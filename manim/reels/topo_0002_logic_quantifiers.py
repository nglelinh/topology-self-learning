import math
import numpy as np
from topo_studio import *

class LogicQuantifiers(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=102))
        t_main = gradient_serif("Thứ Tự Lượng Từ", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("∀x ∃y  KHÁC HOÀN TOÀN  ∃y ∀x", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Lưới P(x, y): ô sáng là mệnh đề ĐÚNG", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=5, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        xs = [-1.6, -0.8, 0.0, 0.8, 1.6]
        ys = [-1.25, -0.45, 0.35, 1.15, 1.95]

        # Diagonal true cells (each x has its own y)
        v1 = view_caption("1. ∀x ∃y P(x, y): Mỗi cột x tự chọn y riêng → ĐÚNG!", color=MINT, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1

        diag_dots = VGroup(*[Dot([xs[i], ys[i], 0], radius=0.22, color=MINT) for i in range(5)])
        col_arrows = VGroup(*[Arrow([xs[i], -2.0, 0], [xs[i], ys[i] - 0.26, 0], buff=0, color=CYAN, stroke_width=3) for i in range(5)])
        note1 = Text("Với mọi x, tìm được y = x sao cho P(x, y) đúng", font=SERIF, font_size=22, color=MINT).move_to([0, -3.55, 0])
        self.play(FadeIn(diag_dots), Create(col_arrows), FadeIn(note1), run_time=2.0)
        self.wait(2.0)

        # Now test ∃y ∀x: horizontal line sweep fails on diagonal!
        v2 = view_caption("2. ∃y ∀x P(x, y): Đòi 1 hàng y chung cho MỌI x → SAI!", color=CORAL, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(col_arrows), FadeOut(note1), run_time=0.7)
        v_cap = v2

        sweep = Line([-2.2, ys[0], 0], [2.2, ys[0], 0], color=CORAL, stroke_width=5)
        self.play(Create(sweep), run_time=0.7)
        for j in range(1, 5):
            self.play(sweep.animate.move_to([0, ys[j], 0]), run_time=0.9)
        note2 = Text("Không có hàng y nào phủ trọn cả 5 cột x!", font=SERIF, font_size=22, color=CORAL).move_to([0, -3.55, 0])
        self.play(FadeIn(note2), run_time=0.8)
        self.wait(1.8)

        # Act 3: Full row lights up -> ∃y ∀x TRUE!
        v3 = view_caption("3. Chỉ khi cả 1 hàng ngang cùng sáng ⇒ ∃y ∀x ĐÚNG!", color=GOLD, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), FadeOut(note2), run_time=0.6)
        v_cap = v3
        row_dots = VGroup(*[Dot([xs[i], ys[2], 0], radius=0.22, color=GOLD) for i in range(5)])
        self.play(sweep.animate.move_to([0, ys[2], 0]).set_color(GOLD), FadeIn(row_dots), run_time=1.5)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.sin(t + 1.5), lambda t: abs(math.sin(t))],
            ["∀x ∃y", "∃y ∀x", "Phủ định ¬(∀∃)≡∃∀¬"],
            [MINT, CORAL, GOLD],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
