import math
import numpy as np
from topo_studio import *

class SpectralSequences(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=805))
        t_main = gradient_serif("Dãy Phổ (Spectral Seq)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Cuốn Sổ Tính Toán E₂ → E₃ → ... → E∞", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Các vi phân d_r nhảy bậc (r, 1-r) khử dần các cặp hạng tử!", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=5, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # 4x4 lattice E_r^{p,q}
        pts = {}
        dots = VGroup()
        for p in range(4):
            for q in range(4):
                pos = np.array([-1.5 + 1.0 * p, -1.15 + 1.0 * q, 0])
                pts[(p, q)] = pos
                dots.add(Dot(pos, radius=0.11, color=CYAN if (p + q) % 2 == 0 else PINK))
        self.play(FadeIn(dots), run_time=1.2)

        d2 = Arrow(pts[(0, 2)], pts[(2, 1)], buff=0.12, color=GOLD, stroke_width=4)
        d3 = Arrow(pts[(0, 3)], pts[(3, 1)], buff=0.12, color=MINT, stroke_width=4)
        l2 = Text("d₂", font=SERIF, font_size=22, color=GOLD).next_to(d2, UP, buff=0.05)
        l3 = Text("d₃", font=SERIF, font_size=22, color=MINT).next_to(d3, UP, buff=0.05)
        n1 = Text("Các hạng tử không bị d_r triệt tiêu sẽ sống sót tới trang E∞!", font=SERIF, font_size=20, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)

        self.play(Create(d2), FadeIn(l2), run_time=1.2)
        self.play(Create(d3), FadeIn(l3), FadeIn(n1), run_time=1.4)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.3*t), lambda t: math.sin(2*t), lambda t: 0.5],
            ["Trang E₂", "Vi phân d_r", "Hội tụ E∞"],
            [CYAN, GOLD, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
