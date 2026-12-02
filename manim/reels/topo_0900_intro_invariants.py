import math
import numpy as np
from topo_studio import *

class IntroInvariants(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=900))
        t_main = gradient_serif("Bất Biến Tô-pô", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Thử Thách Cắt 1 Điểm: (0, 1) vs S¹", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Khoảng mở (0, 1): bỏ 1 điểm ở giữa → đứt làm 2 mảnh!", color=CYAN, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        segL = Line([-1.9, 1.05, 0], [-0.15, 1.05, 0], color=CYAN, stroke_width=6)
        segR = Line([0.15, 1.05, 0], [1.9, 1.05, 0], color=CYAN, stroke_width=6)
        hole = Circle(radius=0.11, color=CORAL, stroke_width=3).move_to([0, 1.05, 0])
        self.play(Create(segL), Create(segR), FadeIn(hole), run_time=1.5)

        v2 = view_caption("2. Đường tròn S¹: bỏ 1 điểm bất kỳ → vẫn LIỀN 1 mảnh!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        arc = Arc(radius=1.0, start_angle=0.2, angle=2*math.pi - 0.4, color=MINT, stroke_width=6).move_arc_center_to([0, -0.65, 0])
        h2 = Circle(radius=0.11, color=CORAL, stroke_width=3).move_to([1.0, -0.65, 0])
        n1 = Text("Số mảnh khi cắt 1 điểm là BẤT BIẾN TÔ-PÔ ⇒ (0, 1) ≇ S¹!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(arc), FadeIn(h2), FadeIn(n1), run_time=1.8)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 2.0, lambda t: 1.0, lambda t: math.sin(t)],
            ["(0, 1)\{p}: 2 mảnh", "S¹\{p}: 1 mảnh", "Bất biến tô-pô"],
            [CYAN, MINT, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
