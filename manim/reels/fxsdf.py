"""fxsdf.py - dựng mặt cong đặc bằng ray marching (numpy) cho reel Manim, đi kèm fx3d.OrthoCam.

Dùng khi cần mặt kín mượt biến hình (cốc -> xuyến, cầu...) mà lưới đa giác Cairo không vẽ nổi: mỗi khung bắn tia trực giao
qua một ô ảnh (thường nửa độ phân giải rồi phóng bilinear), tìm mặt bằng sphere tracing trên hàm khoảng cách có dấu (SDF),
tô bóng (đèn chính + đèn phụ + viền fresnel + bóng che AO), trả ảnh RGBA + bản đồ độ sâu để vẽ đường sáng bị che đúng.

  render_sdf(sdf, cam, rect, color_fn, px_per_unit) -> (rgba uint8, depth, mask, info)
  sdf_image(rgba, rect)                            -> ImageMobject đặt đúng ô rect
  visible_mask(P, cam, depth, info, eps)           -> mảng bool: điểm 3D nào không bị mặt che
  sd_round_cyl, sd_torus_y, sd_sphere, smin, smax  các SDF cơ bản (trục cốc là z, trục lỗ xuyến là y)
"""
import numpy as np
from manim import ImageMobject, RESAMPLING_ALGORITHMS


def _len3(P):
    return np.sqrt((P * P).sum(axis=1))


def sd_sphere(P, c, r):
    return _len3(P - np.asarray(c, np.float32)) - r


def sd_round_cyl(P, c, r, h, rr=0.0):
    """Trụ trục z, tâm c, bán kính r, nửa chiều cao h, bo cạnh rr."""
    q = P - np.asarray(c, np.float32)
    d1 = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - (r - rr)
    d2 = np.abs(q[:, 2]) - (h - rr)
    return np.minimum(np.maximum(d1, d2), 0) + np.sqrt(np.maximum(d1, 0) ** 2 + np.maximum(d2, 0) ** 2) - rr


def sd_torus_y(P, c, R, r):
    """Xuyến có trục (lỗ) theo phương y, vòng lõi nằm trong mặt phẳng xz, tâm c."""
    q = P - np.asarray(c, np.float32)
    a = np.sqrt(q[:, 0] ** 2 + q[:, 2] ** 2) - R
    return np.sqrt(a * a + q[:, 1] ** 2) - r


def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b + (a - b) * h - k * h * (1 - h)


def smax(a, b, k):
    return -smin(-a, -b, k)


def _normal(sdf, P, e=2e-3):
    k = np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1]], np.float32)
    n = np.zeros_like(P)
    for v in k:
        n += v[None, :] * sdf(P + e * v[None, :])[:, None]
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9)


def render_sdf(sdf, cam, rect, color_fn, px_per_unit=60, max_steps=80, start=7.0, far=14.0,
               key=(-0.45, 0.55, 0.70), fill=(0.6, -0.3, 0.3), rim_color=(0.55, 0.85, 1.0), ao=True):
    """rect = (cx, cy, w, h) theo đơn vị khung. key/fill: hướng đèn theo trục màn hình (phải, lên, tới camera).
    color_fn(P, N) -> (n,3) màu nền 0..1 tại các điểm trúng. Trả (rgba uint8 HxWx4, độ sâu HxW, mặt nạ, info)."""
    cx, cy, w, h = rect
    W, H = int(round(w * px_per_unit)), int(round(h * px_per_unit))
    r, u, d = [v.astype(np.float32) for v in cam.basis()]
    xs = cx - w / 2 + (np.arange(W) + 0.5) * w / W
    ys = cy + h / 2 - (np.arange(H) + 0.5) * h / H
    X, Y = np.meshgrid(xs, ys)
    a = ((X.ravel() - cam.cx) / cam.scale).astype(np.float32)
    b = ((Y.ravel() - cam.cy) / cam.scale).astype(np.float32)
    O = a[:, None] * r[None, :] + b[:, None] * u[None, :] + start * d[None, :]
    D = -d
    n = len(O)
    t = np.zeros(n, np.float32)
    hit = np.zeros(n, bool)
    act = np.arange(n)
    eps = 0.6 / (px_per_unit * cam.scale)
    for _ in range(max_steps):
        if len(act) == 0:
            break
        P = O[act] + t[act, None] * D[None, :]
        f = sdf(P)
        done = f < eps
        hit[act[done]] = True
        t[act] += np.where(done, 0, np.maximum(f, eps * 0.5) * 0.9)
        keep = (~done) & (t[act] < far)
        act = act[keep]
    rgba = np.zeros((n, 4), np.float32)
    depth = np.full(n, -1e9, np.float32)
    idx = np.nonzero(hit)[0]
    if len(idx):
        P = O[idx] + t[idx, None] * D[None, :]
        N = _normal(sdf, P)
        base = color_fn(P, N)
        Lk = key[0] * r + key[1] * u + key[2] * d
        Lk /= np.linalg.norm(Lk)
        Lf = fill[0] * r + fill[1] * u + fill[2] * d
        Lf /= np.linalg.norm(Lf)
        V = d
        dk = np.clip(N @ Lk, 0, 1)
        df = np.clip(N @ Lf, 0, 1)
        Hh = (Lk + V) / np.linalg.norm(Lk + V)
        spec = np.clip(N @ Hh, 0, 1) ** 48
        fres = (1 - np.clip(N @ V, 0, 1)) ** 3
        occ = np.ones(len(idx), np.float32)
        if ao:
            s = 0.0
            for k, hh in enumerate((0.06, 0.14, 0.28)):
                s += (hh - sdf(P + N * hh)) / (2 ** k)
            occ = np.clip(1 - 1.6 * s, 0.25, 1)
        col = base * (0.16 + 0.80 * dk + 0.22 * df)[:, None] * occ[:, None]
        col += 0.55 * spec[:, None] + 0.45 * fres[:, None] * np.array(rim_color, np.float32)[None, :]
        rgba[idx, :3] = np.clip(col, 0, 1)
        rgba[idx, 3] = 1.0
        depth[idx] = P @ d
    info = dict(W=W, H=H, rect=rect)
    return ((rgba.reshape(H, W, 4) * 255).astype(np.uint8), depth.reshape(H, W), hit.reshape(H, W), info)


def sdf_image(rgba, rect):
    cx, cy, w, h = rect
    im = ImageMobject(rgba)
    im.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    im.stretch_to_fit_width(w).stretch_to_fit_height(h).move_to([cx, cy, 0])
    return im


def visible_mask(P, cam, depth, info, eps=0.04):
    """True nếu điểm 3D P không bị mặt che (so với bản đồ độ sâu)."""
    S = cam.project(P)
    cx, cy, w, h = info["rect"]
    W, H = info["W"], info["H"]
    i = np.clip(((cy + h / 2 - S[:, 1]) / h * H).astype(int), 0, H - 1)
    j = np.clip(((S[:, 0] - (cx - w / 2)) / w * W).astype(int), 0, W - 1)
    # lấy độ sâu lớn nhất trong ô 3x3 để mép mặt không làm nét nhấp nháy
    best = np.full(len(P), -1e9, np.float32)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            best = np.maximum(best, depth[np.clip(i + di, 0, H - 1), np.clip(j + dj, 0, W - 1)])
    return S[:, 2] >= best - eps
