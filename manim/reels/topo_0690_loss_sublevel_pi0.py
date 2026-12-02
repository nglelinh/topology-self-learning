import math
import numpy as np
from topo_studio import *

class LossSublevelPi0(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=690))
        t_main = gradient_serif("Tập Mức Dưới & π₀(S_c)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hợp Nhất Hai Đáy Hàm Mất Mát L(w) = (w² - 1)²", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Nâng dần mực nước c để theo dõi số thành phần liên thông π₀", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(w, y):
            return np.array([1.35 * w, -1.15 + 1.45 * y, 0.0])

        ws = np.linspace(-1.55, 1.55, 100)
        curve = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(w, (w**2 - 1)**2) for w in ws])
        self.play(Create(curve), run_time=1.4)

        c_tr = ValueTracker(0.15)
        def dyn_water():
            cv = c_tr.get_value()
            y_w = -1.15 + 1.45 * cv
            line = Line([-2.2, y_w, 0], [2.2, y_w, 0], color=GOLD, stroke_width=3.5)
            return line

        def dyn_st():
            cv = c_tr.get_value()
            if cv < 1.0:
                msg, col = f"c = {cv:.2f} < 1 : 2 đáy bị ngăn bởi rào cản ⇒ π₀(S_c) = 2", CORAL
            else:
                msg, col = f"c = {cv:.2f} ≥ 1 : Vượt rào cản yên ngựa ⇒ π₀(S_c) = 1!", MINT
            t = Text(msg, font=SERIF, font_size=21, color=col).move_to([0, -3.30, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        water = always_redraw(dyn_water)
        st = always_redraw(dyn_st)
        self.add(water, st)
        self.play(c_tr.animate.set_value(0.75), run_time=2.5)
        self.wait(1.2)
        self.play(c_tr.animate.set_value(1.45), run_time=3.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: ((t/3.14 - 1)**2 - 1)**2, lambda t: 2.0 if t < 3.5 else 1.0, lambda t: t/6.28],
            ["Hàm mất mát L(w)", "Số thành phần π₀", "Mực nước c"],
            [CYAN, MINT, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
