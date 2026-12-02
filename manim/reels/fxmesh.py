"""fxmesh.py - mặt cong tham số (u, v) dựng bằng splat điểm + z-buffer (numpy), đi kèm fx3d.OrthoCam.

Dùng cho tờ giấy bị cuộn / uốn / dán (hình vuông -> hình trụ -> xuyến, chai Klein): lấy mẫu dày lưới (u, v),
chiếu trực giao, mỗi điểm ảnh giữ mẫu gần camera nhất, lấp lỗ nhỏ, tô bóng hai mặt (mặt trước / mặt sau khác màu:
với mặt không định hướng được, hai màu gặp nhau ở chỗ dán - đúng điều cần thấy).

  param_grid(fn, u0, u1, nu, v0, v1, nv)     -> U, V, P (nu, nv, 3), N (nu, nv, 3) pháp tuyến tham số Pu x Pv
  render_param(P, N, colF, colB, cam, rect)  -> (rgba uint8, độ sâu, mặt nạ, info)  (cùng định dạng với fxsdf)
  grid_tint(U, V, n)                         -> hệ số tối nhẹ theo lưới n x n (thấy tờ giấy bị kéo giãn)
Ảnh trả về đưa vào fxsdf.sdf_image(); vẽ đường sáng trên mặt có che khuất bằng fxsdf.visible_mask().
"""
import numpy as np


def param_grid(fn, u0, u1, nu, v0, v1, nv):
    u = np.linspace(u0, u1, nu)
    v = np.linspace(v0, v1, nv)
    U, V = np.meshgrid(u, v, indexing="ij")
    P = fn(U, V)                                  # (nu, nv, 3)
    Pu = np.gradient(P, axis=0)
    Pv = np.gradient(P, axis=1)
    N = np.cross(Pu, Pv)
    N /= np.linalg.norm(N, axis=2, keepdims=True) + 1e-12
    return U, V, P, N


def grid_tint(U, V, n=8, width=0.035, depth=0.22):
    fu = np.abs(((U * n) + 0.5) % 1.0 - 0.5)
    fv = np.abs(((V * n) + 0.5) % 1.0 - 0.5)
    line = np.clip(1 - np.minimum(fu, fv) / width, 0, 1)
    return 1 - depth * line


def _shade(P, N, base, cam, key=(-0.45, 0.55, 0.70), fill=(0.6, -0.3, 0.3), rim_color=(0.55, 0.85, 1.0)):
    r, u, d = cam.basis()
    Lk = key[0] * r + key[1] * u + key[2] * d
    Lk /= np.linalg.norm(Lk)
    Lf = fill[0] * r + fill[1] * u + fill[2] * d
    Lf /= np.linalg.norm(Lf)
    dk = np.clip(N @ Lk, 0, 1)
    df = np.clip(N @ Lf, 0, 1)
    Hh = (Lk + d) / np.linalg.norm(Lk + d)
    spec = np.clip(N @ Hh, 0, 1) ** 40
    fres = (1 - np.clip(N @ d, 0, 1)) ** 3
    col = base * (0.20 + 0.76 * dk + 0.20 * df)[:, None]
    col += 0.45 * spec[:, None] + 0.35 * fres[:, None] * np.array(rim_color)[None, :]
    return np.clip(col, 0, 1)


def render_param(P, N, colF, colB, cam, rect, ppu=110, fill_passes=2, rim_color=(0.55, 0.85, 1.0)):
    """P, N: (..., 3); colF, colB: (..., 3) hoặc (3,) màu mặt trước (N hướng về camera) / mặt sau."""
    cx, cy, w, h = rect
    W, H = max(int(round(w * ppu)), 2), max(int(round(h * ppu)), 2)
    P = P.reshape(-1, 3)
    N = N.reshape(-1, 3)
    n = len(P)
    colF = np.asarray(colF, float).reshape(-1, 3) if np.ndim(colF) > 1 else np.tile(np.asarray(colF, float), (n, 1))
    colB = np.asarray(colB, float).reshape(-1, 3) if np.ndim(colB) > 1 else np.tile(np.asarray(colB, float), (n, 1))
    assert len(colF) == n and len(colB) == n
    r, u, d = cam.basis()
    sx = P @ r * cam.scale + cam.cx
    sy = P @ u * cam.scale + cam.cy
    dep = P @ d
    j = np.floor((sx - (cx - w / 2)) / w * W).astype(np.int64)
    i = np.floor((cy + h / 2 - sy) / h * H).astype(np.int64)
    ok = np.nonzero((i >= 0) & (i < H) & (j >= 0) & (j < W))[0]
    rgba = np.zeros((H * W, 4), np.float32)
    depth = np.full(H * W, -1e9, np.float32)
    if len(ok):
        order = ok[np.argsort(-dep[ok], kind="stable")]
        pix = i[order] * W + j[order]
        upix, first = np.unique(pix, return_index=True)
        sel = order[first]
        Ns = N[sel]
        front = (Ns @ d) >= 0
        Ns = np.where(front[:, None], Ns, -Ns)
        base = np.where(front[:, None], colF[sel], colB[sel])
        rgba[upix, :3] = _shade(P[sel], Ns, base, cam, rim_color=rim_color)
        rgba[upix, 3] = 1.0
        depth[upix] = dep[sel]
    rgba = rgba.reshape(H, W, 4)
    depth = depth.reshape(H, W)
    # lấp lỗ: điểm ảnh trống có >= 5/8 hàng xóm có mẫu -> lấy trung bình màu, độ sâu lớn nhất
    for _ in range(fill_passes):
        m = rgba[..., 3] > 0
        if m.all():
            break
        acc = np.zeros_like(rgba)
        cnt = np.zeros(m.shape, np.float32)
        dmax = np.full(m.shape, -1e9, np.float32)
        pr = np.pad(rgba, ((1, 1), (1, 1), (0, 0)))
        pm = np.pad(m, 1)
        pd = np.pad(depth, 1, constant_values=-1e9)
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                if di == 0 and dj == 0:
                    continue
                sm = pm[1 + di:1 + di + H, 1 + dj:1 + dj + W]
                acc += pr[1 + di:1 + di + H, 1 + dj:1 + dj + W] * sm[..., None]
                cnt += sm
                dmax = np.maximum(dmax, np.where(sm, pd[1 + di:1 + di + H, 1 + dj:1 + dj + W], -1e9))
        hole = (~m) & (cnt >= 5)
        rgba[hole] = acc[hole] / cnt[hole][:, None]
        depth[hole] = dmax[hole]
    info = dict(W=W, H=H, rect=rect)
    return (np.clip(rgba, 0, 1) * 255).astype(np.uint8), depth, rgba[..., 3] > 0, info
