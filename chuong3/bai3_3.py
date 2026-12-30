import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.3", ten="Basis and coordinates: there and back",
    bia=("Basis and", "coordinates", "there and back", r"v \;\leftrightarrow\; [v]_E = \begin{bmatrix}2\\3\end{bmatrix}"),
    mo_ta="You have a basis and a vector: find the coordinates. You have a basis and the coordinates: find the vector. See it on a grid, solve it by row reduction, and write the way back as a matrix times a column, or a row times a matrix.",
    luyen="E = {(1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1), (1, 0, 0, 2)}. Find the coordinates of v = (4, 3, 1, 5), and the vector u with [u]_E = (2, 0, 1, −1).", dap_an="Put the basis in columns with v on the right. R₂ − R₁, R₃ − R₂ and R₄ − R₃ give d = 3, then c = −1, b = 2, a = 1. So [v]_E = (1, 2, −1, 3). Back: u = 2e₁ + e₃ − e₄ = (1, 2, 1, −1).",
    the="basis, coordinates, linear combination, matrix multiplication")


class Bai3_3(Bai):
    def construct(self):
        self.mo("From a basis to coordinates, and back", [r"E = \{(2,1),\,(-1,1)\}", r"v = (1,5) \;\to\; [v]_E = \;?\qquad [u]_E = (4,1)^T \;\to\; u = \;?"], "You are given a basis. First question: find the coordinates of v. Second question: the coordinates are given, find the vector u.", 70)

        # ----- 1. Tọa độ là gì -----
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
        self.bang(-6.3, 6.0, 2.2, 54, 0.4)
        self.canh("What are coordinates? ^The basis draws a grid on the plane. ^To reach v, count the steps. Two along {e₁|e one}, ^and three along {e₂|e two}. ^These two numbers are the coordinates of v in E.",
                  [P.hinh, FadeIn(g), P.vec(2, 1, XANH, "e_1", (0.4, -1, 0)), P.vec(-1, 1, DO, "e_2"), P.vec(1, 5, LUC, "v", (0.3, 1, 0)), r"v = a\,e_1 + b\,e_2"], [P.vec(4, 2, XANH, day=9), (r"a = 2", XANH)], [P.vec(-3, 3, DO, tu=(4, 2), day=9), (r"b = 3", DO)], (r"[v]_E = " + cot(2, 3), LUC), td="What coordinates mean", nghi=0.9)
        self.het_hinh()

        # ----- 2. Cơ sở + véctơ -> tọa độ -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.34)
        self.canh("Now without a picture. ^Write v as a combination of the basis, with unknown weights a and b. ^{2a|Two a} minus b is one, and a plus b is five. ^Add the two equations: {3a|three a} is six, so a is two. ^Then b is three. ^The coordinates are two, three.",
                  r"a" + cot(2, 1) + r" + b" + cot(-1, 1) + r" = " + cot(1, 5), r"2a - b = 1,\qquad a + b = 5", (r"3a = 6 \;\Rightarrow\; a = 2", XANH), (r"b = 5 - 2 = 3", DO), (r"[v]_E = (2,\,3)^T", LUC), td="From v to its coordinates", nghi=0.9)
        self.canh("A basis is an ordered list, so keep the order. ^With {e₁|e one} first, the coordinates are two, three. ^If you list {e₂|e two} first, they become three, two.",
                  (r"~E = \{e_1,\, e_2\}:\quad v = 2e_1 + 3e_2 \;\Rightarrow\; [v]_E = (2,\,3)^T", XANH), (r"F = \{e_2,\, e_1\}:\quad v = 3e_2 + 2e_1 \;\Rightarrow\; [v]_F = (3,\,2)^T", CAM), td="Keep the order", nghi=1)
        self.het_hinh()

        # ----- 3. Cỡ bất kỳ: khử [E | v] -----
        M = MaTran([r.split() for r in "1 1 0 3;1 2 1 7;0 1 2 7".split(";")], [-3.7, -0.3, 0], cot=1.1, hang=1.05, vach=3)
        t = VGroup(*[MathTex(x, font_size=40, color=m).move_to(M.cho(0, k) + UP * 0.92) for k, (x, m) in enumerate((("e_1", XANH), ("e_2", DO), ("e_3", CAM), ("v", LUC)))])
        self.canh("With three vectors, use row reduction. ^Put the basis in columns, in order, and v on the right. ^Row two minus row one. ^Row three minus row two. ^This is the echelon form. Now go back up.",
                  [M, t, FadeIn(MathTex(r"E = \{(1,1,0),\,(1,2,1),\,(0,1,2)\},\quad v = (3,7,7)", font_size=46).move_to([-6.3, 2.45, 0], aligned_edge=LEFT))], self.khu(M, 1, "R_2-R_1", "0 1 1 4"), self.khu(M, 2, "R_3-R_2", "0 0 1 3"), lambda: [FadeOut(M.nhan), M.tru(0, 0), M.tru(1, 1), M.tru(2, 2)], td="Any size: reduce [e₁ e₂ e₃ | v]")
        self.bang(x=0.8, rong=6.0, y=1.55, co=50, buff=0.32)
        self.canh("^Row three: c is three. ^Row two: b plus three is four, so b is one. ^Row one: a plus one is three, so a is two. ^The coordinates are two, one, three.",
                  (r"c = 3", CAM), (r"b + 3 = 4 \;\Rightarrow\; b = 1", DO), (r"a + 1 = 3 \;\Rightarrow\; a = 2", XANH), (r"[v]_E = (2,\,1,\,3)^T", LUC), nghi=0.9)
        self.het_hinh()

        # ----- 4. Tọa độ -> véctơ: tổ hợp -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.36)
        self.canh("Now go back, with the first basis. The coordinates of u are four, one. ^They are the weights. So u is four times {e₁|e one}, plus {e₂|e two}. ^Four times {e₁|e one} is eight, four. Then add negative one, one. ^So u is seven, five.",
                  [(r"E = \{(2,1),\,(-1,1)\},\quad [u]_E = (4,\,1)^T", LUC), r"u = 4\,e_1 + e_2"], r"u = 4\,(2,1) + (-1,1) = (8,4) + (-1,1)", (r"u = (7,\,5)", LUC), td="From coordinates to u", nghi=0.9)
        self.het_hinh()

        # ----- 5. Nhân ma trận với cột -----
        yy, tex = 1.0, lambda t, x, m=MUC: MathTex(t, font_size=56, color=m).move_to([x, 1.0, 0])
        ma = lambda h, x, y, hang=0.9, **k: MaTran([r.split() for r in h.split(";")], [x, y, 0], hang=hang, vach=0, **k)
        def to(M_, f):
            for r, h_ in enumerate(M_.o):
                for c, o_ in enumerate(h_):
                    o_.set_color(f(r, c))
            return M_
        cm = lambda m: (lambda r, c: m)
        C1, C2 = to(ma("2;1", -5.0, yy), cm(XANH)), to(ma("-1;1", -2.45, yy), cm(DO))
        G, W, KQ = to(ma("2 -1;1 1", 0.2, yy, cot=1.0), lambda r, c: (XANH, DO)[c]), to(ma("4;1", 2.45, yy), cm(TIM)), to(ma("7;5", 4.95, yy), cm(LUC))
        h1, h2 = tex("4", -6.05, TIM), tex("1", -3.45, TIM)
        self.bang(-6.3, 12.4, -1.0, 50, 0.3)
        self.canh("There is a neat way to write this combination. ^Four times the first column, plus one times the second. ^Put the vectors side by side, as the columns of a matrix. ^Put the weights in one column, on the right. This is a matrix times a column. ^To compute it, go row by row. Eight minus one is seven. Four plus one is five. ^So a matrix times a column is a combination of its columns.",
                  [FadeIn(m) for m in (h1, C1, tex("+", -4.0), h2, C2)], [FadeIn(tex("=", -1.28)), FadeIn(G.ngoac), *[TransformFromCopy(C_.o[r][0], G.o[r][c]) for c, C_ in enumerate((C1, C2)) for r in range(2)]],
                  [FadeIn(W.ngoac), TransformFromCopy(h1, W.o[0][0]), TransformFromCopy(h2, W.o[1][0])], [FadeIn(tex("=", 3.7)), FadeIn(KQ), r"2\cdot4 - 1 = 7,\qquad 4 + 1 = 5"],
                  (r"u = \left[\,e_1\;\;e_2\,\right]\,[u]_E", LUC), td="Matrix times a column", nghi=1, lau=1.2)
        self.het_hinh()

        # ----- 6. Nhân hàng với ma trận -----
        y1, y2 = 1.35, -1.2
        A = to(ma("2 -1;1 1", -3.6, y1, 0.9, cot=1.0), lambda r, c: (XANH, DO)[c]), to(ma("4;1", -1.35, y1, 0.9), cm(TIM)), to(ma("7;5", 0.95, y1, 0.9), cm(LUC))
        B = to(ma("4 1", -4.2, y2, cot=1.0), cm(TIM)), to(ma("2 1;-1 1", -1.4, y2, cot=1.0), lambda r, c: (XANH, DO)[r]), to(ma("7 5", 1.75, y2, cot=0.9), cm(LUC))
        bay = lambda i, j: [FadeIn(B[j].ngoac), *[TransformFromCopy(o_, B[j].o[c][r]) for r, h_ in enumerate(A[i].o) for c, o_ in enumerate(h_)]]
        ghi = lambda t, x, y, m=MUC, f=46: MathTex(t, font_size=f, color=m).move_to([x, y, 0], aligned_edge=LEFT)
        self.canh("Now with rows. ^Start from the same product, ^and take the transpose. The order swaps, so the weights come first, in a row on the left. ^The columns {e₁|e one} and {e₂|e two} become rows. ^And the result is u, as a row. ^So a row times a matrix is a combination of its rows: four times the first row, plus the second.",
                  [*[FadeIn(m) for m in A], FadeIn(ghi("=", -0.35, y1, f=56)), FadeIn(ghi(r"\text{columns}", 3.4, y1, NHAT))], bay(1, 0), bay(0, 1), [FadeIn(ghi("=", 0.1, y2, f=56)), *bay(2, 2), FadeIn(ghi(r"\text{rows}", 3.4, y2, NHAT))],
                  FadeIn(ghi(r"4\,(2,1) + (-1,1) = (7,5)\ \checkmark", -5.4, -2.75)), td="Row times a matrix", nghi=1, lau=1.3)
        self.het_hinh()

        # ----- Ba véctơ: cả hai cách viết -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.4)
        self.canh("The same with three vectors. ^The coordinates are one, two, negative one. ^With columns, the weights go on the right. ^With rows, they go on the left. ^Both give three, four, zero.",
                  r"E = \{(1,1,0),\,(1,2,1),\,(0,1,2)\},\quad [u]_E = (1,\,2,\,-1)^T", mt("1 1 0; 1 2 1; 0 1 2") + cot(1, 2, -1) + r" = " + cot(3, 4, 0), r"\begin{bmatrix}1 & 2 & -1\end{bmatrix}" + mt("1 1 0; 1 2 1; 0 1 2") + r" = \begin{bmatrix}3 & 4 & 0\end{bmatrix}", None, td="Three vectors", nghi=1)
        self.het_hinh()

        # ----- Tóm tắt -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.42)
        self.canh("Here is the whole method. ^From a vector to its coordinates, solve for the weights. ^From coordinates to the vector, combine. ^Use columns with the weights on the right, ^or rows with the weights on the left.",
                  (r"v \to [v]_E:\quad \text{solve } a\,e_1 + b\,e_2 = v,\;\; \text{reduce } [\,e_1\;\;e_2 \mid v\,]", XANH), (r"[v]_E \to v:\quad v = a\,e_1 + b\,e_2", CAM), (r"\text{columns:}\quad v = \left[\,e_1\;\;e_2\,\right]" + cot("a", "b"), LUC), (r"\text{rows:}\quad v = \left[\,a\;\;b\,\right]\begin{bmatrix}e_1\\ e_2\end{bmatrix}", LUC), td="Summary", nghi=1)
        self.nho([r"\text{Coordinates are the weights of the basis vectors}", r"\text{New order, or new basis} \to \text{new coordinates}", r"\text{Matrix} \times \text{column} = \text{combination of columns}", r"\text{Row} \times \text{matrix} = \text{combination of rows}"],
                 "To recap. ^Coordinates are the weights of the basis vectors. ^Change the basis, or just its order, and the coordinates change. ^A matrix times a column combines the columns. ^A row times a matrix combines the rows.")
        self.luyen([r"E = \{(1,1,0,0),\,(0,1,1,0),\,(0,0,1,1),\,(1,0,0,2)\}", r"v = (4,3,1,5),\qquad [u]_E = (2,0,1,-1)^T"], "Find the coordinates of v, then find u.", "Your turn, in four dimensions. The basis is given. Find the coordinates of v. Then find the vector u.", 68)
