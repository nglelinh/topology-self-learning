import math
import numpy as np
from topo_studio import *

class PoincareRicciFlow(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=908))
        t_main = gradient_serif("Giả Thuyết Poincaré", size=52, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Dòng Ricci ∂ₜg = -2Ric Làm Tròn Đa Tạp 3D", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Đa tạp đơn liên méo mó bị thắt cổ chai dưới Dòng Ricci", color=CORAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Dumbbell shape morphing into round sphere after surgery!
        ts = np.linspace(0, 2 * math.pi, 120)
        p_tr = ValueTracker(0.0)
        def dyn_shape():
            tv = p_tr.get_value()
            pts = []
            for t in ts:
                # r(t): dumbbell pinch when tv=0, smooth sphere when tv=1
                pinch = 1.0 - (1.0 - tv) * 0.65 * math.exp(-((math.cos(t)) ** 2) * 8)
                r = 1.65 * pinch
                pts.append(np.array([r * math.cos(t), 0.35 + r * math.sin(t) * (1.0 - 0.15 * (1 - tv)), 0]))
            col = CORAL if tv < 0.45 else MINT
            return Polygon(*pts, color=col, fill_color=col, fill_opacity=0.22, stroke_width=4.5)

        shp = always_redraw(dyn_shape)
        self.add(shp)
        self.wait(1.5)
        v2 = view_caption("2. Phẫu thuật cắt cổ hẹp & bơm phồng thành mặt cầu tròn S³!", color=MINT, size=22, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), p_tr.animate.set_value(1.0), run_time=4.0, rate_func=smooth)

        n1 = Text("Perelman (2003): Mọi 3-đa tạp đóng đơn liên đều đồng phôi với S³!", font=SERIF, font_size=20, color=GOLD).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(FadeIn(n1), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.exp(-0.5*t), lambda t: 1.0 - math.exp(-0.5*t), lambda t: math.sin(t)],
            ["Độ méo hình học", "Độ tròn S³", "π₁(M) = {0}"],
            [CORAL, MINT, GOLD],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
