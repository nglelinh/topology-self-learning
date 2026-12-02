import math
import numpy as np
from topo_studio import *

class FourColorMap(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=905))
        t_main = gradient_serif("Định Lý Bốn Màu", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mọi Bản Đồ Phẳng Đều Tô Được Bằng ≤ 4 Màu", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("4 quốc gia đôi một chung biên giới → Đồ thị đối ngẫu K₄ phẳng!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        A = np.array([-1.55, -0.75, 0])
        B = np.array([1.55, -0.75, 0])
        C = np.array([0.0, 1.85, 0])
        D = np.array([0.0, 0.15, 0])
        edges = VGroup(
            Line(A, B, color=WHITE, stroke_width=3.5), Line(B, C, color=WHITE, stroke_width=3.5), Line(C, A, color=WHITE, stroke_width=3.5),
            Line(A, D, color=WHITE, stroke_width=3.5), Line(B, D, color=WHITE, stroke_width=3.5), Line(C, D, color=WHITE, stroke_width=3.5),
        )
        nodes = VGroup(
            Dot(A, radius=0.22, color=CYAN), Dot(B, radius=0.22, color=GOLD),
            Dot(C, radius=0.22, color=PINK), Dot(D, radius=0.22, color=MINT),
        )
        n1 = Text("K₄ cần đủ 4 màu; không tồn tại K₅ phẳng (nhờ χ = 2) ⇒ Tối đa 4 màu!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(edges), FadeIn(nodes), FadeIn(n1), run_time=2.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 4.0, lambda t: 5.0, lambda t: 7.0],
            ["Mặt phẳng: 4 màu", "Bản đồ có K₄", "Mặt xuyến T²: 7 màu"],
            [MINT, CYAN, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
