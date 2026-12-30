import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.4", ten="Change of basis matrix without the confusion",
    bia=("Change of", "basis", "which way does it go?", r"[v]_E = P_{E\leftarrow F}\,[v]_F"),
    mo_ta="Start from the standard basis, where coordinates are just read. The matrix E takes E-coordinates to standard coordinates. From there, build the matrix from F to E, compute it by reducing [E | F], and always know its direction. Then chain three bases, and recover an unknown basis.",
    luyen="P(E←F) = [1 1 0; 0 1 1; 0 0 1] and P(G←F) = [1 0 0; 1 1 0; 0 0 1]. Find P(E←G).", dap_an="P(F←G) is the inverse of P(G←F): [1 0 0; −1 1 0; 0 0 1]. So P(E←G) = P(E←F) P(F←G) = [0 1 0; −1 1 1; 0 0 1].",
    the="change of basis, transition matrix, coordinates")


class Bai3_4(Bai):
    def construct(self):
        self.mo("Find the change of basis matrix", [r"E = \{(1,1),(1,2)\},\quad F = \{(2,3),(3,5)\}", r"P_{E\leftarrow F} = \;?\qquad [y]_E = (3,5)^T \;\Rightarrow\; [y]_F = \;?"],
                "Two bases of the plane. We want a matrix that translates coordinates from one to the other. The hard part is remembering which way it goes.", 66)

        # ----- 1. Cơ sở chính tắc -----
        P = Phang(goc=(2.6, -1.9), u=0.95, x=(-0.8, 4.2), y=(-0.6, 3.6))
        w = P.vec(3, 2, LUC, "v", (0.3, 1, 0))
        s1, s2 = P.vec(1, 0, XANH, "s_1", (0.2, -1, 0)), P.vec(0, 1, DO, "s_2", (-1, 0, 0))
        di = VGroup(P.vec(3, 0, XANH, day=9), P.vec(0, 2, DO, tu=(3, 0), day=9))
        self.bang(-6.3, 6.4, 2.2, 52, 0.36)
        self.canh("Start with the easiest basis: the standard basis. ^Its vectors are one, zero, and zero, one. ^To reach v, go three steps right, and two steps up. ^So the coordinates are three, two: the entries of v. There is nothing to solve. ^This is true in every {Rⁿ|R n}. The standard coordinates of v are v itself.",
                  [P.hinh, w, s1, s2, r"S = \{(1,0),\,(0,1)\}"], [di, r"v = (3,2) = 3\,s_1 + 2\,s_2"], (r"[v]_S = " + cot(3, 2), LUC), (r"\text{in } \mathbb{R}^n:\quad [v]_S = v", LUC), td="The standard basis", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.4)
        self.canh("Other spaces have a standard basis too. ^For polynomials of degree at most two, take {x²|x squared}, x, and one. Just read the coefficients. ^For two by two matrices, read the entries, row by row. ^As always, keep the order. With one, x, {x²|x squared}, the same f gives eight, three, two.",
                  (r"S = \{x^2,\, x,\, 1\}:\;\; f = 2x^2 + 3x + 8 \;\Rightarrow\; [f]_S = (2,\,3,\,8)^T", XANH), (r"M_{2\times2}:\;\; A = " + mt("1 2; 3 4") + r" \;\Rightarrow\; [A]_S = (1,\,2,\,3,\,4)^T", CAM), (r"T = \{1,\, x,\, x^2\}:\;\; [f]_T = (8,\,3,\,2)^T", DO), td="Just read the coordinates", nghi=0.9)
        self.het_hinh()

        # ----- 2. Từ E về cơ sở chính tắc -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.4)
        self.canh("In the last lesson, we went from coordinates back to the vector. ^Put the basis vectors in the columns of a matrix E. Then v is E times its coordinates in E. ^But v is also its own standard coordinates. ^So the matrix E takes coordinates in E, and gives standard coordinates. There is nothing to compute: just write the basis in columns. ^For example, take three, five in our basis E. The vector is eight, thirteen.",
                  r"v = \left[\,e_1\;\;e_2\,\right]\,[v]_E = E\,[v]_E", (r"[v]_S = E\,[v]_E", LUC), (r"P_{S\leftarrow E} = E = " + mt("1 1; 1 2"), XANH), r"[y]_S = " + mt("1 1; 1 2") + cot(3, 5) + " = " + cot(8, 13), td="From E to the standard basis", nghi=0.9)
        self.canh("It works for polynomials too. ^Take this basis, and a polynomial g with coordinates one, negative two, four. ^Write each basis polynomial as a column of its coefficients, and multiply. ^Now read the answer: {x²|x squared} minus {2x|two x} plus three.",
                  r"~E = \{x^2+1,\;\; x+1,\;\; 1\},\quad [g]_E = (1,\,-2,\,4)^T", r"[g]_S = " + mt("1 0 0; 0 1 0; 1 1 1") + cot(1, -2, 4) + " = " + cot(1, -2, 3), (r"g = x^2 - 2x + 3", LUC), td="The same for polynomials", nghi=0.9)
        self.het_hinh()

        # ----- 3. Từ F sang E đi qua S -----
        yh = 1.0
        hop = lambda x, t, m: VGroup(RoundedRectangle(corner_radius=0.2, width=2.3, height=1.2, color=m, stroke_width=4, fill_color=GIAY, fill_opacity=1), MathTex(t, font_size=54, color=m)).move_to([x, yh, 0])
        F_, S_, E_ = hop(-5.0, "[v]_F", DO), hop(0, "[v]_S", MUC), hop(5.0, "[v]_E", XANH)
        ten = lambda a, b, t, m, d: VGroup(Arrow([a, yh, 0], [b, yh, 0], buff=0, color=m, stroke_width=6), MathTex(t, font_size=50, color=m).move_to([(a + b) / 2, yh + d, 0]))
        m1, m2 = ten(-3.75, -1.25, "F", DO, 0.5), ten(1.25, 3.75, "E^{-1}", XANH, 0.5)
        cong = CurvedArrow([-5.0, yh - 0.7, 0], [5.0, yh - 0.7, 0], angle=0.75, color=LUC, stroke_width=6)
        self.canh("Now two bases, E and F. We want to go from F to E. ^Start with coordinates in F. ^The matrix F brings us to the standard basis. ^The matrix E goes from E to the standard basis. We want the opposite direction, so use its inverse. ^Do both steps at once, and you have the change of basis matrix, P, E from F. ^The matrix that acts first is on the right. ^Read the small arrow: coordinates in F go in, coordinates in E come out.",
                  FadeIn(F_), [m1, FadeIn(S_)], [m2, FadeIn(E_)], [Create(cong), FadeIn(MathTex(r"P_{E\leftarrow F}", font_size=54, color=LUC).move_to([0, yh - 2.05, 0]))],
                  FadeIn(MathTex(r"P_{E\leftarrow F} = E^{-1}F", font_size=58, color=LUC).move_to([-3.2, -2.5, 0])), FadeIn(MathTex(r"[v]_E = P_{E\leftarrow F}\,[v]_F", font_size=58).move_to([3.2, -2.5, 0])), td="From F to E", nghi=1)
        self.het_hinh()

        # ----- 4. Tính bằng cách khử [E | F] -----
        M = MaTran([r.split() for r in "1 1 2 3;1 2 3 5".split(";")], [-3.2, 0.9, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("E", font_size=40, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("F", font_size=40, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("You do not have to find the inverse first. ^Put E on the left and F on the right, as columns. Reduce the left side to the identity. ^Row two minus row one. ^Row one minus row two. ^These moves multiply both sides by E inverse. So the right side is now E inverse F. That is P.",
                  [M, t], self.khu(M, 1, "R_2-R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 1 1"),
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*[M.o[i][j] for i in (0, 1) for j in (2, 3)]), color=LUC, buff=0.2, stroke_width=4)), FadeIn(MathTex(r"= P_{E\leftarrow F}", font_size=54, color=LUC).move_to([1.6, 0.9, 0]))],
                  td="Compute it: reduce [E | F]", nghi=0.9)
        self.bang(-6.3, 12.4, -0.9, 50, 0.3)
        self.canh("What do the columns say? ^The first column is one, one. So {f₁|f one} is {e₁|e one} plus {e₂|e two}. ^The second column is one, two. So {f₂|f two} is {e₁|e one} plus two {e₂|e two}. ^The columns of P are the vectors of F, written in the basis E.",
                  r"f_1 = 1\,(1,1) + 1\,(1,2) = (2,3)\ \checkmark", r"f_2 = 1\,(1,1) + 2\,(1,2) = (3,5)\ \checkmark", (r"P_{E\leftarrow F} = \big[\,[f_1]_E \;\; [f_2]_E\,\big]", LUC), nghi=1)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now the second question. ^We know the coordinates in E, and want F. That is the backward direction, so we need the inverse. ^Its determinant is one, so just swap and change signs. ^The answer is one, two.",
                  r"[y]_F = P_{E\leftarrow F}^{-1}\,[y]_E", r"= " + mt("2 -1; -1 1") + cot(3, 5), (r"[y]_F = " + cot(1, 2), LUC), td="Go backwards: the inverse")
        self.canh("^Check in the usual coordinates. Both descriptions give the same vector, eight, thirteen.",
                  r"3(1,1) + 5(1,2) = (8,13) = 1(2,3) + 2(3,5)\ \checkmark", nghi=1)
        self.canh("Next type: three bases. ^You know the coordinates in G, and want the ones in E. Both matrices start from F. ^So go back from G to F first. You don't need an inverse, just solve this small system. b is one, so a is two. ^Then go forward to E: five, three.",
                  r"~P_{E\leftarrow F} = " + mt("2 1; 1 1") + r",\;\; P_{G\leftarrow F} = " + mt("1 1; 0 1") + r",\;\; [v]_G = " + cot(3, 1), (mt("1 1; 0 1") + r"[v]_F = " + cot(3, 1) + r"\;\Rightarrow\; [v]_F = " + cot(2, 1), XANH),
                  (r"[v]_E = " + mt("2 1; 1 1") + cot(2, 1) + "=" + cot(5, 3), LUC), td="Three bases", nghi=0.9)
        self.canh("Last type: you know F and the matrix, and want the basis E. ^The columns of P say how to build F from E. In matrices, F equals E times P. ^So E is F times P inverse. ^The columns of the answer are {e₁|e one} and {e₂|e two}.",
                  r"~F = E\,P_{E\leftarrow F},\quad F = " + mt("3 2; 4 3") + r",\quad P_{E\leftarrow F} = " + mt("2 1; 1 1"), r"E = F\,P^{-1} = " + mt("3 2; 4 3") + mt("1 -1; -1 2") + "=" + mt("1 1; 1 2"),
                  (r"e_1 = (1,1),\quad e_2 = (1,2)", LUC), td="Find the basis E", nghi=0.9)
        self.nho([r"\text{Standard basis: just read. In } \mathbb{R}^n,\; [v]_S = v", r"P_{S\leftarrow E} = E \text{, the basis vectors as columns}", r"P_{E\leftarrow F} = E^{-1}F:\quad [\,E \mid F\,] \to [\,I \mid P_{E\leftarrow F}\,]", r"P_{E\leftarrow F}\,P_{F\leftarrow G} = P_{E\leftarrow G}"],
                 "To recap. ^In the standard basis, just read the coordinates. ^The matrix E goes from E to the standard basis. ^To go from F to E, reduce E next to F. ^To chain two changes, multiply: the inner letters cancel.")
        self.luyen([r"P_{E\leftarrow F} = " + mt("1 1 0; 0 1 1; 0 0 1") + r",\quad P_{G\leftarrow F} = " + mt("1 0 0; 1 1 0; 0 0 1")], "Find the matrix from G to E. Check the arrows first.", "Your turn, with three by three matrices. Find the matrix that goes from G to E. Check the arrows first: one of them points the wrong way.", 72)
