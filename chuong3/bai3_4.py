import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.4", ten="Change of basis matrix without the confusion",
    bia=("Change of", "basis", "which way does it go?", r"[x]_E = P_{E\leftarrow F}\,[x]_F"),
    mo_ta="Find the matrix that turns F-coordinates into E-coordinates, first from the definition, then in two row operations. And a simple way to remember its direction.",
    luyen="P(E←F) = [2 0; 0 3] and P(F←G) = [1 1; 0 1]. Find P(E←G).", dap_an="P(E←G) = P(E←F) P(F←G) = [2 2; 0 3].",
    the="change of basis, transition matrix, coordinates")


class Bai3_4(Bai):
    def construct(self):
        self.mo("Find the change of basis matrix", [r"E = \{(1,1),(1,2)\},\quad F = \{(2,3),(3,5)\}", r"P_{E\leftarrow F} = \;?\qquad [y]_E = (3,5)^T \;\Rightarrow\; [y]_F = \;?"],
                "Two bases of the plane. We want a matrix that translates coordinates from one to the other. The hard part is remembering which way it goes.", 66)
        hop = lambda x, t, m: VGroup(RoundedRectangle(corner_radius=0.2, width=2.6, height=1.3, color=m, stroke_width=4, fill_color=GIAY, fill_opacity=1), MathTex(t, font_size=56, color=m)).move_to([x, 0.6, 0])
        F_, E_ = hop(-3.6, "[x]_F", DO), hop(3.6, "[x]_E", XANH)
        mt1 = Arrow([-2.2, 0.8, 0], [2.2, 0.8, 0], buff=0, color=MUC, stroke_width=6)
        mt2 = Arrow([2.2, 0.3, 0], [-2.2, 0.3, 0], buff=0, color=NHAT, stroke_width=6)
        self.canh("^The matrix P, E from F, takes coordinates in F, ^and gives coordinates in E. Follow the little arrow. ^Its inverse goes back.",
                  F_, [E_, mt1, MathTex(r"P_{E\leftarrow F}", font_size=48).next_to(mt1, UP, 0.15)], [mt2, MathTex(r"P_{E\leftarrow F}^{-1}", font_size=44, color=NHAT).next_to(mt2, DOWN, 0.12)], td="Which way does it go?")
        self.canh("^What are its columns? Each vector of F, written in E.", FadeIn(MathTex(r"P_{E\leftarrow F} = \big[\;[f_1]_E \;\;\; [f_2]_E\;\big]", font_size=60).move_to([0, -1.9, 0])), nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("Way one: ^one small system per vector. ^{f₁|f one} is one {e₁|e one} plus one {e₂|e two}. ^{f₂|f two} is one {e₁|e one} plus two {e₂|e two}. ^Those are the columns.",
                  r"f_j = a\,e_1 + b\,e_2", r"(2,3) = 1(1,1) + 1(1,2)", r"(3,5) = 1(1,1) + 2(1,2)", (r"P_{E\leftarrow F} = " + mt("1 1; 1 2"), LUC), td="Way 1: vector by vector")
        M = MaTran([r.split() for r in "1 1 2 3;1 2 3 5".split(";")], [-3.2, 0.9, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("E", font_size=40, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("F", font_size=40, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("Way two solves both systems at once. ^Put E and F side by side, as columns. ^Row two minus row one. ^Row one minus row two. ^The left side is the identity, and the right side is P.",
                  [*self.xoa(), M, t], self.khu(M, 1, "R_2-R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 1 1"),
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*[M.o[i][j] for i in (0, 1) for j in (2, 3)]), color=LUC, buff=0.2, stroke_width=4)), FadeIn(MathTex(r"P_{E\leftarrow F}", font_size=54, color=LUC).move_to([1.0, 0.9, 0]))],
                  td="Way 2: reduce [E | F]", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now the second question. ^We know the coordinates in E, and want F. That is the backward direction, so we need the inverse. ^Its determinant is one, so just swap and change signs. ^The answer is one, two.",
                  r"[y]_F = P_{E\leftarrow F}^{-1}\,[y]_E", r"= " + mt("2 -1; -1 1") + cot(3, 5), (r"[y]_F = " + cot(1, 2), LUC), td="Go backwards")
        self.canh("^Check in the usual coordinates. Both descriptions give the same vector, eight, thirteen.",
                  r"3(1,1) + 5(1,2) = (8,13) = 1(2,3) + 2(3,5)\ \checkmark", nghi=1)
        self.nho([r"P_{E\leftarrow F} \text{ eats } F\text{-coordinates, returns } E\text{-coordinates}", r"[\,E \mid F\,] \to [\,I \mid P_{E\leftarrow F}\,]", r"P_{E\leftarrow F}\,P_{F\leftarrow G} = P_{E\leftarrow G}"],
                 "To recap. ^Read the arrow: coordinates in F go in, coordinates in E come out. ^Reduce E next to F. ^And to chain two changes, multiply: the inner letters cancel.")
        self.luyen([r"P_{E\leftarrow F} = " + mt("2 0; 0 3") + r",\quad P_{F\leftarrow G} = " + mt("1 1; 0 1")], "Find the matrix from G to E.", "Your turn. Find the matrix that goes from G to E.", 72)
