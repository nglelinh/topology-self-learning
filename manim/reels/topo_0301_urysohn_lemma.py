import math
import numpy as np
from topo_studio import *

class UrysohnLemma(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=301))
        t_main = gradient_serif("Bổ Đề Urysohn", size=56, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tạo Hàm Liên Tục f : X → [0, 1] Từ Tập Đóng", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Không gian chuẩn tắc T₄: hai tập đóng A, B tách rời", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Nested open sets from left (A=0) to right (B=1)
        A_box = RoundedRectangle(width=0.9, height=3.8, corner_radius=0.2, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=3).move_to([-1.85, 0.35, 0])
        B_box = RoundedRectangle(width=0.9, height=3.8, corner_radius=0.2, color=PINK, fill_color=PINK, fill_opacity=0.35, stroke_width=3).move_to([1.85, 0.35, 0])
        lA = Text("A (f=0)", font=SERIF, font_size=21, color=CYAN).move_to(A_box)
        lB = Text("B (f=1)", font=SERIF, font_size=21, color=PINK).move_to(B_box)
        self.play(FadeIn(A_box), FadeIn(B_box), FadeIn(lA), FadeIn(lB), run_time=1.2)

        v1 = view_caption("Xây các vỏ mở lồng nhau theo tỉ lệ nhị phân U_{k/2ⁿ}", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1

        shells = VGroup()
        for frac, col in [(0.25, MINT), (0.50, GOLD), (0.75, LAVENDER)]:
            w = 1.0 + 2.4 * frac
            r = RoundedRectangle(width=w, height=3.6 - 0.3 * (1 - frac), corner_radius=0.25, color=col, stroke_width=2.5, fill_opacity=0.06).move_to([-2.3 + w / 2.0, 0.35, 0])
            shells.add(r)
        self.play(LaggedStart(*[Create(s) for s in shells], lag_ratio=0.4), run_time=2.4)

        # Smooth ramp function from 0 to 1
        v2 = view_caption("Chiều cao hàm f(x) tăng liên tục từ 0 (trên A) lên 1 (trên B)!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        ts = np.linspace(-1.85, 1.85, 80)
        ramp_pts = [np.array([x, -0.8 + 2.3 * (0.5 + 0.5 * math.tanh(1.6 * x)), 0.0]) for x in ts]
        ramp = VMobject(color=GOLD, stroke_width=6).set_points_smoothly(ramp_pts)
        n1 = Text("f(x) = inf { r : x ∈ U_r } liên tục trên toàn không gian X!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(ramp), FadeIn(n1), run_time=2.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 0.5 * (1 - math.cos(t / 2.0)), lambda t: math.sin(t / 2.0), lambda t: math.cos(t)],
            ["Hàm chuyển tiếp f(x)", "Vỏ mở U_r", "Tính chuẩn tắc T₄"],
            [GOLD, MINT, LAVENDER],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
