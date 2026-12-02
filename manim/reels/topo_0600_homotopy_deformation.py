import math
import numpy as np
from topo_studio import *

class HomotopyDeformation(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=600))
        t_main = gradient_serif("Đồng Luân H(x, t)", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Biến Hình Liên Tục Từ Đường f Sang Đường g", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Đoạn phim H(x, t) = (1 - t)f(x) + t·g(x) với t ∈ [0, 1]", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        pL, pR = np.array([-1.9, 0.35, 0]), np.array([1.9, 0.35, 0])
        dL, dR = Dot(pL, radius=0.11, color=WHITE), Dot(pR, radius=0.11, color=WHITE)
        xs = np.linspace(0, 1, 80)
        def f_pt(u): return np.array([-1.9 + 3.8 * u, 0.35 + 1.55 * math.sin(math.pi * u), 0.0])
        def g_pt(u): return np.array([-1.9 + 3.8 * u, 0.35 - 1.45 * math.sin(2 * math.pi * u), 0.0])

        f_curve = VMobject(color=CYAN, stroke_width=3, stroke_opacity=0.45).set_points_smoothly([f_pt(u) for u in xs])
        g_curve = VMobject(color=PINK, stroke_width=3, stroke_opacity=0.45).set_points_smoothly([g_pt(u) for u in xs])
        self.play(Create(f_curve), Create(g_curve), FadeIn(dL), FadeIn(dR), run_time=1.2)

        t_tr = ValueTracker(0.0)
        def dyn_h():
            tv = t_tr.get_value()
            pts = [(1 - tv) * f_pt(u) + tv * g_pt(u) for u in xs]
            return VMobject(color=GOLD, stroke_width=5.5).set_points_smoothly(pts)

        def dyn_t():
            tv = t_tr.get_value()
            return Text(f"t = {tv:.2f} : hai đầu mút cố định, đường cong trượt mượt mà!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])

        h_mob = always_redraw(dyn_h)
        t_lbl = always_redraw(dyn_t)
        self.add(h_mob, t_lbl)
        self.play(t_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(1.6)

        waves = make_waveform_trio(
            [lambda t: math.sin(t / 2.0), lambda t: -math.sin(t), lambda t: 0.5 * (1 - math.cos(t / 2.0))],
            ["Ánh xạ đầu f(x)", "Ánh xạ đích g(x)", "Tham số t: 0 → 1"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
