import json, math, os
import numpy as np
from topo_studio import *


class CompactnessOpenCover(Scene):
    def construct(self):
        timeline = []
        def mark(sid):
            timeline.append((sid, round(float(self.time), 2)))

        self.add(make_starfield(90, seed=201))
        t_main = gradient_serif("Không Gian Compact", size=56, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mọi Phủ Mở Đều Có Phủ Con Hữu Hạn", size=32, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("đoạn đóng [0, 1] vs khoảng mở (0, 1)", color=TEAL, size=27, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))

        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Act 1: Open interval (0, 1) FAILS compactness with cover U_n = (1/n, 1)
        mark("s1")
        v1 = view_caption("1. Khoảng mở (0, 1): Phủ vô hạn Uₙ = (1/n, 1) KHÔNG dừng được!", color=CORAL, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1

        nl = NumberLine(x_range=[0, 1, 0.2], length=4.2, color=WHITE, include_numbers=False).move_to([0, 0.35, 0])
        hL = Circle(radius=0.11, color=CORAL, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=3).move_to(nl.n2p(0))
        hR = Circle(radius=0.11, color=CORAL, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=3).move_to(nl.n2p(1))
        lbl0 = Text("0", font=SERIF, font_size=22, color=CORAL).next_to(hL, DOWN, buff=0.16)
        lbl1 = Text("1", font=SERIF, font_size=22, color=CORAL).next_to(hR, DOWN, buff=0.16)

        n_tr = ValueTracker(2.0)

        def dyn_cover():
            nv = n_tr.get_value()
            left_x = 1.0 / nv
            g = VGroup()
            # Draw glowing cyan open cover bar (1/n, 1)
            pL, pR = nl.n2p(left_x), nl.n2p(1.0)
            g.add(Line(pL, pR, color=CYAN, stroke_width=14, stroke_opacity=0.22))
            g.add(Line(pL, pR, color=CYAN, stroke_width=5))
            g.add(Circle(radius=0.09, color=CYAN, fill_color=STAGE_FILL, fill_opacity=1.0, stroke_width=2.5).move_to(pL))
            # Uncovered red gap (0, 1/n]
            g.add(Line(nl.n2p(0.0), pL, color=CORAL, stroke_width=6))
            return g

        def dyn_ct():
            nv = n_tr.get_value()
            return Text(f"Lấy {int(round(nv))} tập đầu: phủ tới 1/{int(round(nv))} = {1/nv:.3f} — vẫn hở khe đỏ sát 0!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.55, 0])

        live_c = always_redraw(dyn_cover)
        live_ct = always_redraw(dyn_ct)

        self.play(Create(nl), FadeIn(hL), FadeIn(hR), FadeIn(lbl0), FadeIn(lbl1), FadeIn(live_c), FadeIn(live_ct), run_time=1.4)
        self.play(n_tr.animate.set_value(8.0), run_time=4.5, rate_func=smooth)
        self.wait(1.0)
        self.play(n_tr.animate.set_value(40.0), run_time=5.0, rate_func=smooth)
        self.wait(1.5)

        # Act 2: Closed [0, 1] IS COMPACT! Point 0 MUST be covered by some (-eps, eps) -> finite subcover!
        mark("s2")
        self.play(FadeOut(live_c), FadeOut(live_ct), FadeOut(hL), FadeOut(hR), run_time=0.6)
        v2 = view_caption("2. Đoạn đóng [0, 1]: Đóng kín tại 0 và 1 ⇒ COMPACT!", color=MINT, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        d0 = Dot(nl.n2p(0), radius=0.11, color=GOLD)
        d1 = Dot(nl.n2p(1), radius=0.11, color=GOLD)
        self.play(FadeIn(d0, scale=1.4), FadeIn(d1, scale=1.4), run_time=0.8)

        # One open ball around 0 (-0.18, 0.18) + one around 1 + 2 overlapping bars cover ALL of [0, 1]!
        bars = VGroup(
            Line(nl.n2p(-0.08), nl.n2p(0.28), color=GOLD, stroke_width=8).shift(UP * 0.45),
            Line(nl.n2p(0.20), nl.n2p(0.60), color=CYAN, stroke_width=8).shift(UP * 0.85),
            Line(nl.n2p(0.52), nl.n2p(0.86), color=LAVENDER, stroke_width=8).shift(UP * 0.45),
            Line(nl.n2p(0.78), nl.n2p(1.08), color=MINT, stroke_width=8).shift(UP * 0.85),
        )
        t_comp = view_caption("Điểm 0 bị phủ bởi (−ε, ε) → Chỉ cần HỮU HẠN 4 tập mở là phủ kín [0, 1]!", color=MINT, size=21, y=-3.55, w=8.0)

        # Bottom summary waveforms: Heine-Borel (Closed + Bounded) & Extreme Value Theorem
        waves = make_waveform_trio(
            [lambda t: math.sin(t) + 0.4 * math.cos(2 * t), lambda t: 0.7 * math.cos(t), lambda t: math.sin(2 * t)],
            ["đạt Cực đại (EVT)", "đóng & bị chặn", "bất biến liên tục"],
            [GOLD, SKY, MINT],
            t_end=2 * math.pi,
            phase=1.0,
            y_base=-5.25,
        )
        self.play(LaggedStart(*[Create(b) for b in bars], lag_ratio=0.5), FadeIn(t_comp), run_time=3.8)
        self.play(FadeIn(waves), run_time=1.4)
        self.wait(2.8)

        v3 = view_caption("Heine–Borel trong ℝⁿ: Compact ⇔ Đóng và Bị chặn!", color=GOLD, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), run_time=0.8)
        self.wait(3.0)

        if "VO_TIMELINE_JSON" in os.environ:
            json.dump({"timeline": timeline, "total": float(self.time)}, open(os.environ["VO_TIMELINE_JSON"], "w"), indent=2)
