import math
import numpy as np
from topo_studio import *

class SpernerDistributed(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=705))
        t_main = gradient_serif("Bổ Đề Sperner", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Bất Khả Đồng Thuận Bất Đồng Bộ Trong Hệ Phân Tán", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tô màu Sperner: 3 đỉnh 3 màu, cạnh chỉ dùng 2 màu đầu mút", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        A = np.array([-1.75, -0.95, 0])
        B = np.array([1.75, -0.95, 0])
        C = np.array([0.0, 1.85, 0])
        M_AB = 0.5 * (A + B)
        M_BC = 0.5 * (B + C)
        M_CA = 0.5 * (C + A)
        CTR = (A + B + C) / 3.0

        tris = [(A, M_AB, CTR), (M_AB, B, CTR), (B, M_BC, CTR), (M_BC, C, CTR), (C, M_CA, CTR), (M_CA, A, CTR)]
        t_mobs = VGroup(*[Polygon(*tr, color=TEAL, stroke_width=2.5, fill_opacity=0.08) for tr in tris])
        # Highlight rainbow triangle (A=CYAN, M_AB=GOLD, CTR=PINK)
        rainbow = Polygon(A, M_AB, CTR, color=MINT, fill_color=MINT, fill_opacity=0.35, stroke_width=4.5)

        pts_cols = [(A, CYAN), (B, GOLD), (C, PINK), (M_AB, GOLD), (M_BC, PINK), (M_CA, CYAN), (CTR, PINK)]
        dots = VGroup(*[Dot(p, radius=0.14, color=col) for p, col in pts_cols])

        self.play(Create(t_mobs), FadeIn(dots), run_time=1.8)
        n1 = Text("Luôn có số LẺ tam giác đủ 3 màu ⇒ Không thể đồng thuận liên tục!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(rainbow), FadeIn(n1), run_time=1.5)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 3.0, lambda t: math.sin(t)],
            ["Quy tắc Sperner", "Tam giác 3 màu", "Định lý FLP"],
            [CYAN, MINT, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
