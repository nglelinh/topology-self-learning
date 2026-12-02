import json, math, os
import numpy as np
from topo_studio import *


def mobius_pt(u, v):
    R_maj = 2.15
    c = R_maj + v * math.cos(u / 2.0)
    return np.array([c * math.cos(u), c * math.sin(u), v * math.sin(u / 2.0)])


class MobiusOneSide(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=903))

        t_main = gradient_serif("Dải Möbius", size=62, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mặt Chỉ Có Đúng Một Mặt", size=38, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("xoắn nửa vòng (180°) trước khi dán kín", color=TEAL, size=27, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))

        # Precompute centerline + single continuous boundary curve (u in [0, 4*pi]!)
        us_bound = np.linspace(0, 4 * math.pi, 180, endpoint=False)
        bound_pts = np.array([mobius_pt(u, 0.58) for u in us_bound])

        # Rulings (crossbars across the ribbon) for rich translucent 3D surface look
        us_rul = np.linspace(0, 2 * math.pi, 44, endpoint=False)

        elev_tr = ValueTracker(0.95)
        azim_tr = ValueTracker(0.35)
        ant_u = ValueTracker(0.0)

        def dyn_mobius():
            R = rot_matrix(elev_tr.get_value(), azim_tr.get_value())
            g = VGroup()
            # Draw ribbon cross-ruling lines depth-sorted
            ruls = []
            for u in us_rul:
                p0 = mobius_pt(u, -0.58) @ R.T
                p1 = mobius_pt(u, 0.58) @ R.T
                zm = 0.5 * (p0[2] + p1[2])
                ruls.append((zm, p0, p1))
            ruls.sort(key=lambda s: s[0])
            for zm, p0, p1 in ruls:
                a = np.array([p0[0] * 0.72, 0.35 + p0[1] * 0.72, 0.0])
                b = np.array([p1[0] * 0.72, 0.35 + p1[1] * 0.72, 0.0])
                g.add(Line(a, b, color=TEAL, stroke_width=2.2, stroke_opacity=0.45))

            # Glowing continuous boundary curve (proves Möbius strip has ONLY ONE boundary!)
            tube = depth_sorted_glow_tube(bound_pts, R, center_y=0.35, scale=0.72, closed=True,
                                          core_color="#f1f5f9", glow_color=CYAN, core_w=9.0)
            g.add(tube)

            # Luminous gold walker ("con kiến") moving along u from 0 -> 4*pi!
            u_now = ant_u.get_value()
            ap = mobius_pt(u_now, 0.58) @ R.T
            pos = np.array([ap[0] * 0.72, 0.35 + ap[1] * 0.72, 0.0])
            g.add(Dot(pos, radius=0.26, color=GOLD).set_opacity(0.35))
            g.add(Dot(pos, radius=0.12, color=GOLD))
            return g

        fx = lambda u: mobius_pt(u, 0.58)[0]
        fy = lambda u: mobius_pt(u, 0.58)[1]
        fz = lambda u: mobius_pt(u, 0.58)[2]

        def dyn_waves():
            ph = max(0.03, min(1.0, ant_u.get_value() / (4 * math.pi)))
            return make_waveform_trio(
                [fx, fy, fz],
                ["x(u) chu kỳ 4π", "y(u) chu kỳ 4π", "z = v·sin(u/2)"],
                [SKY, MINT, LAVENDER],
                t_end=4 * math.pi,
                phase=ph,
                y_base=-4.65,
            )

        live_m = always_redraw(dyn_mobius)
        live_w = always_redraw(dyn_waves)

        mark("s1")
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.0)
        self.add(live_m, live_w)

        # First lap: u = 0 -> 2*pi (arrives at OPPOSITE edge!)
        self.play(ant_u.animate.set_value(2 * math.pi), azim_tr.animate.set_value(1.55), run_time=5.0, rate_func=smooth)

        mark("s2")
        v_cap2 = view_caption("đi hết 1 vòng (2π) → sang mặt ĐỐI DIỆN!", color=GOLD, size=27, y=4.08)
        self.play(ReplacementTransform(v_cap, v_cap2), run_time=0.6)
        v_cap = v_cap2
        self.wait(0.8)

        # Second lap: u = 2*pi -> 4*pi (returns to exact start!)
        mark("s3")
        self.play(ant_u.animate.set_value(4 * math.pi), azim_tr.animate.set_value(3.6), elev_tr.animate.set_value(1.15), run_time=5.2, rate_func=smooth)

        v_cap3 = view_caption("cần 2 vòng (4π) mới về đích: 1 mặt, 1 biên!", color=PINK, size=27, y=4.08)
        self.play(ReplacementTransform(v_cap, v_cap3), run_time=0.6)
        self.wait(1.8)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
