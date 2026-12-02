import math
import numpy as np
from topo_studio import *

class GeometryVsTopology(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=909))
        t_main = gradient_serif("Hình Học vs Tô-pô", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hai Mặt Cầu R₁ = 1 Và R₂ = 3: Khác Hay Giống?", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Góc nhìn Hình học: Khác bán kính, khác diện tích, khác độ cong K!", color=CYAN, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        s_small = Circle(radius=0.65, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=4).move_to([-1.25, 0.35, 0])
        s_big = Circle(radius=1.35, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=4).move_to([0.95, 0.35, 0])
        l1 = Text("R₁=1, K=1", font=SERIF, font_size=20, color=CYAN).next_to(s_small, DOWN, buff=0.18)
        l2 = Text("R₂=3, K=1/9", font=SERIF, font_size=20, color=PINK).next_to(s_big, DOWN, buff=0.18)
        self.play(Create(s_small), Create(s_big), FadeIn(l1), FadeIn(l2), run_time=1.6)
        self.wait(1.6)

        v2 = view_caption("Góc nhìn Tô-pô: Co giãn f(x) = 3x ⇒ ĐỒNG PHÔI hoàn toàn (χ = 2)!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        n1 = Text("Hình học giữ khoảng cách & độ cong; Tô-pô chỉ giữ tính liên tục!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(s_small.animate.scale(1.35 / 0.65), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 1.0/9.0, lambda t: 2.0],
            ["Độ cong K(S¹)", "Độ cong K(S³)", "Tô-pô χ = 2"],
            [CYAN, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
