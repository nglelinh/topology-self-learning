import math
import numpy as np
from topo_studio import *

class CohomologyCupProduct(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=704))
        t_main = gradient_serif("Đối Đồng Điều & Tích Cup", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phân Biệt T² Với S¹ ∨ S¹ ∨ S² Nhờ Cấu Trúc Vành!", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cả hai có cùng H₀=ℤ, H₁=ℤ², H₂=ℤ — Nhưng tích cup khác hẳn!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Torus square with alpha (horizontal) and beta (vertical) intersecting at 1 point!
        sq = Square(side_length=2.8, color=LAVENDER, fill_color=STAGE_FILL, fill_opacity=0.6, stroke_width=3).move_to([0, 0.35, 0])
        alpha = Line([-1.4, 0.35, 0], [1.4, 0.35, 0], color=CYAN, stroke_width=5)
        beta = Line([0, -1.05, 0], [0, 1.75, 0], color=PINK, stroke_width=5)
        inter = Dot([0, 0.35, 0], radius=0.14, color=GOLD)
        la = Text("α", font=SERIF, font_size=26, color=CYAN).next_to(alpha, RIGHT, buff=0.15)
        lb = Text("β", font=SERIF, font_size=26, color=PINK).next_to(beta, UP, buff=0.15)
        n1 = Text("Trên T²: α ⌣ β ≠ 0 (cắt nhau tại 1 điểm sinh lớp đỉnh H²(T²)!)", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)

        self.play(FadeIn(sq), Create(alpha), Create(beta), FadeIn(la), FadeIn(lb), FadeIn(inter), FadeIn(n1), run_time=2.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: math.cos(t)*math.sin(t)],
            ["Đối chu trình α", "Đối chu trình β", "Tích cup α ⌣ β ≠ 0"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
