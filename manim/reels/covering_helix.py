"""Reel bài 06.03 Không gian phủ: "Lò xo trên vòng tròn: phủ và nâng đường đi" (~2 phút 30 giây, im lặng,
lời dẫn ở vo_scripts_covering_helix.py).
Render (máy dựng): ./render_parallel.sh covering_helix.py CoveringHelix 150 6 covering-helix-lifting
Xem trước một khung: FX_T=60 manim -s -qh covering_helix.py CoveringHelix     (thử một đoạn: FX_RANGE=50,80)
Dùng fx3d.py (ống 3D sắp độ sâu, camera trực giao) + fx_glow.py.

Ánh xạ phủ p: R → S¹, t ↦ (cos 2πt, sin 2πt), vẽ thành lò xo (đường xoắn ốc) r(t) = (R cos 2πt, R sin 2πt, h t)
đứng trên vòng tròn ở sàn; p = chiếu thẳng xuống. Mỗi tầng của lò xo ứng với một số nguyên.
Kiểm tra khi dựng (assert): chiếu lò xo xuống đúng là p; đường nâng của vòng quấn n lần kết thúc ở tầng n;
đường nâng của vòng đi rồi quay lại kết thúc ở tầng 0; mọi biến dạng (cùng hai đầu) giữ nguyên tầng cuối;
đường cong phủ 3 lá khép kín, không tự cắt và chiếu xuống 3 đối 1.
"""
import numpy as np
from fx3d import *
from fx3d import _vm

TOTAL = 150.0
R = 1.6                  # bán kính lò xo = bán kính vòng tròn đáy
HP = 0.82                # bước lò xo (chiều cao một tầng)
ZF = -2.75               # độ cao sàn
NT = 2.5                 # lò xo t ∈ [-NT, NT]
PER = 150                # số điểm mỗi vòng
RHO = 0.55               # phủ 3 lá: bán kính ống xuyến chứa đường cong
WHITEISH = "#e9eef7"
GOLD = "#ffd166"
TEAL = "#2fd3c8"
PINK = "#ff6f91"
GREEN = "#8dffbd"
SKY = "#5ad8ff"
LEVEL_COLS = ["#5ad8ff", "#b18cff", "#ff6f91", "#ffd166", "#8dffbd"]
TW = 0.13
lerp = lambda a, b, s: a + (b - a) * s


def helix(t):
    t = np.asarray(t, float)
    return np.stack([R * np.cos(2 * np.pi * t), R * np.sin(2 * np.pi * t), HP * t], -1)


def floor_pt(theta):
    theta = np.asarray(theta, float)
    return np.stack([R * np.cos(theta), R * np.sin(theta), np.full_like(theta, ZF)], -1)


def p_map(P):
    """Chiếu xuống vòng tròn đáy (theo góc)."""
    P = np.atleast_2d(P)
    return floor_pt(np.arctan2(P[:, 1], P[:, 0]))


def lift(theta_path):
    """Đường nâng bắt đầu ở tầng 0 của một đường trên S¹ cho bởi góc (đã liên tục hoá)."""
    th = np.unwrap(np.asarray(theta_path, float))
    return (th - th[0]) / (2 * np.pi)


def cover3(s, m=1.0):
    """m = 0: 3 vòng lò xo; m = 1: đường cong khép kín quấn 3 vòng quanh trục (phủ 3 lá)."""
    s = np.asarray(s, float)                       # s ∈ [-3π, 3π]
    H = np.stack([R * np.cos(s), R * np.sin(s), HP * s / (2 * np.pi)], -1)
    rr = R + RHO * np.cos(s / 3)
    C = np.stack([rr * np.cos(s), rr * np.sin(s), RHO * np.sin(s / 3)], -1)
    return H + (C - H) * m


# ---------------------------------------------------------- kiểm tra
def _checks():
    t = np.linspace(-NT, NT, 777)
    assert np.allclose(p_map(helix(t))[:, :2], np.stack([R * np.cos(2 * np.pi * t), R * np.sin(2 * np.pi * t)], 1), atol=1e-9)
    for n in (1, 2, -1):
        s = np.linspace(0, 1, 400)
        assert abs(lift(2 * np.pi * n * s)[-1] - n) < 1e-9
    s = np.linspace(0, 1, 400)
    assert abs(lift(1.5 * np.pi * np.sin(np.pi * s))[-1]) < 1e-9
    for a in np.linspace(0, 1.4, 8):            # biến dạng cùng hai đầu: tầng cuối không đổi
        th = 2 * np.pi * (s + a * np.sin(2 * np.pi * 2 * s) / (2 * np.pi))
        assert abs(lift(th)[-1] - 1) < 1e-9
    s = np.linspace(-3 * np.pi, 3 * np.pi, 901)
    C = cover3(s, 1.0)
    assert np.linalg.norm(C[0] - C[-1]) < 1e-9
    assert min_self_distance(C[:-1], exclude=0.5) > 2 * TW / 0.95
    ang = np.arctan2(C[:, 1], C[:, 0])
    d = np.angle(np.exp(1j * (ang - 0.7)))
    hits = int(np.sum((d[:-1] < 0) & (d[1:] >= 0) & (np.abs(d[:-1]) < 1)))
    assert hits == 3, hits


_checks()

# ---------------------------------------------------------- camera
CAM = [(0.0, (-62.0, 18.0, 1.3, 0.0, 1.15)),
       (14.0, (-40.0, 18.0, 1.3, 0.0, 1.15)),
       (20.0, (-90.0, 3.0, 1.3, 0.0, 1.15)),      # nhìn ngang: thấy các tầng xếp chồng
       (29.0, (-120.0, 4.0, 1.3, 0.0, 1.15)),
       (34.0, (-62.0, 24.0, 1.3, 0.0, 1.15)),
       (50.0, (-20.0, 24.0, 1.3, 0.0, 1.15)),
       (52.0, (-30.0, 22.0, 1.3, 0.0, 1.15)),
       (80.0, (-80.0, 22.0, 1.3, 0.0, 1.15)),
       (100.0, (-110.0, 20.0, 1.3, 0.0, 1.35)),
       (118.0, (-70.0, 18.0, 1.3, 0.0, 1.15)),
       (128.0, (-62.0, 34.0, 1.2, 0.0, 0.6)),
       (150.0, (-10.0, 34.0, 1.2, 0.0, 1.6))]


def cam(T):
    return cam_at(CAM, T)


def theta_now(T):
    """Góc của điểm chạy trên vòng tròn đáy theo thời gian (đường đi cần nâng) + tầng đầu, màu, tiến độ."""
    if 51.5 <= T < 60.5:
        u = ramp(T, 52.0, 59.5)
        return 2 * np.pi * u, TEAL, u, "once"
    if 60.5 <= T < 70.0:
        u = ramp(T, 61.0, 69.0)
        return 4 * np.pi * u, PINK, u, "twice"
    if 70.0 <= T < 80.0:
        u = ramp(T, 70.5, 79.0)
        return 1.5 * np.pi * np.sin(np.pi * u), GREEN, u, "back"
    return None


def homotopy_theta(s, T):
    a = 1.3 * np.sin(np.pi * ramp(T, 83.0, 97.0) * 2) ** 2 * window(T, 82.0, 99.0, 1.0)
    return 2 * np.pi * (s + a * np.sin(2 * np.pi * 2 * s) / (2 * np.pi))


class CoveringHelix(TimelineScene):
    TOTAL = TOTAL

    # ---------------------------------------------------------- chữ cố định
    def overlays(self, t):
        T = lambda: t.get_value()
        title = Text("Lò xo trên vòng tròn", font=SERIF, font_size=46).move_to([0, 6.55, 0])
        title.set_color_by_gradient("#5ad8ff", "#b18cff", "#ff6f91")
        caps = captions(t, [
            (0.6, 13.6, "Một lò xo dài vô tận đứng trên một vòng tròn"),
            (14.0, 19.6, "Chiếu thẳng xuống: p(t) = (cos 2πt, sin 2πt)", SKY),
            (20.0, 29.6, "Trên mỗi điểm của vòng tròn có vô số điểm, mỗi tầng một điểm"),
            (30.0, 39.6, "Lấy một cung nhỏ U trên vòng tròn", GOLD),
            (40.0, 49.6, "p⁻¹(U) là các mảnh rời nhau, mỗi mảnh đồng phôi với U", GOLD),
            (50.0, 60.4, "Đi một vòng dưới đáy, đường nâng leo lên đúng một tầng", TEAL),
            (60.8, 69.8, "Đi hai vòng: leo lên hai tầng", PINK),
            (70.2, 79.8, "Đi rồi quay lại: đường nâng về đúng chỗ cũ", GREEN),
            (80.2, 91.6, "Biến dạng liên tục đường đi (giữ hai đầu): đường nâng đổi theo"),
            (92.0, 99.8, "…nhưng điểm cuối vẫn ở tầng 1  ⇒  π₁(S¹) ≅ Z", GOLD),
            (100.2, 108.6, "Dịch cả lò xo lên một tầng: hình không đổi, phép chiếu không đổi"),
            (109.0, 117.6, "Đó là phép biến đổi phủ; các phép dịch n tầng tạo thành nhóm Z", SKY),
            (118.0, 128.6, "Phủ 3 lá z ↦ z³: lò xo 3 vòng khép lại thành một đường cong"),
            (129.0, 137.6, "Mỗi điểm dưới đáy có đúng 3 điểm phía trên", GOLD),
            (138.0, 150.5, "Không gian phủ: nhìn gần thì như nhiều bản sao, nhìn xa thì quấn lại"),
        ], y=5.78, size=24)
        # nhãn tầng (theo thớ trên điểm θ = 0)
        lv = VGroup()
        for n in range(-2, 3):
            m = Text(str(n), font=SERIF, font_size=26, color=WHITE)
            m.n = n

            def upd(x):
                T_ = T()
                c = cam(T_)
                x.move_to(c.screen(helix([x.n]))[0] + RIGHT * 0.42)
                x.set_opacity(max(window(T_, 20.5, 29.6, 0.5), window(T_, 50.5, 99.8, 0.6) * 0.85, window(T_, 100.5, 117.6, 0.5)))
            m.add_updater(upd)
            upd(m)
            lv.add(m)
        lab_u = Text("U", font=SERIF, font_size=30, color=GOLD, slant=ITALIC)

        def updu(x):
            T_ = T()
            c = cam(T_)
            x.move_to(c.screen(floor_pt([U_TH]))[0] + DOWN * 0.38 + RIGHT * 0.2)
            x.set_opacity(window(T_, 30.5, 49.6, 0.5))
        lab_u.add_updater(updu)
        updu(lab_u)
        lab_s = Text("S¹", font=SERIF, font_size=30, color=SKY)

        def upds(x):
            T_ = T()
            c = cam(T_)
            x.move_to(c.screen(floor_pt([np.pi * 0.62]))[0] + LEFT * 0.4 + DOWN * 0.1)
            x.set_opacity(window(T_, 3.0, 49.6, 0.6))
        lab_s.add_updater(upds)
        upds(lab_s)
        lab_r = Text("R", font=SERIF, font_size=30, color=WHITEISH)

        def updr(x):
            T_ = T()
            c = cam(T_)
            x.move_to(c.screen(helix([NT]))[0] + UP * 0.35)
            x.set_opacity(window(T_, 11.0, 49.6, 0.6))
        lab_r.add_updater(updr)
        updr(lab_r)
        # đồ thị tầng theo thời gian (phần đồng luân)
        hud = VGroup()
        ax = Text("tầng", font=FONT, font_size=18, color=MUTED).move_to([-3.3, -3.55, 0])
        ax2 = Text("thời gian s", font=FONT, font_size=18, color=MUTED).move_to([2.9, -5.75, 0])
        for m in (ax, ax2):
            m.add_updater(lambda x: x.set_opacity(window(T(), 80.5, 99.8, 0.5)))
            hud.add(m)
        # tóm tắt
        fl = VGroup()
        lines = [("p: R → S¹ là phủ phổ dụng (R co rút được)", 139.0, INK, 22, FONT),
                 ("nâng đường đi: có và duy nhất khi chọn điểm đầu", 141.0, INK, 22, FONT),
                 ("số tầng leo lên = số vòng quấn  ⇒  π₁(S¹) ≅ Z", 143.0, INK, 22, FONT),
                 ("Đố bạn: phủ z ↦ z³ có bao nhiêu phép biến đổi phủ?", 145.5, GOLD, 23, FONT)]
        for k, (s, t0, col, sz, fnt) in enumerate(lines):
            m = Text(s, font=fnt, font_size=sz, color=col)
            if m.width > 8.3:
                m.scale_to_fit_width(8.3)
            m.move_to([0, -3.7 - 0.62 * k, 0])
            m.t0 = t0
            m.add_updater(lambda x: x.set_opacity(window(T(), x.t0, 151, 0.6)))
            fl.add(m)
        return [title, caps, lv, lab_u, lab_s, lab_r, hud, fl]

    # ---------------------------------------------------------- hình động
    def frame(self, T):
        c = cam(T)
        g = VGroup()
        g.add(self.floor(T, c))
        if T < 121.5:
            g.add(self.helix_part(T, c))
        if T >= 118.0:
            g.add(self.cover_part(T, c))
        if 80.5 <= T <= 100.4:
            g.add(self.hud(T))
        return g

    def floor(self, T, c):
        g = VGroup()
        op = window(T, 0.3, 151, 0.8)
        # sàn: lưới tròn mờ
        for rr in (0.8, 2.4, 3.2):
            P = floor_pt(np.linspace(0, 2 * np.pi, 120)) * np.array([rr / R, rr / R, 1])
            g.add(_vm(c.screen(P), "#4a7bd0", 1.0, 0.22 * op))
        for k in range(12):
            a = k * np.pi / 6
            P = np.array([[0.4 * np.cos(a), 0.4 * np.sin(a), ZF], [3.2 * np.cos(a), 3.2 * np.sin(a), ZF]])
            g.add(_vm(c.screen(P), "#4a7bd0", 1.0, 0.14 * op))
        # vòng tròn S¹ (vẽ dần lúc đầu)
        th = np.linspace(0, 2 * np.pi, 241)
        draw = ramp(T, 0.4, 3.0)
        cols = [SKY] * len(th)
        if 30.0 <= T <= 50.0:
            w = window(T, 30.5, 49.6, 0.5)
            for i, a in enumerate(th):
                if abs(np.angle(np.exp(1j * (a - U_TH)))) < U_HALF and w > 0.5:
                    cols[i] = GOLD
        g.add(tube(floor_pt(th[:-1]), c, width=0.085, colors=cols[:-1], u1=draw, closed=True, opacity=op))
        return g

    def helix_part(self, T, c):
        g = VGroup()
        tmax = NT if T < 118.0 else lerp(NT, 1.5, ramp(T, 118.0, 121.0))
        n = int(2 * NT * PER)
        tt = np.linspace(-NT, NT, n)
        P = helix(tt)
        draw = ramp(T, 1.5, 11.5)
        cols = np.array([WHITEISH] * n, dtype=object)
        extras = []
        # vùng p⁻¹(U)
        if 30.0 <= T <= 50.0:
            w = window(T, 31.0, 49.6, 0.5)
            fr = np.angle(np.exp(1j * (2 * np.pi * tt - U_TH)))
            for k in range(-2, 3):
                on = (np.abs(fr) < U_HALF) & (np.round(tt - U_TH / (2 * np.pi)) == k) & (w > 0.5) & (T >= 32.0 + 0.8 * (k + 2))
                cols[on] = GOLD
        # màu theo tầng (phép biến đổi phủ: màu chảy lên một tầng)
        if 100.0 <= T <= 118.0:
            sh = ramp(T, 102.0, 107.5) + ramp(T, 110.5, 115.5)
            w = window(T, 100.4, 117.6, 0.8)
            if w > 0.3:
                lvl = np.floor(tt - sh + 0.5).astype(int)
                cols = np.array([LEVEL_COLS[(l + 2) % 5] for l in lvl], dtype=object)
        # đường nâng
        st = theta_now(T)
        if st is not None:
            th, col, u, kind = st
            if kind == "back":
                uu = np.linspace(0, u, 200)
                ths = 1.5 * np.pi * np.sin(np.pi * uu)
                tl = ths / (2 * np.pi)
            else:
                tl = np.linspace(0, th / (2 * np.pi), 200)
            lo, hi = tl.min(), tl.max()
            if kind != "back":
                cols[(tt >= lo) & (tt <= hi)] = col
            else:
                cols[(tt >= 0) & (tt <= tl.max())] = col
        if 80.5 <= T <= 100.0:
            s = np.linspace(0, ramp(T, 81.0, 83.0), 300)
            tl = homotopy_theta(s, T) / (2 * np.pi)
            cols[(tt >= max(tl.min(), 0)) & (tt <= tl.max())] = GOLD
        # cắt phần lò xo ngoài [-tmax, tmax] (lúc chuyển sang phủ 3 lá)
        keep = np.abs(tt) <= tmax + 1e-9
        Pk = P[keep]
        ck = list(cols[keep])
        # bút vẽ: vẽ từ dưới lên
        g_op = 1.0 - sstep(ramp(T, 120.6, 121.5))
        # thớ trên điểm θ = 0 (các tầng) và điểm chạy
        dots = []
        if 20.0 <= T <= 29.8 or 100.0 <= T <= 117.8:
            w = max(window(T, 20.5, 29.6, 0.5), window(T, 100.4, 117.6, 0.5))
            for k in range(-2, 3):
                q = helix([k])[0]
                dots.append((c.project([q])[0, 2] + 0.02, glow_dot(c.screen([q])[0], WHITE, radius=0.045 * w, halo=0.16, layers=5, peak=0.55 * w)))
        runner = None
        if st is not None:
            th, col, u, kind = st
            tcur = th / (2 * np.pi)
            q = helix([tcur])[0]
            runner = (q, col)
        if 80.5 <= T <= 100.0:
            s_now = ramp(T, 81.0, 83.0)
            # điểm chạy đi hết đường nâng đã biến dạng, lặp lại mỗi 4 giây
            ph = ((T - 83.0) % 4.0) / 4.0 if T > 83.0 else s_now
            q = helix(homotopy_theta(np.array([ph]), T) / (2 * np.pi))[0]
            runner = (q, GOLD)
            qe = helix([1.0])[0]
            dots.append((c.project([qe])[0, 2] + 0.02, glow_dot(c.screen([qe])[0], GOLD, radius=0.05, halo=0.2, layers=6, peak=0.6)))
        if runner is not None:
            q, col = runner
            dots.append((c.project([q])[0, 2] + 0.03, glow_dot(c.screen([q])[0], col, radius=0.05, halo=0.22, layers=7, peak=0.6)))
            # đường chiếu xuống + chấm trên vòng tròn
            fq = p_map(q[None, :])[0]
            g.add(DashedVMobject(Line(c.screen([q])[0], c.screen([fq])[0]), num_dashes=22).set_stroke(col, 1.6, 0.55))
            g.add(glow_dot(c.screen([fq])[0], col, radius=0.05, halo=0.2, layers=6, peak=0.6))
        # bút vẽ lúc mở đầu: chiếu đầu bút xuống đáy
        if 1.5 <= T <= 12.5:
            u = draw
            tcur = -NT + 2 * NT * u
            q = helix([tcur])[0]
            fq = p_map(q[None, :])[0]
            o = window(T, 1.6, 11.8, 0.6)
            g.add(_vm(c.screen([q, fq]), SKY, 1.4, 0.45 * o))
            g.add(glow_dot(c.screen([fq])[0], SKY, radius=0.04 * o, halo=0.17, layers=5, peak=0.55 * o))
            dots.append((c.project([q])[0, 2] + 0.03, pen_head(c.screen([q])[0], WHITE, 1.3)))
        # p⁻¹(U): các đường thẳng đứng nối mảnh với U
        if 40.0 <= T <= 50.0:
            w = window(T, 40.5, 49.6, 0.6)
            for k in range(-2, 3):
                for a in (U_TH - U_HALF, U_TH + U_HALF):
                    q = helix([k + a / (2 * np.pi)])[0]
                    g.add(_vm(c.screen([q, floor_pt([a])[0]]), GOLD, 1.2, 0.35 * w))
        g.add(tube(Pk, c, width=TW, colors=ck, u1=draw if T < 12.0 else 1.0, closed=False, opacity=g_op, extras=dots))
        return g

    def cover_part(self, T, c):
        g = VGroup()
        m = ramp(T, 121.0, 128.0)
        s = np.linspace(-3 * np.pi, 3 * np.pi, 3 * PER + 1)
        P = cover3(s, m)
        op = sstep(ramp(T, 120.6, 121.5))
        if op <= 0.003:
            return g
        lvl = np.floor((s + 3 * np.pi) / (2 * np.pi)).clip(0, 2).astype(int)
        cols = [LEVEL_COLS[[0, 2, 3][l]] for l in lvl]
        closed = m > 0.999
        dots = []
        if T >= 129.0:
            th0 = 0.9 + 0.55 * (T - 129.0)
            fq = floor_pt([th0])[0]
            w = window(T, 129.2, 151, 0.6)
            for k in (-1, 0, 1):
                ss = np.angle(np.exp(1j * th0)) + 2 * np.pi * k
                q = cover3(np.array([ss]), m)[0]
                dots.append((c.project([q])[0, 2] + 0.03, glow_dot(c.screen([q])[0], GOLD, radius=0.05 * w, halo=0.2, layers=6, peak=0.6 * w)))
                g.add(_vm(c.screen([q, np.array([q[0], q[1], ZF])]), GOLD, 1.3, 0.4 * w))
                g.add(_vm(c.screen([np.array([q[0], q[1], ZF]), fq]), GOLD, 1.3, 0.4 * w))
            g.add(glow_dot(c.screen([fq])[0], GOLD, radius=0.05 * w, halo=0.2, layers=6, peak=0.6 * w))
        g.add(tube(P[:-1] if closed else P, c, width=TW, colors=cols[:-1] if closed else cols, closed=closed, opacity=op, extras=dots))
        return g

    def hud(self, T):
        """Đồ thị tầng t(s) của đường nâng theo thời gian s: đường cong đổi, điểm cuối (1, 1) đứng yên."""
        g = VGroup()
        w = window(T, 80.5, 99.8, 0.5)
        x0, x1, y0, y1 = -3.0, 3.0, -5.5, -3.8
        g.add(_vm(np.array([[x0, y0, 0], [x1, y0, 0]]), MUTED, 1.2, 0.6 * w))
        g.add(_vm(np.array([[x0, y0, 0], [x0, y1 + 0.2, 0]]), MUTED, 1.2, 0.6 * w))
        g.add(_vm(np.array([[x0, y1, 0], [x1, y1, 0]]), GOLD, 1.0, 0.25 * w))
        s = np.linspace(0, 1, 200)
        tl = homotopy_theta(s, T) / (2 * np.pi)
        tl = np.clip(tl, -0.35, 1.35)
        pts = np.stack([x0 + (x1 - x0) * s, y0 + (y1 - y0) * tl, 0 * s], 1)
        g.add(glow_line(pts, GOLD, 2.6, w, glow=(9.0, 0.08, 4.5, 0.18)))
        g.add(glow_dot([x1, y1, 0], GOLD, radius=0.05 * w, halo=0.18, layers=6, peak=0.6 * w))
        g.add(glow_dot([x0, y0, 0], WHITE, radius=0.04 * w, halo=0.14, layers=5, peak=0.5 * w))
        return g


U_TH = 0.35 * np.pi       # tâm cung U
U_HALF = 0.26             # nửa độ dài cung U (rad)
