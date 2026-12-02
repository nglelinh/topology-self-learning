import math
import numpy as np
from topo_studio import *

class OnePointCompactification(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=202))
        t_main = gradient_serif("Compact Hóa Một Điểm", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đường Thẳng ℝ ∪ {∞} ≅ Đường Tròn S¹", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Phép chiếu nổi từ cực Bắc N = ∞ xuống đường thẳng ℝ", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        R_line = Line([-2.3, -1.05, 0], [2.3, -1.05, 0], color=CYAN, stroke_width=4.5)
        circ = Circle(radius=1.05, color=PINK, stroke_width=4.5).move_to([0, 0.65, 0])
        north = Dot([0, 1.70, 0], radius=0.11, color=GOLD)
        lbl_N = Text("∞ (Cực Bắc)", font=SERIF, font_size=22, color=GOLD).next_to(north, UP, buff=0.12)
        lbl_R = Text("ℝ (không compact)", font=SERIF, font_size=21, color=CYAN).next_to(R_line, DOWN, buff=0.15)
        self.play(Create(R_line), Create(circ), FadeIn(north), FadeIn(lbl_N), FadeIn(lbl_R), run_time=1.5)

        x_tr = ValueTracker(-2.1)
        N_pt = np.array([0.0, 1.70, 0.0])
        C_cen = np.array([0.0, 0.65, 0.0])
        R_c = 1.05

        def proj_pt(x_val):
            # Line y = -1.05, N = (0, 1.70), circle center (0, 0.65), radius 1.05
            P = np.array([x_val, -1.05, 0.0])
            d = P - N_pt
            # Solve |N + t d - C|^2 = R^2; N - C = (0, 1.05)
            oc = N_pt - C_cen
            a = float(np.dot(d, d))
            b = 2.0 * float(np.dot(oc, d))
            t = -b / a
            return N_pt + t * d

        def dyn_ray():
            xv = x_tr.get_value()
            P = np.array([xv, -1.05, 0.0])
            Q = proj_pt(xv)
            return VGroup(
                Line(N_pt, P, color=GOLD, stroke_width=2.2, stroke_opacity=0.75),
                Dot(P, radius=0.10, color=CYAN),
                Dot(Q, radius=0.11, color=MINT),
            )

        ray = always_redraw(dyn_ray)
        self.add(ray)
        v1 = view_caption("Khi x chạy từ -∞ → 0 → +∞, ảnh trên S¹ khép kín tại ∞!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        self.play(x_tr.animate.set_value(2.1), run_time=6.5, rate_func=smooth)
        self.wait(1.5)

        note = Text("Mọi lân cận của ∞ trên S¹ tương ứng phần ngoài [-M, M]ᶜ của ℝ", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.55, 0])
        if note.width > 8.0: note.scale_to_fit_width(8.0)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.tan((t - math.pi) * 0.42), lambda t: math.cos(t), lambda t: math.sin(t)],
            ["Tọa độ x ∈ ℝ", "cos θ trên S¹", "sin θ trên S¹"],
            [CYAN, PINK, GOLD],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
