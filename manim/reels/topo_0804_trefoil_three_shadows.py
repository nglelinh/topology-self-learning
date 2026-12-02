import json, math, os
import numpy as np
from topo_studio import *


def trefoil_pts(n=140):
    ts = np.linspace(0, 2 * math.pi, n, endpoint=False)
    x = np.sin(ts) + 2.0 * np.sin(2.0 * ts)
    y = np.cos(ts) - 2.0 * np.cos(2.0 * ts)
    z = -2.0 * np.sin(3.0 * ts)
    return np.stack([x, y, z], axis=1)


class TrefoilThreeShadows(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        stars = make_starfield(90, seed=1498)
        self.add(stars)

        # Gradient Serif Header (exact @themathsframe aesthetic!)
        t_main = gradient_serif("Một Nút Ba Lá", size=60, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ba Hình Chiếu Không Gian", size=38, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("nhìn từ trên: hình chiếu xy", color=TEAL, size=29, y=4.08)

        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        pts = trefoil_pts(132)
        elev_tr = ValueTracker(0.0)       # 0 = top (xy), pi/2 = front (xz)
        azim_tr = ValueTracker(0.0)       # 0 = front (xz), pi/2 = side (yz)
        phase_tr = ValueTracker(0.05)     # waveform tracer sweep [0..1]

        fx = lambda t: math.sin(t) + 2.0 * math.sin(2.0 * t)
        fy = lambda t: math.cos(t) - 2.0 * math.cos(2.0 * t)
        fz = lambda t: -2.0 * math.sin(3.0 * t)

        def dyn_knot():
            R = rot_matrix(elev_tr.get_value(), azim_tr.get_value())
            tube = depth_sorted_glow_tube(pts, R, center_y=0.35, scale=0.66, closed=True)
            # Also show glowing tracer bead synced with waveform phase!
            idx = int(round(phase_tr.get_value() * (len(pts) - 1))) % len(pts)
            p_rot = pts[idx] @ R.T
            bead_pos = np.array([p_rot[0] * 0.66, 0.35 + p_rot[1] * 0.66, 0.0])
            bead = VGroup(
                Dot(bead_pos, radius=0.22, color=CYAN).set_opacity(0.35),
                Dot(bead_pos, radius=0.10, color=GOLD),
            )
            return VGroup(tube, bead)

        def dyn_waves():
            return make_waveform_trio(
                [fx, fy, fz],
                ["x = sin t + 2sin 2t", "y = cos t − 2cos 2t", "z = −2sin 3t"],
                [SKY, MINT, LAVENDER],
                t_end=2 * math.pi,
                phase=phase_tr.get_value(),
                y_base=-4.65,
            )

        live_knot = always_redraw(dyn_knot)
        live_waves = always_redraw(dyn_waves)

        mark("s1")
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.0)
        self.add(live_knot, live_waves)
        # Sweep waveform tracer across full 2*pi on Top View (xy shadow)
        self.play(phase_tr.animate.set_value(1.0), run_time=4.2, rate_func=smooth)
        self.wait(0.8)

        # Rotate smoothly to Front View: xz shadow (elev = pi/2, azim = 0)
        mark("s2")
        v_cap2 = view_caption("nhìn từ trước: hình chiếu xz", color=GOLD, size=29, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v_cap2),
            elev_tr.animate.set_value(math.pi / 2),
            run_time=2.6,
            rate_func=smooth,
        )
        v_cap = v_cap2
        phase_tr.set_value(0.05)
        self.play(phase_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(0.8)

        # Rotate smoothly to Side View: yz shadow (elev = pi/2, azim = pi/2)
        mark("s3")
        v_cap3 = view_caption("nhìn từ bên: hình chiếu yz", color=CORAL, size=29, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v_cap3),
            azim_tr.animate.set_value(math.pi / 2),
            run_time=2.6,
            rate_func=smooth,
        )
        v_cap = v_cap3
        phase_tr.set_value(0.05)
        self.play(phase_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.wait(0.8)

        # Free 3D cinematic orbit showing it is ONE single 3D knot!
        mark("s4")
        v_cap4 = view_caption("cùng một nút 3D — bất biến tô-pô!", color=PINK, size=29, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v_cap4),
            elev_tr.animate.set_value(0.95),
            azim_tr.animate.set_value(math.pi * 2.5),
            run_time=5.2,
            rate_func=smooth,
        )
        self.wait(1.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
