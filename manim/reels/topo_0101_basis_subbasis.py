import math
import numpy as np
from topo_studio import *

class BasisSubbasis(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=111))
        t_main = gradient_serif("Cơ Sở & Tiền Cơ Sở", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Khối Ghép Nhỏ Sinh Ra Toàn Bộ Tô-pô", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tiền cơ sở (dải đứng ∩ dải ngang) → Hình chữ nhật mở", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        strip_v = Rectangle(width=1.6, height=4.4, color=CYAN, fill_color=CYAN, fill_opacity=0.20, stroke_width=2.5).move_to([-0.3, 0.35, 0])
        strip_h = Rectangle(width=4.4, height=1.5, color=GOLD, fill_color=GOLD, fill_opacity=0.20, stroke_width=2.5).move_to([0, 0.75, 0])
        rect_basis = Rectangle(width=1.6, height=1.5, color=MINT, fill_color=MINT, fill_opacity=0.45, stroke_width=4).move_to([-0.3, 0.75, 0])
        lbl_b = Text("Phần tử cơ sở B = S₁ ∩ S₂", font=SERIF, font_size=22, color=MINT).move_to([0, -3.55, 0])

        self.play(FadeIn(strip_v), run_time=1.0)
        self.play(FadeIn(strip_h), run_time=1.0)
        self.play(FadeIn(rect_basis), FadeIn(lbl_b), run_time=1.2)
        self.wait(1.8)

        # Act 2: Comparing disk basis vs square basis
        self.play(FadeOut(strip_v), FadeOut(strip_h), FadeOut(rect_basis), FadeOut(lbl_b), run_time=0.6)
        v2 = view_caption("2. So sánh Cơ sở Đĩa tròn vs Hình vuông quanh điểm x", color=PINK, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        pt_x = Dot([0, 0.35, 0], radius=0.09, color=WHITE)
        disk_out = Circle(radius=1.75, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.5).move_to([0, 0.35, 0])
        sq_in = Square(side_length=2.3, color=GOLD, fill_color=GOLD, fill_opacity=0.20, stroke_width=3.5).move_to([0, 0.35, 0])
        disk_in = Circle(radius=0.85, color=PINK, fill_color=PINK, fill_opacity=0.25, stroke_width=3.5).move_to([0, 0.35, 0])
        note2 = Text("Đĩa ngoài ⊃ Vuông giữa ⊃ Đĩa trong ⇒ Hai cơ sở TƯƠNG ĐƯƠNG!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.55, 0])
        if note2.width > 8.0: note2.scale_to_fit_width(8.0)

        self.play(FadeIn(pt_x), Create(disk_out), run_time=1.0)
        self.play(Create(sq_in), run_time=1.2)
        self.play(Create(disk_in), FadeIn(note2), run_time=1.4)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(t), lambda t: math.sin(2 * t) * 0.7],
            ["Tiền cơ sở S", "Cơ sở B = ∩ hữu hạn", "Tô-pô τ = ∪ tùy ý"],
            [CYAN, GOLD, MINT],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
