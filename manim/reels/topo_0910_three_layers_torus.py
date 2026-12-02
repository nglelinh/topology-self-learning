import math
import numpy as np
from topo_studio import *

class ThreeLayersTorus(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=910))
        t_main = gradient_serif("3 Tầng Thuật Ngữ Trên T²", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tập Hợp (00–04) → Đại Số (05–08) → Đa Tạp (08–09)", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khám sức khỏe toàn diện Hình Xuyến T² = S¹ × S¹", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ts = np.linspace(0, 2 * math.pi, 220, endpoint=False)
        R_m, r_m = 1.6, 0.62
        pts3d = np.array([[(R_m + r_m * math.cos(5 * t)) * math.cos(3 * t),
                           (R_m + r_m * math.cos(5 * t)) * math.sin(3 * t),
                           r_m * math.sin(5 * t)] for t in ts])
        az = ValueTracker(0.4)
        tor = always_redraw(lambda: depth_sorted_glow_tube(pts3d, rot_matrix(0.7, az.get_value()), center_y=0.35, scale=0.88, core_color="#f0f9ff", glow_color=LAVENDER, core_w=9.5))
        self.play(FadeIn(tor), run_time=1.0)

        t1 = Text("Tầng 1: Hausdorff, Compact, Liên thông", font=SERIF, font_size=21, color=CYAN).move_to([0, -2.95, 0])
        t2 = Text("Tầng 2: π₁(T²) = ℤ², H₁ = ℤ², χ = 0", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.40, 0])
        self.play(FadeIn(t1), FadeIn(t2), az.animate.set_value(3.8), run_time=5.2, rate_func=linear)
        self.wait(1.2)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 2.0, lambda t: 0.0],
            ["Tầng 1: Compact", "Tầng 2: β₁ = 2", "Tầng 3: χ(T²) = 0"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
