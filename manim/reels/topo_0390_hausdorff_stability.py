import math
import numpy as np
from topo_studio import *

class HausdorffStability(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=390))
        t_main = gradient_serif("Khoảng Cách Hausdorff", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đo Độ Gần Hai Tập Hợp & Độ Nhạy Nhiễu", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Hai đám mây điểm A (xanh) và B (hồng) gần khớp nhau", color=TEAL, size=23, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        ptsA = [np.array([-1.3, 0.6, 0]), np.array([-0.5, 1.1, 0]), np.array([0.4, 0.8, 0]), np.array([0.1, -0.3, 0])]
        ptsB = [p + np.array([0.18, -0.15, 0]) for p in ptsA]
        dA = VGroup(*[Dot(p, radius=0.11, color=CYAN) for p in ptsA])
        dB = VGroup(*[Dot(p, radius=0.11, color=PINK) for p in ptsB])
        halos = VGroup(*[Circle(radius=0.32, color=CYAN, stroke_width=2, fill_color=CYAN, fill_opacity=0.12).move_to(p) for p in ptsA])
        n1 = Text("Không có nhiễu: d_H(A, B) rất nhỏ (≈ 0.23)", font=SERIF, font_size=22, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(dA), FadeIn(dB), FadeIn(halos), FadeIn(n1), run_time=1.8)
        self.wait(2.0)

        # Outlier added!
        v2 = view_caption("2. Chỉ thêm 1 điểm nhiễu ngoại lai → d_H(A, B) NHẢY VỌT!", color=CORAL, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.6)
        out_pt = np.array([1.95, 2.05, 0])
        out_dot = Dot(out_pt, radius=0.14, color=CORAL)
        dist_line = DashedLine(ptsA[2], out_pt, color=GOLD, stroke_width=4)
        n2 = Text("Một điểm ngoại lai kéo d_H tăng gấp 10 lần ⇒ cần Wasserstein!", font=SERIF, font_size=21, color=CORAL).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(FadeIn(out_dot), Create(dist_line), FadeIn(n2), run_time=1.8)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 0.25 if t < 3.2 else 1.8, lambda t: 0.3 + 0.1 * math.sin(2 * t), lambda t: math.cos(t)],
            ["d_H (nhạy nhiễu)", "d_W (ổn định)", "Biên độ nhiễu"],
            [CORAL, MINT, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
