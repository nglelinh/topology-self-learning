import math
import numpy as np
from topo_studio import *

class SpinDoubleCover(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=806))
        t_main = gradient_serif("Phủ Kép Spin(2) → SO(2)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vì Sao Phải Xoay Đủ 720° Mới Trở Về Trạng Thái Cũ?", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Xoay 360° đổi dấu thành -1 (xoắn); xoay tiếp 360° (720°) mới về +1!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        th = ValueTracker(0.0)
        c_out = Circle(radius=1.65, color=CYAN, stroke_width=3).move_to([0, 0.35, 0])
        self.play(Create(c_out), run_time=0.8)

        def dyn_spin():
            tv = th.get_value()
            # SO(2) hand rotates at tv, Spin(2) hand rotates at tv/2!
            p_so = np.array([1.55 * math.cos(tv), 0.35 + 1.55 * math.sin(tv), 0])
            p_sp = np.array([1.15 * math.cos(tv / 2), 0.35 + 1.15 * math.sin(tv / 2), 0])
            return VGroup(
                Arrow([0, 0.35, 0], p_so, buff=0, color=CYAN, stroke_width=4),
                Arrow([0, 0.35, 0], p_sp, buff=0, color=GOLD, stroke_width=5),
            )

        def dyn_deg():
            deg = int(round(math.degrees(th.get_value())))
            col = CORAL if 300 <= deg <= 420 else MINT
            return Text(f"Góc SO(2) = {deg}° | Góc Spin(2) = {deg//2}°", font=SERIF, font_size=22, color=col).move_to([0, -3.30, 0])

        sp = always_redraw(dyn_spin)
        dg = always_redraw(dyn_deg)
        self.add(sp, dg)
        self.play(th.animate.set_value(2 * math.pi), run_time=2.8, rate_func=linear)
        self.wait(0.8)
        self.play(th.animate.set_value(4 * math.pi), run_time=2.8, rate_func=linear)
        self.wait(1.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(2*t), lambda t: math.cos(t), lambda t: math.sin(t)],
            ["SO(2): chu kỳ 360°", "Spin(2): chu kỳ 720°", "Hạt Spin-1/2"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
