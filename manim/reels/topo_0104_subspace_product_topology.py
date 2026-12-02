import math
import numpy as np
from topo_studio import *

def torus_grid_curves(R_maj=1.7, r_min=0.68):
    curves = []
    for phi in np.linspace(0, 2 * math.pi, 10, endpoint=False):
        ts = np.linspace(0, 2 * math.pi, 65)
        pts = np.array([[(R_maj + r_min * math.cos(t)) * math.cos(phi),
                         (R_maj + r_min * math.cos(t)) * math.sin(phi),
                         r_min * math.sin(t)] for t in ts])
        curves.append((pts, CYAN))
    for th in np.linspace(0, 2 * math.pi, 8, endpoint=False):
        ts = np.linspace(0, 2 * math.pi, 85)
        pts = np.array([[(R_maj + r_min * math.cos(th)) * math.cos(t),
                         (R_maj + r_min * math.cos(th)) * math.sin(t),
                         r_min * math.sin(th)] for t in ts])
        curves.append((pts, PINK))
    return curves

class SubspaceProductTopology(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=114))
        t_main = gradient_serif("Tô-pô Con & Tô-pô Tích", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tích Hai Vòng Tròn S¹ × S¹ = Mặt Xuyến T²", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Chiếu một vòng tròn S¹ theo phương thẳng đứng & ngang", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Show 3D rotating glowing torus via depth_sorted_glow_tube on a (3,5)-torus knot spine!
        az = ValueTracker(0.4)
        def torus_knot_pts(n=220):
            ts = np.linspace(0, 2 * math.pi, n, endpoint=False)
            R, r = 1.65, 0.68
            return np.array([[(R + r * math.cos(5 * t)) * math.cos(3 * t),
                              (R + r * math.cos(5 * t)) * math.sin(3 * t),
                              r * math.sin(5 * t)] for t in ts])

        pts3d = torus_knot_pts()
        def dyn_torus():
            R = rot_matrix(0.75, az.get_value())
            return depth_sorted_glow_tube(pts3d, R, center_y=0.35, scale=0.88, closed=True, core_color="#e0f2fe", glow_color=CYAN, core_w=9.5)

        tor = always_redraw(dyn_torus)
        self.play(FadeIn(tor), run_time=1.2)

        note1 = Text("Mỗi điểm trên T² là cặp tọa độ (θ₁, θ₂) ∈ S¹ × S¹", font=SERIF, font_size=22, color=GOLD).move_to([0, -3.55, 0])
        self.play(FadeIn(note1), az.animate.set_value(2.4), run_time=4.5, rate_func=linear)

        v2 = view_caption("2. Ánh xạ chiếu π₁, π₂ liên tục & mở trên S¹ × S¹", color=MINT, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        self.play(az.animate.set_value(4.5), run_time=4.5, rate_func=linear)

        waves = make_waveform_trio(
            [lambda t: (1.65 + 0.68 * math.cos(5 * t)) * math.cos(3 * t),
             lambda t: (1.65 + 0.68 * math.cos(5 * t)) * math.sin(3 * t),
             lambda t: 0.68 * math.sin(5 * t)],
            ["x(t) trên S¹×S¹", "y(t) trên S¹×S¹", "z(t) chiều cao"],
            [CYAN, PINK, GOLD],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
