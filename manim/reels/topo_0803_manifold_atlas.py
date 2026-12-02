import math
import numpy as np
from topo_studio import *

class ManifoldAtlas(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=803))
        t_main = gradient_serif("Đa Tạp & Tập Bản Đồ", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phủ S¹ Bằng 2 Bản Đồ Trơn φ_N và φ_S", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Mỗi bản đồ ánh xạ phần mở của S¹ sang đường thẳng Euclid ℝ", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        circ = Circle(radius=1.2, color=WHITE, stroke_width=2.5, stroke_opacity=0.4).move_to([0, 0.75, 0])
        arc_N = Arc(radius=1.2, start_angle=-math.pi*0.75, angle=math.pi*1.5, color=CYAN, stroke_width=6).move_arc_center_to([0, 0.75, 0])
        arc_S = Arc(radius=1.2, start_angle=math.pi*0.25, angle=math.pi*1.5, color=PINK, stroke_width=6).move_arc_center_to([0, 0.75, 0])
        r_line = Line([-2.0, -1.25, 0], [2.0, -1.25, 0], color=GOLD, stroke_width=4)
        self.play(Create(circ), Create(arc_N), Create(arc_S), Create(r_line), run_time=1.8)

        n1 = Text("Trên giao U_N ∩ U_S: hàm chuyển tiếp φ_S ∘ φ_N⁻¹(u) = 1/u trơn mượt!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: 1.0 / (0.4 + abs(math.sin(t))), lambda t: math.sin(t)],
            ["Bản đồ φ_N", "Chuyển tiếp 1/u", "Bản đồ φ_S"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
