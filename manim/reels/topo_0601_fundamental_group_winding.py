import json, math, os
import numpy as np
from topo_studio import *


class FundamentalGroupWinding(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=601))
        t_main = gradient_serif("Nhóm Cơ Bản π₁", size=58, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Số Vòng Quấn quanh Lỗ Hổng", size=36, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("mặt phẳng đục lỗ ℝ² \\ {0}: lỗ đỏ không thể vượt qua!", color=CORAL, size=24, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "right"))

        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Central puncture singularity at (0, 0.35)
        hole = VGroup(
            Circle(radius=0.30, color=CORAL, fill_color=CORAL, fill_opacity=0.25, stroke_width=2.5).move_to([0, 0.35, 0]),
            Dot([0, 0.35, 0], radius=0.10, color=CORAL),
            Text("0", font=SERIF, font_size=18, color=CORAL).move_to([0.28, 0.62, 0]),
        )
        base_pt = Dot([1.55, 0.35, 0], radius=0.11, color=GOLD)
        base_lbl = Text("x₀", font=SERIF, font_size=22, color=GOLD).next_to(base_pt, RIGHT, buff=0.12)
        self.play(FadeIn(hole), FadeIn(base_pt), FadeIn(base_lbl), run_time=1.0)

        # Act 1: Contractible loop (winding number n = 0) shrinks smoothly to x0!
        mark("s1")
        v1 = view_caption("vòng không ôm lỗ (n = 0): co rút mượt về đúng điểm x₀!", color=MINT, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1

        s_tr = ValueTracker(1.0)

        def dyn_loop0():
            s = s_tr.get_value()
            ts = np.linspace(0, 2 * math.pi, 90)
            cx = 1.55 - 0.55 * s
            pts = [np.array([cx + 0.55 * s * math.cos(t), 0.35 + 0.55 * s * math.sin(t), 0.0]) for t in ts]
            glow = VMobject(color=MINT, stroke_width=11, stroke_opacity=0.22).set_points_smoothly(pts)
            core = VMobject(color=WHITE, stroke_width=3.8).set_points_smoothly(pts)
            return VGroup(glow, core)

        live_0 = always_redraw(dyn_loop0)
        n_txt = Text("số vòng quấn w = 0  (đồng luân với vòng hằng!)", font=SERIF, font_size=23, color=MINT).move_to([0, -3.55, 0])
        self.play(FadeIn(live_0), FadeIn(n_txt), run_time=1.0)
        self.play(s_tr.animate.set_value(0.05), run_time=4.5, rate_func=smooth)
        self.wait(1.2)
        self.play(FadeOut(live_0), FadeOut(n_txt), run_time=0.5)

        # Act 2: Winding loops n = +1, then n = +2, snagged on the puncture!
        mark("s2")
        v2 = view_caption("vòng ôm lỗ n = +1 và n = +2: bị MẮC KẸT vào lỗ 0!", color=GOLD, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        wind_tr = ValueTracker(1.0)
        ph_tr = ValueTracker(0.04)

        def loop_pt(t, w_num):
            ang = w_num * t
            r = 1.55 + 0.22 * math.sin(2.0 * t) * (1.0 if abs(w_num) > 1.2 else 0.0)
            return np.array([r * math.cos(ang), 0.35 + r * math.sin(ang), 0.0])

        def dyn_wind():
            w_num = wind_tr.get_value()
            ph = ph_tr.get_value()
            ts = np.linspace(0, 2 * math.pi * ph, 140)
            pts = [loop_pt(t, w_num) for t in ts]
            col = CYAN if w_num < 1.5 else LAVENDER
            glow = VMobject(color=col, stroke_width=12, stroke_opacity=0.24).set_points_smoothly(pts)
            core = VMobject(color=WHITE, stroke_width=4.0).set_points_smoothly(pts)
            tip = Dot(pts[-1], radius=0.11, color=GOLD)
            return VGroup(glow, core, tip)

        def dyn_w_waves():
            w_num = wind_tr.get_value()
            ph = ph_tr.get_value()
            return make_waveform_trio(
                [lambda t: math.cos(w_num * t), lambda t: math.sin(w_num * t), lambda t: (w_num * t) / (2 * math.pi)],
                ["cos(n·t)", "sin(n·t)", "góc θ(t) / 2π = n"],
                [SKY, MINT, GOLD],
                t_end=2 * math.pi,
                phase=ph,
                y_base=-5.25,
            )

        def dyn_w_txt():
            w_num = wind_tr.get_value()
            ph = ph_tr.get_value()
            return Text(f"số vòng quấn hiện tại: θ(t)/2π = {w_num * ph:+.2f}  (lớp [γ] ∈ π₁ ≅ ℤ)", font=SERIF, font_size=22, color=GOLD).move_to([0, -3.55, 0])

        live_w = always_redraw(dyn_wind)
        live_ww = always_redraw(dyn_w_waves)
        live_wt = always_redraw(dyn_w_txt)

        self.add(live_w, live_ww, live_wt)
        # Sweep n = +1 full circle
        self.play(ph_tr.animate.set_value(1.0), run_time=5.0, rate_func=smooth)
        self.wait(1.2)

        # Sweep n = +2 double loop!
        mark("s3")
        wind_tr.set_value(2.0)
        ph_tr.set_value(0.04)
        self.play(ph_tr.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(1.5)

        v3 = view_caption("π₁(S¹) ≅ π₁(ℝ² \\ {0}) ≅ ℤ — Đếm số vòng quấn có dấu!", color=PINK, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), run_time=0.8)
        self.wait(3.0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
