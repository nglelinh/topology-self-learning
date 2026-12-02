import math
import numpy as np
from topo_studio import *

class PersistenceDiagram(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=790))
        t_main = gradient_serif("Biểu Đồ Bền Vững", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Ánh Xạ Barcode [b, d] Lên Mặt Phẳng (Birth, Death)", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Điểm xa đường chéo d = b là đặc trưng thật; sát chéo là nhiễu!", color=TEAL, size=21, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        def to_p(b, d):
            return np.array([-1.8 + 3.6 * b, -1.45 + 3.6 * d, 0.0])

        diag = Line(to_p(0, 0), to_p(1, 1), color=WHITE, stroke_width=2.5, stroke_opacity=0.55)
        ax = VGroup(Line(to_p(0, 0), to_p(1.05, 0), color=TEAL, stroke_width=2), Line(to_p(0, 0), to_p(0, 1.05), color=TEAL, stroke_width=2))
        self.play(Create(ax), Create(diag), run_time=1.0)

        noise = [(0.15, 0.21), (0.35, 0.42), (0.55, 0.60), (0.72, 0.78)]
        signal = [(0.18, 0.86), (0.25, 0.78)]
        n_dots = VGroup(*[Dot(to_p(b, d), radius=0.09, color=CORAL) for b, d in noise])
        s_dots = VGroup(*[Dot(to_p(b, d), radius=0.14, color=MINT) for b, d in signal])
        s_bars = VGroup(*[DashedLine(to_p(b, b), to_p(b, d), color=MINT, stroke_width=2.5) for b, d in signal])

        n1 = Text("Tuổi thọ (d - b) càng lớn ⇒ Cấu trúc tô-pô càng bền vững!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        self.play(FadeIn(n_dots), FadeIn(s_dots), Create(s_bars), FadeIn(n1), run_time=2.2)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: 0.68, lambda t: 0.06, lambda t: math.exp(-0.5*t)],
            ["Tín hiệu (d-b lớn)", "Nhiễu (d-b ≈ 0)", "Độ ổn định Wasserstein"],
            [MINT, CORAL, CYAN],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
