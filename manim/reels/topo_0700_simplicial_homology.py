import math
import numpy as np
from topo_studio import *

class SimplicialHomology(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=700))
        t_main = gradient_serif("Đồng Điều Đơn Hình", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hₙ(K) = Chu Trình Zₙ / Biên Bₙ  (Số Betti βₙ)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tam giác RỖNG: có chu trình z = e₁+e₂+e₃ nhưng KHÔNG là biên!", color=CYAN, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        pts = [np.array([-1.45, -0.75, 0]), np.array([1.45, -0.75, 0]), np.array([0.0, 1.75, 0])]
        edges = VGroup(
            Arrow(pts[0], pts[1], buff=0.05, color=CYAN, stroke_width=5),
            Arrow(pts[1], pts[2], buff=0.05, color=CYAN, stroke_width=5),
            Arrow(pts[2], pts[0], buff=0.05, color=CYAN, stroke_width=5),
        )
        verts = VGroup(*[Dot(p, radius=0.12, color=GOLD) for p in pts])
        n1 = Text("∂z = 0 (chu trình) và B₁ = 0 ⇒ β₁ = dim H₁ = 1 (có 1 lỗ!)", font=SERIF, font_size=21, color=CYAN).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(edges), FadeIn(verts), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        v2 = view_caption("2. Tam giác ĐẶC: mặt 2-đơn hình σ lấp kín → ∂σ = z ∈ B₁!", color=PINK, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.6)
        tri = Polygon(*pts, color=PINK, fill_color=PINK, fill_opacity=0.35, stroke_width=0)
        n2 = Text("Z₁ = B₁ ⇒ H₁ = 0, β₁ = 0 (lỗ biến mất khi dán mặt!)", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(FadeIn(tri), FadeIn(n2), run_time=1.6)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 1.0, lambda t: 1.0 if t < 3.2 else 0.0, lambda t: math.sin(t)],
            ["β₀ = 1 (liên thông)", "β₁: 1 → 0 (lỗ)", "∂² = 0"],
            [GOLD, CYAN, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
