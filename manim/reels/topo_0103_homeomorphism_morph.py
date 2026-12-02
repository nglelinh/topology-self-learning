import json, math, os
import numpy as np
from topo_studio import *


def shape_pts(alpha, n=140):
    """Smooth continuous homeomorphism:
    alpha in [0,1]: Circle -> Rounded Square
    alpha in [1,2]: Rounded Square -> 3-lobe Star
    alpha in [2,3]: 3-lobe Star -> 3D Twisted Loop (still homeomorphic to S¹!)
    """
    ts = np.linspace(0, 2 * math.pi, n, endpoint=False)
    # Base shapes
    cx, cy = 2.0 * np.cos(ts), 2.0 * np.sin(ts)
    # Superellipse (square)
    sq_r = 2.0 / ((np.abs(np.cos(ts)) ** 4 + np.abs(np.sin(ts)) ** 4) ** 0.25)
    sx, sy = sq_r * np.cos(ts), sq_r * np.sin(ts)
    # 3-lobe organic star
    st_r = 1.75 + 0.55 * np.cos(3.0 * ts)
    tx, ty = st_r * np.cos(ts), st_r * np.sin(ts)
    # 3D wavy loop (still S^1!)
    wx, wy, wz = 2.0 * np.cos(ts), 2.0 * np.sin(ts), 0.95 * np.sin(2.0 * ts)

    if alpha <= 1.0:
        u = alpha
        x = (1 - u) * cx + u * sx
        y = (1 - u) * cy + u * sy
        z = np.zeros_like(ts)
    elif alpha <= 2.0:
        u = alpha - 1.0
        x = (1 - u) * sx + u * tx
        y = (1 - u) * sy + u * ty
        z = np.zeros_like(ts)
    else:
        u = alpha - 2.0
        x = (1 - u) * tx + u * wx
        y = (1 - u) * ty + u * wy
        z = u * wz
    return np.stack([x, y, z], axis=1)


class HomeomorphismMorph(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=103))

        t_main = gradient_serif("Phép Đồng Phôi", size=60, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Kéo Giãn Liên Tục — Không Cắt Dán", size=34, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("đường tròn S¹: 1 thành phần, 1 lỗ hổng", color=TEAL, size=27, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))

        alpha_tr = ValueTracker(0.0)
        elev_tr = ValueTracker(0.0)
        azim_tr = ValueTracker(0.0)

        def dyn_loop():
            pts = shape_pts(alpha_tr.get_value(), 132)
            R = rot_matrix(elev_tr.get_value(), azim_tr.get_value())
            return depth_sorted_glow_tube(pts, R, center_y=0.35, scale=0.82, closed=True,
                                          core_color="#f1f5f9", glow_color=PINK, core_w=12.0)

        def dyn_waves():
            a = alpha_tr.get_value()
            pts = shape_pts(a, 90)
            def arr_fn(col_i):
                return lambda t: float(pts[int(round(t / (2 * math.pi) * 89)) % 90, col_i])
            return make_waveform_trio(
                [arr_fn(0), arr_fn(1), arr_fn(2)],
                ["x(t) liên tục", "y(t) liên tục", "z(t) nâng 3D"],
                [SKY, MINT, LAVENDER],
                t_end=2 * math.pi,
                phase=1.0,
                y_base=-4.65,
            )

        live_loop = always_redraw(dyn_loop)
        live_w = always_redraw(dyn_waves)

        mark("s1")
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.0)
        self.add(live_loop, live_w)
        self.wait(1.0)

        # Circle -> Square
        mark("s2")
        v2 = view_caption("biến thành hình vuông: vẫn ĐỒNG PHÔI với S¹!", color=GOLD, size=27, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), alpha_tr.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        v_cap = v2
        self.wait(0.8)

        # Square -> 3-lobe Star
        mark("s3")
        v3 = view_caption("kéo thành sao 3 cánh: không cắt, không tự cắt!", color=CORAL, size=27, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), alpha_tr.animate.set_value(2.0), run_time=3.2, rate_func=smooth)
        v_cap = v3
        self.wait(0.8)

        # 3-lobe Star -> 3D Wavy Loop with smooth 3D camera tilt!
        mark("s4")
        v4 = view_caption("uốn cong vào không gian 3D: bất biến tô-pô giữ nguyên!", color=PINK, size=25, y=4.08)
        self.play(
            ReplacementTransform(v_cap, v4),
            alpha_tr.animate.set_value(3.0),
            elev_tr.animate.set_value(1.05),
            azim_tr.animate.set_value(2.2),
            run_time=4.5,
            rate_func=smooth,
        )
        self.wait(1.5)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
