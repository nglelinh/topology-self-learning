import math
import numpy as np
from topo_studio import *

class CoffeeDonutGenus(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=901))
        t_main = gradient_serif("Cà Phê & Bánh Donut", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phép Đồng Phôi Bảo Toàn Số Lỗ (Giống g = 1)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Ly cà phê (1 quai cầm = 1 lỗ xuyên qua)", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Mug outline
        cup = RoundedRectangle(width=1.8, height=2.2, corner_radius=0.2, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=4.5).move_to([-0.25, 0.35, 0])
        handle = Arc(radius=0.65, start_angle=-math.pi/2, angle=math.pi, color=GOLD, stroke_width=8).move_arc_center_to([0.65, 0.35, 0])
        mug = VGroup(cup, handle)
        self.play(Create(mug), run_time=1.4)
        self.wait(1.2)

        v2 = view_caption("2. Bóp nặn liên tục không xé rách → Bánh Donut (T²)! g = 1", color=PINK, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)

        donut_out = Circle(radius=1.55, color=PINK, fill_color=PINK, fill_opacity=0.20, stroke_width=5).move_to([0, 0.35, 0])
        donut_in = Circle(radius=0.58, color=STAGE_FILL, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=4).set_stroke(PINK).move_to([0, 0.35, 0])
        donut = VGroup(donut_out, donut_in)
        n1 = Text("Thân ly nén phẳng thành mặt bánh, quai cầm phình thành vòng tròn!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(ReplacementTransform(mug, donut), FadeIn(n1), run_time=2.4)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 0.0, lambda t: math.cos(t)],
            ["Số lỗ g = 1", "Đặc trưng χ = 0", "Đồng phôi ≅"],
            [GOLD, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
