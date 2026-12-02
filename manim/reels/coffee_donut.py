"""Reel bài 09.01 Cốc cà phê và bánh donut (~2 phút 30 giây, im lặng, lời dẫn ở vo_scripts_coffee_donut.py).
Render (máy dựng): ./render_parallel.sh coffee_donut.py CoffeeDonut 150 6 coffee-donut-morph
Xem trước một khung: FX_T=50 manim -s -qh coffee_donut.py CoffeeDonut      (thử một đoạn: FX_RANGE=38,64)
Dùng fxsdf.py (mặt đặc dựng bằng ray marching + bản đồ độ sâu để vòng sáng bị che đúng) + fx3d.py + fx_glow.py.

Hình học (trục cốc = z, quai nằm trong mặt xz, lỗ quai có trục y):
  thân cốc = trụ bo cạnh, lòng cốc = trụ khoét bớt; quai = cả một mặt xuyến, nửa trong nằm chìm trong thành cốc.
  đổ đầy (f: 0 → 1): đáy lòng cốc dâng lên tới miệng → cốc thành khối đặc có quai.
  biến hình (m: 0 → 1): thân co lại thành viên nhỏ nằm trong ống, quai phình thành xuyến R = 1.5, r = 0.6,
  cuối cùng xoay 90° quanh trục x cho xuyến nằm ngang.
Kiểm tra khi dựng (assert): trong suốt quá trình biến hình, trục của lỗ (đường thẳng song song y qua tâm quai)
không chạm vật → lỗ không bao giờ bị lấp; viên thân cuối nằm trọn trong ống xuyến.
"""
import numpy as np
from fx3d import *
from fx3d import _vm
from fxsdf import render_sdf, sdf_image, visible_mask, sd_round_cyl, sd_torus_y, sd_sphere, smin, smax

TOTAL = 150.0
PPU = 84                     # điểm ảnh ray march trên một đơn vị khung (khung rộng 9 → ~760 px, phóng bilinear lên 1080)
RING = "#ffd166"
RED = "#ff5c6c"
TEAL = "#2fd3c8"
lerp = lambda a, b, s: a + (b - a) * s

# ---------------------------------------------------------- tham số theo thời gian
def fill_of(T):
    return ramp(T, 29.0, 37.0) - ramp(T, 81.5, 84.0) + ramp(T, 86.0, 88.0)


def morph_of(T):
    return ramp(T, 38.5, 64.0) - ramp(T, 75.5, 81.5) + ramp(T, 88.0, 94.5)


def ice_of(T):
    return ramp(T, 64.0, 69.0) - ramp(T, 75.0, 76.5) + ramp(T, 93.0, 95.0)


def squash_of(T):
    """Kéo giãn / ép phần luật chơi: hệ số co dãn theo z."""
    x = ramp(T, 11.0, 18.0)
    return 1.0 + 0.28 * np.sin(2 * np.pi * x) * np.sin(np.pi * x)


def alpha_of(m):
    return np.pi / 2 * sstep((m - 0.72) / 0.28) if m > 0.72 else 0.0


def mug_params(f, m):
    return dict(bx=lerp(-0.55, -1.5, m), br=lerp(1.2, 0.32, m), bh=lerp(1.3, 0.32, m), rr=lerp(0.14, 0.30, m),
                hc=lerp(0.85, 0.0, m), R=lerp(0.72, 1.5, m), r=lerp(0.16, 0.6, m), zb=lerp(-1.1, 1.48, f))


def mug_local_sdf(Q, p):
    body = sd_round_cyl(Q, (p["bx"], 0, 0), p["br"], p["bh"], p["rr"])
    handle = sd_torus_y(Q, (p["hc"], 0, 0), p["R"], p["r"])
    s = smin(body, handle, 0.12)
    if p["zb"] < 1.45:
        top = 2.6
        cav = sd_round_cyl(Q, (p["bx"], 0, (p["zb"] + top) / 2), 1.04, (top - p["zb"]) / 2, 0.10)
        s = smax(s, -cav, 0.04)
    return s


def rot_x(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], np.float32)


# ---------------------------------------------------------- kiểm tra hình học
def _checks():
    ys = np.linspace(-3, 3, 241)
    for f in (0.0, 1.0):
        for m in np.linspace(0, 1, 41):
            p = mug_params(f, m)
            L = np.stack([np.full_like(ys, p["hc"]), ys, np.zeros_like(ys)], 1).astype(np.float32)
            assert mug_local_sdf(L, p).min() > 0.05, ("lỗ bị lấp", f, m)
    p = mug_params(1, 1)
    assert p["bx"] == -1.5 and p["br"] + 0.0 < p["r"], "viên thân phải nằm trong ống"
    # lòng cốc (khi rỗng) là chỗ lõm, không xuyên: đáy lòng cốc còn dày
    p = mug_params(0, 0)
    assert p["zb"] > -p["bh"] + 0.15


_checks()

# ---------------------------------------------------------- tô màu
CERAMIC = np.array([0.93, 0.95, 0.98], np.float32)
COFFEE = np.array([0.36, 0.20, 0.10], np.float32)
CREMA = np.array([0.72, 0.50, 0.30], np.float32)
DOUGH = np.array([0.86, 0.60, 0.34], np.float32)
ICING = np.array([1.00, 0.47, 0.63], np.float32)
SPR = np.array([[0.36, 0.85, 1.0], [1.0, 0.82, 0.40], [0.62, 1.0, 0.70], [1.0, 1.0, 1.0]], np.float32)
SPHERE = np.array([0.30, 0.80, 0.86], np.float32)


def donut_color(Pl, Nw, base, w_ice):
    """Pl: toạ độ trong khung xuyến (trục z, chưa co giãn). Nw: pháp tuyến (khung thế giới, z lên)."""
    if w_ice <= 0.002:
        return base
    ang = np.arctan2(Pl[:, 1], Pl[:, 0])
    edge = 0.05 + 0.10 * np.sin(7 * ang) + 0.05 * np.sin(17 * ang + 1.0)
    k = np.clip((Nw[:, 2] - edge) / 0.08, 0, 1)
    col = base * (1 - k[:, None]) + ICING[None, :] * k[:, None]
    cell = np.floor(Pl * 8.0)
    h = np.modf(np.abs(np.sin(cell @ np.array([12.9898, 78.233, 37.719])) * 43758.5453))[0]
    off = Pl * 8.0 - cell - 0.5
    dot = (np.sqrt((off * off).sum(1)) < 0.22) & (h < 0.35) & (k > 0.9)
    if dot.any():
        col[dot] = SPR[(h[dot] * 97).astype(int) % 4]
    return base * (1 - w_ice) + col * w_ice


# ---------------------------------------------------------- camera
CORNER = (-52.0, 22.0)
CAM = [(0.0, (-30.0, 16.0, 1.45, 0.0, 0.9)),
       (10.0, (-52.0, 22.0, 1.45, 0.0, 0.9)),
       (28.0, (-52.0, 22.0, 1.45, 0.0, 0.9)),
       (37.0, (-62.0, 40.0, 1.45, 0.0, 0.9)),     # nhìn chếch xuống thấy cà phê
       (39.0, (-62.0, 34.0, 1.38, 0.0, 0.9)),
       (52.0, (40.0, 26.0, 1.30, 0.0, 0.9)),       # vòng quanh trong lúc biến hình
       (64.0, (128.0, 30.0, 1.30, 0.0, 0.9)),
       (72.0, (228.0, 36.0, 1.30, 0.0, 0.9)),
       (75.0, (248.0, 30.0, 1.30, 0.0, 0.9)),
       (94.0, (308.0, 28.0, 1.32, 0.0, 0.9)),
       (95.0, (310.0, 28.0, 1.32, 0.0, 0.9)),
       (99.0, (270.0, 30.0, 1.25, 0.0, 0.9)),      # đặt cầu cạnh xuyến, nhìn chính diện
       (129.0, (270.0, 30.0, 1.25, 0.0, 0.9)),
       (133.0, (262.0, 34.0, 0.80, 0.0, 2.55)),
       (150.0, (226.0, 34.0, 0.80, 0.0, 2.55))]


def cam(T):
    return cam_at(CAM, T)


# ---------------------------------------------------------- cặp cầu / xuyến (phần so sánh)
SPH_C = np.array([-1.9, 0.0, 0.0])
TOR_C = np.array([1.85, 0.0, 0.0])
TOR_S = 0.6


def pair_state(T):
    u = sstep(ramp(T, 95.0, 99.0))
    tc = TOR_C * u
    ts = lerp(1.0, TOR_S, u)
    rho = 0.95 * sstep(ramp(T, 96.0, 99.0))
    return tc, ts, rho


def sd_torus_z(P, c, R, r):
    q = P - np.asarray(c, np.float32)
    a = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2) - R
    return np.sqrt(a * a + q[:, 2] ** 2) - r


# ---------------------------------------------------------- vòng sáng
def circle3(c, e1, e2, rad, n=120):
    a = np.linspace(0, 2 * np.pi, n)
    return np.asarray(c)[None, :] + rad * (np.cos(a)[:, None] * np.asarray(e1)[None, :] + np.sin(a)[:, None] * np.asarray(e2)[None, :])


def occluded_ring(P3, c, depth, info, color, op=1.0, width=3.2, frac=1.0):
    """Vẽ đường 3D khép kín: phần thấy được sáng rõ, phần bị mặt che mờ."""
    g = VGroup()
    if op <= 0.003:
        return g
    vis = visible_mask(P3, c, depth, info) if depth is not None else np.ones(len(P3), bool)
    S = c.screen(P3)
    if frac < 0.999:                               # đang được vẽ dần: đường hở + đầu bút
        k = max(2, int(round(frac * len(S))))
        S, vis = S[:k], vis[:k]
        for a, b in _runs(vis):
            g.add(glow_line(S[a:b], color, width, op, glow=(13.0, 0.10, 6.5, 0.22)))
        g.add(_vm(S, color, 1.6, 0.22 * op))
        g.add(pen_head(S[-1], color, 1.2).set_opacity(op))
        return g
    g.add(_vm(np.vstack([S, S[:1]]), color, 1.6, 0.22 * op))
    # tách các đoạn thấy được liên tiếp (vòng khép kín)
    n = len(S)
    if vis.all():
        g.add(glow_line(np.vstack([S, S[:1]]), color, width, op, glow=(13.0, 0.10, 6.5, 0.22)))
        return g
    if not vis.any():
        return g
    k0 = int(np.argmin(vis))                     # bắt đầu tại một điểm bị che
    order = [(k0 + i) % n for i in range(n + 1)]
    run = []
    for i in order:
        if vis[i]:
            run.append(S[i])
        elif len(run) > 1:
            g.add(glow_line(np.array(run), color, width, op, glow=(13.0, 0.10, 6.5, 0.22)))
            run = []
        else:
            run = []
    if len(run) > 1:
        g.add(glow_line(np.array(run), color, width, op, glow=(13.0, 0.10, 6.5, 0.22)))
    return g


def _runs(vis):
    out, a = [], None
    for i, v in enumerate(vis):
        if v and a is None:
            a = i
        if not v and a is not None:
            if i - a > 1:
                out.append((a, i))
            a = None
    if a is not None and len(vis) - a > 1:
        out.append((a, len(vis)))
    return out


def project_bounds(c, lo, hi, pad=0.12):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    C = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
    S = c.project(C)
    x0, x1 = S[:, 0].min() - pad, S[:, 0].max() + pad
    y0, y1 = S[:, 1].min() - pad, S[:, 1].max() + pad
    x0, x1 = max(x0, -4.55), min(x1, 4.55)
    y0, y1 = max(y0, -8.05), min(y1, 8.05)
    return ((x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0)


class CoffeeDonut(TimelineScene):
    TOTAL = TOTAL

    # ---------------------------------------------------------- chữ cố định
    def overlays(self, t):
        T = lambda: t.get_value()
        title = Text("Cốc cà phê và bánh donut", font=SERIF, font_size=44).move_to([0, 6.55, 0])
        title.set_color_by_gradient("#5ad8ff", "#b18cff", "#ff6f91")
        caps = captions(t, [
            (0.6, 10.4, "Nhà tô-pô học không phân biệt cốc cà phê với bánh donut"),
            (11.0, 18.4, "Luật chơi: được kéo giãn, uốn cong, co lại"),
            (18.8, 23.4, "…nhưng không được cắt, không được dán", RED),
            (23.8, 28.4, "Quai cốc tạo ra một lỗ xuyên qua", RING),
            (28.8, 37.9, "Đổ đầy cốc: lòng cốc chỉ là chỗ lõm, không phải lỗ"),
            (38.4, 50.4, "Thân cốc co dần lại, chui vào trong quai"),
            (50.8, 63.6, "Quai phình to ra, lỗ vẫn còn nguyên", RING),
            (64.0, 74.6, "Đặt nằm xuống: bánh donut, tức mặt xuyến T²", ICE_HEX),
            (75.2, 85.4, "Chạy ngược lại cũng được: biến đổi liên tục hai chiều"),
            (85.8, 94.6, "Đó là phép đồng phôi: cốc cà phê ≅ bánh donut"),
            (95.4, 101.6, "So sánh: mặt cầu S² và mặt xuyến T²"),
            (102.0, 110.6, "Trên mặt cầu, vòng nào cũng co lại được thành một điểm", TEAL),
            (111.0, 119.6, "Trên xuyến, vòng luồn qua lỗ bị kẹt lại", RED),
            (120.0, 129.4, "Vòng chạy quanh lỗ cũng kẹt ⇒ S² không đồng phôi với T²"),
            (130.0, 150.5, "Đếm lỗ là cách nhanh nhất để phân biệt mặt cong"),
        ], y=5.78, size=25)
        # nhãn luật chơi
        rules = VGroup()
        for k, (s, col, t0) in enumerate((("✓ kéo giãn", "#9dffb0", 11.5), ("✓ uốn cong", "#9dffb0", 12.5),
                                          ("✓ co lại", "#9dffb0", 13.5), ("✗ cắt", RED, 19.0), ("✗ dán", RED, 19.8))):
            m = Text(s, font=FONT, font_size=22, color=col)
            m.move_to([(-2.6 + 2.6 * k) if k < 3 else (-1.2 + 2.4 * (k - 3)), 4.9 if k < 3 else 4.3, 0])
            m.t0 = t0
            m.add_updater(lambda mm: mm.set_opacity(window(T(), mm.t0, 28.2, 0.4)))
            rules.add(m)
        # bộ đếm lỗ
        cnt = VGroup()
        lab = Text("số lỗ xuyên qua:", font=FONT, font_size=21, color=INK)
        num = Text("1", font=SERIF, font_size=40, color=RING)
        grp = VGroup(lab, num).arrange(RIGHT, buff=0.22).move_to([0, -4.35, 0])
        for mm in (lab, num):
            mm.add_updater(lambda x: x.set_opacity(window(T(), 24.5, 94.6, 0.5)))
        cnt.add(grp)
        # nhãn S², T²
        labs = VGroup()
        for s, P3, col in (("S²", SPH_C + np.array([0, 0, -1.0]), TEAL), ("T²", TOR_C + np.array([0, 0, -0.75]), ICE_HEX)):
            m = Text(s, font=SERIF, font_size=34, color=col)
            m.P3 = P3

            def upd(x):
                c = cam(T())
                x.move_to(c.screen([x.P3])[0] + DOWN * 0.55)
                x.set_opacity(window(T(), 99.0, 151, 0.6))
            m.add_updater(upd)
            upd(m)
            labs.add(m)
        # nhãn trạng thái vòng
        st = VGroup()
        for s, P3, col, t0, t1 in (("co về một điểm ✓", SPH_C + np.array([0, 0, 1.3]), TEAL, 108.5, 129.4),
                                   ("kẹt ✗", TOR_C + np.array([0.9, 0, 0.75]), RED, 117.0, 129.4),
                                   ("kẹt ✗", TOR_C + np.array([0, 0.2, 0.9]), RED, 126.0, 129.4)):
            m = Text(s, font=FONT, font_size=21, color=col)
            m.P3, m.t0, m.t1 = P3, t0, t1

            def upd(x):
                c = cam(T())
                x.move_to(c.screen([x.P3])[0] + UP * 0.25)
                x.set_opacity(window(T(), x.t0, x.t1, 0.4))
            m.add_updater(upd)
            upd(m)
            st.add(m)
        st[2].P3 = TOR_C + np.array([0.0, 0.0, 0.0])
        # tóm tắt cuối
        fl = VGroup()
        lines = [("cốc cà phê ≅ bánh donut ≅ mặt xuyến T²  (1 lỗ)", 131.0, INK, 22, FONT),
                 ("mặt cầu S²: 0 lỗ  ⇒  S² ≇ T²", 133.0, INK, 22, FONT),
                 ("đặc trưng Euler:  χ(S²) = 2,   χ(T²) = 0", 135.0, INK, 22, SERIF),
                 ("Đố bạn: cốc có hai quai đồng phôi với mặt nào?", 138.0, RING, 23, FONT)]
        for k, (s, t0, col, sz, fnt) in enumerate(lines):
            m = Text(s, font=fnt, font_size=sz, color=col)
            if m.width > 8.3:
                m.scale_to_fit_width(8.3)
            m.move_to([0, -1.55 - 0.72 * k, 0])
            m.t0 = t0
            m.add_updater(lambda mm: mm.set_opacity(window(T(), mm.t0, 151, 0.6)))
            fl.add(m)
        return [title, caps, rules, cnt, labs, st, fl]

    # ---------------------------------------------------------- hình động
    def frame(self, T):
        c = cam(T)
        g = Group()
        if T < 95.0:
            surf, depth, info, rings = self.mug_phase(T, c)
        else:
            surf, depth, info, rings = self.pair_phase(T, c)
        g.add(self.ground(T, c, depth, info))
        if surf is not None:
            g.add(surf)
        g.add(rings)
        return g

    def ground(self, T, c, depth, info):
        z = -1.42 if T < 95 else -1.05
        rad = 2.35 if T < 95 else 3.3
        op = 0.33 * window(T, 0.5, 151, 1.0)
        g = VGroup()
        for k, (rr, oo) in enumerate(((rad, op), (rad * 0.62, op * 0.5))):
            P3 = circle3([0, 0, z], [1, 0, 0], [0, 1, 0], rr, 160)
            g.add(occluded_ring(P3, c, depth, info, "#4a7bd0", oo, width=1.4))
        return g

    def mug_phase(self, T, c):
        f, m, w_ice = fill_of(T), morph_of(T), ice_of(T)
        p = mug_params(f, m)
        a = alpha_of(m)
        Rm = rot_x(a)
        Rinv = Rm.T
        sz = squash_of(T)
        sv = np.array([1 / np.sqrt(sz), 1 / np.sqrt(sz), sz], np.float32)
        grow = sstep(ramp(T, 0.3, 2.6))
        lift = np.array([0, 0, 0.0], np.float32)

        def local(P):
            Q = (P - lift) @ Rm            # = Rinv · P (hàng vectơ)
            return Q / sv[None, :]

        def sdf(P):
            return mug_local_sdf(local(P), p) * min(sv.min(), 1.0) + (1 - grow) * 3.0

        def color(P, N):
            Q = local(P)
            Nl = N @ Rm
            base = np.repeat(CERAMIC[None, :], len(P), 0)
            # cà phê: mặt nằm ngang trong lòng cốc
            wc = min(1.0, f * 6) * (1 - ramp(m, 0.0, 0.25))
            if wc > 0:
                rad = np.sqrt((Q[:, 0] - p["bx"]) ** 2 + Q[:, 1] ** 2)
                k = ((rad < 1.0) & (Nl[:, 2] > 0.6)).astype(np.float32) * wc
                cc = COFFEE[None, :] * np.clip(rad / 1.0, 0, 1)[:, None] ** 3 * 0 + COFFEE[None, :]
                cc = cc + (CREMA - COFFEE)[None, :] * np.clip((rad - 0.78) / 0.22, 0, 1)[:, None] * 0.6
                base = base * (1 - k[:, None]) + cc * k[:, None]
            # gốm → bột bánh khi biến hình
            wd = ramp(m, 0.35, 0.9)
            if wd > 0:
                base = base * (1 - wd) + DOUGH[None, :] * wd
            return donut_color(P, N, base, w_ice)

        # hộp bao (khung thế giới) để giới hạn vùng bắn tia
        B = 2.25 * max(sz, 1 / np.sqrt(sz))
        lo, hi = np.array([-B, -B, -B]), np.array([B, B, B])
        rect = project_bounds(c, lo, hi)
        rgba, depth, mask, info = render_sdf(sdf, c, rect, color, PPU, start=B * 1.8 + 1, far=B * 3.6 + 2,
                                             rim_color=(0.45, 0.80, 1.0))
        surf = sdf_image(rgba, rect)
        rings = VGroup()
        # vòng luồn qua lỗ quai (vòng quanh ống của quai)
        op = window(T, 23.6, 94.6, 0.6)
        if op > 0:
            pulse = 1 + 0.25 * np.exp(-((T - 25.9) / 0.5) ** 2)
            rad = (p["r"] + 0.14) * pulse
            ctr = np.array([p["hc"] + p["R"], 0, 0])
            P3 = circle3(ctr, [1, 0, 0], [0, 1, 0], rad, 140)
            P3 = (P3 * sv[None, :]) @ Rinv + lift
            rings.add(occluded_ring(P3, c, depth, info, RING, op, frac=ramp(T, 23.6, 25.4)))
            # trục lỗ: chấm sáng ở tâm lỗ
            hole = (np.array([[p["hc"], 0, 0]]) * sv[None, :]) @ Rinv
            if visible_mask(hole, c, depth, info)[0]:
                rings.add(glow_dot(c.screen(hole)[0], RING, radius=0.03, halo=0.14, layers=5, peak=0.5).set_opacity(0.8 * op))
        return surf, depth, info, rings

    def pair_phase(self, T, c):
        tc, ts, rho = pair_state(T)
        R, r = 1.5 * ts, 0.6 * ts
        w_ice = 1.0

        def sdf(P):
            d = sd_torus_z(P, tc, R, r)
            if rho > 0.01:
                d = np.minimum(d, sd_sphere(P, SPH_C, rho))
            return d

        def color(P, N):
            ds = np.linalg.norm(P - SPH_C[None, :], axis=1) - rho
            dt = sd_torus_z(P, tc, R, r)
            Pl = (P - tc[None, :]) / ts
            col = donut_color(Pl, N, np.repeat(DOUGH[None, :], len(P), 0), w_ice)
            k = (ds < dt)[:, None]
            # mặt cầu: thêm sọc kinh tuyến mờ
            lon = np.arctan2(P[:, 1] - SPH_C[1], P[:, 0] - SPH_C[0])
            stripe = 0.88 + 0.12 * (np.cos(lon * 6) > 0.9)
            sc = SPHERE[None, :] * stripe[:, None]
            return np.where(k, sc, col)

        lo = np.array([-3.0, -1.6, -1.1])
        hi = np.array([3.0, 1.6, 1.1])
        if T < 99:
            lo, hi = np.array([-3.0, -2.2, -2.2]), np.array([3.0, 2.2, 2.2])
        rect = project_bounds(c, lo, hi)
        rgba, depth, mask, info = render_sdf(sdf, c, rect, color, PPU, start=6.0, far=12.0, rim_color=(0.45, 0.80, 1.0))
        surf = sdf_image(rgba, rect)
        rings = VGroup()
        # vòng trên mặt cầu: trượt lên cực bắc và co về một điểm
        if 101.5 <= T <= 111.0 and rho > 0.5:
            u = sstep(ramp(T, 102.5, 108.5))
            z = lerp(-0.15, rho, u)
            rad = np.sqrt(max(rho ** 2 - z ** 2, 0.0)) + 0.035 * (1 - u)
            op = window(T, 101.5, 110.8, 0.5)
            if rad > 0.02:
                P3 = circle3(SPH_C + np.array([0, 0, z + 0.03]), [1, 0, 0], [0, 1, 0], rad + 0.03, 120)
                rings.add(occluded_ring(P3, c, depth, info, TEAL, op))
            else:
                pt = c.screen([SPH_C + np.array([0, 0, rho + 0.03])])[0]
                rings.add(glow_dot(pt, TEAL, radius=0.04, halo=0.2, layers=6, peak=0.6).set_opacity(op))
        if 108.5 <= T <= 129.4:
            pt = c.screen([SPH_C + np.array([0, 0, rho + 0.03])])[0]
            rings.add(glow_dot(pt, TEAL, radius=0.035, halo=0.16, layers=6, peak=0.55).set_opacity(window(T, 108.5, 129.4, 0.4)))
        # vòng quanh ống xuyến (luồn qua lỗ): cố co lại nhưng kẹt
        if 110.5 <= T <= 129.6:
            u = sstep(ramp(T, 111.5, 116.5))
            shake = 0.012 * np.sin(2 * np.pi * 5 * T) * window(T, 116.5, 118.5, 0.3)
            rad = lerp(r + 0.24, r + 0.07, u) + shake
            col = RING if T < 116.5 else RED
            ctr = tc + np.array([R, 0, 0])              # ống bên phải: vòng nằm trong mặt xz, nhìn rõ hình elip
            P3 = circle3(ctr, [1, 0, 0], [0, 0, 1], rad, 140)
            rings.add(occluded_ring(P3, c, depth, info, col, window(T, 110.5, 129.4, 0.5)))
        # vòng chạy quanh lỗ (trên mặt trên xuyến): co vào tới mép lỗ thì kẹt
        if 119.5 <= T <= 129.6:
            u = sstep(ramp(T, 120.5, 125.5))
            rr = lerp(R, R - r * 0.98, u)
            z = np.sqrt(max(r ** 2 - (rr - R) ** 2, 0.0)) + 0.035
            col = RING if T < 125.5 else RED
            P3 = circle3(tc + np.array([0, 0, z]), [1, 0, 0], [0, 1, 0], rr, 160)
            rings.add(occluded_ring(P3, c, depth, info, col, window(T, 119.5, 129.4, 0.5)))
        return surf, depth, info, rings


ICE_HEX = "#ff78a0"
