import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.3", ten="Coordinates of a vector in another basis",
    bia=("Coordinates in", "a new basis", "same arrow, new numbers", r"[v]_E = \begin{bmatrix}2\\3\end{bmatrix}"),
    mo_ta="The same vector has different coordinates in a different basis. See them on the grid, solve for them, start from the standard basis, and see why the order of the basis matters. Then one method for any size: reduce [E | v]. Also for polynomials, and back from coordinates to the vector.",
    luyen="E = {(1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 2)}. Find the coordinates of v = (4, 3, 1, 5).", dap_an="Put the basis in columns with v on the right. R₂ − R₁, R₃ − R₂ and R₄ − R₃ give d = 3, then c = −1, b = 2, a = 1. So [v]_E = (1, 2, −1, 3).",
    the="coordinates, basis, vector space, polynomials")


class Bai3_3(Bai):
    def construct(self):
        self.mo("Find the coordinates of v in the basis E", [r"E = \{(2,1),\,(-1,1)\},\qquad v = (1,5)"], "Coordinates depend on the basis you choose. Same arrow, different numbers. Let's find them.", 76)
        P = Phang(goc=(3.0, -2.4), u=0.85, x=(-3, 4.2), y=(-0.8, 5.6))
        g = VGroup()
        for k in range(-3, 7):
            for a, b in ((np.array([2, 1]), np.array([-1, 1])), (np.array([-1, 1]), np.array([2, 1]))):
                diem = []
                lo, hi = -99., 99.
                for i, (l, h) in enumerate((P.x, P.y)):
                    q = sorted(((l - k * a[i]) / b[i], (h - k * a[i]) / b[i]))
                    lo, hi = max(lo, q[0]), min(hi, q[1])
                if lo < hi:
                    g.add(Line(P.p(*(k * a + lo * b)), P.p(*(k * a + hi * b))))
        g.set_stroke(XANH, 2, 0.35).set_z_index(-5)
        v = P.vec(1, 5, LUC, "v", (0.3, 1, 0))
        s1, s2 = P.vec(1, 0, XANH, "s_1", (0.2, -1, 0)), P.vec(0, 1, DO, "s_2", (-1, 0, 0))
        di = VGroup(P.vec(1, 0, XANH, day=9), P.vec(0, 5, DO, tu=(1, 0), day=9))
        self.canh(
                  "^Start with the easiest basis: the standard basis. Its vectors are one, zero, and zero, one. ^To reach v, go one step right, and five steps up. ^So the coordinates are one, five. These are just the entries of v. There is nothing to solve. That is why the standard basis is so convenient.",
                  [P.hinh, v, s1, s2, r"S = \{(1,0),\,(0,1)\}"], [di, r"v = 1\,s_1 + 5\,s_2"], (r"[v]_S = " + cot(1, 5), LUC), td="The standard basis", nghi=0.8)
        self.canh("This is true in every {Rⁿ|R n}. ^Take a vector with entries {x₁|x one} up to {xₙ|x n}. ^It is {x₁|x one} times {s₁|s one}, plus the others, up to {xₙ|x n} times {sₙ|s n}. ^So its standard coordinates are the vector itself. When you write a vector as a column of numbers, you are already using the standard basis. ^In {Rⁿ|R n}, a vector and its standard coordinates are the same column. In any other basis, they are usually two different columns.",
                  r"~v = (x_1,\,\dots,\,x_n) \in \mathbb{R}^n", r"v = x_1 s_1 + \dots + x_n s_n", (r"[v]_S = v", LUC), (r"[v]_E \neq v \;\text{ in general}", DO), td="In Rⁿ, a vector is its coordinates", nghi=0.9)
        self.canh("But E has its own directions, ^and its own grid. ^How many steps of each reach the same v?",
                  lambda: [*self.xoa(), FadeOut(di), FadeOut(s1), FadeOut(s2), FadeIn(g), FadeIn(P.vec(2, 1, XANH, "e_1")), FadeIn(P.vec(-1, 1, DO, "e_2"))], r"v = a\,e_1 + b\,e_2", td="A different grid")
        self.canh("^Write it with numbers, one equation for each entry. {2a|Two a} minus b is one, and a plus b is five. ^Here, just add the two equations: {3a|three a} is six. So a is two, ^and b is three.",
                  r"a\begin{bmatrix}2\\1\end{bmatrix} + b\begin{bmatrix}-1\\1\end{bmatrix} = \begin{bmatrix}1\\5\end{bmatrix}", (r"3a = 6 \;\Rightarrow\; a = 2", XANH), (r"b = 5 - 2 = 3", DO), td="Solve for the coordinates")
        self.canh("^Check it on the grid. Two steps along {e₁|e one}, ^then three steps along {e₂|e two}. We land exactly on v. ^So the coordinates of v in E are two, three.",
                  P.vec(4, 2, XANH, day=9), P.vec(-3, 3, DO, tu=(4, 2), day=9), (r"[v]_E = " + cot(2, 3), LUC), nghi=0.9)
        self.het_hinh()

        # ----- Thứ tự của cơ sở, lỗi hay gặp -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.38)
        self.canh("Now, something important. A basis is an ordered list. ^Here is E: first {e₁|e one}, then {e₂|e two}. The coordinates of v are two, three. ^Swap the two vectors, and call it F. ^The vectors are the same, but the order is not. So F is a different basis. ^And v has different coordinates: three, two.",
                  (r"E = \{(2,1),\,(-1,1)\}:\quad v = 2e_1 + 3e_2 \;\Rightarrow\; [v]_E = (2,3)^T", XANH), (r"F = \{(-1,1),\,(2,1)\}", CAM), (r"\text{same vectors, new order} \;\Rightarrow\; F \neq E", MUC), (r"v = 3f_1 + 2f_2 \;\Rightarrow\; [v]_F = (3,2)^T", CAM), td="The order matters", nghi=0.9)
        self.het_hinh()

        # ----- Tổ hợp các cột = ma trận nhân cột hệ số -----
        yy, tex = 1.35, lambda t, x, m=MUC: MathTex(t, font_size=60, color=m).move_to([x, 1.35, 0])
        C1, C2 = MaTran([["2"], ["1"]], [-5.1, yy, 0], hang=0.95, vach=0), MaTran([["-1"], ["1"]], [-2.5, yy, 0], hang=0.95, vach=0)
        G, W = MaTran([["2", "-1"], ["1", "1"]], [0.35, yy, 0], cot=1.05, hang=0.95, vach=0), MaTran([["2"], ["3"]], [2.6, yy, 0], hang=0.95, vach=0)
        KQ = MaTran([["1"], ["5"]], [5.0, yy, 0], hang=0.95, vach=0)
        for M_, cs in ((C1, (XANH,)), (C2, (DO,)), (G, (XANH, DO)), (W, (TIM,)), (KQ, (LUC,))):
            for h_ in M_.o:
                for o_, c_ in zip(h_, cs):
                    o_.set_color(c_)
        h2, h3 = tex("2", -6.1, TIM), tex("3", -3.5, TIM)
        self.bang(-6.3, 12.4, -0.35, 50, 0.32)
        self.canh("There is a faster way to compute a combination of columns. ^Take two times {e₁|e one}, plus three times {e₂|e two}. ^Put the two vectors side by side, as the columns of a matrix. ^Put the weights, two and three, in one column. Then multiply. ^First row: four minus three is one. ^Second row: two plus three is five. ^So a combination of columns is a matrix times the column of weights.",
                  [FadeIn(m) for m in (h2, C1, tex("+", -4.0), h3, C2)], [FadeIn(tex("=", -1.4)), FadeIn(G.ngoac), *[TransformFromCopy(C_.o[r][0], G.o[r][c]) for c, C_ in enumerate((C1, C2)) for r in (0, 1)]],
                  [FadeIn(W.ngoac), TransformFromCopy(h2, W.o[0][0]), TransformFromCopy(h3, W.o[1][0])], [FadeIn(tex("=", 3.8)), FadeIn(KQ.ngoac), FadeIn(KQ.o[0][0]), r"2\cdot2 + (-1)\cdot3 = 1"], [FadeIn(KQ.o[1][0]), r"1\cdot2 + 1\cdot3 = 5"],
                  (r"a\,e_1 + b\,e_2 = \left[\,e_1\;\;e_2\,\right]" + cot("a", "b"), LUC), td="A combination is a product", nghi=0.9, lau=1.2)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.36)
        self.canh("The weights are exactly the coordinates. ^So, with the basis vectors as the columns of E, the vector is E times its coordinates. ^Try it in three dimensions. The coordinates are one, two, negative one. ^One product, and you have the vector: three, four, zero.",
                  (r"~v = E\,[v]_E", LUC), r"E = " + mt("1 1 0; 1 2 1; 0 1 2") + r",\quad [v]_E = " + cot(1, 2, -1), r"v = " + mt("1 1 0; 1 2 1; 0 1 2") + cot(1, 2, -1) + r" = \begin{bmatrix}1 + 2 + 0\\ 1 + 4 - 1\\ 0 + 2 - 2\end{bmatrix} = " + cot(3, 4, 0), td="From coordinates to the vector", nghi=0.9)
        self.het_hinh()

        # ----- Kỹ thuật chung: khử [E | v] -----
        M = MaTran([r.split() for r in "1 1 0 3;1 2 1 7;0 1 2 7".split(";")], [-3.7, -0.3, 0], cot=1.1, hang=1.05, vach=3)
        t = VGroup(*[MathTex(x, font_size=40, color=m).move_to(M.cho(0, k) + UP * 0.92) for k, (x, m) in enumerate((("e_1", XANH), ("e_2", DO), ("e_3", CAM), ("v", LUC)))])
        self.canh("^Now the other direction. We know v, and want its coordinates. So solve E times the unknown column equals v. Basis vectors in columns, and v on the right. In the order of the basis. ^Row two minus row one. ^Row three minus row two. ^We have the echelon form. Now go back up.",
                  [M, t, FadeIn(MathTex(r"E = \{(1,1,0),\,(1,2,1),\,(0,1,2)\},\quad v = (3,7,7)", font_size=46).move_to([-6.3, 2.45, 0], aligned_edge=LEFT))], self.khu(M, 1, "R_2-R_1", "0 1 1 4"), self.khu(M, 2, "R_3-R_2", "0 0 1 3"), lambda: [FadeOut(M.nhan), M.tru(0, 0), M.tru(1, 1), M.tru(2, 2)], td="Any size: reduce [E | v]")
        self.bang(x=0.8, rong=6.0, y=1.55, co=50, buff=0.32)
        self.canh("^Row three: c is three. ^Row two: b plus three is four, so b is one. ^Row one: a plus one is three, so a is two. ^There is a pivot in every column, so there is only one answer. That is why coordinates make sense.",
                  (r"c = 3", CAM), (r"b + 3 = 4 \;\Rightarrow\; b = 1", DO), (r"a + 1 = 3 \;\Rightarrow\; a = 2", XANH), (r"[v]_E = (2,\,1,\,3)^T", LUC), nghi=0.8)
        self.canh("Quick check: ^two of the first, plus one of the second, plus three of the third. That gives three, seven, seven.",
                  (r"2e_1 + e_2 + 3e_3 = (3,7,7)\ \checkmark", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.3)
        self.canh("Other spaces have a standard basis too. ^In three dimensions, you read the three entries. ^For polynomials of degree at most two, take {x²|x squared}, x, and one, and read the coefficients. ^For two by two matrices, read the four entries, row by row. ^But watch the order again. If you list the basis as one, x, {x²|x squared}, the same f has coordinates eight, three, two.",
                  r"\mathbb{R}^3:\;\; v = (3,7,7) \;\Rightarrow\; [v]_S = (3,\,7,\,7)^T", (r"S = \{x^2,\, x,\, 1\}:\;\; f = 2x^2 + 3x + 8 \;\Rightarrow\; [f]_S = (2,\,3,\,8)^T", XANH), (r"M_{2\times2}:\;\; A = " + mt("1 2; 3 4") + r" \;\Rightarrow\; [A]_S = (1,\,2,\,3,\,4)^T", CAM), (r"T = \{1,\, x,\, x^2\}:\;\; [f]_T = (8,\,3,\,2)^T", DO), td="Standard bases: just read", nghi=0.9)
        self.canh("Now take a polynomial, in a basis that is not standard. ^Here is the basis, and the polynomial f.",
                  [r"~E = \{x^2+1,\;\; x+1,\;\; 1\}", r"f = 2x^2 + 3x + 8"], td="A polynomial in another basis")
        self.canh("^You could write a three by three system. ^But look: only the first one contains {x²|x squared}. So a is two. ^Only the second contains x. So b is three. ^The constants: two plus three plus c is eight. So c is three.",
                  r"f = a(x^2+1) + b(x+1) + c", (r"x^2:\;\; a = 2", XANH), (r"x:\;\; b = 3", DO), [(r"1:\;\; a + b + c = 8 \;\Rightarrow\; c = 3", CAM)])
        self.canh("^The coordinates are two, three, three. ^Always match the coefficient that involves only one unknown first.", (r"[f]_E = (2,\,3,\,3)^T", LUC), None, nghi=0.8)
        self.het_hinh()
        N = MaTran([r.split() for r in "1 0 0 2;0 1 0 3;1 1 1 8".split(";")], [-3.7, 0.3, 0], cot=1.35, hang=1.05, vach=3)
        tn = VGroup(*[MathTex(x, font_size=36, color=m).move_to(N.cho(0, k) + UP * 0.95) for k, (x, m) in enumerate(((r"x^2{+}1", XANH), (r"x{+}1", DO), ("1", CAM), ("f", LUC)))])
        self.bang(x=1.2, rong=5.4, y=1.6, co=50, buff=0.4)
        self.canh("The standard basis helps here too. ^Write every polynomial as a column of its coefficients. Now it is the same reduction as before. ^Row three minus row one, minus row two. ^The left side is the identity, and the coordinates are on the right: two, three, three.",
                  [N, tn], self.khu(N, 2, "R_3-R_1-R_2", "0 0 1 3"), lambda: [FadeOut(N.nhan), Create(SurroundingRectangle(VGroup(*[N.o[r][3] for r in range(3)]), color=LUC, buff=0.16, stroke_width=4)), (r"[f]_E = (2,\,3,\,3)^T", LUC)], td="Polynomials as columns", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.3)
        self.canh("And from coordinates back to a polynomial: multiply again. ^The columns are the coefficients of the basis polynomials. The coordinates of g are one, negative two, four. ^The product is one, negative two, three. ^Read the coefficients: {x²|x squared} minus {2x|two x} plus three.",
                  r"E = \{x^2+1,\;\; x+1,\;\; 1\},\quad [g]_E = (1,\,-2,\,4)^T", r"[g]_S = " + mt("1 0 0; 0 1 0; 1 1 1") + cot(1, -2, 4) + " = " + cot(1, -2, 3), (r"g = x^2 - 2x + 3", LUC), td="Back to the polynomial", nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.45)
        self.canh("Here is the summary. One equation does everything. ^The vector is E times its coordinates, with the basis in the columns of E, in order. ^If you know the coordinates, multiply. ^If you know the vector, solve the system: reduce E with v on the right.",
                  (r"v = E\,[v]_E", LUC), (r"[v]_E \to v:\;\; \text{multiply } E\,[v]_E", CAM), (r"v \to [v]_E:\;\; [\,E \mid v\,] \;\xrightarrow{\text{ERO}}\; [\,I \mid [v]_E\,]", XANH), td="Summary: both directions", nghi=1)
        self.nho([r"v = a\,e_1 + b\,e_2 = E\,[v]_E", r"\text{Standard basis: just read. In } \mathbb{R}^n,\; [v]_S = v", r"\text{New order} \to \text{new basis} \to \text{new coordinates}", r"\text{Any other basis: reduce } [\,E \mid v\,]"],
                 "To recap. ^Coordinates are the weights of the basis vectors, so v is E times its coordinates. ^In the standard basis, just read them. In {Rⁿ|R n}, they are the vector itself. ^Change the order, and you get a new basis, with new coordinates. ^For any other basis, solve the system.")
        self.luyen([r"E = \{(1,1,0,0),\,(0,1,1,0),\,(0,0,1,1),\,(1,0,0,2)\}", r"v = (4,3,1,5)"], "Find the coordinates of v in E.", "Your turn, in four dimensions. Find the coordinates of v in this basis.", 72)
