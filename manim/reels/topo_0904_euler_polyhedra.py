import math
import numpy as np
from topo_studio import *

class EulerPolyhedra(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=904))
        t_main = gradient_serif("Đặc Trưng Euler V - E + F", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mọi Đa Diện Lồi Đều Có V - E + F = 2", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Khối lập phương 3D: 8 đỉnh, 12 cạnh, 6 mặt", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        az = ValueTracker(0.4)
        verts = np.array([[x, y, z] for x in (-1.2, 1.2) for y in (-1.2, 1.2) for z in (-1.2, 1.2)])
        cube_edges = [(0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),(4,5),(4,6),(5,7),(6,7)]

        def dyn_cube():
            R = rot_matrix(0.55, az.get_value())
            rot = verts @ R.T
            g = VGroup()
            for u, v in cube_edges:
                p0 = np.array([rot[u,0]*0.95, 0.35 + rot[u,1]*0.95, 0])
                p1 = np.array([rot[v,0]*0.95, 0.35 + rot[v,1]*0.95, 0])
                g.add(Line(p0, p1, color=CYAN, stroke_width=4))
            for k in range(8):
                g.add(Dot([rot[k,0]*0.95, 0.35 + rot[k,1]*0.95, 0], radius=0.10, color=GOLD))
            return g

        cube = always_redraw(dyn_cube)
        self.play(FadeIn(cube), run_time=1.0)
        n1 = Text("V - E + F = 8 - 12 + 6 = 2  (Bất biến với MỌI phép chia lưới S²!)", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.8), run_time=5.0, rate_func=linear)
        self.wait(1.2)

        waves = make_waveform_trio(
            [lambda t: 8.0, lambda t: 12.0, lambda t: 2.0],
            ["Đỉnh V = 8", "Cạnh E = 12", "χ = V-E+F = 2"],
            [GOLD, CYAN, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
