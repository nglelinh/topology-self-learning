import math
import numpy as np
from topo_studio import *

class HawaiianEarring(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=605))
        t_main = gradient_serif("Khuyên Tai Hawaii", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Tô-pô Hoang Dã: Vô Hạn Vòng Tròn Thu Nhỏ Về 0", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Họ đường tròn Cₙ bán kính 1/n tiếp xúc chung tại gốc O", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        base = np.array([-1.65, 0.35, 0])
        cols = [CYAN, TEAL, MINT, GOLD, PINK, LAVENDER, CORAL, SKY, WHITE]
        circs = VGroup(*[
            Circle(radius=1.8 / n, color=cols[(n - 1) % len(cols)], stroke_width=3.2).move_to(base + np.array([1.8 / n, 0, 0]))
            for n in range(1, 13)
        ])
        origin_dot = Dot(base, radius=0.11, color=GOLD)
        self.play(LaggedStart(*[Create(c) for c in circs], lag_ratio=0.18), FadeIn(origin_dot), run_time=3.5)

        n1 = Text("Compact nhưng KHÔNG bán đơn liên địa phương ⇒ không có phủ phổ dụng!", font=SERIF, font_size=20, color=CORAL).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.2)
        self.wait(2.2)

        waves = make_waveform_trio(
            [lambda t: 1.0 / (1.0 + t), lambda t: math.sin(6 * t) * math.exp(-0.3 * t), lambda t: math.cos(t)],
            ["Bán kính rₙ = 1/n", "Vòng lặp dồn về O", "Tô-pô hoang dã"],
            [CYAN, GOLD, CORAL],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
