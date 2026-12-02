"""Reel bài 05.01 Phân loại mặt: "Dán hình vuông: hình trụ, mặt xuyến, chai Klein" (~2 phút 30 giây, im lặng,
lời dẫn ở vo_scripts_gluing_surfaces.py).
Render (máy dựng): ./render_parallel.sh gluing_surfaces.py GluingSurfaces 150 6 gluing-square-surfaces
Xem trước một khung: FX_T=50 manim -s -qh gluing_surfaces.py GluingSurfaces     (thử một đoạn: FX_RANGE=40,66)
Dùng fxmesh.py (mặt tham số dựng bằng splat + z-buffer, hai mặt hai màu) + fxsdf.py + fx3d.py + fx_glow.py.

Hình học: tờ giấy (u, v) ∈ [0,1]², rộng W = 3 theo u, cao 3 theo v. Cạnh trái/phải là b (dán trước, cuộn quanh trục
đứng thành hình trụ bán kính W/2π), cạnh dưới/trên là a. Mặt xuyến: kéo ống dài ra 6.2 rồi uốn trục ống thành
đường tròn bán kính 6.2/2π > W/2π. Chai Klein: tham số "hình chai" quen thuộc, nét bút quét dọc chai.
Kiểm tra khi dựng (assert): bốn góc dồn về một điểm ở mặt xuyến (V = 1); đi một vòng dọc chai Klein theo
v = π/2 thì quay về đúng điểm cũ nhưng pháp tuyến bị lật (không định hướng được); hai đầu chai dán ngược chiều.
"""
import numpy as np
from fx3d import *
from fx3d import _vm
from fxsdf import render_sdf, sdf_image, visible_mask, smin
from fxmesh import param_grid, render_param, grid_tint

TOTAL = 150.0
PPU = 110
W = 3.0
H0, H1 = 3.0, 6.2
RT = W / (2 * np.pi)
A_COL = "#ffd166"          # cạnh a
B_COL = "#ff6f91"          # cạnh b
TEAL = "#2fd3c8"
RED = "#ff5c6c"
FRONT = np.array([0.24, 0.78, 0.84])
BACK = np.array([1.00, 0.56, 0.42])
lerp = lambda a, b, s: a + (b - a) * s


# ---------------------------------------------------------- tham số theo thời gian
def c_of(T):          # cuộn (dán b)
    return ramp(T, 24.0, 36.0) - ramp(T, 67.5, 73.0) + ramp(T, 75.0, 82.0)


def st_of(T):         # kéo dài ống
    return ramp(T, 40.0, 46.5) - ramp(T, 66.8, 71.0)


def b_of(T):          # uốn trục ống (dán a)
    return ramp(T, 45.5, 57.0) - ramp(T, 66.0, 70.0)


def klein_mode(T):
    return T >= 72.6


def sweep_of(T):
    return np.pi * sstep(ramp(T, 86.5, 99.0))


# ---------------------------------------------------------- tờ giấy
def _sinc(x):
    return np.sinc(x / np.pi)


def sheet(U, V, c, b, st):
    s = (U - 0.5) * W
    phi = s * (2 * np.pi * c / W)
    x = s * _sinc(phi)
    y = s * (phi / 2) * _sinc(phi / 2) ** 2 - c * RT
    Hs = lerp(H0, H1, st)
    t = (V - 0.5) * Hs
    psi = t * (2 * np.pi * b / Hs)
    ax = t * (psi / 2) * _sinc(psi / 2) ** 2 - b * Hs / (2 * np.pi)
    az = t * _sinc(psi)
    X = ax + x * np.cos(psi)
    Z = az - x * np.sin(psi)
    return np.stack([X, y + 0 * X, Z], -1)


def sheet_pn(u, v, c, b, st, e=1e-3):
    P = sheet(u, v, c, b, st)
    Pu = sheet(u + e, v, c, b, st) - sheet(u - e, v, c, b, st)
    Pv = sheet(u, v + e, c, b, st) - sheet(u, v - e, c, b, st)
    N = np.cross(Pu, Pv)
    return P, N / (np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12)


# ---------------------------------------------------------- chai Klein (tham số hình chai)
def klein_raw(u, v):
    cu, su, cv, sv = np.cos(u), np.sin(u), np.cos(v), np.sin(v)
    x = -2 / 15 * cu * (3 * cv - 30 * su + 90 * cu ** 4 * su - 60 * cu ** 6 * su + 5 * cu * cv * su)
    y = -1 / 15 * su * (3 * cv - 3 * cu ** 2 * cv - 48 * cu ** 4 * cv + 48 * cu ** 6 * cv - 60 * su + 5 * cu * cv * su
                        - 5 * cu ** 3 * cv * su - 80 * cu ** 5 * cv * su + 80 * cu ** 7 * cv * su)
    z = 2 / 15 * (3 + 5 * cu * su) * sv
    return np.stack([x, -z, y], -1)            # (x, -z, y): thân chai đứng, mặt v = π/2 quay về phía camera


_G = klein_raw(*np.meshgrid(np.linspace(0, np.pi, 200), np.linspace(0, 2 * np.pi, 120), indexing="ij")).reshape(-1, 3)
K_C = (_G.min(0) + _G.max(0)) / 2
K_S = 3.3 / (_G[:, 2].max() - _G[:, 2].min())


def klein(u, v, scale=None):
    s = K_S if scale is None else scale
    return (klein_raw(u, v) - K_C) * s


def klein_n(u, v, e=1e-4):
    Pu = klein(u + e, v) - klein(u - e, v)
    Pv = klein(u, v + e) - klein(u, v - e)
    N = np.cross(Pu, Pv)
    return N / (np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12)


# ---------------------------------------------------------- kiểm tra hình học
def _checks():
    corners = np.array([sheet(np.float64(u), np.float64(v), 1.0, 1.0, 1.0) for u in (0, 1) for v in (0, 1)])
    assert np.ptp(corners, axis=0).max() < 1e-6, "4 góc phải dồn về 1 đỉnh"
    assert H1 / (2 * np.pi) > RT + 0.3, "xuyến không được tự cắt"
    p0, p1 = klein(np.float64(0), np.float64(np.pi / 2)), klein(np.float64(np.pi), np.float64(np.pi / 2))
    assert np.linalg.norm(p0 - p1) < 1e-9, "đi một vòng phải quay về điểm cũ"
    n0, n1 = klein_n(np.float64(1e-3), np.float64(np.pi / 2)), klein_n(np.float64(np.pi - 1e-3), np.float64(np.pi / 2))
    assert float(n0 @ n1) < -0.9, "pháp tuyến phải bị lật"
    v = np.linspace(0, 2 * np.pi, 50)
    assert np.allclose(klein(np.zeros_like(v) + np.pi, v), klein(np.zeros_like(v), np.pi - v), atol=1e-9), "dán ngược chiều"


_checks()


# ---------------------------------------------------------- camera
CAM = [(0.0, (-90.0, 8.0, 1.3, 0.0, 0.8)),
       (22.0, (-90.0, 8.0, 1.3, 0.0, 0.8)),
       (36.0, (30.0, 22.0, 1.35, 0.0, 0.8)),       # vòng ra sau để thấy đường dán b
       (46.0, (45.0, 26.0, 1.15, 0.0, 0.8)),
       (58.0, (60.0, 30.0, 1.3, 0.0, 0.8)),       # đỉnh duy nhất nằm phía +y
       (66.0, (85.0, 34.0, 1.3, 0.0, 0.8)),
       (73.0, (270.0, 8.0, 1.3, 0.0, 0.8)),
       (75.0, (270.0, 8.0, 1.3, 0.0, 0.8)),
       (84.0, (400.0, 22.0, 1.35, 0.0, 0.8)),
       (99.0, (290.0, 18.0, 1.15, 0.0, 0.6)),      # mặt v = π/2 của chai quay về phía camera (-y)
       (101.0, (282.0, 14.0, 1.15, 0.0, 0.6)),
       (112.0, (250.0, 16.0, 1.15, 0.0, 0.6))]


def cam(T):
    return cam_at(CAM, T)


def project_bounds(c, lo, hi, pad=0.12):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    C = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    S = c.project(C)
    x0, x1 = max(S[:, 0].min() - pad, -4.55), min(S[:, 0].max() + pad, 4.55)
    y0, y1 = max(S[:, 1].min() - pad, -8.05), min(S[:, 1].max() + pad, 8.05)
    return ((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)


def glow_path3(P3, c, depth, info, color, op=1.0, width=3.4, closed=False, faint=0.22, frac=1.0, pen=False):
    """Đường 3D (trên mặt): đoạn thấy được phát sáng, đoạn bị che vẽ mờ. frac < 1: vẽ dần (có đầu bút)."""
    g = VGroup()
    if op <= 0.003 or len(P3) < 2:
        return g
    if frac < 0.999:
        k = max(2, int(round(frac * len(P3))))
        P3, closed = P3[:k], False
    vis = visible_mask(P3, c, depth, info) if depth is not None else np.ones(len(P3), bool)
    S = c.screen(P3)
    if closed:
        S = np.vstack([S, S[:1]])
        vis = np.concatenate([vis, vis[:1]])
    g.add(_vm(S, color, 1.5, faint * op))
    a = None
    for i in range(len(S) + 1):
        v = vis[i] if i < len(S) else False
        if v and a is None:
            a = i
        if not v and a is not None:
            if i - a > 1:
                g.add(glow_line(S[a:i], color, width, op, glow=(12.0, 0.10, 6.0, 0.22)))
            a = None
    if pen or frac < 0.999:
        g.add(gdot(S[-1], color, op, radius=0.05, halo=0.23, layers=7, peak=0.6))
    return g


def chevron(P, t, n, c, color, op, double=False, size=0.13, vis=True):
    """Mũi tên chữ V trên mặt tại P, chỉ theo tiếp tuyến t (3D), mặt phẳng mũi tên vuông góc pháp tuyến n."""
    g = VGroup()
    if op <= 0.003:
        return g
    t = t / (np.linalg.norm(t) + 1e-12)
    s = np.cross(n, t)
    s = s / (np.linalg.norm(s) + 1e-12)
    for k in ((0.0, 0.11) if double else (0.0,)):
        tip = P + t * (size * 0.5 + k)
        pts = np.array([tip - t * size + s * size * 0.75, tip, tip - t * size - s * size * 0.75])
        g.add(glow_line(c.screen(pts), color, 3.4, op * (1.0 if vis else 0.3), glow=(10.0, 0.10, 5.0, 0.22)))
    return g


def gdot(pt, color, op, radius=0.04, halo=0.16, layers=6, peak=0.55):
    """Chấm sáng có độ đục tổng op (không dùng glow_dot().set_opacity: lệnh đó làm quầng thành đĩa đặc)."""
    g = glow_dot(pt, color, radius=radius, halo=halo, layers=layers, peak=peak * op)
    g[-1].set_fill(opacity=op)
    return g


def toward_cam(P, N, c, off=0.018):
    d = c.basis()[2]
    sgn = np.sign(N @ d)
    sgn[sgn == 0] = 1
    return P + off * N * sgn[..., None]


class GluingSurfaces(TimelineScene):
    TOTAL = TOTAL

    # ---------------------------------------------------------- chữ cố định
    def overlays(self, t):
        T = lambda: t.get_value()
        title = Text("Dán hình vuông thành mặt cong", font=SERIF, font_size=42).move_to([0, 6.55, 0])
        title.set_color_by_gradient("#5ad8ff", "#b18cff", "#ff6f91")
        caps = captions(t, [
            (0.6, 11.6, "Một tờ giấy vuông, bốn cạnh gắn chữ và mũi tên"),
            (12.0, 21.6, "Luật dán: hai cạnh cùng chữ dán vào nhau, mũi tên trùng chiều"),
            (22.0, 39.4, "Dán hai cạnh b: được hình trụ", B_COL),
            (39.8, 47.4, "Cao su mà: kéo ống dài ra…"),
            (47.8, 57.4, "…uốn cong lại, dán hai cạnh a: mặt xuyến T²", A_COL),
            (57.8, 66.4, "Bốn góc dồn về một đỉnh"),
            (66.8, 74.4, "Làm lại, nhưng đổi chiều một mũi tên a", RED),
            (74.8, 86.0, "Dán b như cũ; hai vòng a ở hai đầu ống ngược chiều nhau"),
            (86.4, 93.6, "Muốn dán ngược chiều, ống phải luồn xuyên qua thành của chính nó"),
            (94.0, 100.4, "Đó là chai Klein K (trong R³ phải tự cắt, trong R⁴ thì không)", TEAL),
            (100.8, 106.6, "Đi dọc chai một vòng, mang theo một mũi tên pháp tuyến"),
            (107.0, 112.0, "Quay về chỗ cũ thì mũi tên bị lật: K không định hướng được", RED),
            (112.4, 124.6, "Định lý phân loại: mặt đóng chỉ cần biết hai điều"),
            (125.0, 150.5, "Có định hướng được không, và đặc trưng Euler χ bằng bao nhiêu"),
        ], y=5.78, size=24)
        # chữ a, b cạnh tờ giấy (bám theo hình)
        labs = VGroup()
        for name, uv, col, off in (("a", (0.5, 0.0), A_COL, (0, -0.32)), ("a", (0.5, 1.0), A_COL, (0, 0.32)),
                                   ("b", (0.0, 0.5), B_COL, (-0.32, 0)), ("b", (1.0, 0.5), B_COL, (0.32, 0))):
            m = Text(name, font=SERIF, font_size=34, color=col, slant=ITALIC)
            m.uv, m.off = uv, np.array([*off, 0.0])

            def upd(x):
                T_ = T()
                c = cam(T_)
                P = sheet(np.float64(x.uv[0]), np.float64(x.uv[1]), c_of(T_), b_of(T_), st_of(T_))
                x.move_to(c.screen([P])[0] + x.off)
                x.set_opacity(max(window(T_, 4.5, 23.5, 0.6), window(T_, 71.0, 75.5, 0.6)))
            m.add_updater(upd)
            upd(m)
            labs.add(m)
        # từ biên
        words = VGroup()
        for s, t0, t1 in (("từ biên:  a b a⁻¹ b⁻¹   →   mặt xuyến", 13.0, 66.4), ("từ biên:  a b a b⁻¹   →   chai Klein", 73.5, 112.0)):
            m = Text(s, font=SERIF, font_size=27, color=INK).move_to([0, -3.75, 0])
            m.t0, m.t1 = t0, t1
            m.add_updater(lambda x: x.set_opacity(window(T(), x.t0, x.t1, 0.5)))
            words.add(m)
        # đếm V, E, F
        vef = VGroup()
        for k, (s, t0, col) in enumerate((("4 góc → 1 đỉnh:  V = 1", 58.2, INK), ("4 cạnh → 2 cạnh a, b:  E = 2", 59.6, INK),
                                          ("1 mặt:  F = 1", 61.0, INK), ("χ = V − E + F = 0", 62.4, A_COL))):
            m = Text(s, font=SERIF if k == 3 else FONT, font_size=30 if k == 3 else 23, color=col)
            m.move_to([0, -4.45 - 0.55 * k, 0])
            m.t0 = t0
            m.add_updater(lambda x: x.set_opacity(window(T(), x.t0, 66.4, 0.5)))
            vef.add(m)
        # bộ sưu tập (phân loại)
        gal = VGroup()
        for k, (s, sub, col) in enumerate((("S²", "χ = 2 · định hướng được", TEAL), ("T²", "χ = 0 · định hướng được", TEAL),
                                           ("Σ₂", "χ = −2 · định hướng được", TEAL), ("K", "χ = 0 · không định hướng", RED))):
            cx, cy = GAL[k][0], GAL[k][1]
            a = Text(s, font=SERIF, font_size=32, color=INK).move_to([cx, cy - 1.3, 0])
            b = Text(sub, font=FONT, font_size=18, color=col).move_to([cx, cy - 1.72, 0])
            for m in (a, b):
                m.t0 = 113.0 + 1.6 * k
                m.add_updater(lambda x: x.set_opacity(window(T(), x.t0, 151, 0.5)))
            gal.add(a, b)
        fl = VGroup()
        lines = [("định hướng được, giống g:   χ = 2 − 2g", 126.0, INK, 24, SERIF),
                 ("không định hướng, k mặt RP²:   χ = 2 − k", 128.0, INK, 24, SERIF),
                 ("T² và K cùng χ = 0, khác nhau ở tính định hướng", 130.5, INK, 21, FONT),
                 ("K ≅ RP² # RP²", 132.5, TEAL, 26, SERIF),
                 ("Đố bạn: hình vuông với từ biên a b a b cho mặt nào?", 136.0, A_COL, 23, FONT)]
        for k, (s, t0, col, sz, fnt) in enumerate(lines):
            m = Text(s, font=fnt, font_size=sz, color=col)
            if m.width > 8.3:
                m.scale_to_fit_width(8.3)
            m.move_to([0, -2.75 - 0.66 * k, 0])
            m.t0 = t0
            m.add_updater(lambda x: x.set_opacity(window(T(), x.t0, 151, 0.6)))
            fl.add(m)
        return [title, caps, labs, words, vef, gal, fl]

    # ---------------------------------------------------------- hình động
    def frame(self, T):
        g = Group()
        c = cam(T)
        if T < 90.6:
            g.add(*self.sheet_phase(T, c))
        if 86.0 <= T < 112.6:
            g.add(*self.klein_phase(T, c))
        if T >= 111.8:
            g.add(*self.gallery(T))
        return g

    def sheet_phase(self, T, c):
        cc, bb, st = c_of(T), b_of(T), st_of(T)
        op = sstep(ramp(T, 6.5, 9.0)) * (1 - sstep(ramp(T, 87.0, 90.5)))
        out = []
        depth = info = None
        if op > 0.003:
            nu = 520
            nv = int(520 + 480 * st)
            U, V, P, N = param_grid(lambda u, v: sheet(u, v, cc, bb, st), 0, 1, nu, 0, 1, nv)
            tint = grid_tint(U, V, 8)[..., None]
            Hs = lerp(H0, H1, st)
            B = max(W, Hs) / 2 + 0.3
            rect = project_bounds(c, [-B, -B, -B], [B, B, B])
            rgba, depth, mask, info = render_param(P, N, FRONT[None, None, :] * tint, BACK[None, None, :] * tint, c, rect, PPU)
            im = sdf_image(rgba, rect)
            im.set_opacity(op)
            out.append(im)
        # cạnh a, b + mũi tên + góc
        lines = VGroup()
        e_op = window(T, 0.8, 87.5, 0.8)
        draw = ramp(T, 1.0, 6.5)                         # bút vẽ chu vi lúc mở đầu
        n = 140
        s_ = np.linspace(0, 1, n)
        z_ = np.zeros(n)
        o_ = np.ones(n)
        flip = -1.0 if klein_mode(T) else 1.0
        flip_flash = np.exp(-((T - 72.6) / 0.35) ** 2)
        # theo chiều vẽ: dưới (a), phải (b), trên (a), trái (b)
        edges = [("a", s_, z_, 1.0, A_COL), ("b", o_, s_, 1.0, B_COL), ("a", s_[::-1], o_, 1.0, A_COL), ("b", z_, s_[::-1], 1.0, B_COL)]
        for k, (nm, uu, vv, _, col) in enumerate(edges):
            fr = np.clip(draw * 4 - k, 0, 1)
            if fr <= 0:
                continue
            P, Nn = sheet_pn(uu, vv, cc, bb, st)
            P = toward_cam(P, Nn, c)
            hi = 1.0
            if 12.5 <= T <= 21.6:                        # nhấn từng cặp khi nói luật dán
                hi = 1 + 0.6 * (window(T, 13.0, 16.4, 0.4) if nm == "b" else window(T, 17.0, 21.0, 0.4))
            lines.add(glow_path3(P, c, depth, info, col, e_op * min(hi, 1.0), width=3.4 * hi, frac=fr))
            if fr >= 0.999 and draw >= 0.999:
                m = n // 2
                # chiều mũi tên theo tham số: a theo +u, b theo +v (cạnh trên đảo khi ở phần chai Klein)
                if nm == "a":
                    i0, i1 = (m - 2, m + 2) if uu[0] < uu[-1] else (m + 2, m - 2)
                    sgn = flip if vv[0] > 0.5 else 1.0
                else:
                    i0, i1 = (m - 2, m + 2) if vv[0] < vv[-1] else (m + 2, m - 2)
                    sgn = 1.0
                tvec = (P[i1] - P[i0]) * sgn
                vis = visible_mask(P[m:m + 1], c, depth, info)[0] if depth is not None else True
                aop = e_op * window(T, 7.0, 86.4, 0.5)
                colr = col
                if nm == "a" and vv[0] > 0.5 and flip_flash > 0.05:
                    colr = interpolate_color(ManimColor(col), ManimColor(RED), min(1.0, flip_flash * 1.5))
                lines.add(chevron(P[m], tvec, Nn[m], c, colr, aop, double=(nm == "b"), vis=vis))
        if draw < 0.999:
            pass
        # bốn góc
        dots = VGroup()
        d_op = window(T, 7.0, 66.4, 0.5) * (1 - 0.0)
        if d_op > 0:
            for (u, v) in ((0, 0), (1, 0), (1, 1), (0, 1)):
                P, Nn = sheet_pn(np.array([u], float), np.array([v], float), cc, bb, st)
                P = toward_cam(P, Nn, c, 0.03)
                vis = visible_mask(P, c, depth, info)[0] if depth is not None else True
                dots.add(gdot(c.screen(P)[0], WHITE, d_op * (1.0 if vis else 0.3), radius=0.04, halo=0.17))
            Pv, _ = sheet_pn(np.array([0.0]), np.array([0.0]), cc, bb, st)
            dots.add(ring_pulse(c.screen(Pv)[0], T, 57.2, WHITE, r_max=0.7, dur=1.2))
        out += [lines, dots]
        return out

    def klein_phase(self, T, c):
        Umax = sweep_of(T)
        out = []
        depth = info = None
        rings = VGroup()
        if Umax > 0.02:
            nu = max(12, int(760 * Umax / np.pi))
            U, V, P, N = param_grid(lambda u, v: klein(u, v), 0, Umax, nu, 0, 2 * np.pi, 560)
            tint = grid_tint(U / np.pi, V / (2 * np.pi), 8)[..., None]
            rect = project_bounds(c, [-1.9, -1.9, -1.9], [1.9, 1.9, 1.9])
            rgba, depth, mask, info = render_param(P, N, FRONT[None, None, :] * tint, BACK[None, None, :] * tint, c, rect, PPU)
            out.append(sdf_image(rgba, rect))
        v = np.linspace(0, 2 * np.pi, 160)
        op = window(T, 86.5, 111.8, 0.6)
        # vòng đầu (u = 0) màu a, vòng đầu bút (u = Umax) phát sáng
        P0 = klein(np.zeros_like(v), v)
        N0 = klein_n(np.zeros_like(v) + 1e-3, v)
        rings.add(glow_path3(toward_cam(P0, N0, c), c, depth, info, A_COL, op, closed=True))
        k = 40                                           # v = π/2 là chỉ số gần 40/160
        k = int(np.argmin(np.abs(v - np.pi / 2)))
        rings.add(chevron(toward_cam(P0[k:k + 1], N0[k:k + 1], c)[0], P0[k + 1] - P0[k - 1], N0[k], c, A_COL, op * window(T, 87.0, 101.0, 0.4)))
        if T < 100.4:
            u1 = np.full_like(v, Umax)
            P1 = klein(u1, v)
            N1 = klein_n(np.clip(u1, 1e-3, np.pi - 1e-3), v)
            lead = glow_path3(toward_cam(P1, N1, c), c, depth, info, WHITE, op, width=3.0, closed=True)
            rings.add(lead)
            if Umax > np.pi * 0.985:
                rings.add(chevron(toward_cam(P1[k:k + 1], N1[k:k + 1], c)[0], P1[k + 1] - P1[k - 1], N1[k], c, RED, op * window(T, 99.0, 101.0, 0.3), size=0.17))
            if Umax > np.pi * 0.995:
                rings.add(ring_pulse(c.screen(P1[k:k + 1])[0], T, 99.1, A_COL, r_max=0.8, dur=1.3))
        # người đi bộ: mũi tên pháp tuyến dọc v = π/2
        if 100.6 <= T <= 112.6:
            w = ramp(T, 101.2, 108.2)
            uu = np.linspace(0, np.pi, 300)
            vv = np.full_like(uu, np.pi / 2)
            path = klein(uu, vv)
            pn = klein_n(np.clip(uu, 1e-3, np.pi - 1e-3), vv)
            wop = window(T, 100.8, 111.8, 0.5)
            rings.add(glow_path3(toward_cam(path, pn, c, 0.03), c, depth, info, TEAL, wop * 0.8, width=2.4, frac=max(w, 0.01), pen=False))
            j = int(round(w * (len(uu) - 1)))
            base = path[j] + 0.03 * pn[j]
            n0 = pn[0]
            # mũi tên lúc xuất phát (để so sánh)
            ghost = np.array([path[0], path[0] + 0.55 * n0])
            rings.add(glow_line(c.screen(ghost), WHITE, 2.4, wop * 0.55, glow=(8.0, 0.08, 4.0, 0.16)))
            col = interpolate_color(ManimColor(WHITE), ManimColor(RED), ramp(T, 107.6, 108.4))
            tipP = base + 0.55 * pn[j]
            vis = visible_mask(np.array([base, tipP]), c, depth, info)
            o2 = wop * (1.0 if vis.any() else 0.35)
            rings.add(glow_line(c.screen(np.array([base, tipP])), col, 3.6, o2, glow=(12.0, 0.10, 6.0, 0.22)))
            rings.add(gdot(c.screen([tipP])[0], col, o2, radius=0.045, halo=0.15))
            rings.add(gdot(c.screen([base])[0], TEAL, o2, radius=0.035, halo=0.14))
            rings.add(ring_pulse(c.screen([path[0]])[0], T, 108.3, RED, r_max=0.8, dur=1.2))
        fade = 1 - sstep(ramp(T, 111.8, 112.6))
        if out:
            out[0].set_opacity(fade)
        out.append(rings)
        return out

    def gallery(self, T):
        out = []
        th = -60.0 + 14.0 * (T - 112.0)
        for k in range(4):
            cx, cy = GAL[k]
            op = sstep(ramp(T, 112.4 + 1.6 * k, 113.6 + 1.6 * k))
            if op <= 0.003:
                continue
            c = OrthoCam(th + 25 * k, 28.0, 0.62, cx, cy)
            rect = (cx, cy, 4.2, 2.6)
            if k == 2:
                def sdf(P):
                    q1 = P - np.array([-0.95, 0, 0], np.float32)
                    q2 = P - np.array([0.95, 0, 0], np.float32)
                    a1 = np.sqrt(q1[:, 0] ** 2 + q1[:, 1] ** 2) - 0.85
                    a2 = np.sqrt(q2[:, 0] ** 2 + q2[:, 1] ** 2) - 0.85
                    return smin(np.sqrt(a1 * a1 + q1[:, 2] ** 2) - 0.33, np.sqrt(a2 * a2 + q2[:, 2] ** 2) - 0.33, 0.18)
                rgba, _, _, _ = render_sdf(sdf, c, rect, lambda P, N: np.repeat(FRONT[None, :].astype(np.float32), len(P), 0),
                                           PPU, start=5.0, far=10.0, ao=True)
            else:
                if k == 0:
                    fn = lambda u, v: 1.05 * np.stack([np.sin(u) * np.cos(v), np.sin(u) * np.sin(v), np.cos(u)], -1)
                    U, V, P, N = param_grid(fn, 1e-3, np.pi - 1e-3, 260, 0, 2 * np.pi, 420)
                elif k == 1:
                    fn = lambda u, v: np.stack([(1.05 + 0.42 * np.cos(u)) * np.cos(v), (1.05 + 0.42 * np.cos(u)) * np.sin(v), 0.42 * np.sin(u)], -1)
                    U, V, P, N = param_grid(fn, 0, 2 * np.pi, 260, 0, 2 * np.pi, 520)
                else:
                    fn = lambda u, v: klein(u, v, K_S * 0.9)
                    U, V, P, N = param_grid(fn, 0, np.pi, 480, 0, 2 * np.pi, 300)
                rgba, _, _, _ = render_param(P, N, FRONT, FRONT if k < 3 else BACK, c, rect, PPU)
            im = sdf_image(rgba, rect)
            im.set_opacity(op)
            out.append(im)
        return out


GAL = [(-2.15, 3.05), (2.15, 3.05), (-2.15, -0.15), (2.15, -0.15)]
