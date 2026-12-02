import math
import numpy as np
from topo_studio import *

class CountabilityAxioms(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=302))
        t_main = gradient_serif("Tiên Đề Đếm Được", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("C₁ (Tại Điểm) vs C₂ (Toàn Không Gian)", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Đếm được thứ nhất (C₁): dãy lân cận lồng nhau B(x, 1/n)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        cx = np.array([0.0, 0.35, 0.0])
        pt_x = Dot(cx, radius=0.10, color=GOLD)
        self.play(FadeIn(pt_x), run_time=0.6)

        rings = VGroup(*[Circle(radius=2.0 / n, color=CYAN, stroke_width=2.5, fill_color=CYAN, fill_opacity=0.06).move_to(cx) for n in range(1, 7)])
        seq_pts = [cx + np.array([(1.7 / n) * math.cos(0.9 * n), (1.7 / n) * math.sin(0.9 * n), 0]) for n in range(1, 8)]
        seq_dots = VGroup(*[Dot(p, radius=0.08, color=PINK) for p in seq_pts])
        n1 = Text("Cơ sở lân cận đếm được ⇒ Dãy xₙ đủ sức xác định bao đóng!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)

        self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.25), run_time=2.2)
        self.play(LaggedStart(*[FadeIn(d) for d in seq_dots], lag_ratio=0.2), FadeIn(n1), run_time=2.0)
        self.wait(1.8)

        # Act 2: C2 countable basis covering whole space
        self.play(FadeOut(rings), FadeOut(seq_dots), FadeOut(n1), FadeOut(pt_x), run_time=0.6)
        v2 = view_caption("2. Đếm được thứ hai (C₂): Cơ sở hữu tỉ đếm được phủ toàn ℝ²!", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)

        q_balls = VGroup()
        for gx in [-1.4, -0.45, 0.5, 1.45]:
            for gy in [-1.0, 0.35, 1.65]:
                q_balls.add(Circle(radius=0.65, color=GOLD, fill_color=GOLD, fill_opacity=0.10, stroke_width=1.8).move_to([gx, gy, 0]))
                q_balls.add(Dot([gx, gy, 0], radius=0.06, color=WHITE))
        n2 = Text("C₂ ⇒ Vừa khả ly (chứa ℚⁿ trù mật), vừa Lindelöf, vừa C₁!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(FadeIn(q_balls), FadeIn(n2), run_time=2.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4 * t), lambda t: math.sin(2 * t), lambda t: math.cos(t)],
            ["Bán kính 1/n → 0", "Dãy hội tụ xₙ", "Cơ sở đếm được C₂"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
