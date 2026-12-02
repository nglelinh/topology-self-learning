import math
import numpy as np
from topo_studio import *

class VanKampen(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=604))
        t_main = gradient_serif("Seifert–van Kampen", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Chia Để Trị Tính Nhóm Cơ Bản π₁(X)", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tách mặt cầu S² thành 2 nắp mở U, V có giao liên thông U ∩ V", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        U_cap = Arc(radius=1.55, start_angle=-0.25, angle=math.pi + 0.5, color=CYAN, stroke_width=6).move_arc_center_to([0, 0.55, 0])
        V_cap = Arc(radius=1.55, start_angle=math.pi - 0.25, angle=math.pi + 0.5, color=PINK, stroke_width=6).move_arc_center_to([0, 0.15, 0])
        belt = Ellipse(width=3.1, height=0.65, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=3).move_to([0, 0.35, 0])
        lU = Text("U (co rút → π₁=0)", font=SERIF, font_size=20, color=CYAN).move_to([0, 1.55, 0])
        lV = Text("V (co rút → π₁=0)", font=SERIF, font_size=20, color=PINK).move_to([0, -0.85, 0])
        lI = Text("U ∩ V (dải xích đạo)", font=SERIF, font_size=19, color=GOLD).move_to([0, 0.35, 0])

        self.play(Create(U_cap), FadeIn(lU), run_time=1.2)
        self.play(Create(V_cap), FadeIn(lV), run_time=1.2)
        self.play(FadeIn(belt), FadeIn(lI), run_time=1.2)

        n1 = Text("π₁(S²) = π₁(U) *_{π₁(U∩V)} π₁(V) = 0 * 0 = {0} (đơn liên!)", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: max(0, math.sin(t)), lambda t: max(0, -math.sin(t)), lambda t: math.exp(-((t-math.pi)**2)*3)],
            ["Nửa mở U", "Nửa mở V", "Giao U ∩ V"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
