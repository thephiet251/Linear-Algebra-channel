import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.3", ten="Basis and coordinates: there and back",
    bia=("Basis and", "coordinates", "there and back", r"v \;\leftrightarrow\; [v]_E = \begin{bmatrix}2\\3\end{bmatrix}"),
    mo_ta="Find a basis of a span, then go both ways: from a vector to its coordinates, and from coordinates back to the vector. The way back is a linear combination, and we write it as a matrix times a column, or a row times a matrix.",
    luyen="W is the span of (1, 0, 1, 2), (1, 1, 1, 3), (2, 1, 2, 5) and (0, 1, 1, 1). Find a basis E of W, the coordinates of v = (2, −1, 3, 3), and the vector u with [u]_E = (1, 3, −2).", dap_an="With the vectors in rows, the nonzero rows are (1, 0, 1, 2), (0, 1, 0, 1), (0, 0, 1, 0). In this basis, [v]_E = (2, −1, 1) and u = (1, 3, −1, 5). Another basis is fine too, but then the coordinates change.",
    the="basis, coordinates, linear combination, matrix multiplication")


class Bai3_3(Bai):
    def construct(self):
        self.mo("Basis and coordinates", [r"W = \operatorname{span}\{(1,1,2),\,(1,2,3),\,(2,3,5)\}", r"v = (2,5,7) \;\to\; [v]_E = \;?\qquad [u]_E = (3,-1)^T \;\to\; u = \;?"], "Three questions about one space W. Find a basis E. Find the coordinates of v. And find u from its coordinates.", 64)

        # ----- 1. Tìm cơ sở -----
        M = MaTran([r.split() for r in "1 1 2;1 2 3;2 3 5".split(";")], [-3.7, 0.5, 0], cot=1.15, hang=1.05, vach=0)
        self.canh("First, a basis. ^Put the vectors in rows, like in the last video. ^Row two minus row one. ^Row three minus twice row one. ^Row three minus row two. It vanishes.",
                  M, self.khu(M, 1, "R_2-R_1", "0 1 1"), self.khu(M, 2, "R_3-2R_1", "0 1 1"), self.khu(M, 2, "R_3-R_2", "0 0 0"), td="Step 1: find a basis")
        self.bang(x=0.6, rong=6.2, y=1.5, co=50, buff=0.4)
        self.canh("^The nonzero rows are a basis. Call them {e₁|e one} and {e₂|e two}. ^There are two of them, so W is a plane.",
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*M.o[0], *M.o[1]), color=LUC, buff=0.18, stroke_width=4)), (r"e_1 = (1,1,2)", XANH), (r"e_2 = (0,1,1)", DO)], (r"E = \{e_1,\, e_2\},\quad \dim W = 2", LUC), nghi=0.9)
        self.het_hinh()

        # ----- 2. Tọa độ là gì -----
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
        self.canh("What are coordinates? ^Look at the plane W from the front. The basis draws a grid on it. ^To reach v, count the steps. Two along {e₁|e one}, ^and three along {e₂|e two}. ^These two numbers are the coordinates of v in E.",
                  [FadeIn(g), P.vec(2, 1, XANH, "e_1", (0.4, -1, 0)), P.vec(-1, 1, DO, "e_2"), P.vec(1, 5, LUC, "v", (0.3, 1, 0)), r"v = a\,e_1 + b\,e_2"], [P.vec(4, 2, XANH, day=9), (r"a = 2", XANH)], [P.vec(-3, 3, DO, tu=(4, 2), day=9), (r"b = 3", DO)], (r"[v]_E = " + cot(2, 3), LUC), td="What coordinates mean", nghi=0.9)
        self.het_hinh()

        # ----- 3. Véctơ -> tọa độ -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.34)
        self.canh("Now without a picture. ^Write v as a combination of the basis, with unknown weights a and b. ^First entry: a is two. ^Second entry: a plus b is five, so b is three. ^Third entry: four plus three is seven. It works, so v is really in W. ^The coordinates are two, three.",
                  r"a" + cot(1, 1, 2) + r" + b" + cot(0, 1, 1) + r" = " + cot(2, 5, 7), (r"a = 2", XANH), (r"a + b = 5 \;\Rightarrow\; b = 3", DO), r"2a + b = 4 + 3 = 7\ \checkmark", (r"[v]_E = (2,\,3)^T", LUC), td="Step 2: from v to coordinates", nghi=0.9)
        self.canh("It was quick, because the basis comes from an echelon form. ^For any other basis, it is the same idea: solve the system with the basis vectors in columns, and v on the right. ^And keep the order. If you list {e₂|e two} first, the coordinates become three, two.",
                  (r"~\text{any basis:}\quad [\;e_1\;\;e_2\;\mid\;v\;] \;\xrightarrow{\text{ERO}}\; a,\; b", XANH), [r"E = \{e_1,\, e_2\}:\;\; [v]_E = (2,\,3)^T", (r"F = \{e_2,\, e_1\}:\;\; [v]_F = (3,\,2)^T", CAM)], td="Any basis, and its order", nghi=1)

        # ----- 4. Tọa độ -> véctơ: tổ hợp -----
        self.canh("Now go back. The coordinates of u are three, negative one. ^They are the weights. So u is three times {e₁|e one}, minus {e₂|e two}. ^Three times {e₁|e one} is three, three, six. Then subtract zero, one, one. ^So u is three, two, five.",
                  [(r"~[u]_E = (3,\,-1)^T", LUC), r"u = 3\,e_1 - e_2"], r"u = 3\,(1,1,2) - (0,1,1) = (3,3,6) - (0,1,1)", (r"u = (3,\,2,\,5)", LUC), td="Step 3: from coordinates to u", nghi=0.9)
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
        C1, C2 = to(ma("1;1;2", -5.15, yy), cm(XANH)), to(ma("0;1;1", -2.3, yy), cm(DO))
        G, W, KQ = to(ma("1 0;1 1;2 1", 0.2, yy, cot=1.0), lambda r, c: (XANH, DO)[c]), to(ma("3;-1", 2.45, yy), cm(TIM)), to(ma("3;2;5", 4.95, yy), cm(LUC))
        h1, h2 = tex("3", -6.12, TIM), tex(r"+(-1)", -3.72, TIM).scale(0.68)
        self.bang(-6.3, 12.4, -1.0, 50, 0.3)
        self.canh("There is a neat way to write this combination. ^Three times the first column, minus one times the second. ^Put the vectors side by side, as the columns of a matrix. ^Put the weights in one column, on the right. This is a matrix times a column. ^To compute it, go row by row. Three plus zero, three minus one, six minus one. ^So a matrix times a column is a combination of its columns.",
                  [FadeIn(m) for m in (h1, C1, h2, C2)], [FadeIn(tex("=", -1.28)), FadeIn(G.ngoac), *[TransformFromCopy(C_.o[r][0], G.o[r][c]) for c, C_ in enumerate((C1, C2)) for r in range(3)]],
                  [FadeIn(W.ngoac), TransformFromCopy(h1, W.o[0][0]), TransformFromCopy(h2, W.o[1][0])], [FadeIn(tex("=", 3.7)), FadeIn(KQ), r"3+0 = 3,\quad 3-1 = 2,\quad 6-1 = 5"],
                  (r"u = \left[\,e_1\;\;e_2\,\right]\,[u]_E", LUC), td="Matrix times a column", nghi=1, lau=1.2)
        self.het_hinh()

        # ----- 6. Nhân hàng với ma trận -----
        y1, y2 = 1.35, -1.2
        A = to(ma("1 0;1 1;2 1", -3.6, y1, 0.8, cot=1.0), lambda r, c: (XANH, DO)[c]), to(ma("3;-1", -1.35, y1, 0.8), cm(TIM)), to(ma("3;2;5", 0.95, y1, 0.8), cm(LUC))
        B = to(ma("3 -1", -4.4, y2, cot=1.0), cm(TIM)), to(ma("1 1 2;0 1 1", -1.1, y2, cot=0.95), lambda r, c: (XANH, DO)[r]), to(ma("3 2 5", 2.9, y2, cot=0.85), cm(LUC))
        bay = lambda i, j: [FadeIn(B[j].ngoac), *[TransformFromCopy(o_, B[j].o[c][r]) for r, h_ in enumerate(A[i].o) for c, o_ in enumerate(h_)]]
        ghi = lambda t, x, y, m=MUC, f=46: MathTex(t, font_size=f, color=m).move_to([x, y, 0], aligned_edge=LEFT)
        self.canh("Now with rows. ^Start from the same product, ^and take the transpose. The order swaps, so the weights come first, in a row on the left. ^The columns {e₁|e one} and {e₂|e two} become rows. ^And the result is u, as a row. ^So a row times a matrix is a combination of its rows: three times the first row, minus the second.",
                  [*[FadeIn(m) for m in A], FadeIn(ghi("=", -0.35, y1, f=56)), FadeIn(ghi(r"\text{columns}", 3.0, y1, NHAT))], bay(1, 0), bay(0, 1), [FadeIn(ghi("=", 0.85, y2, f=56)), *bay(2, 2), FadeIn(ghi(r"\text{rows}", 4.9, y2, NHAT))],
                  FadeIn(ghi(r"3\,(1,1,2) - (0,1,1) = (3,2,5)\ \checkmark", -5.4, -2.75)), td="Row times a matrix", nghi=1, lau=1.3)
        self.het_hinh()

        # ----- Tóm tắt -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.42)
        self.canh("Here is the whole method. ^To find a basis, put the vectors in rows and reduce. Keep the nonzero rows. ^From a vector to its coordinates, solve for the weights. ^From coordinates to the vector, combine. ^Use columns with the weights on the right, ^or rows with the weights on the left.",
                  (r"\text{basis:}\quad \text{rows} \;\xrightarrow{\text{ERO}}\; \text{nonzero rows}", MUC), (r"v \to [v]_E:\quad \text{solve } a\,e_1 + b\,e_2 = v", XANH), (r"[v]_E \to v:\quad v = a\,e_1 + b\,e_2", CAM), (r"\text{columns:}\quad v = \left[\,e_1\;\;e_2\,\right]" + cot("a", "b"), LUC), (r"\text{rows:}\quad v = \left[\,a\;\;b\,\right]\begin{bmatrix}e_1\\ e_2\end{bmatrix}", LUC), td="Summary", nghi=1)
        self.nho([r"\text{Coordinates are the weights of the basis vectors}", r"\text{New order, or new basis} \to \text{new coordinates}", r"\text{Matrix} \times \text{column} = \text{combination of columns}", r"\text{Row} \times \text{matrix} = \text{combination of rows}"],
                 "To recap. ^Coordinates are the weights of the basis vectors. ^Change the basis, or just its order, and the coordinates change. ^A matrix times a column combines the columns. ^A row times a matrix combines the rows.")
        self.luyen([r"W = \operatorname{span}\{(1,0,1,2),\,(1,1,1,3),\,(2,1,2,5),\,(0,1,1,1)\}", r"v = (2,-1,3,3),\qquad [u]_E = (1,3,-2)^T"], "Find a basis E, then the coordinates of v, then u.", "Your turn, with four vectors in four dimensions. Find a basis E from the echelon form. Then find the coordinates of v, and the vector u.", 62)
