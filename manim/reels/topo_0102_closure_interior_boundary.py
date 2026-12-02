import math
import numpy as np
from topo_studio import *

class ClosureInteriorBoundary(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=112))
        t_main = gradient_serif("Bao Đóng · Phần Trong · Biên", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Bốn Vai Trò Của Một Điểm So Với Tập A", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tập A (hình đĩa) và lân cận tròn U(x) của điểm x", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        setA = Circle(radius=1.45, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=4).move_to([0, 0.35, 0])
        lblA = Text("A", font=SERIF, font_size=28, color=CYAN).move_to([-0.9, 1.35, 0])
        self.play(FadeIn(setA), FadeIn(lblA), run_time=1.0)

        x_dot = Dot([0.2, 0.45, 0], radius=0.09, color=WHITE)
        nbhd = Circle(radius=0.45, color=MINT, fill_color=MINT, fill_opacity=0.25, stroke_width=3).move_to([0.2, 0.45, 0])

        # 1. Interior
        v1 = view_caption("1. Điểm trong int(A): có lân cận nằm TRỌN trong A", color=MINT, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), FadeIn(x_dot), FadeIn(nbhd), run_time=1.0)
        v_cap = v1
        n1 = Text("x ∈ int(A) ⇒ U(x) ⊂ A", font=SERIF, font_size=24, color=MINT).move_to([0, -3.55, 0])
        self.play(FadeIn(n1), run_time=0.8)
        self.wait(2.0)

        # 2. Boundary
        v2 = view_caption("2. Điểm biên ∂A: mọi lân cận đều cắt CẢ A lẫn ngoài A", color=GOLD, size=23, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v2), FadeOut(n1),
            x_dot.animate.move_to([1.45, 0.35, 0]),
            nbhd.animate.move_to([1.45, 0.35, 0]).set_color(GOLD),
            run_time=1.6,
        )
        v_cap = v2
        n2 = Text("x ∈ ∂A ⇒ U(x) ∩ A ≠ ∅ và U(x) ∩ Aᶜ ≠ ∅", font=SERIF, font_size=23, color=GOLD).move_to([0, -3.55, 0])
        self.play(FadeIn(n2), run_time=0.8)
        self.wait(2.2)

        # 3. Exterior
        v3 = view_caption("3. Điểm ngoài ext(A): lân cận nằm TRỌN ngoài A", color=CORAL, size=23, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v3), FadeOut(n2),
            x_dot.animate.move_to([2.05, 1.55, 0]),
            nbhd.animate.move_to([2.05, 1.55, 0]).set_color(CORAL),
            run_time=1.6,
        )
        v_cap = v3
        n3 = Text("cl(A) = int(A) ∪ ∂A  (Bao đóng = Phần trong + Biên)", font=SERIF, font_size=22, color=LAVENDER).move_to([0, -3.55, 0])
        self.play(FadeIn(n3), run_time=0.8)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: max(0.0, math.sin(t)), lambda t: math.exp(-((t - math.pi) ** 2) * 3), lambda t: math.cos(t)],
            ["Phần trong int(A)", "Biên ∂A", "Bao đóng cl(A)"],
            [MINT, GOLD, LAVENDER],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
