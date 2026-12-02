import math
import numpy as np
from topo_studio import *

class KonigsbergBridges(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=902))
        t_main = gradient_serif("7 Cây Cầu Königsberg", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Bài Toán Khai Sinh Tô-pô & Lý Thuyết Đồ Thị (1736)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Rút gọn 4 vùng đất thành 4 đỉnh, 7 cây cầu thành 7 cạnh!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        N = np.array([0, 1.75, 0])
        S = np.array([0, -1.05, 0])
        C = np.array([-0.55, 0.35, 0])
        E = np.array([1.45, 0.35, 0])

        edges = VGroup(
            CurvedArrow(C, N, angle=0.35, color=CYAN, stroke_width=4, tip_length=0.01),
            CurvedArrow(C, N, angle=-0.35, color=CYAN, stroke_width=4, tip_length=0.01),
            CurvedArrow(C, S, angle=0.35, color=CYAN, stroke_width=4, tip_length=0.01),
            CurvedArrow(C, S, angle=-0.35, color=CYAN, stroke_width=4, tip_length=0.01),
            Line(C, E, color=CYAN, stroke_width=4),
            Line(N, E, color=CYAN, stroke_width=4),
            Line(S, E, color=CYAN, stroke_width=4),
        )
        nodes = VGroup(
            Dot(N, radius=0.16, color=CORAL), Dot(S, radius=0.16, color=CORAL),
            Dot(C, radius=0.16, color=CORAL), Dot(E, radius=0.16, color=CORAL),
        )
        degs = VGroup(
            Text("bậc 3", font=SERIF, font_size=20, color=GOLD).next_to(N, UP, buff=0.12),
            Text("bậc 3", font=SERIF, font_size=20, color=GOLD).next_to(S, DOWN, buff=0.12),
            Text("bậc 5", font=SERIF, font_size=20, color=GOLD).next_to(C, LEFT, buff=0.15),
            Text("bậc 3", font=SERIF, font_size=20, color=GOLD).next_to(E, RIGHT, buff=0.15),
        )
        n1 = Text("Cả 4 đỉnh đều bậc LẺ (> 2 đỉnh lẻ) ⇒ VÔ NGHIỆM!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.30, 0])
        self.play(Create(edges), FadeIn(nodes), FadeIn(degs), FadeIn(n1), run_time=2.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 3.0, lambda t: 5.0, lambda t: 4.0],
            ["Đỉnh Bắc/Nam/Đông: 3", "Đảo giữa: bậc 5", "4 đỉnh lẻ ⇒ Không đi được"],
            [GOLD, CYAN, CORAL],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
