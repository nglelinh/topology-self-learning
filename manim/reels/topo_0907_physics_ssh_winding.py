import math
import numpy as np
from topo_studio import *

class PhysicsSshWinding(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=907))
        t_main = gradient_serif("Số Quấn Trong Vật Lý", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mô Hình SSH 1D: Chất Cách Điện Tô-pô", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Khi |v| > |w|: vòng tròn KHÔNG ôm gốc O → Số quấn W = 0", color=CYAN, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        origin = Dot([0, 0.35, 0], radius=0.11, color=GOLD)
        l_O = Text("O", font=SERIF, font_size=22, color=GOLD).next_to(origin, DOWN, buff=0.10)
        self.play(FadeIn(origin), FadeIn(l_O), run_time=0.7)

        v_tr = ValueTracker(1.25) # v > w=0.75 initially
        def dyn_ssh():
            vv = v_tr.get_value()
            col = CYAN if vv > 0.75 else PINK
            return Circle(radius=0.85, color=col, stroke_width=5).move_to([vv, 0.35, 0])

        def dyn_w():
            vv = v_tr.get_value()
            if vv > 0.75:
                msg, col = "W = 0 : Chất cách điện tầm thường (không có trạng thái biên)", CYAN
            else:
                msg, col = "W = 1 : Đã ôm gốc O ⇒ Chất cách điện TÔ-PÔ!", PINK
            t = Text(msg, font=SERIF, font_size=21, color=col).move_to([0, -3.30, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        ssh = always_redraw(dyn_ssh)
        st = always_redraw(dyn_w)
        self.add(ssh, st)
        self.wait(1.6)
        v2 = view_caption("2. Chuyển pha khi |w| > |v|: vòng tròn trượt qua ôm trọn gốc O!", color=PINK, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), v_tr.animate.set_value(0.25), run_time=3.5, rate_func=smooth)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 0.25 + 0.85*math.cos(t), lambda t: 0.85*math.sin(t), lambda t: 0.0 if t < 3.2 else 1.0],
            ["dₓ(k) = v + w cos k", "d_y(k) = w sin k", "Số quấn W = 0 → 1"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
