import math
import numpy as np
from topo_studio import *

class SetTheoryPreimage(Scene):
    def construct(self):
        self.add(make_starfield(85, seed=100))
        t_main = gradient_serif("Ánh Xạ & Ảnh Ngược", size=54, colors=(CYAN, LAVENDER, PINK), y=5.75)
        t_sub = gradient_serif("Vì Sao Tô-pô Dùng f⁻¹ Thay Vì f?", size=30, colors=(GOLD, CORAL), y=4.88, glow=False)
        v_cap = view_caption("f(x) = x² : ánh xạ không đơn ánh từ X → Y", color=TEAL, size=25, y=4.08)
        stage = make_projection_stage(size=5.0, center_y=0.35, grid_n=6, active_edges=("top", "left"))
        self.play(FadeIn(t_main, shift=DOWN * 0.2), FadeIn(t_sub), FadeIn(v_cap), FadeIn(stage), run_time=1.2)

        # Left domain X, Right codomain Y
        dom = RoundedRectangle(width=1.7, height=3.8, corner_radius=0.35, color=CYAN, fill_color="#0a2530", fill_opacity=0.65, stroke_width=2.5).move_to([-1.45, 0.35, 0])
        cod = RoundedRectangle(width=1.7, height=3.8, corner_radius=0.35, color=LAVENDER, fill_color="#1a1635", fill_opacity=0.65, stroke_width=2.5).move_to([1.45, 0.35, 0])
        l_x = Text("X", font=SERIF, font_size=28, color=CYAN).next_to(dom, UP, buff=0.12)
        l_y = Text("Y", font=SERIF, font_size=28, color=LAVENDER).next_to(cod, UP, buff=0.12)
        self.play(FadeIn(dom), FadeIn(cod), FadeIn(l_x), FadeIn(l_y), run_time=0.9)

        # Act 1: Forward image fails intersection!
        v1 = view_caption("1. Ảnh xuôi f(A ∩ B) ≠ f(A) ∩ f(B)", color=CORAL, size=24, y=4.08)
        self.play(ReplacementTransform(v_cap, v1), run_time=0.6)
        v_cap = v1

        A_set = Ellipse(width=1.15, height=1.2, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5).move_to([-1.45, 1.15, 0])
        B_set = Ellipse(width=1.15, height=1.2, color=PINK, fill_color=PINK, fill_opacity=0.22, stroke_width=2.5).move_to([-1.45, -0.45, 0])
        lA = Text("A (-2)", font=SERIF, font_size=20, color=GOLD).move_to(A_set)
        lB = Text("B (+2)", font=SERIF, font_size=20, color=PINK).move_to(B_set)

        fAB = Ellipse(width=1.15, height=1.1, color=MINT, fill_color=MINT, fill_opacity=0.28, stroke_width=3).move_to([1.45, 0.35, 0])
        lf = Text("f(A)=f(B)={4}", font=SERIF, font_size=19, color=MINT).move_to(fAB)

        ar1 = CurvedArrow([-0.8, 1.15, 0], [0.8, 0.55, 0], angle=-0.3, color=GOLD, stroke_width=3)
        ar2 = CurvedArrow([-0.8, -0.45, 0], [0.8, 0.15, 0], angle=0.3, color=PINK, stroke_width=3)
        note1 = Text("A ∩ B = ∅ nhưng f(A) ∩ f(B) = {4} ≠ ∅!", font=SERIF, font_size=22, color=CORAL).move_to([0, -3.55, 0])
        if note1.width > 8.0: note1.scale_to_fit_width(8.0)

        self.play(FadeIn(A_set), FadeIn(B_set), FadeIn(lA), FadeIn(lB), run_time=1.0)
        self.play(Create(ar1), Create(ar2), FadeIn(fAB), FadeIn(lf), FadeIn(note1), run_time=1.6)
        self.wait(2.2)

        # Act 2: Preimage preserves everything!
        self.play(FadeOut(A_set), FadeOut(B_set), FadeOut(lA), FadeOut(lB), FadeOut(fAB), FadeOut(lf), FadeOut(ar1), FadeOut(ar2), FadeOut(note1), run_time=0.7)
        v2 = view_caption("2. Ảnh ngược f⁻¹ bảo toàn hoàn toàn ∩, ∪ và phần bù!", color=MINT, size=23, y=4.08)
        self.play(ReplacementTransform(v_cap, v2), run_time=0.6)
        v_cap = v2

        U_set = Ellipse(width=1.2, height=1.5, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.5).move_to([1.45, 0.75, 0])
        V_set = Ellipse(width=1.2, height=1.5, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5).move_to([1.45, -0.05, 0])
        lU = Text("U", font=SERIF, font_size=22, color=CYAN).move_to([1.45, 1.15, 0])
        lV = Text("V", font=SERIF, font_size=22, color=GOLD).move_to([1.45, -0.45, 0])
        inter_r = Intersection(U_set, V_set, color=MINT, fill_color=MINT, fill_opacity=0.45, stroke_width=3)

        pU = Ellipse(width=1.2, height=1.1, color=CYAN, fill_color=CYAN, fill_opacity=0.22, stroke_width=2.5).move_to([-1.45, 0.75, 0])
        pV = Ellipse(width=1.2, height=1.1, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5).move_to([-1.45, -0.05, 0])
        inter_l = Intersection(pU, pV, color=MINT, fill_color=MINT, fill_opacity=0.55, stroke_width=3)
        lp = Text("f⁻¹(U ∩ V)", font=SERIF, font_size=19, color=WHITE).move_to([-1.45, 0.35, 0])

        back_ar = CurvedArrow([0.8, 0.35, 0], [-0.8, 0.35, 0], angle=0.35, color=MINT, stroke_width=3.5)
        note2 = Text("f⁻¹(U ∩ V) = f⁻¹(U) ∩ f⁻¹(V) — đúng với MỌI ánh xạ!", font=SERIF, font_size=22, color=MINT).move_to([0, -3.55, 0])
        if note2.width > 8.0: note2.scale_to_fit_width(8.0)

        self.play(FadeIn(U_set), FadeIn(V_set), FadeIn(lU), FadeIn(lV), FadeIn(inter_r), run_time=1.2)
        self.play(Create(back_ar), FadeIn(pU), FadeIn(pV), FadeIn(inter_l), FadeIn(lp), FadeIn(note2), run_time=1.8)
        self.wait(2.2)

        # Bottom synchronized waveform trio
        waves = make_waveform_trio(
            [lambda t: math.sin(t), lambda t: math.cos(2 * t), lambda t: math.sin(t) * math.cos(t)],
            ["x(t) = sin t", "y(t) = cos 2t", "f⁻¹ bảo toàn cấu trúc"],
            [CYAN, GOLD, MINT],
            phase=1.0,
        )
        self.play(FadeIn(waves), run_time=1.2)
        self.wait(2.0)
