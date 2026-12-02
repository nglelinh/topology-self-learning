import math
import numpy as np
from topo_studio import *

class CwComplexes(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=502))
        t_main = gradient_serif("Phức CW (Tế Bào)", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dựng Hình Xuyến T² Từ Khung X⁽⁰⁾ ⊆ X⁽¹⁾ ⊆ X⁽²⁾", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Bước 1: X⁽⁰⁾ — Đặt 1 đỉnh duy nhất (0-tế bào)", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        v0 = Dot([0, 0.35, 0], radius=0.16, color=GOLD)
        self.play(FadeIn(v0), run_time=0.9)
        self.wait(1.0)

        v1 = view_caption("Bước 2: X⁽¹⁾ — Dán 2 cạnh a, b tạo hình số 8 (S¹ ∨ S¹)", color=CYAN, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1
        loop_a = Circle(radius=0.85, color=CYAN, stroke_width=4.5).move_to([-0.85, 0.35, 0])
        loop_b = Circle(radius=0.85, color=PINK, stroke_width=4.5).move_to([0.85, 0.35, 0])
        self.play(Create(loop_a), Create(loop_b), run_time=1.6)
        self.bring_to_front(v0)
        self.wait(1.2)

        v2 = view_caption("Bước 3: X⁽²⁾ — Dán đĩa 2-tế bào D² dọc theo từ biên aba⁻¹b⁻¹!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(loop_a), FadeOut(loop_b), FadeOut(v0), run_time=0.7)
        sq = Square(side_length=2.8, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=0).move_to([0, 0.35, 0])
        e_b = Line([-1.4, -1.05, 0], [1.4, -1.05, 0], color=PINK, stroke_width=4.5)
        e_t = Line([-1.4, 1.75, 0], [1.4, 1.75, 0], color=PINK, stroke_width=4.5)
        e_l = Line([-1.4, -1.05, 0], [-1.4, 1.75, 0], color=CYAN, stroke_width=4.5)
        e_r = Line([1.4, -1.05, 0], [1.4, 1.75, 0], color=CYAN, stroke_width=4.5)
        n1 = Text("Mỗi tầng X⁽ⁿ⁾ dán thêm n-tế bào qua ánh xạ biên Sⁿ⁻¹ → X⁽ⁿ⁻¹⁾", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(sq), Create(e_b), Create(e_t), Create(e_l), Create(e_r), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 2.0, lambda t: 1.0],
            ["X⁽⁰⁾: 1 đỉnh", "X⁽¹⁾: 2 vòng", "X⁽²⁾: 1 mặt D²"],
            [GOLD, CYAN, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
