"""Reel bài 08.04 Lý thuyết nút: "Nút ba lá — một sợi dây, ba cái bóng" (~2 phút 45 giây, im lặng, lời dẫn ở vo_scripts_knot_trefoil.py).
Render (máy dựng): REEL_LANG=vi manim -qh --frame_rate 30 knot_trefoil.py KnotTrefoil
Xem trước một khung: FX_T=40 manim -s -ql knot_trefoil.py KnotTrefoil      (thử một đoạn: FX_RANGE=86,120)
Dùng fx3d.py (ống 3D sắp độ sâu, hộp góc ba tường, camera trực giao bay tới các mặt) + fx_glow.py.

Số liệu được kiểm tra khi dựng (assert):
  - hình chiếu xy của r(t) = (sin t + 2 sin 2t, cos t − 2 cos 2t, −2 sin 3t) có đúng 3 giao điểm, xen kẽ trên/dưới, 3 cung;
  - tại mỗi giao điểm ba cung gặp nhau có 3 màu khác nhau (tô 3 màu hợp lệ);
  - sợi "đi xuống" (cùng bóng, đổi trên/dưới ở 2 giao điểm) được kéo thành vòng tròn mà không lúc nào tự cắt
    (khoảng cách tự thân nhỏ nhất > đường kính ống);
  - mỗi sơ đồ Reidemeister có đúng số giao điểm trước/sau mong đợi (R1: 1 → 0, R2: 0 → 2, R3: 3 → 3).
"""
import numpy as np
from fx3d import *
from fx3d import _vm

TOTAL = 165.0
N = 600
TW = 0.17                                       # bề rộng ống trên màn hình


def tref(t):
    return np.array([np.sin(t) + 2 * np.sin(2 * t), np.cos(t) - 2 * np.cos(2 * t), -2 * np.sin(3 * t)])


P, TP = resample_closed(tref, N)
BOX = CornerBox(((-3.3, 3.3), (-3.3, 3.3), (-2.5, 2.5)))

# ---- camera
C0 = pose_of("corner", 0.72, 0, 1.0)
TOP = pose_of("xy", 0.95, 0, 1.0)
FRONT = pose_of("xz", 0.92, 0, 1.0)
SIDE = pose_of("yz", 0.92, 0, 1.0)
LEFT_SMALL = pose_of("xy", 0.48, -2.15, 1.0)
CAM = [(0, C0), (16, C0), (19, TOP), (22, TOP), (25, FRONT), (27.5, FRONT), (30.5, SIDE), (33, SIDE), (36, C0),
       (36.2, C0), (39, TOP), (63, TOP), (67, C0), (88, C0), (89.5, pose_of("xy", 1.0, 0, 1.0)),
       (119.6, pose_of("xy", 1.0, 0, 1.0)), (120, TOP), (138, TOP), (140.5, LEFT_SMALL), (145.5, LEFT_SMALL),
       (148, TOP), (150, C0)]


def cam(T):
    if T > 150:            # quay chậm đều trong phần tóm tắt
        th = -52 + 32 * (T - 150) / 15
        return OrthoCam(th, 24, 0.72, 0, 1.0)
    return cam_at(CAM, T)


# ---- giao điểm, cung, tô màu
CAM_TOP = OrthoCam(*TOP)
CR = crossings(P, CAM_TOP)
assert len(CR) == 3, CR
ARC, NARC = arcs_from_crossings(CR, N)
assert NARC == 3
CR_PTS = [c["pt"] for c in CR]
for c in CR:
    ov = int(round(c["a"] if c["over"] == "a" else c["b"])) % N
    un = c["b"] if c["over"] == "a" else c["a"]
    before, after = ARC[int(np.floor(un)) % N], ARC[int(np.ceil(un) + 1) % N]
    assert len({ARC[ov], before, after}) == 3, "tô 3 màu sai"
# xen kẽ: đi dọc dây, lần lượt trên, dưới, trên, dưới...
ev = sorted([(c["a"], c["over"] == "a") for c in CR] + [(c["b"], c["over"] == "b") for c in CR])
assert all(ev[k][1] != ev[k + 1][1] for k in range(len(ev) - 1)), "sơ đồ không xen kẽ"

# ---- sợi "đi xuống": cùng bóng xy, z tăng dần từ đỉnh thuỳ t = π rồi rơi thẳng về
S_ = ((TP - np.pi) % (2 * np.pi)) / (2 * np.pi)
A_, FRAC = 2.4, 0.96
ZR = np.where(S_ < FRAC, -A_ + 2 * A_ * S_ / FRAC, A_ - 2 * A_ * np.array([sstep(w) for w in (S_ - FRAC) / (1 - FRAC)]))
U0 = P.copy()
U0[:, 2] = ZR
CU = crossings(U0, CAM_TOP)
FLIP = [k for k, (c, d) in enumerate(zip(CR, CU)) if c["over"] != d["over"]]
assert len(CU) == 3 and len(FLIP) == 2, FLIP
E_ = np.where(S_ >= FRAC, 1.0, np.minimum(np.exp(-(S_ / 0.07) ** 2) + np.exp(-((FRAC - S_) / 0.07) ** 2), 1.0))
ANG = np.where(S_ < FRAC, -np.pi / 2 + 2 * np.pi * S_ / FRAC, -np.pi / 2)
RAD = 2.0 + 1.8 * E_
TG = np.stack([RAD * np.cos(ANG), RAD * np.sin(ANG)], 1)          # vòng phẳng đích (có mấu ở chỗ nối)
CIRC = np.stack([2.2 * np.cos(ANG), 2.2 * np.sin(ANG)], 1)
DIAM = TW / 0.72


def untangle(s, k, c):
    """s: kéo bóng về vòng đích; k: hệ số nén z (1 -> 0); c: làm tròn vòng phẳng."""
    xy = (1 - s) * P[:, :2] + s * TG
    xy = (1 - c) * xy + c * CIRC
    return np.column_stack([xy, ZR * k])


for s in np.linspace(0, 1, 26):
    assert min_self_distance(untangle(s, 1, 0)) > DIAM, s
for k in np.linspace(1, 0.05, 12):
    assert min_self_distance(untangle(1, k, 0)) > DIAM, k


# ---- Reidemeister (toạ độ cục bộ, nhìn từ trên)
def r1(r):
    u = np.linspace(-1.15, 1.15, 360)
    w, e = 0.3, 0.06
    sp = lambda x: np.logaddexp(0, x)
    g = (sp((u + w) / e) - sp((u - w) / e)) * e / (2 * w)
    ph = 2 * np.pi * g
    return np.stack([2.4 * u + r * np.sin(ph), r * (1 - np.cos(ph)) - 0.75, 0.6 * u], 1)


def r2(d):
    x = np.linspace(-2.7, 2.7, 260)
    b = np.exp(-(x / 1.15) ** 2)
    A = np.stack([x, 1.15 - d * b, 0.5 + 0 * x], 1)
    B = np.stack([x, -1.15 + d * b, -0.5 + 0 * x], 1)
    return [A, B]


def r3(h):
    x = np.linspace(-2.7, 2.7, 200)
    s = np.linspace(-2.1, 2.1, 200)
    return [np.stack([x, h + 0 * x, 0.8 + 0 * x], 1), np.stack([s, s - 0.15, 0 * s], 1), np.stack([s, -s - 0.15, -0.8 + 0 * s], 1)]


assert len(crossings(r1(1.0), CAM_TOP, closed=False)) == 1 and len(crossings(r1(0.15), CAM_TOP, closed=False)) == 0
R1T, R2T, R3T = (89.5, 99.5), (99.5, 109.5), (109.5, 119.5)
R_COLS = [spectral(0.05), spectral(0.55), spectral(0.95)]
R_STRANDS = [[R_COLS[0]], ["#8dffbd", "#c9a2ff"], ["#ffd166", "#ff6f91", "#5ad8ff"]]


def r_param(T, t0, a, b):
    """giữ a -> chuyển sang b -> giữ -> về a, trong 10 giây bắt đầu t0."""
    return a + (b - a) * (ramp(T, t0 + 1.5, t0 + 4.5) - ramp(T, t0 + 5.5, t0 + 8.5))


class KnotTrefoil(TimelineScene):
    TOTAL = TOTAL

    # ---------------------------------------------------------- chữ cố định
    def overlays(self, t):
        T = lambda: t.get_value()
        title = Text("Nút ba lá", font=SERIF, font_size=46).move_to([0, 6.55, 0])
        title.set_color_by_gradient("#5ad8ff", "#b18cff", "#ff6f91")
        caps = captions(t, [
            (0.6, 15.6, "Một sợi dây khép kín · ba cái bóng trên ba bức tường"),
            (16.3, 21.6, "Nhìn từ trên xuống: bóng trên sàn (mặt xy)", WALL["xy"]),
            (22.3, 27.2, "Nhìn từ phía trước: bóng trên tường xz", WALL["xz"]),
            (27.8, 32.8, "Nhìn từ bên cạnh: bóng trên tường yz", WALL["yz"]),
            (33.2, 35.7, "Cùng một sợi dây, mỗi hướng một cái bóng"),
            (36.3, 45.6, "Ở mỗi giao điểm: một nhánh đi trên, một nhánh đi dưới"),
            (46.0, 55.6, "Sơ đồ nút: nhánh dưới vẽ ngắt quãng · 3 giao điểm"),
            (58.3, 62.6, "Giữ nguyên cái bóng, đổi trên ↔ dưới ở 2 giao điểm", TRI[0]),
            (63.0, 67.6, "Nhìn nghiêng: một sợi dây khác hẳn"),
            (68.0, 81.6, "Kéo nhẹ một chút… sợi dây bung ra"),
            (82.0, 87.6, "Vòng tròn: nút tầm thường (unknot)", TRI[2]),
            (88.3, 98.9, "R1: thêm hoặc bỏ một vòng xoắn", R_COLS[0]),
            (99.6, 108.9, "R2: kéo một sợi chồng lên, hoặc tách ra", R_COLS[1]),
            (109.6, 115.6, "R3: trượt một sợi qua một giao điểm", R_COLS[2]),
            (116.0, 119.6, "Reidemeister (1927): cùng một nút ⇔ nối được bằng R1, R2, R3"),
            (120.3, 127.6, "Tô màu: mỗi cung đi từ chỗ chui này tới chỗ chui sau"),
            (128.0, 137.6, "Ở mỗi giao điểm: 3 cung cùng màu, hoặc 3 màu khác nhau"),
            (138.0, 145.6, "Vòng tròn chỉ có 1 cung → chỉ tô được 1 màu"),
            (146.0, 149.6, "⇒ Nút ba lá không gỡ thành vòng tròn được", TRI[2]),
            (150.3, 165.5, "Bóng + thông tin trên/dưới = sơ đồ nút"),
        ], y=5.78, size=25)
        # nhãn tường (bám theo camera)
        wl = VGroup()
        for name, txt in (("yz", "bóng yz"), ("xz", "bóng xz"), ("xy", "bóng xy")):
            lab = Text(txt, font=FONT, font_size=19, color=WALL[name])
            lab.name_ = name

            def upd(m):
                T_ = T()
                c = cam(T_)
                C = BOX.corners(m.name_)
                if m.name_ == "xy":
                    p = (C[0] + C[1]) / 2
                    off = DOWN * 0.32
                else:
                    p = (C[2] + C[3]) / 2
                    off = UP * 0.28
                m.move_to(c.screen([p])[0] + off)
                vis = max(window(T_, 4.0, 15.5, 1.0), window(T_, 150.5, 165, 1.0))
                m.set_opacity(vis * min(1.0, 2.5 * BOX.facing(c, m.name_)))
            lab.add_updater(upd)
            upd(lab)
            wl.add(lab)
        # đồ thị thành phần (chữ)
        self.graphs = [CompGraph(lambda x: np.sin(x) + 2 * np.sin(2 * x), "x = sin t + 2 sin 2t", "#5ad8ff", (-2.9, -3.8)),
                       CompGraph(lambda x: np.cos(x) - 2 * np.cos(2 * x), "y = cos t − 2 cos 2t", "#8dffbd", (0, -3.8)),
                       CompGraph(lambda x: -2 * np.sin(3 * x), "z = −2 sin 3t", "#c9a2ff", (2.9, -3.8))]
        glabs = VGroup()
        for g in self.graphs:
            if g.label.width > 2.6:
                g.label.scale_to_fit_width(2.6)
            g.label.add_updater(lambda m: m.set_opacity(self.hud_op(T())))
            glabs.add(g.label)
        # số thứ tự giao điểm
        nums = VGroup()
        for k, c in enumerate(CR):
            lab = Text(str(k + 1), font=FONT, font_size=22, color=WHITE, weight=BOLD)
            p = CAM_TOP.screen([P[int(round(c["a"])) % N]])[0]
            dirv = c["pt"] - np.array([0, 1.0, 0])
            dirv = dirv / (np.linalg.norm(dirv) + 1e-9)
            lab.move_to(c["pt"] + dirv * 0.55)
            lab.t0 = 40.5 + 1.5 * k
            lab.add_updater(lambda m: m.set_opacity(window(T(), m.t0, 57.5, 0.4)))
            nums.add(lab)
        # dấu ✓ khi kiểm tra tô màu
        chk = VGroup()
        for k, c in enumerate(CR):
            m = Text("3 màu ✓", font=FONT, font_size=18, color="#9dffb0")
            dirv = c["pt"] - np.array([0, 1.0, 0])
            dirv = dirv / (np.linalg.norm(dirv) + 1e-9)
            m.move_to(c["pt"] + dirv * 0.75)
            m.t0 = 128.5 + 2.0 * k
            m.add_updater(lambda mm: mm.set_opacity(window(T(), mm.t0, 137.6, 0.4)))
            chk.add(m)
        # nhãn Reidemeister lớn
        rl = VGroup()
        for k, (a, b) in enumerate((R1T, R2T, R3T)):
            m = Text(f"R{k + 1}", font=SERIF, font_size=40, color=R_COLS[k]).move_to([0, 4.45, 0])
            m.t0, m.t1 = a + 0.4, b - 0.8
            m.add_updater(lambda mm: mm.set_opacity(window(T(), mm.t0, mm.t1, 0.4)))
            rl.add(m)
        # vòng tròn bên phải ở phần tô màu
        cl = Text("1 cung → 1 màu", font=FONT, font_size=20, color=TRI[2]).move_to([2.15, -1.25, 0])
        cl.add_updater(lambda m: m.set_opacity(window(T(), 139.5, 145.6, 0.4)))
        tl = Text("3 cung → 3 màu", font=FONT, font_size=20, color=INK).move_to([-2.15, -1.25, 0])
        tl.add_updater(lambda m: m.set_opacity(window(T(), 139.5, 145.6, 0.4)))
        # tóm tắt cuối
        fl = VGroup()
        lines = [("r(t) = (sin t + 2 sin 2t,  cos t − 2 cos 2t,  −2 sin 3t)", 151.0, INK, 21, SERIF),
                 ("nút ba lá: 3 giao điểm · 3 cung · tô được 3 màu", 153.0, INK, 21, FONT),
                 ("vòng tròn: 1 cung · chỉ 1 màu  ⇒  khác nút ba lá", 155.0, INK, 21, FONT),
                 ("Đố bạn: nút số tám (4 giao điểm) có tô được 3 màu không?", 158.0, TRI[2], 22, FONT)]
        for k, (s, t0, col, sz, fnt) in enumerate(lines):
            m = Text(s, font=fnt, font_size=sz, color=col)
            if m.width > 8.3:
                m.scale_to_fit_width(8.3)
            m.move_to([0, -3.15 - 0.62 * k, 0])
            m.t0 = t0
            m.add_updater(lambda mm: mm.set_opacity(window(T(), mm.t0, 166, 0.6)))
            fl.add(m)
        return [title, caps, wl, glabs, nums, chk, rl, cl, tl, fl]

    def hud_op(self, T):
        return window(T, 0.8, 35.5, 0.8)

    # ---------------------------------------------------------- hình động
    def knot_state(self, T):
        """(điểm 3D, màu, độ đục) của sợi dây chính."""
        cols = WHITE
        Q = P
        if 58 <= T < 88:
            w = ramp(T, 60.4, 61.0)
            Q = P.copy()
            Q[:, 2] = (1 - w) * P[:, 2] + w * ZR
            if T >= 68:
                s = ramp(T, 68.0, 77.5)
                k = 1 - ramp(T, 78.0, 82.0)
                c = ramp(T, 81.0, 84.5)
                Q = untangle(s, k, c)
        if 120 <= T:
            cl = [ManimColor(c) for c in TRI]
            wv = [ramp(T, 122 + 2 * k, 122.6 + 2 * k) for k in range(3)]
            cols = [interpolate_color(ManimColor(WHITE), cl[ARC[i]], wv[ARC[i]]) for i in range(N)]
        op = 1.0
        if 88 <= T < 120:
            op = 1 - ramp(T, 88, 89.2)
        if 120 <= T:
            op = ramp(T, 120, 121.4)
        return Q, cols, op

    def frame(self, T):
        c = cam(T)
        g = VGroup()
        # hộp
        box_op = ramp(T, 0, 1.2) * (1 - ramp(T, 46, 48)) + ramp(T, 62, 64.5) * (1 - ramp(T, 88, 89.4))
        box_op += ramp(T, 148.5, 150.5) * 0.85
        box_op = min(box_op, 1.0)
        if T < 46:
            box_op = ramp(T, 0, 1.2)
        g.add(BOX.build(c, opacity=box_op))

        Q, cols, op = self.knot_state(T)
        u = min(max((T - 1.5) / 12.0, 0.0), 1.0)
        extras = []
        # bóng trên tường
        sh_all = (1 - ramp(T, 39, 41)) if T < 58 else 0.0
        sh_xy = sh_all + (ramp(T, 63, 65) * (1 - ramp(T, 88, 89.4)) if 58 <= T < 90 else 0.0)
        if T >= 148:
            sh_all = sh_xy = ramp(T, 149, 151) * 0.9
        m = int(u * N)
        for plane, so in (("yz", sh_all), ("xz", sh_all), ("xy", sh_xy)):
            if so <= 0.01 or (m < 2 and T < 14):
                continue
            Sh = BOX.shadow(Q if T >= 14 else Q[:m + 1], plane)
            pts = c.screen(Sh)
            if T >= 14:
                pts = np.vstack([pts, pts[:1]])
            col = interpolate_color(ManimColor(WALL[plane]), ManimColor(WHITE), 0.72)
            g.add(glow_line(pts, col, 2.6, 0.8 * so * box_op if T >= 58 else 0.8 * so, glow=(9, 0.07, 4.5, 0.16)))
        # bút + đường chiếu trong phần vẽ
        if 1.5 <= T < 15.5:
            H = P[min(int(u * N), N - 1)]
            hs = c.project([H])[0]
            fade = 1 - ramp(T, 13.6, 15.2)
            for plane in ("yz", "xz", "xy"):
                W3 = BOX.shadow([H], plane)[0]
                ws = c.project([W3])[0]
                ln = _vm([hs * [1, 1, 0], ws * [1, 1, 0]], WHITE, 1.3, 0.38 * fade)
                extras.append((min(hs[2], ws[2]) - 0.01, ln))
                extras.append((ws[2], glow_dot(ws * [1, 1, 0], WALL[plane], radius=0.04, halo=0.15, layers=6, peak=0.6).set_opacity(fade)))
            extras.append((1e6, pen_head(hs * [1, 1, 0]).set_opacity(fade)))
        # sợi dây chính
        if op > 0.01:
            st_dia = ramp(T, 47, 49) * (1 - ramp(T, 56, 58)) if T < 60 else 0.0
            u1 = u if T < 14 else 1.0
            if st_dia < 0.999:
                g.add(tube(Q, c, TW, cols, u1=u1, opacity=op * (1 - st_dia), extras=extras))
            elif extras:
                g.add(*[mm for _, mm in sorted(extras, key=lambda e: e[0])])
            if st_dia > 0.001:
                g.add(tube(Q, c, 0.07, "#f4f1ea", style="diagram", opacity=st_dia))
        # vòng tròn bên phải (phần tô màu)
        if 138 <= T < 147.5:
            co = window(T, 138.5, 145.6, 0.8)
            C3 = np.column_stack([CIRC, 0 * CIRC[:, 0]])
            g.add(tube(C3, OrthoCam(*pose_of("xy", 0.48, 2.15, 1.0)), TW, TRI[2], opacity=co))
        # Reidemeister
        for (a, b), fn, rng, k in ((R1T, r1, (1.0, 0.15), 0), (R2T, r2, (0.0, 1.95), 1), (R3T, r3, (1.5, -1.5), 2)):
            if a <= T < b + 0.1:
                o = window(T, a + 0.1, b - 0.7, 0.6)
                val = r_param(T, a, *rng)
                curves = fn(val)
                curves = curves if isinstance(curves, list) else [curves]
                items = []
                for j, C3 in enumerate(curves):
                    items += tube(C3, c, TW, R_STRANDS[k][j],
                                  closed=False, opacity=o, return_items=True)
                items.sort(key=lambda e: e[0])
                g.add(*[mm for _, mm in items])
        # chớp sáng
        pulses = [(13.5, c.screen([P[0]])[0], WHITE)]
        pulses += [(40.5 + 1.5 * k, CR_PTS[k], WHITE) for k in range(3)]
        pulses += [(60.4, CR_PTS[k], TRI[0]) for k in FLIP]
        pulses += [(128.5 + 2.0 * k, CR_PTS[k], "#9dffb0") for k in range(3)]
        for t0, pt, col in pulses:
            g.add(ring_pulse(pt, T, t0, col))
        # HUD đồ thị
        ho = self.hud_op(T)
        if ho > 0.01:
            uu = u if T < 14 else 1.0
            for gr in self.graphs:
                g.add(gr.build(uu, ho))
        return g
