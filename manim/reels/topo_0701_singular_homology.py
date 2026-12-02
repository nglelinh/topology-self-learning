import math
import numpy as np
from topo_studio import *

class SingularHomology(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=701))
        t_main = gradient_serif("Đồng Điều Kỳ Dị", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dò Không Gian X Bằng Đơn Hình Chuẩn Δⁿ", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Thay vì cắt lưới cứng, ta ánh xạ liên tục σ : Δ² → X!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Standard triangle on left, curved image on right sphere
        tri = Polygon([-1.95, -0.5, 0], [-0.75, -0.5, 0], [-1.35, 0.85, 0], color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=4)
        l_d = Text("Δ²", font=SERIF, font_size=26, color=CYAN).next_to(tri, DOWN, buff=0.15)
        sph = Circle(radius=1.25, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.14, stroke_width=3).move_to([1.05, 0.35, 0])
        arr = CurvedArrow([-0.65, 0.45, 0], [0.15, 0.75, 0], angle=-0.35, color=GOLD, stroke_width=3.5)

        # Curved singular 2-simplex on sphere
        pA, pB, pC = np.array([0.35, -0.15, 0]), np.array([1.75, -0.10, 0]), np.array([1.05, 1.25, 0])
        s_tri = Polygon(pA, pB, pC, color=PINK, fill_color=PINK, fill_opacity=0.32, stroke_width=4)
        l_s = Text("σ(Δ²)", font=SERIF, font_size=24, color=PINK).move_to([1.05, 0.25, 0])
        n1 = Text("Áp dụng cho MỌI không gian tô-pô & bất biến qua đồng luân!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)

        self.play(Create(tri), FadeIn(l_d), Create(sph), run_time=1.2)
        self.play(Create(arr), FadeIn(s_tri), FadeIn(l_s), FadeIn(n1), run_time=2.0)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(t), lambda t: math.sin(2*t)*0.7],
            ["Đơn hình Δⁿ", "Ánh xạ σ: Δⁿ→X", "Bất biến đồng luân"],
            [CYAN, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
