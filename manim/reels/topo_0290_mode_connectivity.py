import math
import numpy as np
from topo_studio import *

class ModeConnectivity(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=290))
        t_main = gradient_serif("Mode Connectivity", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Các Cực Tiểu Mạng Nơ-ron Liên Thông Nhau!", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Cảnh quan hàm mất mát L(θ) với hai cực tiểu w₁ và w₂", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Mountain ridge in the middle, two low valleys w1, w2
        ridge = Ellipse(width=1.9, height=1.5, color=CORAL, fill_color=CORAL, fill_opacity=0.25, stroke_width=2.5).move_to([0, 0.35, 0])
        ridge_in = Ellipse(width=0.95, height=0.75, color=CORAL, fill_color=CORAL, fill_opacity=0.45, stroke_width=2).move_to([0, 0.35, 0])
        lbl_m = Text("Đỉnh Loss Cao", font=SERIF, font_size=19, color=CORAL).move_to([0, 0.35, 0])

        w1 = np.array([-1.65, -0.35, 0])
        w2 = np.array([1.65, -0.35, 0])
        d1 = Dot(w1, radius=0.15, color=CYAN)
        d2 = Dot(w2, radius=0.15, color=CYAN)
        lw1 = Text("w₁", font=SERIF, font_size=26, color=CYAN).next_to(d1, DOWN, buff=0.12)
        lw2 = Text("w₂", font=SERIF, font_size=26, color=CYAN).next_to(d2, DOWN, buff=0.12)
        self.play(FadeIn(ridge), FadeIn(ridge_in), FadeIn(lbl_m), FadeIn(d1), FadeIn(d2), FadeIn(lw1), FadeIn(lw2), run_time=1.4)

        # Straight line hits mountain
        v1 = view_caption("1. Nối thẳng w₁ → w₂: vướng núi cao (loss tăng vọt)!", color=CORAL, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1
        straight = DashedLine(w1, w2, color=CORAL, stroke_width=4)
        self.play(Create(straight), run_time=1.5)
        self.wait(1.6)

        # Curved valley path stays low!
        v2 = view_caption("2. Đường cong uốn quanh thung lũng: giữ Loss THẤP ĐỀU!", color=MINT, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2
        ts = np.linspace(0, 1, 80)
        valley_pts = [np.array([-1.65 + 3.3 * t, -0.35 + 1.95 * math.sin(math.pi * t), 0.0]) for t in ts]
        valley = VMobject(color=MINT, stroke_width=6).set_points_smoothly(valley_pts)
        tracer = Dot(w1, radius=0.13, color=GOLD)
        note = Text("Mọi điểm trên đường cong đều có độ chính xác cao tương đương!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.55, 0])
        if note.width > 8.0: note.scale_to_fit_width(8.0)

        self.play(Create(valley), FadeIn(note), run_time=2.2)
        self.play(MoveAlongPath(tracer, valley), run_time=3.0, rate_func=smooth)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.sin(t / 2.0) ** 2, lambda t: 0.08 + 0.04 * math.sin(3 * t), lambda t: math.cos(t)],
            ["Loss đường thẳng", "Loss đường cong", "Độ phẳng thung lũng"],
            [CORAL, MINT, GOLD],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
