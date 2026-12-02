import math
import numpy as np
from topo_studio import *

class MetricOpenBalls(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=400))
        t_main = gradient_serif("Quả Cầu Mở & Tô-pô Metric", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vì Sao Mọi Quả Cầu Mở Đều Là Tập Mở?", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Lấy bất kỳ điểm y nào bên trong quả cầu lớn B(x, R)", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        cx = np.array([0.0, 0.35, 0.0])
        R = 1.95
        big_ball = Circle(radius=R, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=4).move_to(cx)
        dx = Dot(cx, radius=0.10, color=CYAN)
        lx = Text("x", font=SERIF, font_size=24, color=CYAN).next_to(dx, LEFT, buff=0.10)
        self.play(Create(big_ball), FadeIn(dx), FadeIn(lx), run_time=1.2)

        py = np.array([1.05, 0.95, 0.0])
        dist_xy = float(np.linalg.norm(py - cx))
        r_small = R - dist_xy
        dy = Dot(py, radius=0.10, color=GOLD)
        ly = Text("y", font=SERIF, font_size=24, color=GOLD).next_to(dy, UP, buff=0.10)
        seg = Line(cx, py, color=WHITE, stroke_width=2.5)
        small_ball = Circle(radius=r_small, color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=3.5).move_to(py)

        v1 = view_caption("Chọn bán kính r = R - d(x, y) > 0 quanh y:", color=GOLD, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), FadeIn(dy), FadeIn(ly), Create(seg), run_time=1.2)
        self.play(Create(small_ball), run_time=1.4)

        n1 = Text("Nhờ BĐT tam giác: d(x, z) ≤ d(x, y) + d(y, z) < R ⇒ B(y, r) ⊂ B(x, R)!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: 0.45 * math.sin(2 * t), lambda t: abs(math.sin(t))],
            ["Quả cầu B(x, R)", "Quả cầu con B(y, r)", "BĐT Tam giác"],
            [CYAN, GOLD, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
