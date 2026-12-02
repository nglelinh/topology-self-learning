import math
import numpy as np
from topo_studio import *

class CartesianProductsZorn(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=101))
        t_main = gradient_serif("Bổ Đề Zorn", size=56, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Mọi Xích Có Chặn Trên ⇒ Có Phần Tử Cực Đại", size=29, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("Tập sắp thứ tự bộ phận (Poset)", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "right"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Hasse diagram nodes
        pts = {
            "0": np.array([0.0, -1.4, 0.0]),
            "a": np.array([-1.3, -0.4, 0.0]),
            "b": np.array([0.0, -0.4, 0.0]),
            "c": np.array([1.3, -0.4, 0.0]),
            "ab": np.array([-0.8, 0.75, 0.0]),
            "bc": np.array([0.8, 0.75, 0.0]),
            "m1": np.array([-1.2, 1.85, 0.0]),
            "m2": np.array([1.2, 1.85, 0.0]),
        }
        edges = [("0","a"),("0","b"),("0","c"),("a","ab"),("b","ab"),("b","bc"),("c","bc"),("ab","m1"),("bc","m2")]
        edge_mobs = VGroup(*[Line(pts[u], pts[v], color=TEAL, stroke_width=2.5, stroke_opacity=0.55) for u, v in edges])
        node_mobs = VGroup(*[Dot(p, radius=0.14, color=CYAN) for p in pts.values()])
        self.play(Create(edge_mobs), FadeIn(node_mobs), run_time=1.4)

        # Highlight Chain 1 climbing to m1
        v1 = view_caption("1. Xích C₁ leo lên & bị chặn trên bởi cực đại m₁", color=GOLD, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1
        c1_edges = VGroup(*[Line(pts[u], pts[v], color=GOLD, stroke_width=6) for u, v in [("0","a"),("a","ab"),("ab","m1")]])
        c1_dots = VGroup(*[Dot(pts[k], radius=0.19, color=GOLD) for k in ["0","a","ab","m1"]])
        lbl_m1 = Text("Cực đại m₁", font=SERIF, font_size=22, color=GOLD).next_to(pts["m1"], UP, buff=0.15)
        self.play(Create(c1_edges), FadeIn(c1_dots), FadeIn(lbl_m1), run_time=2.0)
        self.wait(1.5)

        # Highlight Chain 2 climbing to m2
        v2 = view_caption("2. Xích C₂ khác lại hội tụ về cực đại m₂!", color=PINK, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2
        c2_edges = VGroup(*[Line(pts[u], pts[v], color=PINK, stroke_width=6) for u, v in [("0","c"),("c","bc"),("bc","m2")]])
        c2_dots = VGroup(*[Dot(pts[k], radius=0.19, color=PINK) for k in ["0","c","bc","m2"]])
        lbl_m2 = Text("Cực đại m₂", font=SERIF, font_size=22, color=PINK).next_to(pts["m2"], UP, buff=0.15)
        self.play(Create(c2_edges), FadeIn(c2_dots), FadeIn(lbl_m2), run_time=2.0)

        note = Text("Có thể có NHIỀU phần tử cực đại (không nhất thiết có lớn nhất)", font=SERIF, font_size=21, color=MINT).move_to([0, -3.55, 0])
        if note.width > 8.0: note.scale_to_fit_width(8.0)
        self.play(FadeIn(note), run_time=1.0)
        self.wait(1.8)

        waves = make_waveform_trio(
            [lambda t: math.tanh(t - math.pi), lambda t: 1.0 - math.exp(-0.5 * t), lambda t: math.sin(2 * t) * 0.6],
            ["Chuỗi tăng dần", "Chặn trên", "Phần tử cực đại"],
            [GOLD, CYAN, PINK],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
