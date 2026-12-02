import math
import numpy as np
from topo_studio import *

class PointwiseVsUniform(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=403))
        t_main = gradient_serif("Hội Tụ Từng Điểm vs Đều", size=48, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vì Sao fₙ(x) = xⁿ Đứt Gãy Tại x = 1?", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Dãy hàm liên tục fₙ(x) = xⁿ trên đoạn [0, 1]", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(x, y):
            return np.array([-1.85 + 3.7 * x, -1.35 + 3.4 * y, 0.0])

        ax = VGroup(
            Line(to_p(0, 0), to_p(1.05, 0), color=WHITE, stroke_width=2, stroke_opacity=0.4),
            Line(to_p(0, 0), to_p(0, 1.05), color=WHITE, stroke_width=2, stroke_opacity=0.4),
        )
        self.play(Create(ax), run_time=0.8)

        n_tr = ValueTracker(1.0)
        xs = np.linspace(0, 1, 90)
        def dyn_fn():
            nv = n_tr.get_value()
            pts = [to_p(x, x ** nv) for x in xs]
            return VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly(pts)

        def dyn_lbl():
            nv = int(round(n_tr.get_value()))
            t = Text(f"n = {nv} : hàm liên tục nhưng bị ép sát đáy, dựng đứng gần x=1!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        fn_curve = always_redraw(dyn_fn)
        lbl = always_redraw(dyn_lbl)
        self.add(fn_curve, lbl)

        v1 = view_caption("Tăng n = 1 → 35: giới hạn f(x) nhảy vọt từ 0 lên 1 tại x=1!", color=PINK, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        self.play(n_tr.animate.set_value(35.0), run_time=5.5, rate_func=smooth)

        lim_0 = Line(to_p(0, 0), to_p(1, 0), color=CORAL, stroke_width=4)
        lim_1 = Dot(to_p(1, 1), radius=0.11, color=CORAL)
        self.play(Create(lim_0), FadeIn(lim_1), run_time=1.0)
        self.wait(1.6)

        waves = make_waveform_trio(
            [lambda t: (t / (2 * math.pi)) ** 4, lambda t: (t / (2 * math.pi)) ** 18, lambda t: 1.0],
            ["f₄(x) = x⁴", "f₁₈(x) = x¹⁸", "sup |fₙ - f| = 1"],
            [CYAN, PINK, CORAL],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
