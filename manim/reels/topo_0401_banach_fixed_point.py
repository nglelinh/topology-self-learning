import math
import numpy as np
from topo_studio import *

class BanachFixedPoint(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=401))
        t_main = gradient_serif("Ánh Xạ Co Banach", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Hội Tụ Chắc Chắn Về Điểm Bất Động Duy Nhất", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Không gian đầy đủ + ánh xạ co |T(x)-T(y)| ≤ k|x-y| (k < 1)", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("bottom", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Map [0, 1] -> [-1.9, 1.9] in stage coords, y in [-1.55, 2.25]
        def to_p(x, y):
            return np.array([-1.9 + 3.8 * x, -1.55 + 3.8 * y, 0.0])

        diag = Line(to_p(0, 0), to_p(1, 1), color=TEAL, stroke_width=2.5)
        def T_fn(x):
            return 0.42 * math.cos(1.3 * x) + 0.30
        xs = np.linspace(0, 1, 80)
        curve = VMobject(color=CYAN, stroke_width=4.5).set_points_smoothly([to_p(x, T_fn(x)) for x in xs])
        self.play(Create(diag), Create(curve), run_time=1.4)

        v1 = view_caption("Lặp xₙ₊₁ = T(xₙ): quỹ đạo xoắn ốc thu hẹp theo cấp số nhân kⁿ!", color=GOLD, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)

        x = 0.08
        cob = VGroup()
        cur = to_p(x, 0.0)
        for step in range(7):
            nx = T_fn(x)
            p_vert = to_p(x, nx)
            p_horiz = to_p(nx, nx)
            cob.add(Line(cur, p_vert, color=GOLD, stroke_width=3))
            cob.add(Line(p_vert, p_horiz, color=PINK, stroke_width=3))
            cur = p_horiz
            x = nx

        self.play(Create(cob), run_time=3.5, rate_func=linear)
        star = Dot(cur, radius=0.14, color=MINT)
        lbl = Text("x* = T(x*)", font=SERIF, font_size=24, color=MINT).next_to(star, UP, buff=0.15)
        n1 = Text("Tính đầy đủ bảo đảm 'lỗ thủng' không tồn tại — x* luôn thuộc X!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(star), FadeIn(lbl), FadeIn(n1), run_time=1.2)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.6 * t), lambda t: math.cos(3 * t) * math.exp(-0.4 * t), lambda t: 0.55],
            ["Sai số ≤ kⁿ/(1-k)", "Quỹ đạo xₙ → x*", "Điểm bất động x*"],
            [GOLD, PINK, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
