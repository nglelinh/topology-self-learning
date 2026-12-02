import math
import numpy as np
from topo_studio import *

class TdaClusteringH0(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=191))
        t_main = gradient_serif("Phân Cụm Tô-pô H₀", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Single-Linkage = Homology Bền Vững Bậc 0", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("5 điểm dữ liệu tạo 2 cụm tự nhiên (trái & phải)", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        pts = [
            np.array([-1.55, 0.85, 0]), np.array([-1.15, 0.25, 0]), np.array([-1.65, -0.25, 0]),
            np.array([1.25, 0.70, 0]), np.array([1.55, 0.05, 0]),
        ]
        dots = VGroup(*[Dot(p, radius=0.12, color=WHITE) for p in pts])
        self.play(FadeIn(dots), run_time=1.0)

        r_tr = ValueTracker(0.15)
        def dyn_h0():
            r = r_tr.get_value()
            g = VGroup()
            for p in pts:
                g.add(Circle(radius=r, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=1.6, stroke_opacity=0.5).move_to(p))
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    if np.linalg.norm(pts[i] - pts[j]) <= 2 * r:
                        g.add(Line(pts[i], pts[j], color=GOLD, stroke_width=4.5))
            return g

        def dyn_cnt():
            r = r_tr.get_value()
            if r < 0.36:
                c, col = "5 cụm rời rạc (β₀ = 5)", CYAN
            elif r < 1.25:
                c, col = "2 cụm bền vững (β₀ = 2) — khoảng trống lớn giữa 2 cụm!", MINT
            else:
                c, col = "1 cụm duy nhất (β₀ = 1) — tất cả đã hợp nhất", PINK
            t = Text(c, font=SERIF, font_size=21, color=col).move_to([0, -3.55, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        h0 = always_redraw(dyn_h0)
        cnt = always_redraw(dyn_cnt)
        self.add(h0, cnt)
        self.bring_to_front(dots)

        v1 = view_caption("Tăng ngưỡng ε: cụm gần nối trước, khoảng hở giữ β₀ = 2 lâu dài", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        self.play(r_tr.animate.set_value(0.55), run_time=3.5, rate_func=smooth)
        self.wait(2.2)
        self.play(r_tr.animate.set_value(1.55), run_time=3.8, rate_func=smooth)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: 5 - int(t * 0.7), lambda t: 2.0 if 1.2 < t < 4.5 else 0.3, lambda t: math.sin(t)],
            ["Số thành phần β₀", "Khoảng bền vững cụm", "Ngưỡng lọc ε"],
            [CYAN, MINT, GOLD],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
