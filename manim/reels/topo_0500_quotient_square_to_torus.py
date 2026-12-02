import json, math, os
import numpy as np
from topo_studio import *


def square_to_torus_pt(u, v, s1, s2):
    """Smooth 3D homotopy from flat square -> cylinder (s1: 0..1) -> torus (s2: 0..1).
    u, v in [-pi, pi].
    """
    # Stage 1: bend v-direction into a circle of radius r = 0.72
    r = 0.72
    if s1 < 1e-4:
        y1 = v * r
        z1 = 0.0
    else:
        ang_v = v * s1
        rv = r / s1
        y1 = rv * math.sin(ang_v)
        z1 = rv * (1.0 - math.cos(ang_v)) - r * s1
    x1 = u * 0.62

    # Stage 2: bend x1-direction into a big circle of radius R = 1.95
    R = 1.95
    if s2 < 1e-4:
        return np.array([x1, y1, z1])
    else:
        ang_u = u * s2
        Ru = R / s2
        rad = Ru + z1
        x2 = rad * math.sin(ang_u)
        z2 = rad * (1.0 - math.cos(ang_u)) - R * s2
        return np.array([x2, y1, z2])


class QuotientSquareToTorus(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(95, seed=500))
        t_main = gradient_serif("Tô-pô Thương", size=60, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dán Hình Vuông Thành Hình Xuyến T²", size=34, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("bước 1: hình vuông phẳng [0, 1]²", color=TEAL, size=27, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        s1_tr = ValueTracker(0.0)
        s2_tr = ValueTracker(0.0)
        elev_tr = ValueTracker(0.45)
        azim_tr = ValueTracker(0.30)

        us_grid = np.linspace(-math.pi, math.pi, 11)
        vs_grid = np.linspace(-math.pi, math.pi, 9)
        u_dense = np.linspace(-math.pi, math.pi, 48)
        v_dense = np.linspace(-math.pi, math.pi, 36)

        def dyn_surface():
            s1, s2 = s1_tr.get_value(), s2_tr.get_value()
            R = rot_matrix(elev_tr.get_value(), azim_tr.get_value())
            sc = 0.72
            items = []
            # Meridians (constant u)
            for idx_u, u in enumerate(us_grid):
                is_edge = (idx_u == 0 or idx_u == len(us_grid) - 1)
                col = GOLD if is_edge else TEAL
                sw = 5.0 if is_edge else 1.8
                op = 0.95 if is_edge else 0.45
                pts3 = np.array([square_to_torus_pt(u, v, s1, s2) for v in v_dense])
                rot = pts3 @ R.T
                z_m = float(np.mean(rot[:, 2]))
                pts2 = [np.array([p[0] * sc, 0.35 + p[1] * sc, 0.0]) for p in rot]
                items.append((z_m, VMobject(color=col, stroke_width=sw, stroke_opacity=op).set_points_smoothly(pts2)))
            # Parallels (constant v)
            for idx_v, v in enumerate(vs_grid):
                is_edge = (idx_v == 0 or idx_v == len(vs_grid) - 1)
                col = CORAL if is_edge else CYAN
                sw = 5.0 if is_edge else 1.8
                op = 0.95 if is_edge else 0.45
                pts3 = np.array([square_to_torus_pt(u, v, s1, s2) for u in u_dense])
                rot = pts3 @ R.T
                z_m = float(np.mean(rot[:, 2]))
                pts2 = [np.array([p[0] * sc, 0.35 + p[1] * sc, 0.0]) for p in rot]
                items.append((z_m, VMobject(color=col, stroke_width=sw, stroke_opacity=op).set_points_smoothly(pts2)))
            items.sort(key=lambda x: x[0])
            return VGroup(*[m for _, m in items])

        def dyn_waves():
            s1, s2 = s1_tr.get_value(), s2_tr.get_value()
            # Show the 3 coordinates of the seam curve u = t, v = pi/3!
            return make_waveform_trio(
                [lambda t: square_to_torus_pt(t - math.pi, 0.8, s1, s2)[0],
                 lambda t: square_to_torus_pt(t - math.pi, 0.8, s1, s2)[1],
                 lambda t: square_to_torus_pt(t - math.pi, 0.8, s1, s2)[2]],
                ["x(u, v) uốn vòng", "y(u, v) ống trụ", "z(u, v) độ sâu 3D"],
                [SKY, MINT, LAVENDER],
                t_end=2 * math.pi,
                phase=1.0,
                y_base=-4.65,
            )

        live_surf = always_redraw(dyn_surface)
        live_w = always_redraw(dyn_waves)
        self.add(live_surf, live_w)
        self.wait(1.8)

        # Step 1: Glue red edges -> 3D Cylinder!
        mark("s1")
        v1 = view_caption("bước 2: dán hai cạnh ĐỎ → ống trụ S¹ × [0, 1]", color=CORAL, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), s1_tr.animate.set_value(1.0), elev_tr.animate.set_value(0.75), run_time=5.0, rate_func=smooth)
        v_cap = v1
        self.wait(1.5)

        # Step 2: Bend & glue gold ends -> 3D Torus T² = S¹ × S¹!
        mark("s2")
        v2 = view_caption("bước 3: uốn cong dán hai vòng VÀNG → Hình Xuyến T²!", color=GOLD, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), s2_tr.animate.set_value(1.0), elev_tr.animate.set_value(1.0), azim_tr.animate.set_value(0.9), run_time=6.0, rate_func=smooth)
        v_cap = v2
        self.wait(1.2)

        # Step 3: Cinematic 3D orbit around the finished glowing Torus!
        mark("s3")
        v3 = view_caption("T² = [0,1]² / ~  ≅  S¹ × S¹  (tô-pô thương!)", color=PINK, size=26, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), azim_tr.animate.set_value(4.5), elev_tr.animate.set_value(0.65), run_time=7.0, rate_func=smooth)
        self.wait(2.0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
