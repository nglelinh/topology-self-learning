import math
import numpy as np
from topo_studio import *

class UrysohnMetrization(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=303))
        t_main = gradient_serif("Mê-tric Hóa Urysohn", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Nhúng Không Gian X Vào Lập Phương Hilbert [0, 1]ω", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Giả thiết: T₃ (Chính quy) + C₂ (Đếm được thứ hai)", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Draw a glowing 3D wireframe cube [0,1]^3 representing projection of Hilbert cube
        az = ValueTracker(0.5)
        verts = np.array([[x, y, z] for x in (-1.2, 1.2) for y in (-1.2, 1.2) for z in (-1.2, 1.2)])
        cube_edges = [(0,1),(0,2),(0,4),(1,3),(1,5),(2,3),(2,6),(3,7),(4,5),(4,6),(5,7),(6,7)]

        def dyn_cube():
            R = rot_matrix(0.55, az.get_value())
            rot = verts @ R.T
            g = VGroup()
            for u, v in cube_edges:
                p0 = np.array([rot[u,0]*0.95, 0.35 + rot[u,1]*0.95, 0])
                p1 = np.array([rot[v,0]*0.95, 0.35 + rot[v,1]*0.95, 0])
                g.add(Line(p0, p1, color=CYAN, stroke_width=3, stroke_opacity=0.75))
            # Embedded curve F(x) inside Hilbert cube
            ts = np.linspace(0, 2 * math.pi, 90)
            cpts = np.array([[0.9 * math.cos(t), 0.9 * math.sin(2 * t), 0.85 * math.sin(t)] for t in ts])
            crot = cpts @ R.T
            mpts = [np.array([crot[i,0]*0.95, 0.35 + crot[i,1]*0.95, 0]) for i in range(len(ts))]
            g.add(VMobject(color=GOLD, stroke_width=5).set_points_smoothly(mpts))
            return g

        cube = always_redraw(dyn_cube)
        self.play(FadeIn(cube), run_time=1.2)
        v1 = view_caption("F(x) = (f₁(x), f₂(x)/2, f₃(x)/3, ...) ∈ [0, 1]ω là phép nhúng!", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        n1 = Text("Khoảng cách trên [0, 1]ω kéo ngược về X thành mê-tric thật!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), az.animate.set_value(3.8), run_time=6.5, rate_func=linear)
        self.wait(1.2)

        waves = make_waveform_trio(
            [lambda t: math.cos(t), lambda t: 0.5 * math.sin(2 * t), lambda t: 0.33 * math.sin(3 * t)],
            ["Tọa độ f₁(x)", "Tọa độ f₂(x)/2", "Tọa độ f₃(x)/3"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
