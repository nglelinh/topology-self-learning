import math
import numpy as np
from topo_studio import *

class MorseTheoryTorus(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=802))
        t_main = gradient_serif("Lý Thuyết Morse", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Quét Hàm Chiều Cao & Dán Tế Bào Theo Chỉ Số λ", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("4 điểm tới hạn trên hình xuyến đứng T²: λ = 0, 1, 1, 2", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        outer = Ellipse(width=2.6, height=3.8, color=CYAN, stroke_width=4.5).move_to([0, 0.35, 0])
        inner = Ellipse(width=0.95, height=1.65, color=CYAN, stroke_width=4).move_to([0, 0.35, 0])
        crit_pts = [
            (np.array([0, -1.55, 0]), MINT, "λ=0 (0-tế bào)"),
            (np.array([0, -0.47, 0]), GOLD, "λ=1 (1-tế bào)"),
            (np.array([0, 1.17, 0]), GOLD, "λ=1 (1-tế bào)"),
            (np.array([0, 2.25, 0]), PINK, "λ=2 (2-tế bào)"),
        ]
        self.play(Create(outer), Create(inner), run_time=1.4)

        h_tr = ValueTracker(-1.7)
        sweep = always_redraw(lambda: Line([-2.1, h_tr.get_value(), 0], [2.1, h_tr.get_value(), 0], color=GOLD, stroke_width=3.5))
        self.add(sweep)

        dots_g = VGroup()
        for p, col, txt in crit_pts:
            self.play(h_tr.animate.set_value(p[1]), run_time=1.1, rate_func=smooth)
            d = Dot(p, radius=0.12, color=col)
            l = Text(txt, font=SERIF, font_size=18, color=col).next_to(d, RIGHT, buff=0.25)
            dots_g.add(d, l)
            self.play(FadeIn(d), FadeIn(l), run_time=0.5)

        n1 = Text("c₀ - c₁ + c₂ = 1 - 2 + 1 = 0 = χ(T²)!", font=SERIF, font_size=22, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 2.0, lambda t: 1.0],
            ["c₀ = 1 (Cực tiểu)", "c₁ = 2 (Yên ngựa)", "c₂ = 1 (Cực đại)"],
            [MINT, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
