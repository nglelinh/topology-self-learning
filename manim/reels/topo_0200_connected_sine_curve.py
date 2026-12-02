import json, math, os
import numpy as np
from topo_studio import *


class ConnectedSineCurve(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=200))
        t_main = gradient_serif("Không Gian Liên Thông", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Liên Thông ≠ Liên Thông Đường!", size=36, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("liên thông: không thể tách thành 2 tập mở rời nhau", color=TEAL, size=24, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))

        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Act 1: Disconnected vs Connected (two glowing islands merging into one bridge)
        mark("s1")
        sep_tr = ValueTracker(1.25)

        def dyn_islands():
            d = sep_tr.get_value()
            c1 = Circle(radius=0.95, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3.5).move_to([-d, 0.35, 0])
            c2 = Circle(radius=0.95, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3.5).move_to([d, 0.35, 0])
            if d > 0.96:
                wall = DashedLine([0, -1.6, 0], [0, 2.3, 0], color=CORAL, stroke_width=3)
                txt = Text("KHÔNG LIÊN THÔNG: Tách đôi được bởi 2 tập mở rời nhau!", font=SERIF, font_size=22, color=CORAL).move_to([0, -3.55, 0])
                return VGroup(c1, c2, wall, txt)
            else:
                txt = Text("LIÊN THÔNG: Mọi lát cắt đều phải chạm vào phần chung!", font=SERIF, font_size=22, color=MINT).move_to([0, -3.55, 0])
                return VGroup(c1, c2, txt)

        live_isl = always_redraw(dyn_islands)
        self.play(FadeIn(live_isl), run_time=1.2)
        self.wait(2.0)
        self.play(sep_tr.animate.set_value(0.55), run_time=4.5, rate_func=smooth)
        self.wait(2.0)

        # Act 2: Topologist's Sine Curve! y = sin(1/x) for x in (0, 1] U {0}x[-1, 1]
        mark("s2")
        self.play(FadeOut(live_isl), run_time=0.6)
        v2 = view_caption("Phản ví dụ kinh điển: Đường cong Sin Tô-pô y = sin(1/x)", color=GOLD, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        # Draw vertical limit segment {0} x [-1, 1] in glowing GOLD
        x_zero = -1.9
        y_mid = 0.35
        amp = 1.65
        seg = Line([x_zero, y_mid - amp, 0], [x_zero, y_mid + amp, 0], color=GOLD, stroke_width=6)
        seg_glow = Line([x_zero, y_mid - amp, 0], [x_zero, y_mid + amp, 0], color=GOLD, stroke_width=16, stroke_opacity=0.20)

        # Reveal sin(1/x) from x = 1.0 down toward x -> 0.015 (wildly oscillating!)
        prog_tr = ValueTracker(0.08)
        xs_all = np.geomspace(0.016, 1.0, 420)[::-1]  # from 1.0 down to 0.016

        def dyn_sine():
            p = prog_tr.get_value()
            k = max(3, int(round(p * len(xs_all))))
            sub_x = xs_all[:k]
            pts = [np.array([x_zero + 3.85 * x, y_mid + amp * math.sin(1.0 / x), 0.0]) for x in sub_x]
            glow = VMobject(color=CYAN, stroke_width=10, stroke_opacity=0.20).set_points_as_corners(pts)
            core = VMobject(color=WHITE, stroke_width=3.2).set_points_as_corners(pts)
            tip = Dot(pts[-1], radius=0.11, color=PINK)
            return VGroup(glow, core, tip)

        def dyn_s_txt():
            p = prog_tr.get_value()
            if p < 0.55:
                s = "Khi x → 0: tần số dao động 1/x tăng VÔ HẠN lần!"
            else:
                s = "Đoạn vàng nằm trong BAO ĐÓNG → Liên thông, nhưng KHÔNG có đường đi tới (0,0)!"
            return view_caption(s, color=CYAN, size=21, y=-3.55, w=8.0)

        def dyn_s_waves():
            return make_waveform_trio(
                [lambda t: 1.0 - t / (2 * math.pi), lambda t: math.sin(1.0 / max(0.06, 1.0 - 0.92 * t / (2 * math.pi))), lambda t: 1.0 / max(0.15, 1.0 - 0.85 * t / (2 * math.pi))],
                ["x(t) → 0", "y = sin(1/x)", "tốc độ |y'(t)| → ∞"],
                [SKY, MINT, CORAL],
                t_end=2 * math.pi,
                phase=prog_tr.get_value(),
                y_base=-5.25,
            )

        live_s = always_redraw(dyn_sine)
        live_st = always_redraw(dyn_s_txt)
        live_sw = always_redraw(dyn_s_waves)

        self.play(FadeIn(seg_glow), Create(seg), FadeIn(live_s), FadeIn(live_st), FadeIn(live_sw), run_time=1.4)
        self.play(prog_tr.animate.set_value(0.50), run_time=5.0, rate_func=smooth)
        self.wait(1.2)
        self.play(prog_tr.animate.set_value(1.00), run_time=6.5, rate_func=smooth)
        self.wait(2.5)

        mark("s3")
        v3 = view_caption("Liên thông đường ⇒ Liên thông (chiều ngược lại SAI!)", color=PINK, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), run_time=0.8)
        self.wait(3.2)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
