import math
import numpy as np
from topo_studio import *

class FiberBundlesMobius(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=801))
        t_main = gradient_serif("Bó Thớ & Hàm Chuyển Tiếp", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hình Trụ (g₁₂ = +1) vs Dải Möbius (g₁₂ = -1)", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cùng đáy S¹ và sợi [-1, 1], nhưng hàm chuyển tiếp đổi dấu xoắn 180°!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Twisted 3D Mobius boundary curve via depth_sorted_glow_tube
        ts = np.linspace(0, 4 * math.pi, 180, endpoint=False)
        pts3d = np.array([[
            (1.6 + 0.55 * math.cos(t / 2)) * math.cos(t),
            (1.6 + 0.55 * math.cos(t / 2)) * math.sin(t),
            0.55 * math.sin(t / 2)
        ] for t in ts])
        az = ValueTracker(0.4)
        def dyn_mob():
            R = rot_matrix(0.65, az.get_value())
            return depth_sorted_glow_tube(pts3d, R, center_y=0.35, scale=0.92, closed=True, core_color="#fef3c7", glow_color=GOLD, core_w=10.5)

        mob = always_redraw(dyn_mob)
        self.play(FadeIn(mob), run_time=1.2)
        n1 = Text("Bó không tầm thường: mọi lát cắt liên tục đều phải cắt 0 ít nhất 1 lần!", font=SERIF, font_size=20, color=PINK).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.6), run_time=5.2, rate_func=linear)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.cos(t / 2), lambda t: math.sin(t / 2), lambda t: -1.0 if t > 3.14 else 1.0],
            ["Xoắn nửa góc θ/2", "Chiều cao sợi", "Hàm chuyển g₁₂ = ±1"],
            [GOLD, CYAN, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
