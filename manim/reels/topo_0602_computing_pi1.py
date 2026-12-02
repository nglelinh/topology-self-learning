import math
import numpy as np
from topo_studio import *

class ComputingPi1(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=602))
        t_main = gradient_serif("Tính π₁(S¹) ≅ ℤ", size=56, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Kỹ Thuật Nâng Đường Đi Qua Ánh Xạ Phủ ℝ → S¹", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Vòng lặp quấn 2 vòng trên S¹ được mở xoắn lên đường xoắn ốc 3D", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # 3D Helix using depth_sorted_glow_tube!
        ts = np.linspace(0, 4 * math.pi, 180)
        helix_pts = np.array([[1.25 * math.cos(t), 1.25 * math.sin(t), -1.1 + 2.2 * (t / (4 * math.pi))] for t in ts])
        az = ValueTracker(0.5)
        def dyn_helix():
            R = rot_matrix(0.55, az.get_value())
            return depth_sorted_glow_tube(helix_pts, R, center_y=0.35, scale=0.95, closed=False, core_color="#e0f2fe", glow_color=CYAN, core_w=10.0)

        hlx = always_redraw(dyn_helix)
        self.play(FadeIn(hlx), run_time=1.2)
        n1 = Text("Quấn n = 2 vòng ⇒ Đường nâng dừng tại độ cao z = 2 ∈ ℤ!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.8), run_time=6.0, rate_func=linear)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.cos(2 * t), lambda t: math.sin(2 * t), lambda t: t / math.pi],
            ["cos(2θ)", "sin(2θ)", "Cao độ nâng n ∈ ℤ"],
            [CYAN, PINK, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
