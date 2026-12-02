import math
import numpy as np
from topo_studio import *

class MapperNerve(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=590))
        t_main = gradient_serif("Thuật Toán Mapper", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Bổ Đề Thần Kinh & Phép Lấy Thương Theo Sợi", size=28, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("1. Đám mây điểm hình vòng tròn được phủ bởi 3 dải chồng lấn", color=TEAL, size=22, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Circle point cloud
        angs = np.linspace(0, 2 * math.pi, 16, endpoint=False)
        pts = [np.array([1.55 * math.cos(a), 0.35 + 1.55 * math.sin(a), 0]) for a in angs]
        dots = VGroup(*[Dot(p, radius=0.08, color=WHITE) for p in pts])
        self.play(FadeIn(dots), run_time=1.0)

        # 3 overlapping horizontal bands
        b_bot = Rectangle(width=4.4, height=1.35, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=2).move_to([0, -0.75, 0])
        b_mid = Rectangle(width=4.4, height=1.55, color=GOLD, fill_color=GOLD, fill_opacity=0.14, stroke_width=2).move_to([0, 0.35, 0])
        b_top = Rectangle(width=4.4, height=1.35, color=PINK, fill_color=PINK, fill_opacity=0.14, stroke_width=2).move_to([0, 1.45, 0])
        self.play(FadeIn(b_bot), FadeIn(b_mid), FadeIn(b_top), run_time=1.5)
        self.wait(1.2)

        v1 = view_caption("2. Phân cụm trong từng dải & nối cạnh nếu giao nhau → Đồ thị Nerve!", color=MINT, size=21, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        nodes = [np.array([0, -1.1, 0]), np.array([-1.45, 0.35, 0]), np.array([1.45, 0.35, 0]), np.array([0, 1.8, 0])]
        n_mobs = VGroup(*[Dot(p, radius=0.19, color=MINT) for p in nodes])
        edges = VGroup(
            Line(nodes[0], nodes[1], color=MINT, stroke_width=5),
            Line(nodes[0], nodes[2], color=MINT, stroke_width=5),
            Line(nodes[1], nodes[3], color=MINT, stroke_width=5),
            Line(nodes[2], nodes[3], color=MINT, stroke_width=5),
        )
        n1 = Text("Đồ thị Mapper giữ nguyên đúng 1 vòng lặp của dữ liệu gốc!", font=SERIF, font_size=21, color=MINT).move_to([0, -3.30, 0])
        if n1.width > 8.0: n1.scale_to_fit_width(8.0)
        self.play(Create(edges), FadeIn(n_mobs), FadeIn(n1), run_time=2.0)
        self.wait(2.0)

        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(t), lambda t: 1.0],
            ["Hàm lọc f(x)", "Phủ chồng lấn", "Đồ thị Nerve"],
            [CYAN, GOLD, MINT],
            phase=1.0, y_base=-4.85
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
