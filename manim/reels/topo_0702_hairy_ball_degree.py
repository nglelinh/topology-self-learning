import math
import numpy as np
from topo_studio import *

class HairyBallDegree(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=702))
        t_main = gradient_serif("Định Lý Quả Bóng Có Lông", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Không Thể Chải Mượt S² — Bậc deg(-id) = (-1)ⁿ⁺¹", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Trên đường tròn S¹ (n=1 lẻ): chải mượt ĐƯỢC hết!", color=MINT, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        c1 = Circle(radius=1.35, color=MINT, stroke_width=3.5).move_to([0, 0.35, 0])
        vecs1 = VGroup()
        for k in range(12):
            a = 2 * math.pi * k / 12
            p = np.array([1.35 * math.cos(a), 0.35 + 1.35 * math.sin(a), 0])
            t_dir = np.array([-math.sin(a), math.cos(a), 0]) * 0.52
            vecs1.add(Arrow(p, p + t_dir, buff=0, color=GOLD, stroke_width=3.5, max_tip_length_to_length_ratio=0.28))
        self.play(Create(c1), Create(vecs1), run_time=1.8)
        self.wait(1.6)

        v2 = view_caption("2. Trên mặt cầu S² (n=2 chẵn): LUÔN xuất hiện xoáy v(x) = 0!", color=CORAL, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(c1), FadeOut(vecs1), run_time=0.7)
        s2 = Circle(radius=1.65, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.5).move_to([0, 0.35, 0])
        swirl = VGroup()
        for r in [0.55, 1.05, 1.45]:
            for k in range(8):
                a = 2 * math.pi * k / 8
                p = np.array([r * math.cos(a), 0.35 + r * math.sin(a), 0])
                d = np.array([-math.sin(a), math.cos(a), 0]) * (0.35 * r / 1.45)
                swirl.add(Arrow(p, p + d, buff=0, color=PINK, stroke_width=2.8, max_tip_length_to_length_ratio=0.35))
        pole = Dot([0, 0.35, 0], radius=0.13, color=CORAL)
        n1 = Text("deg(-id) = -1 ≠ +1 = deg(id) ⇒ Ít nhất 1 điểm tóc dựng/triệt tiêu!", font=SERIF, font_size=20, color=CORAL).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(s2), Create(swirl), FadeIn(pole), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 0.0, lambda t: 2.0, lambda t: -1.0],
            ["χ(S¹) = 0 (mượt)", "χ(S²) = 2 (xoáy)", "deg(-id trên S²) = -1"],
            [MINT, PINK, CORAL],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
