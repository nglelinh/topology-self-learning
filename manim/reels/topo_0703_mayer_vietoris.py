import math
import numpy as np
from topo_studio import *

class MayerVietoris(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=703))
        t_main = gradient_serif("Dãy Mayer–Vietoris", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Nguyên Lý Bù–Trừ Cho Nhóm Đồng Điều Hₙ", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tách S² = U ∪ V : giao U ∩ V là vành xích đạo ~ S¹", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        u_hem = Arc(radius=1.55, start_angle=-0.25, angle=math.pi + 0.5, color=CYAN, stroke_width=5).move_arc_center_to([0, 0.55, 0])
        v_hem = Arc(radius=1.55, start_angle=math.pi - 0.25, angle=math.pi + 0.5, color=PINK, stroke_width=5).move_arc_center_to([0, 0.15, 0])
        eq = Ellipse(width=3.1, height=0.65, color=GOLD, fill_color=GOLD, fill_opacity=0.25, stroke_width=4).move_to([0, 0.35, 0])
        self.play(Create(u_hem), Create(v_hem), FadeIn(eq), run_time=1.8)

        n1 = Text("0 → H₂(S²) →∂ H₁(U∩V) → H₁(U)⊕H₁(V)=0 ⇒ H₂(S²) ≅ H₁(S¹) ≅ ℤ!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.4)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(t), lambda t: 1.0],
            ["Chu trình H₁(U∩V)", "Đồng cấu nối ∂", "Lỗ 2D H₂(S²) ≅ ℤ"],
            [GOLD, CYAN, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
