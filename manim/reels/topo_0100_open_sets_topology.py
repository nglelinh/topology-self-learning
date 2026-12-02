import json, math, os
import numpy as np
from topo_studio import *


class OpenSetsTopology(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=100))
        t_main = gradient_serif("Tập Mở & Tô-pô", size=58, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ba Tiên Đề Xây Dựng Không Gian", size=34, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("tập mở: mọi điểm đều có 'vùng đệm' ε bên trong", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))

        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Act 1: Open Disk U — moving point x with breathing open ball B(x, eps) strictly inside U!
        mark("s1")
        U = Circle(radius=1.75, color=CYAN, stroke_width=3.5, fill_color=CYAN, fill_opacity=0.14).move_to([0, 0.35, 0])
        U_dash = DashedVMobject(Circle(radius=1.75, color=CYAN, stroke_width=3.0).move_to([0, 0.35, 0]), num_dashes=36)
        r_tr = ValueTracker(0.0)
        ang_tr = ValueTracker(0.3)

        def dyn_ball():
            rad = r_tr.get_value()
            ang = ang_tr.get_value()
            px = rad * math.cos(ang)
            py = 0.35 + rad * math.sin(ang)
            eps = max(0.08, 1.72 - rad)
            ball = Circle(radius=eps, color=GOLD, stroke_width=3.0, fill_color=GOLD, fill_opacity=0.22).move_to([px, py, 0])
            pt = Dot([px, py, 0], radius=0.09, color=WHITE)
            return VGroup(ball, pt)

        def dyn_note():
            rad = r_tr.get_value()
            eps = max(0.08, 1.72 - rad)
            return Text(f"khoảng cách tới biên: ε = {eps:.2f} > 0  (vẫn còn vùng đệm!)", font=SERIF, font_size=24, color=GOLD).move_to([0, -3.55, 0])

        live_b = always_redraw(dyn_ball)
        live_n = always_redraw(dyn_note)
        self.play(FadeIn(U), Create(U_dash), FadeIn(live_b), FadeIn(live_n), run_time=1.4)
        self.play(r_tr.animate.set_value(1.38), ang_tr.animate.set_value(2.4), run_time=4.5, rate_func=smooth)
        self.play(r_tr.animate.set_value(1.56), ang_tr.animate.set_value(5.2), run_time=4.5, rate_func=smooth)
        self.wait(1.0)

        # Act 2: Union of open sets is open & Finite intersection is open
        mark("s2")
        self.play(FadeOut(U), FadeOut(U_dash), FadeOut(live_b), FadeOut(live_n), run_time=0.6)
        v2 = view_caption("Tiên đề 2: Hợp TÙY Ý các tập mở luôn là tập mở", color=MINT, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        disks = VGroup(
            Circle(radius=1.1, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=3).move_to([-0.9, 0.9, 0]),
            Circle(radius=1.05, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.22, stroke_width=3).move_to([0.85, 0.75, 0]),
            Circle(radius=1.0, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=3).move_to([0.0, -0.55, 0]),
        )
        n2 = Text("⋃ Uᵢ luôn giữ được vùng đệm mở quanh mọi điểm bên trong!", font=SERIF, font_size=23, color=MINT).move_to([0, -3.55, 0])
        self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in disks], lag_ratio=0.4), FadeIn(n2), run_time=3.0)
        self.wait(2.2)

        # Act 3: WHY finite intersection only? Infinite intersection (-1/n, 1/n) -> {0} (CLOSED!)
        mark("s3")
        self.play(FadeOut(disks), FadeOut(n2), run_time=0.6)
        v3 = view_caption("Tiên đề 3: Giao VÔ HẠN tập mở có thể sụp thành tập ĐÓNG!", color=CORAL, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), run_time=0.6)
        v_cap = v3

        nl = NumberLine(x_range=[-1.2, 1.2, 0.5], length=4.4, color=WHITE, include_numbers=False).move_to([0, 0.35, 0])
        zero_dot = Dot(nl.n2p(0), radius=0.09, color=GOLD)
        n_tr = ValueTracker(1.0)

        def dyn_int():
            nv = n_tr.get_value()
            half = 1.0 / nv
            pL = nl.n2p(-half)
            pR = nl.n2p(half)
            bar = Line(pL, pR, color=CORAL, stroke_width=10)
            cL = Circle(radius=0.11, color=CORAL, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=3).move_to(pL)
            cR = Circle(radius=0.11, color=CORAL, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=3).move_to(pR)
            return VGroup(bar, cL, cR)

        def dyn_int_txt():
            nv = n_tr.get_value()
            if nv < 18:
                s = f"U_n = (−1/{int(round(nv))}, +1/{int(round(nv))}) — vẫn là khoảng MỞ"
            else:
                s = "⋂ (−1/n, 1/n) = {0} — CHỈ CÒN 1 ĐIỂM (KHÔNG MỞ!)"
            return Text(s, font=SERIF, font_size=23, color=CORAL).move_to([0, -3.55, 0])

        def dyn_int_waves():
            ph = min(1.0, (n_tr.get_value() - 1.0) / 24.0)
            return make_waveform_trio(
                [lambda t: 1.0 / (1.0 + 4.0 * t), lambda t: -1.0 / (1.0 + 4.0 * t), lambda t: 2.0 / (1.0 + 4.0 * t)],
                ["cận phải +1/n", "cận trái −1/n", "độ rộng 2/n → 0"],
                [SKY, CORAL, GOLD],
                t_end=2 * math.pi,
                phase=max(0.04, ph),
                y_base=-5.25,
            )

        live_i = always_redraw(dyn_int)
        live_it = always_redraw(dyn_int_txt)
        live_iw = always_redraw(dyn_int_waves)

        self.play(Create(nl), FadeIn(zero_dot), FadeIn(live_i), FadeIn(live_it), FadeIn(live_iw), run_time=1.2)
        self.play(n_tr.animate.set_value(4.0), run_time=3.5, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(25.0), run_time=5.5, rate_func=smooth)
        self.wait(2.2)

        # Closing summary
        mark("s4")
        v4 = view_caption("Tô-pô = {∅, X} + Hợp tùy ý + Giao hữu hạn!", color=GOLD, size=26, y=4.08)
        self.play(ReplacementTransform(v_cap, v4), run_time=0.8)
        self.wait(3.0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
