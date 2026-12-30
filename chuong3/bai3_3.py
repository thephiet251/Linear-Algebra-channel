import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.3", ten="Coordinates of a vector in another basis",
    bia=("Coordinates in", "a new basis", "same arrow, new numbers", r"[v]_E = \begin{bmatrix}2\\3\end{bmatrix}"),
    mo_ta="The coordinates of a vector are the weights of the basis vectors. See them on the grid, start from the standard basis, and see why the order matters. Then compute the vector with one product: vectors in columns with the weights on the right, or take the transpose, with vectors in rows and the weights on the left. Also for polynomials.",
    luyen="E = {(1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 2)} and [v]_E = (1, 2, −1, 3). Find v with one product. Then write the same product with rows.", dap_an="Put the basis in the columns of E and multiply by the column (1, 2, −1, 3): v = (4, 3, 1, 5). With rows: the row [1 2 −1 3] times the matrix whose rows are the basis vectors gives [4 3 1 5].",
    the="coordinates, basis, vector space, polynomials")


class Bai3_3(Bai):
    def construct(self):
        self.mo("Find v from its coordinates in E", [r"E = \{(2,1),\,(-1,1)\},\qquad [v]_E = (2,3)^T"], "Coordinates depend on the basis you choose. Here they are given in the basis E. Let's find the vector.", 76)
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
        w = P.vec(3, 2, CAM, "w", (0.3, 1, 0))
        s1, s2 = P.vec(1, 0, XANH, "s_1", (0.2, -1, 0)), P.vec(0, 1, DO, "s_2", (-1, 0, 0))
        di = VGroup(P.vec(3, 0, XANH, day=9), P.vec(0, 2, DO, tu=(3, 0), day=9))
        self.canh(
                  "^Start with the easiest basis: the standard basis. Its vectors are one, zero, and zero, one. ^To reach w, go three steps right, and two steps up. ^So the coordinates are three, two. These are just the entries of w. There is nothing to compute. That is why the standard basis is so convenient.",
                  [P.hinh, w, s1, s2, r"S = \{(1,0),\,(0,1)\}"], [di, r"w = 3\,s_1 + 2\,s_2"], (r"[w]_S = " + cot(3, 2), LUC), td="The standard basis", nghi=0.8)
        self.canh("This is true in every {Rⁿ|R n}. ^Take a vector with entries {x₁|x one} up to {xₙ|x n}. ^It is {x₁|x one} times {s₁|s one}, plus the others, up to {xₙ|x n} times {sₙ|s n}. ^So its standard coordinates are the vector itself. When you write a vector as a column of numbers, you are already using the standard basis. ^In {Rⁿ|R n}, a vector and its standard coordinates are the same column. In any other basis, they are usually two different columns.",
                  r"~v = (x_1,\,\dots,\,x_n) \in \mathbb{R}^n", r"v = x_1 s_1 + \dots + x_n s_n", (r"[v]_S = v", LUC), (r"[v]_E \neq v \;\text{ in general}", DO), td="In Rⁿ, a vector is its coordinates", nghi=0.9)
        self.canh("The basis E has its own directions, ^and its own grid. ^The coordinates of v are two, three. ^So go two steps along {e₁|e one}, ^then three steps along {e₂|e two}. ^We land on v. In the standard basis, this point is one, five. ^Same arrow, but two different columns of numbers.",
                  lambda: [*self.xoa(), FadeOut(di), FadeOut(s1), FadeOut(s2), FadeOut(w), FadeIn(g), FadeIn(P.vec(2, 1, XANH, "e_1", (0.4, -1, 0))), FadeIn(P.vec(-1, 1, DO, "e_2"))], (r"[v]_E = " + cot(2, 3), LUC),
                  [P.vec(4, 2, XANH, day=9), r"v = 2\,e_1 + 3\,e_2"], P.vec(-3, 3, DO, tu=(4, 2), day=9), [v, (r"[v]_S = " + cot(1, 5), CAM)], None, td="A different grid", nghi=0.9)
        self.het_hinh()

        # ----- Thứ tự của cơ sở -----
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
        self.canh("You do not need the grid. You can compute v directly. ^Take two times {e₁|e one}, plus three times {e₂|e two}. ^Put the two vectors side by side, as the columns of a matrix. ^Put the weights, two and three, in one column. Then multiply. ^First row: four minus three is one. ^Second row: two plus three is five. ^So a combination of columns is a matrix times the column of weights.",
                  [FadeIn(m) for m in (h2, C1, tex("+", -4.0), h3, C2)], [FadeIn(tex("=", -1.4)), FadeIn(G.ngoac), *[TransformFromCopy(C_.o[r][0], G.o[r][c]) for c, C_ in enumerate((C1, C2)) for r in (0, 1)]],
                  [FadeIn(W.ngoac), TransformFromCopy(h2, W.o[0][0]), TransformFromCopy(h3, W.o[1][0])], [FadeIn(tex("=", 3.8)), FadeIn(KQ.ngoac), FadeIn(KQ.o[0][0]), r"2\cdot2 + (-1)\cdot3 = 1"], [FadeIn(KQ.o[1][0]), r"1\cdot2 + 1\cdot3 = 5"],
                  (r"a\,e_1 + b\,e_2 = \left[\,e_1\;\;e_2\,\right]" + cot("a", "b"), LUC), td="A combination is a product", nghi=0.9, lau=1.2)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.36)
        self.canh("The weights are exactly the coordinates. ^So, with the basis vectors as the columns of E, the vector is E times its coordinates. ^Try it in three dimensions. The coordinates are one, two, negative one. ^One product, and you have the vector: three, four, zero.",
                  (r"~v = E\,[v]_E", LUC), r"E = " + mt("1 1 0; 1 2 1; 0 1 2") + r",\quad [v]_E = " + cot(1, 2, -1), r"v = " + mt("1 1 0; 1 2 1; 0 1 2") + cot(1, 2, -1) + r" = \begin{bmatrix}1 + 2 + 0\\ 1 + 4 - 1\\ 0 + 2 - 2\end{bmatrix} = " + cot(3, 4, 0), td="From coordinates to the vector", nghi=0.9)
        self.het_hinh()

        # ----- Chuyển vị: tổ hợp các hàng -----
        y1, y2 = 1.55, -1.0
        A = MaTran([["2", "-1"], ["1", "1"]], [-3.6, y1, 0], cot=1.05, hang=0.95, vach=0), MaTran([["2"], ["3"]], [-1.2, y1, 0], hang=0.95, vach=0), MaTran([["1"], ["5"]], [1.2, y1, 0], hang=0.95, vach=0)
        B = MaTran([["2", "3"]], [-4.3, y2, 0], cot=0.95, vach=0), MaTran([["2", "1"], ["-1", "1"]], [-1.3, y2, 0], cot=1.05, hang=0.95, vach=0), MaTran([["1", "5"]], [2.2, y2, 0], cot=0.95, vach=0)
        mau = lambda i, r, c: ((XANH, DO)[c], TIM, LUC)[i]
        for i in range(3):
            for r, h_ in enumerate(A[i].o):
                for c, o_ in enumerate(h_):
                    o_.set_color(mau(i, r, c))
        bay = lambda i, j: [FadeIn(B[j].ngoac), *[TransformFromCopy(o_, B[j].o[c][r].set_color(mau(i, r, c))) for r, h_ in enumerate(A[i].o) for c, o_ in enumerate(h_)]]
        ghi = lambda t, x, y, m=MUC, f=48: MathTex(t, font_size=f, color=m).move_to([x, y, 0], aligned_edge=LEFT)
        self.canh("What if the vectors are written as rows? ^Start from the product we have. ^Take the transpose of both sides. A transpose swaps the order, so the weights come first, as a row. ^The columns {e₁|e one} and {e₂|e two} become rows. ^And the result is v, as a row. ^Check it: two times the first row, plus three times the second row. That is one, five.",
                  [*[FadeIn(m) for m in A], FadeIn(ghi("=", -0.2, y1, f=60)), FadeIn(ghi(r"v = E\,[v]_E", 3.0, y1, LUC))], bay(1, 0), bay(0, 1), [FadeIn(ghi("=", 0.3, y2, f=60)), *bay(2, 2), FadeIn(ghi(r"v^T = [v]_E^T\,E^T", 3.8, y2, LUC))],
                  FadeIn(ghi(r"2\,(2,\,1) + 3\,(-1,\,1) = (1,\,5)\ \checkmark", -5.4, -2.6)), td="Take the transpose: rows", nghi=1, lau=1.3)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.36)
        self.canh("So you can combine rows directly. ^Here are three vectors with four entries. We want two {u₁|u one}, minus {u₂|u two}, plus {u₃|u three}. ^Put the vectors in the rows, and the weights in a row on the left. ^First entry: two, plus zero, plus two, is four. Second: zero, minus one, plus one, is zero. Third: four, minus one, plus zero, is three. Last: two, plus one, plus one, is four.",
                  [r"u_1 = (1,0,2,1),\;\; u_2 = (0,1,1,-1),\;\; u_3 = (2,1,0,1)", (r"2u_1 - u_2 + u_3 = \;?", TIM)], r"\begin{bmatrix}2 & -1 & 1\end{bmatrix}" + mt("1 0 2 1; 0 1 1 -1; 2 1 0 1"), (r"= \begin{bmatrix}4 & 0 & 3 & 4\end{bmatrix}", LUC), td="Combine rows directly", nghi=1)
        self.het_hinh()

        # ----- Không gian khác -----
        self.bang(-6.3, 12.4, 2.3, 58, 0.3)
        self.canh("Other spaces have a standard basis too. ^In three dimensions, you read the three entries. ^For polynomials of degree at most two, take {x²|x squared}, x, and one, and read the coefficients. ^For two by two matrices, read the four entries, row by row. ^But watch the order again. If you list the basis as one, x, {x²|x squared}, the same f has coordinates eight, three, two.",
                  r"\mathbb{R}^3:\;\; v = (3,7,7) \;\Rightarrow\; [v]_S = (3,\,7,\,7)^T", (r"S = \{x^2,\, x,\, 1\}:\;\; f = 2x^2 + 3x + 8 \;\Rightarrow\; [f]_S = (2,\,3,\,8)^T", XANH), (r"M_{2\times2}:\;\; A = " + mt("1 2; 3 4") + r" \;\Rightarrow\; [A]_S = (1,\,2,\,3,\,4)^T", CAM), (r"T = \{1,\, x,\, x^2\}:\;\; [f]_T = (8,\,3,\,2)^T", DO), td="Standard bases: just read", nghi=0.9)
        self.canh("The same product works for polynomials, in a basis that is not standard. ^Here is the basis E. The coordinates of g are one, negative two, four. ^Write each basis polynomial as a column of its coefficients, then multiply. The product is one, negative two, three. ^Read the coefficients: {x²|x squared} minus {2x|two x} plus three.",
                  r"~E = \{x^2+1,\;\; x+1,\;\; 1\},\quad [g]_E = (1,\,-2,\,4)^T", r"[g]_S = " + mt("1 0 0; 0 1 0; 1 1 1") + cot(1, -2, 4) + " = " + cot(1, -2, 3), (r"g = x^2 - 2x + 3", LUC), td="The same for polynomials", nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.45)
        self.canh("Here is the summary. ^Vectors in columns: the coordinates go on the right, as a column. ^Vectors in rows: the coordinates go on the left, as a row. ^Going from the vector to its coordinates means solving a system. We will do that in the next lesson.",
                  (r"\text{columns:}\quad v = \left[\,e_1\;\;e_2\,\right]" + cot("a", "b") + r" = E\,[v]_E", XANH), (r"\text{rows:}\quad v^T = \begin{bmatrix}a & b\end{bmatrix}\begin{bmatrix}e_1^T\\[4pt] e_2^T\end{bmatrix} = [v]_E^T\,E^T", CAM), (r"v \to [v]_E:\;\; \text{next lesson}", NHAT), td="Summary: columns or rows", nghi=1)
        self.nho([r"[v]_E \text{ holds the weights: } v = a\,e_1 + b\,e_2", r"\text{In } \mathbb{R}^n \text{, standard basis: } [v]_S = v", r"\text{New order} \to \text{new basis} \to \text{new coordinates}", r"v = E\,[v]_E \quad\text{or}\quad v^T = [v]_E^T\,E^T"],
                 "To recap. ^Coordinates are the weights of the basis vectors. ^In {Rⁿ|R n}, with the standard basis, they are the vector itself. ^Change the order, and you get a new basis, with new coordinates. ^To find the vector, multiply: columns with the weights on the right, or rows with the weights on the left.")
        self.luyen([r"E = \{(1,1,0,0),\,(0,1,1,0),\,(0,0,1,1),\,(1,0,0,2)\}", r"[v]_E = (1,2,-1,3)^T"], "Find v with one product. Then write it with rows.", "Your turn, in four dimensions. Find v with one product. Then write the same product with rows.", 72)
