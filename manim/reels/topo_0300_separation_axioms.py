import math
import numpy as np
from topo_studio import *

class SeparationAxioms(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=300))
        t_main = gradient_serif("Tiên Đề Tách T₂", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Không Gian Hausdorff: Hai Bong Bóng Rời Nhau", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Không gian Hausdorff (T₂): mọi x ≠ y đều tách được", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        px, py = np.array([-1.15, 0.35, 0]), np.array([1.15, 0.35, 0])
        dx = Dot(px, radius=0.11, color=CYAN)
        dy = Dot(py, radius=0.11, color=PINK)
        lx = Text("x", font=SERIF, font_size=26, color=CYAN).next_to(dx, DOWN, buff=0.12)
        ly = Text("y", font=SERIF, font_size=26, color=PINK).next_to(dy, DOWN, buff=0.12)
        ux = Circle(radius=0.95, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.5).move_to(px)
        uy = Circle(radius=0.95, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.5).move_to(py)
        n1 = Text("U ∩ V = ∅ ⇒ Giới hạn dãy là DUY NHẤT!", font=SERIF, font_size=22, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(dx), FadeIn(dy), FadeIn(lx), FadeIn(ly), Create(ux), Create(uy), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        # Act 2: Line with Two Origins (T1 but NOT T2)
        self.play(FadeOut(dx), FadeOut(dy), FadeOut(lx), FadeOut(ly), FadeOut(ux), FadeOut(uy), FadeOut(n1), run_time=0.6)
        v2 = view_caption("2. Đường thẳng hai gốc 0_A, 0_B: Vẫn T₁ nhưng KHÔNG Hausdorff!", color=CORAL, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        line_l = Line([-2.2, 0.35, 0], [-0.12, 0.35, 0], color=TEAL, stroke_width=4)
        line_r = Line([0.12, 0.35, 0], [2.2, 0.35, 0], color=TEAL, stroke_width=4)
        oA = Dot([0, 0.78, 0], radius=0.11, color=GOLD)
        oB = Dot([0, -0.08, 0], radius=0.11, color=CORAL)
        lA = Text("0_A", font=SERIF, font_size=22, color=GOLD).next_to(oA, UP, buff=0.10)
        lB = Text("0_B", font=SERIF, font_size=22, color=CORAL).next_to(oB, DOWN, buff=0.10)
        uA = Line([-0.95, 0.35, 0], [0.95, 0.35, 0], color=GOLD, stroke_width=10, stroke_opacity=0.45)
        uB = Line([-0.75, 0.35, 0], [0.75, 0.35, 0], color=CORAL, stroke_width=5, stroke_opacity=0.85)
        n2 = Text("Mọi lân cận của 0_A và 0_B đều cắt nhau trên trục thực!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)

        self.play(Create(line_l), Create(line_r), FadeIn(oA), FadeIn(oB), FadeIn(lA), FadeIn(lB), run_time=1.2)
        self.play(Create(uA), Create(uB), FadeIn(n2), run_time=1.6)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.exp(-((t - 1.8) ** 2) * 2), lambda t: math.exp(-((t - 4.5) ** 2) * 2), lambda t: math.sin(t)],
            ["Bong bóng U(x)", "Bong bóng V(y)", "U ∩ V = ∅"],
            [CYAN, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
