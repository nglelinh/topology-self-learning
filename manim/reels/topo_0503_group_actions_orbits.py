import math
import numpy as np
from topo_studio import *

class GroupActionsOrbits(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=503))
        t_main = gradient_serif("Tác Động Nhóm & Quỹ Đạo", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Orbit G·x  vs  Nhóm Ổn Định Hóa Stab(x)", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Nhóm quay SO(2) tác động lên mặt phẳng ℝ² quanh gốc O", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        O_pt = np.array([0, 0.35, 0])
        dO = Dot(O_pt, radius=0.13, color=GOLD)
        orb1 = Circle(radius=0.85, color=CYAN, stroke_width=2.5, stroke_opacity=0.65).move_to(O_pt)
        orb2 = Circle(radius=1.65, color=PINK, stroke_width=2.5, stroke_opacity=0.65).move_to(O_pt)
        self.play(FadeIn(dO), Create(orb1), Create(orb2), run_time=1.2)

        th = ValueTracker(0.0)
        p1 = always_redraw(lambda: Dot(O_pt + np.array([0.85*math.cos(th.get_value()), 0.85*math.sin(th.get_value()), 0]), radius=0.11, color=CYAN))
        p2 = always_redraw(lambda: Dot(O_pt + np.array([1.65*math.cos(-1.5*th.get_value()), 1.65*math.sin(-1.5*th.get_value()), 0]), radius=0.11, color=PINK))
        self.add(p1, p2)

        v1 = view_caption("x ≠ 0: Quỹ đạo là đường tròn S¹, Stab(x) = {e} (tự do)", color=CYAN, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        n1 = Text("Tại gốc O: Quỹ đạo = {O}, Stab(O) = toàn bộ SO(2)!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        self.play(th.animate.set_value(2 * math.pi), FadeIn(n1), run_time=4.5, rate_func=linear)
        self.wait(1.6)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: 0.0],
            ["Quỹ đạo x(t)", "Quỹ đạo y(t)", "Stab(O) cố định"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
