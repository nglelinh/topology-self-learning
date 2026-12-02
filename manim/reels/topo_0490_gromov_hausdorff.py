import math
import numpy as np
from topo_studio import *

class GromovHausdorff(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=490))
        t_main = gradient_serif("Gromov–Hausdorff", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("So Sánh Hình Dạng Hai Không Gian Độc Lập", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Hai không gian X (xanh) và Y (hồng) tách biệt hoàn toàn", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ptsX = [np.array([-1.5, -0.3, 0]), np.array([-0.5, 1.2, 0]), np.array([-0.2, -0.4, 0])]
        triX = Polygon(*ptsX, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=4)

        ptsY = [np.array([0.8, 1.4, 0]), np.array([1.9, 0.4, 0]), np.array([0.7, 0.2, 0])]
        triY = Polygon(*ptsY, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=4)

        self.play(Create(triX), Create(triY), run_time=1.4)
        self.wait(1.2)

        v1 = view_caption("2. Nhúng đẳng cự vào không gian chung Z & xoay khớp tối ưu!", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        n1 = Text("d_GH(X, Y) = inf d_H(φ(X), ψ(Y)) — bất biến với phép dời hình!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)

        self.play(
            triX.animate.shift(RIGHT * 0.75),
            triY.animate.move_to(triX.get_center() + RIGHT * 0.75).rotate(0.45),
            FadeIn(n1),
            run_time=2.5, rate_func=smooth
        )
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.5 - 1.2 * (1 - math.exp(-0.5 * t)), lambda t: math.sin(t), lambda t: math.cos(t)],
            ["d_H giảm khi xoay", "Nhúng φ(X)", "Nhúng ψ(Y)"],
            [MINT, CYAN, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
