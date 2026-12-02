import math
import numpy as np
from topo_studio import *

class EulerCurveEcc(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=990))
        t_main = gradient_serif("Đường Cong Euler (ECC)", size=50, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vật Liệu Xốp: Theo Dõi χ(t) = V - E + F Theo Ngưỡng", size=27, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Lọc dần các ô vật liệu theo mật độ t để đếm V, E, F", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # 3x3 ring of 8 squares with central pore
        cells = []
        for r in range(3):
            for c in range(3):
                if r == 1 and c == 1:
                    continue
                x = -1.05 + c * 1.05
                y = 1.40 - r * 1.05
                cells.append(Square(side_length=0.98, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=3).move_to([x, y, 0]))

        self.play(LaggedStart(*[FadeIn(sq) for sq in cells[:4]], lag_ratio=0.2), run_time=1.6)
        n1 = Text("t thấp: 4 mảnh rời ⇒ χ = 4", font=SERIF, font_size=22, color=CYAN).move_to([0, -3.30, 0])
        self.play(FadeIn(n1), run_time=0.8)
        self.wait(1.2)

        self.play(LaggedStart(*[FadeIn(sq) for sq in cells[4:]], lag_ratio=0.2), FadeOut(n1), run_time=1.8)
        n2 = Text("t cao: khép thành vòng quanh lỗ xốp giữa ⇒ χ = 1 - 1 = 0!", font=SERIF, font_size=21, color=GOLD).move_to([0, -3.30, 0])
        if n2.width > 8.0: n2.scale_to_fit_width(8.0)
        self.play(FadeIn(n2), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: 4.0 if t < 3.2 else 0.0, lambda t: 0.0 if t < 3.2 else 1.0, lambda t: t/6.28],
            ["Đường cong χ(t)", "Lỗ xốp β₁", "Ngưỡng lọc t"],
            [CYAN, GOLD, PINK],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
