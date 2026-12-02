import math
import numpy as np
from topo_studio import *

def lp_ball_pts(p_val, r=1.65, cy=0.35, n=120):
    pts = []
    for k in range(n + 1):
        th = 2 * math.pi * k / n
        c, s = math.cos(th), math.sin(th)
        if p_val > 50:
            denom = max(abs(c), abs(s))
        else:
            denom = (abs(c) ** p_val + abs(s) ** p_val) ** (1.0 / p_val)
        x = r * c / denom
        y = cy + r * s / denom
        pts.append(np.array([x, y, 0.0]))
    return pts

class MetricBallsNorms(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=103))
        t_main = gradient_serif("Ba Thước Đo Trên ℝ²", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hình Thoi d₁ → Hình Tròn d₂ → Hình Vuông d∞", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Quả cầu đơn vị B_p(0, 1) biến hình theo p", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        axes = VGroup(
            Line([-2.2, 0.35, 0], [2.2, 0.35, 0], color=WHITE, stroke_width=1.4, stroke_opacity=0.4),
            Line([0, -1.85, 0], [0, 2.55, 0], color=WHITE, stroke_width=1.4, stroke_opacity=0.4),
        )
        self.play(Create(axes), run_time=0.8)

        p_tr = ValueTracker(1.0)
        def dyn_ball():
            pv = p_tr.get_value()
            pts = lp_ball_pts(pv, r=1.65, cy=0.35)
            col = GOLD if pv < 1.4 else (CYAN if pv < 4.5 else PINK)
            poly = Polygon(*pts, color=col, fill_color=col, fill_opacity=0.22, stroke_width=5)
            return poly

        def dyn_lbl():
            pv = p_tr.get_value()
            txt = "p = ∞ (Chebyshev d∞)" if pv > 15 else f"p = {pv:.2f}"
            return Text(txt, font=SERIF, font_size=26, color=WHITE).move_to([0, -3.55, 0])

        ball = always_redraw(dyn_ball)
        lbl = always_redraw(dyn_lbl)
        self.play(FadeIn(ball), FadeIn(lbl), run_time=1.0)

        v1 = view_caption("1. p = 1: Mê-tric Manhattan (hình thoi)", color=GOLD, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1
        self.wait(1.5)

        v2 = view_caption("2. p = 2: Mê-tric Euclid chuẩn (hình tròn)", color=CYAN, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), p_tr.animate.set_value(2.0), run_time=3.2)
        v_cap = v2
        self.wait(1.5)

        v3 = view_caption("3. p → ∞: Mê-tric Cực đại (hình vuông)", color=PINK, size=25, y=4.08)
        self.play(ReplacementTransform(v_cap, v3), p_tr.animate.set_value(20.0), run_time=3.5)
        v_cap = v3
        self.wait(1.5)

        # Nested equivalence
        v4 = view_caption("4. Quả cầu lồng nhau ⇒ Cả 3 sinh CÙNG TÔ-PÔ!", color=MINT, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v4), FadeOut(ball), FadeOut(lbl), run_time=0.6)
        v_cap = v4
        b_inf = Polygon(*lp_ball_pts(100, r=1.55), color=PINK, fill_opacity=0.10, stroke_width=3.5)
        b_2 = Polygon(*lp_ball_pts(2, r=1.55), color=CYAN, fill_opacity=0.14, stroke_width=3.5)
        b_1 = Polygon(*lp_ball_pts(1, r=1.55), color=GOLD, fill_opacity=0.20, stroke_width=3.5)
        note = Text("B₁(0, r) ⊂ B₂(0, r) ⊂ B∞(0, r) ⊂ B₁(0, 2r)", font=SERIF, font_size=22, color=MINT).move_to([0, -3.55, 0])
        self.play(Create(b_inf), Create(b_2), Create(b_1), FadeIn(note), run_time=2.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: abs(math.cos(t)) + abs(math.sin(t)), lambda t: 1.0, lambda t: max(abs(math.cos(t)), abs(math.sin(t)))],
            ["Chuẩn d₁", "Chuẩn d₂", "Chuẩn d∞"],
            [GOLD, CYAN, PINK],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
