import math
import numpy as np
from topo_studio import *

class HopfFibration(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=800))
        t_main = gradient_serif("Phân Thớ Hopf S³ → S²", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mỗi Điểm Trên S² Là Một Vòng Tròn S¹ Móc Xích Nhau!", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Các sợi S¹ trong ℝ³ tạo thành chuỗi vòng liên kết (Hopf Link)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Two linked circles via depth_sorted_glow_tube!
        ts = np.linspace(0, 2 * math.pi, 100, endpoint=False)
        ring1 = np.array([[1.45 * math.cos(t), 1.45 * math.sin(t), 0.0] for t in ts])
        ring2 = np.array([[1.45 + 1.15 * math.cos(t), 0.0, 1.15 * math.sin(t)] for t in ts])

        az = ValueTracker(0.5)
        def dyn_hopf():
            R = rot_matrix(0.55, az.get_value())
            g1 = depth_sorted_glow_tube(ring1, R, center_y=0.35, scale=0.82, closed=True, core_color="#e0f2fe", glow_color=CYAN, core_w=11.0)
            g2 = depth_sorted_glow_tube(ring2, R, center_y=0.35, scale=0.82, closed=True, core_color="#fdf2f8", glow_color=PINK, core_w=11.0)
            return VGroup(g1, g2)

        hopf = always_redraw(dyn_hopf)
        self.play(FadeIn(hopf), run_time=1.2)
        n1 = Text("Sợi móc xích bậc 1 ⇒ Đồng luân bậc cao π₃(S²) ≅ ℤ ≠ 0!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.8), run_time=5.5, rate_func=linear)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: math.sin(t), lambda t: 1.0],
            ["Sợi 1 (S¹)", "Sợi 2 (S¹)", "Chỉ số móc = 1"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
