import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.4", ten="Change of basis matrix without the confusion",
    bia=("Change of", "basis", "which way does it go?", r"[v]_E = P_{F\to E}\,[v]_F"),
    mo_ta="Start from the standard basis, where coordinates are just read. Call it I. The matrix P(E→I) has the basis vectors as columns. From there, build P(F→E) step by step: a combination of columns is a matrix times coordinates, then transition times transition times coordinates. Compute it with an inverse, or with one row reduction, and always know its direction. Then chain three bases, and recover an unknown basis.",
    luyen="P(F→E) = [1 1 0; 0 1 1; 0 0 1] and P(F→G) = [1 0 0; 1 1 0; 0 0 1]. Find P(G→E).", dap_an="P(G→F) is the inverse of P(F→G): [1 0 0; −1 1 0; 0 0 1]. So P(G→E) = P(F→E) P(G→F) = [0 1 0; −1 1 1; 0 0 1].",
    the="change of basis, transition matrix, coordinates")


class Bai3_4(Bai):
    def construct(self):
        self.mo("Find the change of basis matrix", [r"E = \{(1,1),(1,2)\},\quad F = \{(2,3),(3,5)\}", r"P_{F\to E} = \;?\qquad [y]_E = (3,5)^T \;\Rightarrow\; [y]_F = \;?"],
                "Two bases of the plane. We want a matrix that translates coordinates from one to the other. The hard part is remembering which way it goes.", 66)

        # ----- 1. Cơ sở chính tắc -----
        P = Phang(goc=(2.6, -1.9), u=0.95, x=(-0.8, 4.2), y=(-0.6, 3.6))
        w = P.vec(3, 2, LUC, "v", (0.3, 1, 0))
        s1, s2 = P.vec(1, 0, XANH, "i_1", (0.2, -1, 0)), P.vec(0, 1, DO, "i_2", (-1, 0, 0))
        di = VGroup(P.vec(3, 0, XANH, day=9), P.vec(0, 2, DO, tu=(3, 0), day=9))
        self.bang(-6.3, 6.4, 2.2, 52, 0.36)
        self.canh("Start with the easiest basis: the standard basis. ^Call it I. Its vectors are one, zero, and zero, one. ^To reach v, go three steps right, and two steps up. ^So the coordinates are three, two: the entries of v. There is nothing to solve. ^This is true in every {Rⁿ|R n}. The standard coordinates of v are v itself.",
                  [P.hinh, w, s1, s2, r"I = \{(1,0),\,(0,1)\}"], [di, r"v = (3,2) = 3\,i_1 + 2\,i_2"], (r"[v]_I = " + cot(3, 2), LUC), (r"\text{in } \mathbb{R}^n:\quad [v]_I = v", LUC), td="The standard basis", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.4)
        self.canh("Other spaces have a standard basis too. ^For polynomials of degree at most two, take {x²|x squared}, x, and one. Just read the coefficients. ^For two by two matrices, read the entries, row by row. ^As always, keep the order. With one, x, {x²|x squared}, the same f gives eight, three, two.",
                  (r"I = \{x^2,\, x,\, 1\}:\;\; f = 2x^2 + 3x + 8 \;\Rightarrow\; [f]_I = (2,\,3,\,8)^T", XANH), (r"M_{2\times2}:\;\; A = " + mt("1 2; 3 4") + r" \;\Rightarrow\; [A]_I = (1,\,2,\,3,\,4)^T", CAM), (r"T = \{1,\, x,\, x^2\}:\;\; [f]_T = (8,\,3,\,2)^T", DO), td="Just read the coordinates", nghi=0.9)
        self.het_hinh()

        # ----- 2. Từ E về cơ sở chính tắc -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.4)
        self.canh("Now a basis E. ^Take a vector v, with coordinates a and b in E. So v is a combination of {e₁|e one} and {e₂|e two}. ^A combination of columns is a matrix times a column. The basis vectors are the columns, and a and b go in the column. ^So v is the matrix of basis vectors, times the coordinates of v in E. ^But v is also its own coordinates in I. So this matrix goes from E to I. Call it P, from E to I. There is nothing to compute: just write the basis in columns.",
                  r"v = a\,e_1 + b\,e_2 = a" + cot(1, 1) + r" + b" + cot(1, 2), (r"= " + mt("1 1; 1 2") + cot("a", "b"), XANH), (r"= \left[\,e_1\;\;e_2\,\right]\,[v]_E", XANH), (r"[v]_I = P_{E\to I}\,[v]_E,\qquad P_{E\to I} = \left[\,e_1\;\;e_2\,\right] = " + mt("1 1; 1 2"), LUC), td="From E to the standard basis I", nghi=1)
        self.canh("Try it with numbers. ^Take the vector y, with coordinates three, five in E. Three times the first column, plus five times the second. That is eight, thirteen.",
                  r"~[y]_E = " + cot(3, 5) + r":\quad y = " + mt("1 1; 1 2") + cot(3, 5) + r" = 3" + cot(1, 1) + r" + 5" + cot(1, 2) + " = " + cot(8, 13), nghi=1)
        self.canh("It works for polynomials too. ^Take this basis, and a polynomial g with coordinates one, negative two, four. ^Write each basis polynomial as a column of its coefficients, and multiply. ^Now read the answer: {x²|x squared} minus {2x|two x} plus three.",
                  r"~E = \{x^2+1,\;\; x+1,\;\; 1\},\quad [g]_E = (1,\,-2,\,4)^T", r"[g]_I = P_{E\to I}\,[g]_E = " + mt("1 0 0; 0 1 0; 1 1 1") + cot(1, -2, 4) + " = " + cot(1, -2, 3), (r"g = x^2 - 2x + 3", LUC), td="The same for polynomials", nghi=0.9)
        self.het_hinh()

        # ----- 3. Từ F sang E đi qua I -----
        yh = 1.0
        hop = lambda x, t, m: VGroup(RoundedRectangle(corner_radius=0.2, width=2.3, height=1.2, color=m, stroke_width=4, fill_color=GIAY, fill_opacity=1), MathTex(t, font_size=54, color=m)).move_to([x, yh, 0])
        F_, I_, E_ = hop(-5.0, "[v]_F", DO), hop(0, "[v]_I", MUC), hop(5.0, "[v]_E", XANH)
        ten = lambda a, b, t, m, d: VGroup(Arrow([a, yh, 0], [b, yh, 0], buff=0, color=m, stroke_width=6), MathTex(t, font_size=46, color=m).move_to([(a + b) / 2, yh + d, 0]))
        m1, m2 = ten(-3.75, -1.25, r"P_{F\to I}", DO, 0.5), ten(1.25, 3.75, r"P_{I\to E}", XANH, 0.5)
        cong = CurvedArrow([-5.0, yh - 0.7, 0], [5.0, yh - 0.7, 0], angle=0.75, color=LUC, stroke_width=6)
        self.canh("Now two bases, E and F. We want to go from F to E. ^Start with coordinates in F. ^P from F to I brings us to the standard basis. ^P from I to E brings us to E. ^Do both steps at once, and you have the change of basis matrix, P from F to E. ^The matrix that acts first is on the right. ^Read the small arrow: coordinates in F go in, coordinates in E come out.",
                  FadeIn(F_), [m1, FadeIn(I_)], [m2, FadeIn(E_)], [Create(cong), FadeIn(MathTex(r"P_{F\to E}", font_size=54, color=LUC).move_to([0, yh - 2.05, 0]))],
                  FadeIn(MathTex(r"P_{F\to E} = P_{I\to E}\,P_{F\to I}", font_size=54, color=LUC).move_to([-3.3, -2.5, 0])), FadeIn(MathTex(r"[v]_E = P_{F\to E}\,[v]_F", font_size=54).move_to([3.4, -2.5, 0])), td="From F to E", nghi=1)
        self.het_hinh()

        # ----- 3b. Xây từng bước, bằng số -----
        self.bang(-6.3, 12.4, 2.3, 48, 0.3)
        self.canh("Let's build it step by step, with our two bases. ^Start with v, and its coordinates c and d in F. v is a combination of {f₁|f one} and {f₂|f two}. ^That is a matrix times coordinates: the vectors of F in columns. This is P from F to I. ^Now we need the coordinates of v in E. So multiply by the transition from I to E. ^Replace v. The coordinates in E are: transition, times transition, times the coordinates in F.",
                  r"v = c\,f_1 + d\,f_2 = c" + cot(2, 3) + r" + d" + cot(3, 5) + r" = " + mt("2 3; 3 5") + cot("c", "d"), (r"v = \left[\,f_1\;\;f_2\,\right]\,[v]_F = P_{F\to I}\,[v]_F", DO), (r"[v]_E = P_{I\to E}\;v", XANH), (r"[v]_E = P_{I\to E}\;P_{F\to I}\;[v]_F", LUC), td="Build it step by step", nghi=1)
        self.canh("Now find the numbers. ^We know P from E to I: the vectors of E in columns. Going the other way is the inverse. ^The determinant is two minus one: one. So swap the diagonal, and change the other two signs. ^Then multiply. Transition from I to E, on the left, and the vectors of F, on the right.",
                  (r"~P_{I\to E} = P_{E\to I}^{-1} = " + mt("1 1; 1 2") + r"^{-1}", XANH), (r"P_{I\to E} = " + mt("2 -1; -1 1"), XANH), r"P_{F\to E} = P_{I\to E}\,P_{F\to I} = " + mt("2 -1; -1 1") + mt("2 3; 3 5"), td="Way 1: inverse, then multiply", nghi=0.8)
        self.canh("Multiply one column at a time. ^The first column of F is two, three. Take two times the first column, plus three times the second. That gives one, one. ^The second is three, five. Three times the first column, plus five times the second, gives one, two. ^Put them side by side. This is P from F to E.",
                  (r"~" + mt("2 -1; -1 1") + cot(2, 3) + r" = 2" + cot(2, -1) + r" + 3" + cot(-1, 1) + r" = " + cot(1, 1) + r" = [f_1]_E", XANH), (mt("2 -1; -1 1") + cot(3, 5) + r" = 3" + cot(2, -1) + r" + 5" + cot(-1, 1) + r" = " + cot(1, 2) + r" = [f_2]_E", DO), (r"P_{F\to E} = " + mt("1 1; 1 2"), LUC), td="Way 1: one column at a time", nghi=1)
        self.het_hinh()

        # ----- 4. Tính bằng cách khử [P_{E→I} | P_{F→I}] -----
        M = MaTran([r.split() for r in "1 1 2 3;1 2 3 5".split(";")], [-3.2, 0.9, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex(r"P_{E\to I}", font_size=40, color=XANH).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex(r"P_{F\to I}", font_size=40, color=DO).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("Way two does both steps at once, without finding the inverse first. It saves time when the matrices are three by three. ^Put the vectors of E on the left, and the vectors of F on the right, as columns. These are the two matrices to I. Reduce the left side to the identity matrix. ^Row two minus row one. ^Row one minus row two. ^These moves multiply both sides by the inverse of the left matrix. So the right side is now P from F to E. The same answer.",
                  [M, t], self.khu(M, 1, "R_2-R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 1 1"),
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*[M.o[i][j] for i in (0, 1) for j in (2, 3)]), color=LUC, buff=0.2, stroke_width=4)), FadeIn(MathTex(r"= P_{F\to E}", font_size=54, color=LUC).move_to([1.6, 0.9, 0]))],
                  td="Way 2: row reduction", nghi=0.9)
        self.bang(-6.3, 12.4, -0.9, 50, 0.3)
        self.canh("What do the columns say? ^The first column is one, one. So {f₁|f one} is {e₁|e one} plus {e₂|e two}. ^The second column is one, two. So {f₂|f two} is {e₁|e one} plus two {e₂|e two}. ^The columns of P are the vectors of F, written in the basis E.",
                  r"f_1 = 1\,(1,1) + 1\,(1,2) = (2,3)\ \checkmark", r"f_2 = 1\,(1,1) + 2\,(1,2) = (3,5)\ \checkmark", (r"P_{F\to E} = \big[\,[f_1]_E \;\; [f_2]_E\,\big]", LUC), nghi=1)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now the second question. ^We know the coordinates in E, and want F. That is the backward direction, so we need the inverse. ^Its determinant is one, so just swap and change signs. ^The answer is one, two.",
                  r"[y]_F = P_{F\to E}^{-1}\,[y]_E", r"= " + mt("2 -1; -1 1") + cot(3, 5), (r"[y]_F = " + cot(1, 2), LUC), td="Go backwards: the inverse")
        self.canh("^Check in the usual coordinates. Both descriptions give the same vector, eight, thirteen.",
                  r"3(1,1) + 5(1,2) = (8,13) = 1(2,3) + 2(3,5)\ \checkmark", nghi=1)
        self.canh("Next type: three bases. ^You know the coordinates in G, and want the ones in E. Both arrows start from F. ^So go back from G to F first. You don't need an inverse, just solve this small system. b is one, so a is two. ^Then go forward to E: five, three.",
                  r"~P_{F\to E} = " + mt("2 1; 1 1") + r",\;\; P_{F\to G} = " + mt("1 1; 0 1") + r",\;\; [v]_G = " + cot(3, 1), (mt("1 1; 0 1") + r"[v]_F = " + cot(3, 1) + r"\;\Rightarrow\; [v]_F = " + cot(2, 1), XANH),
                  (r"[v]_E = " + mt("2 1; 1 1") + cot(2, 1) + "=" + cot(5, 3), LUC), td="Three bases", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.38)
        self.canh("Last type: you know the basis F and the matrix P from F to E, and want the basis E. ^The vectors of E are the columns of P from E to I. ^To go from E to I, go from E to F first, then from F to I. ^From E to F is the inverse of the given matrix. Multiply. ^The columns of the answer are {e₁|e one} and {e₂|e two}.",
                  r"P_{F\to I} = " + mt("3 2; 4 3") + r",\quad P_{F\to E} = " + mt("2 1; 1 1"), (r"P_{E\to I} = P_{F\to I}\,P_{E\to F} = P_{F\to I}\,P_{F\to E}^{-1}", XANH), r"= " + mt("3 2; 4 3") + mt("1 -1; -1 2") + " = " + mt("1 1; 1 2"),
                  (r"e_1 = (1,1),\quad e_2 = (1,2)", LUC), td="Find the basis E", nghi=0.9)
        self.nho([r"v = [\,e_1\;\;e_2\,]\,[v]_E = P_{E\to I}\,[v]_E", r"[v]_E = P_{I\to E}\;v,\qquad P_{I\to E} = P_{E\to I}^{-1}", r"[v]_E = P_{I\to E}\;P_{F\to I}\;[v]_F,\quad \text{first step on the right}", r"[\,P_{E\to I} \mid P_{F\to I}\,] \xrightarrow{\text{ERO}} [\,\text{identity} \mid P_{F\to E}\,]"],
                 "To recap. ^A vector is the matrix of basis vectors, times its coordinates. That matrix goes from E to I. ^To find the coordinates, use the inverse: from I to E. ^From F to E: transition, times transition, times coordinates. The first step is on the right. ^Or do it all at once, with row reduction.")
        self.luyen([r"P_{F\to E} = " + mt("1 1 0; 0 1 1; 0 0 1") + r",\quad P_{F\to G} = " + mt("1 0 0; 1 1 0; 0 0 1")], "Find the matrix from G to E. Check the arrows first.", "Your turn, with three by three matrices. Find the matrix that goes from G to E. Check the arrows first: one of them points the wrong way.", 72)
