import math
import numpy as np
from topo_studio import *

class UniformContinuity(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=402))
        t_main = gradient_serif("Liên Tục Đều", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Một Hộp (δ, ε) Dùng Chung Cho Mọi Điểm?", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Hàm f(x) = x² trên [0, ∞): độ dốc tăng liên tục!", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def f_p(x):
            # x in [0, 1.8] -> stage x in [-1.8, 1.8], y = 0.35 - 1.5 + 0.95 * x^2
            return np.array([-1.8 + 2.0 * x, -1.15 + 0.98 * (x ** 2), 0.0])

        xs = np.linspace(0, 1.8, 80)
        curve = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([f_p(x) for x in xs])
        self.play(Create(curve), run_time=1.2)

        x_tr = ValueTracker(0.35)
        def dyn_box():
            xv = x_tr.get_value()
            pt = f_p(xv)
            eps_h = 0.55
            slope = max(0.3, 1.96 * xv)
            delta_w = min(1.0, eps_h / slope)
            box = Rectangle(width=2 * delta_w, height=2 * eps_h, color=GOLD, fill_color=GOLD, fill_opacity=0.18, stroke_width=3).move_to(pt)
            dot = Dot(pt, radius=0.09, color=PINK)
            return VGroup(box, dot)

        def dyn_lbl():
            xv = x_tr.get_value()
            slope = max(0.3, 1.96 * xv)
            delta_w = min(1.0, 0.55 / slope)
            t = Text(f"Tại x = {xv:.2f} : phải thu hẹp δ ≈ {delta_w:.2f} mới giữ được ε!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.30, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        box_g = always_redraw(dyn_box)
        lbl_g = always_redraw(dyn_lbl)
        self.add(box_g, lbl_g)

        v1 = view_caption("Càng lên cao, δ bị bóp nghẹt → 0 ⇒ KHÔNG liên tục đều!", color=CORAL, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        self.play(x_tr.animate.set_value(1.55), run_time=5.0, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: (t / 6.0) ** 2, lambda t: 1.0 / (0.5 + t), lambda t: 0.45],
            ["Độ dốc f'(x)", "Bề rộng δ(x) → 0", "Trên Compact: δ cố định"],
            [CYAN, CORAL, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
