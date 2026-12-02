import math
import numpy as np
from topo_studio import *

class CoveringSpaces(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=603))
        t_main = gradient_serif("Không Gian Phủ", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ánh Xạ Phủ 3 Lá  p₃(z) = z³ : S¹ → S¹", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Mỗi lân cận mở dưới đáy được phủ đều bởi 3 lá tách rời!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        top_c = Circle(radius=1.1, color=CYAN, stroke_width=3.5).move_to([0, 1.35, 0])
        bot_c = Circle(radius=1.1, color=PINK, stroke_width=3.5).move_to([0, -1.05, 0])
        arr = Arrow([0, 0.20, 0], [0, -0.05, 0], buff=0, color=GOLD, stroke_width=4)
        self.play(Create(top_c), Create(bot_c), Create(arr), run_time=1.2)

        # Highlight 1 arc on bottom, 3 preimage arcs on top!
        bot_arc = Arc(radius=1.1, start_angle=-0.25, angle=0.5, color=GOLD, stroke_width=8).move_arc_center_to([0, -1.05, 0])
        top_arcs = VGroup(*[
            Arc(radius=1.1, start_angle=(k * 2 * math.pi - 0.25) / 3.0, angle=0.5 / 3.0, color=MINT, stroke_width=8).move_arc_center_to([0, 1.35, 0])
            for k in range(3)
        ])
        n1 = Text("1 cung vàng dưới S¹ ⇔ 3 lá xanh đồng phôi phía trên!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(Create(bot_arc), Create(top_arcs), FadeIn(n1), run_time=1.8)

        th = ValueTracker(0.0)
        d_bot = always_redraw(lambda: Dot([0 + 1.1*math.cos(3*th.get_value()), -1.05 + 1.1*math.sin(3*th.get_value()), 0], radius=0.11, color=GOLD))
        d_top = always_redraw(lambda: VGroup(*[
            Dot([0 + 1.1*math.cos(th.get_value() + k*2*math.pi/3), 1.35 + 1.1*math.sin(th.get_value() + k*2*math.pi/3), 0], radius=0.10, color=MINT)
            for k in range(3)
        ]))
        self.add(d_bot, d_top)
        self.play(th.animate.set_value(2 * math.pi / 3), run_time=4.5, rate_func=linear)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.cos(3 * t), lambda t: 3.0],
            ["Tốc độ trên (θ)", "Tốc độ dưới (3θ)", "Bậc phủ = 3 lá"],
            [MINT, GOLD, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
