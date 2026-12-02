import math
import numpy as np
from topo_studio import *

class HodgeLaplacian(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=890))
        t_main = gradient_serif("Hodge Laplacian L₁", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Học Sâu Tô-pô: Phân Biệt Lỗ Rỗng Và Mặt Đặc", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Tam giác RỖNG: dòng xoáy điều hòa có λ = 0 (ker L₁ ≠ 0)!", color=CYAN, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        pts = [np.array([-1.4, -0.7, 0]), np.array([1.4, -0.7, 0]), np.array([0, 1.7, 0])]
        flow = VGroup(
            Arrow(pts[0], pts[1], buff=0.1, color=GOLD, stroke_width=5.5),
            Arrow(pts[1], pts[2], buff=0.1, color=GOLD, stroke_width=5.5),
            Arrow(pts[2], pts[0], buff=0.1, color=GOLD, stroke_width=5.5),
        )
        verts = VGroup(*[Dot(p, radius=0.12, color=CYAN) for p in pts])
        n1 = Text("L₁ = B₁ᵀB₁ + B₂B₂ᵀ : không có mặt B₂ ⇒ Dòng xoáy bảo toàn (λ=0)!", font=SERIF, font_size=20, color=CYAN).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(flow), FadeIn(verts), FadeIn(n1), run_time=1.8)
        self.wait(1.8)

        v2 = view_caption("2. Khi LẤP ĐẦY mặt 2-đơn hình: B₂B₂ᵀ bật lên ⇒ λ > 0!", color=PINK, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(n1), run_time=0.6)
        tri = Polygon(*pts, color=PINK, fill_color=PINK, fill_opacity=0.35, stroke_width=0)
        n2 = Text("Số chiều ker(L_k) = Số Betti β_k — cầu nối Đại số & Học sâu!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(FadeIn(tri), FadeIn(n2), run_time=1.5)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 0.0 if t < 3.2 else 3.0, lambda t: math.sin(2*t), lambda t: 1.0 if t < 3.2 else 0.0],
            ["Giá trị riêng λ₁", "Dòng trên cạnh", "Số Betti β₁"],
            [PINK, GOLD, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
