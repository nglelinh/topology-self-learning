import math
import numpy as np
from topo_studio import *

class ClassificationSurfaces(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=501))
        t_main = gradient_serif("Phân Loại Mặt Đóng", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Đa Giác Dán Cạnh & Đặc Trưng Euler χ = 2 - 2g", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Từ đa giác 8 cạnh aba⁻¹b⁻¹cdc⁻¹d⁻¹ → Mặt xuyến 2 lỗ!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Octagon with color-coded edge pairs
        R = 1.75
        cols = [CYAN, GOLD, CYAN, GOLD, PINK, MINT, PINK, MINT]
        names = ["a", "b", "a⁻¹", "b⁻¹", "c", "d", "c⁻¹", "d⁻¹"]
        verts = [np.array([R * math.cos(i * math.pi / 4 + math.pi / 8), 0.35 + R * math.sin(i * math.pi / 4 + math.pi / 8), 0]) for i in range(8)]
        poly_fill = Polygon(*verts, fill_color=STAGE_FILL, fill_opacity=0.6, stroke_width=0)
        edges = VGroup()
        lbls = VGroup()
        for i in range(8):
            p0, p1 = verts[i], verts[(i + 1) % 8]
            edges.add(Line(p0, p1, color=cols[i], stroke_width=4.5))
            mid = 0.5 * (p0 + p1)
            out = (mid - np.array([0, 0.35, 0])) * 1.24 + np.array([0, 0.35, 0])
            lbls.add(Text(names[i], font=SERIF, font_size=21, color=cols[i]).move_to(out))

        self.play(FadeIn(poly_fill), Create(edges), FadeIn(lbls), run_time=2.0)
        n1 = Text("1 đỉnh (V=1), 4 cặp cạnh dán (E=4), 1 mặt (F=1) ⇒ χ = 1 - 4 + 1 = -2", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(2.2)

        # Morph to double-torus 3D projection
        v2 = view_caption("Mặt định hướng được chỉ phụ thuộc duy nhất vào số lỗ g!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), FadeOut(poly_fill), FadeOut(edges), FadeOut(lbls), run_time=0.8)
        ts = np.linspace(0, 2 * math.pi, 180, endpoint=False)
        pts3d = np.array([[1.45 * math.cos(t) + 0.55 * math.cos(3 * t),
                           1.15 * math.sin(t) - 0.55 * math.sin(3 * t),
                           0.55 * math.sin(2 * t)] for t in ts])
        tube = depth_sorted_glow_tube(pts3d, rot_matrix(0.55, 0.4), center_y=0.35, scale=0.95, core_color="#f8fafc", glow_color=PINK, core_w=11.0)
        self.play(FadeIn(tube), run_time=1.4)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 2.0, lambda t: 0.0, lambda t: -2.0],
            ["S² (g=0, χ=2)", "T² (g=1, χ=0)", "Σ₂ (g=2, χ=-2)"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
