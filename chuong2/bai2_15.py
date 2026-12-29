import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.15", ten="Determinant rules, and when a matrix is invertible",
    bia=("Determinant", "rules", "watch out for det(3A)", r"\det(3A^2B^T) = \;?"),
    mo_ta="Compute det(3A²Bᵀ) and det((2A)⁻¹B) without knowing A or B, then find every m that makes a matrix invertible, and see what happens when the rows change. Two more examples: find det A from a matrix equation, and the determinant of a sum.",
    luyen="A and B are 4×4 with det A = 2 and det B = −4. Find det(−2AᵀB⁻¹A²).", dap_an="(−2)⁴ · 2 · (−1/4) · 2² = 16 · (−2) = −32. The size is 4, so the factor −2 comes out four times.",
    the="determinant properties, inverse, invertible matrix, parameter")


class Bai2_15(Bai):
    def construct(self):
        self.mo("Find both determinants", [r"A, B \text{ are } 3\times3,\quad \det A = 2,\quad \det B = -5", r"\det(3A^2B^T),\qquad \det\big((2A)^{-1}B\big)"],
                "You are not told what A and B are. Only their determinants. That is enough.", 64)
        self.bang(x=-6.3, rong=6.6)
        MAT = (([(0, 0), (1, 0), (1, 1), (0, 1)], XANH), ([(0, 1), (1, 1), (1.4, 1.3), (0.4, 1.3)], VANG), ([(1, 0), (1.4, 0.3), (1.4, 1.3), (1, 1)], CAM))
        hop = lambda s: VGroup(*[Polygon(*[np.array([3.0 + s * x, -1.8 + s * y, 0]) for x, y in f], stroke_color=MUC, stroke_width=3,
                                         fill_color=c, fill_opacity=0.6) for f, c in MAT])
        k = hop(0.8)
        self.canh("The determinant of a product is the product of the determinants. ^So the square of A gives two squared. ^And a transpose changes nothing.",
                  r"\det(A^2) = (\det A)^2 = 4", r"\det(B^T) = \det B = -5", td="Products and transposes")
        nhan = MathTex(r"\det \times 1", font_size=40).move_to([4.6, 2.5, 0])
        nhan2 = MathTex(r"\det \times 3^3 = 27", font_size=40, color=DO).move_to([4.6, 2.5, 0])
        self.canh("Here is the famous trap. ^In three dimensions, the determinant is a volume. ^Multiply the matrix by three, and all three directions stretch. ^The volume grows by three cubed: twenty seven, not three.",
                  [k, nhan], [Transform(k, hop(2.4)), FadeOut(nhan)], [nhan2, sai(r"\det(3A) = 3\det A"), (r"\det(3A) = 3^3\det A", LUC)], td="The trap: det(3A)", lau=1.4)
        self.canh("^So the first answer is twenty seven, times four, times negative five: ^negative five hundred forty.",
                  r"\det(3A^2B^T) = 27\cdot 4\cdot(-5)", (r"= -540", LUC))
        self.canh("Now the second. ^The determinant of an inverse is one over the determinant. ^Two A has determinant eight times two, sixteen. ^So the answer is negative five sixteenths.",
                  r"~\det(M^{-1}) = \frac{1}{\det M}", r"\det(2A) = 2^3\cdot 2 = 16", (r"\det\big((2A)^{-1}B\big) = \frac{-5}{16}", LUC), td="Inverses")
        M = MaTran([r.split() for r in "1 2 1;0 1 1;2 m 1".split(";")], [3.4, 0.6, 0], cot=1.3, hang=1.05, vach=0)
        self.canh("One more use. ^For which m is this matrix invertible? ^Exactly when its determinant is not zero.",
                  [FadeOut(k), FadeOut(nhan2), *self.xoa(), M], r"\text{Invertible} \iff \det \neq 0", td="Is it invertible?")
        self.canh("^Row three minus twice row one. ^Expand along the first column: ^negative one, minus m minus four. That is three minus m.",
                  self.khu(M, 2, "R_3-2R_1", "0 m-4 -1"), r"\det = 1\cdot\begin{vmatrix}1&1\\m-4&-1\end{vmatrix}", r"= -1 - (m-4) = 3 - m")
        self.canh("^So the matrix is invertible for every m, except three.", (r"m \neq 3", LUC), nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.3)
        self.canh("One more type. You know one determinant, and the rows are changed. ^The rows are a, b, c, and the determinant is five. ^What if the first row is doubled, and three times a is added to c? ^Doubling a row doubles the determinant. ^Adding a multiple of another row changes nothing. ^So the answer is ten.",
                  r"\det\begin{bmatrix}a\\b\\c\end{bmatrix} = 5", r"\det\begin{bmatrix}2a\\b\\c+3a\end{bmatrix} = \;?", None, None, (r"= 2\cdot5 = 10", LUC), td="When the rows change", nghi=0.9)
        # ----- Ví dụ: det A từ một phương trình -----
        self.canh("Now two examples that mix the rules. ^First, find the determinant of A from an equation. {A|eigh} and B are three by three, and A is invertible. ^You can't solve for A, but you don't have to. Take the determinant of both sides. ^On the left: one over the determinant of A, times four squared. ^On the right, watch the trap. Two comes out as two cubed, so eight times four is thirty two. ^Sixteen over the determinant of A is thirty two, so the determinant of A is one half.",
                  r"~A^{-1}B^2 = 2B^T \;\; (3 \times 3),\qquad \det B = 4,\qquad \det A = \;?", (r"\det(A^{-1}B^2) = \det(2B^T)", CAM), (r"\text{Left: } \frac{1}{\det A}\cdot 4^2 = \frac{16}{\det A}", XANH), (r"\text{Right: } 2^3\cdot\det B = 8\cdot4 = 32", DO), (r"\frac{16}{\det A} = 32 \;\Rightarrow\; \det A = \tfrac12", LUC), td="Example: from an equation", nghi=0.9)
        self.het_hinh()

        # ----- Ví dụ: định thức của một tổng -----
        self.bang(x=-6.3, rong=6.2, y=2.35, co=46, buff=0.32)
        K = dt([[1, 1, 0], [0, 3, 1], [1, 0, 2]], [2.1, 0.5, 0], cot=0.95, hang=0.95, co=52)
        self.canh("^Second, the determinant of a sum. The determinant of A is three, and B is given. ^Careful: there is no rule for sums. You cannot add two determinants. ^But A is on the left of both terms, so take it out. ^Now it is a product. The first determinant is three, and only the second one is left.",
                  [r"\det A = 3,\quad \det(AB + 2A) = \;?", r"B = " + mt("-1 1 0; 0 1 1; 1 0 0")], sai(r"\det(X + Y) = \det X + \det Y"), (r"AB + 2A = A(B + 2I)", XANH), r"\det = 3\cdot\det(B + 2I)", td="Example: a sum", nghi=0.5)
        self.canh("^Add two on the diagonal of B. Here is B plus two I. ^Row three minus row one. That is move three, so nothing changes. ^Row one, column one: the sum is even, so plus. Cross out the row and the column, ^and take out the two by two. Six plus one is seven. ^Three times seven is twenty one.",
                  [K, FadeIn(MathTex(r"B + 2I", font_size=42, color=NHAT).move_to([2.1, 2.45, 0]))], [FadeIn(K.tru(0, 0)), *self.khu(K, 2, "R_3-R_1", "0 -1 2")()], lambda: [FadeOut(K.nhan), Create(gach(K, 0, 0)), FadeIn(MathTex(r"=+1\cdot", font_size=40).move_to([4.3, 0.5, 0]))],
                  lambda: [*trich(K, 0, 0, np.array([5.95, 0.5, 0]), cot=0.85, hang=0.95, co=50)[1], FadeIn(MathTex(r"= 3\cdot2 - 1\cdot(-1) = 7", font_size=46).move_to([3.7, -1.7, 0]))], (r"= 3\cdot7 = 21", LUC), lau=1.4, nghi=0.9)
        self.nho([r"\det(AB) = \det A\cdot\det B,\quad \det A^T = \det A", r"\det(kA) = k^n\det A \;\text{ for an } n\times n \text{ matrix}", r"\det A^{-1} = \tfrac{1}{\det A},\quad \text{invertible} \iff \det A \neq 0", r"\text{A sum has no rule: factor it into a product first}"],
                 "To recap. ^Products multiply, and transposes change nothing. ^A number k comes out as k to the n. ^And a matrix is invertible exactly when its determinant is not zero. ^For a sum, there is no rule. Factor it into a product first.")
        self.luyen([r"A, B \text{ are } 4\times4,\quad \det A = 2,\quad \det B = -4", r"\det(-2A^TB^{-1}A^2) = \;?"], "Mind the size, and the sign.", "Your turn. Mind the size of the matrices, and mind the sign.", 76)
