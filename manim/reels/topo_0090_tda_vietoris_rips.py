import math
import numpy as np
from topo_studio import *

class TdaVietorisRips(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=190))
        t_main = gradient_serif("Phân Tích Dữ Liệu Tô-pô", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Phức Vietoris–Rips & Mã Vạch H₁", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Đám mây điểm xếp thành vòng tròn nhiễu", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # 8 noisy points around a circle
        angles = np.linspace(0, 2 * math.pi, 8, endpoint=False)
        radii = [1.55, 1.48, 1.62, 1.50, 1.58, 1.45, 1.60, 1.52]
        pts = [np.array([r * math.cos(a), 0.35 + r * math.sin(a), 0.0]) for a, r in zip(angles, radii)]
        dots = VGroup(*[Dot(p, radius=0.10, color=WHITE) for p in pts])
        self.play(FadeIn(dots), run_time=1.0)

        eps_tr = ValueTracker(0.15)
        def dyn_vr():
            eps = eps_tr.get_value()
            g = VGroup()
            for p in pts:
                g.add(Circle(radius=eps, color=CYAN, fill_color=CYAN, fill_opacity=0.11, stroke_width=1.4, stroke_opacity=0.45).move_to(p))
            # Connect edges if dist <= 2*eps
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    if np.linalg.norm(pts[i] - pts[j]) <= 2 * eps:
                        g.add(Line(pts[i], pts[j], color=GOLD, stroke_width=3.5))
            # Fill triangles if pairwise <= 2*eps
            for i in range(len(pts)):
                for j in range(i + 1, len(pts)):
                    for k in range(j + 1, len(pts)):
                        d12 = np.linalg.norm(pts[i] - pts[j])
                        d23 = np.linalg.norm(pts[j] - pts[k])
                        d13 = np.linalg.norm(pts[i] - pts[k])
                        if max(d12, d23, d13) <= 2 * eps:
                            g.add(Polygon(pts[i], pts[j], pts[k], color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=0))
            return g

        def dyn_status():
            eps = eps_tr.get_value()
            if eps < 0.58:
                msg, col = f"ε = {eps:.2f} : các điểm rời rạc (H₀ nhiều thành phần)", CYAN
            elif eps < 1.15:
                msg, col = f"ε = {eps:.2f} : vòng H₁ XUẤT HIỆN! (thanh Barcode dài)", MINT
            else:
                msg, col = f"ε = {eps:.2f} : tam giác lấp đầy → lỗ H₁ tắt!", CORAL
            t = Text(msg, font=SERIF, font_size=21, color=col).move_to([0, -3.55, 0])
            if t.width > 8.0: t.scale_to_fit_width(8.0)
            return t

        vr = always_redraw(dyn_vr)
        st = always_redraw(dyn_status)
        self.add(vr, st)
        self.bring_to_front(dots)

        v1 = view_caption("Tăng bán kính ε: các vòng sinh ra rồi lấp đầy", color=GOLD, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        self.play(eps_tr.animate.set_value(0.75), run_time=4.0, rate_func=smooth)
        self.wait(1.8)
        self.play(eps_tr.animate.set_value(1.35), run_time=4.0, rate_func=smooth)
        self.wait(1.5)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.4 * t) * 8, lambda t: 1.0 if 1.5 < t < 4.8 else 0.0, lambda t: math.sin(t)],
            ["H₀ (Số cụm)", "Barcode H₁ (Lỗ)", "Độ bền vững"],
            [CYAN, MINT, PINK],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
