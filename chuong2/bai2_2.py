import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.2", ten="Matrix multiplication and matrix polynomials",
    bia=("Polynomial", "of a matrix", "factor it first", r"f(A) = A^2 - 3A + 2I"),
    mo_ta="Compute f(A) = A² − 3A + 2I, step by step and then by factoring the polynomial. Plus a shortcut for the trace of ABᵀ.",
    luyen="Compute f(A) for f(x) = x² − 1 and A = [1 2; 0 3].", dap_an="f(A) = (A − I)(A + I) = [0 2; 0 2]·[2 2; 0 4] = [0 8; 0 8].",
    the="matrix multiplication, matrix polynomial, trace, transpose")


class Bai2_2(Bai):
    def construct(self):
        self.mo("Put a matrix into a polynomial", [r"f(x) = x^2 - 3x + 2,\qquad A = " + mt("1 2; 3 0"), r"f(A) = \;?"],
                "Here is a polynomial, and here is a matrix. What does it mean to plug the matrix in?", 70)
        A, B = MaTran([[1, 2], [3, 0]], [-4.4, 0.6, 0], vach=0), MaTran([[1, 2], [3, 0]], [-1.3, 0.6, 0], vach=0)
        C = MaTran([[r"\cdot"] * 2] * 2, [2.6, 0.6, 0], vach=0)
        for M in (A, B, C):
            VGroup(*M.o[0], *M.o[1]).set_color(MUC)
        C.mau = (LUC, LUC)
        bang = MathTex("=", font_size=60).move_to([0.6, 0.6, 0])
        h = lambda i: RoundedRectangle(corner_radius=0.15, width=2.2, height=0.85, stroke_width=0, fill_color="#BFD3F7", fill_opacity=1).move_to((A.cho(i, 0) + A.cho(i, 1)) / 2).set_z_index(-1)
        c = lambda j: RoundedRectangle(corner_radius=0.15, width=0.95, height=1.8, stroke_width=0, fill_color="#F6C9C5", fill_opacity=1).move_to((B.cho(0, j) + B.cho(1, j)) / 2).set_z_index(-1)
        hh, cc = h(0), c(0)
        t = [None]

        def o(i, j, tex, v):
            def chay():
                moi = MathTex(tex, font_size=54, color=LUC).move_to([0, -1.6, 0])
                ra = [Transform(hh, h(i)), Transform(cc, c(j)), FadeIn(moi), C.doi(i, j, v)] + ([FadeOut(t[0])] if t[0] else [])
                t[0] = moi
                return ra
            return chay
        self.canh("First, A squared. ^Take a row from the left, and a column from the right. ^One times one, plus two times three, is seven. ^One times two, plus two times zero, is two. ^Next row: three. ^And six.",
                  [A, B, C, bang, hh, cc], o(0, 0, r"1\cdot1 + 2\cdot3 = 7", 7), o(0, 1, r"1\cdot2 + 2\cdot0 = 2", 2), o(1, 0, r"3\cdot1 + 0\cdot3 = 3", 3), o(1, 1, r"3\cdot2 + 0\cdot0 = 6", 6), td="Row times column")
        self.bang_rong()
        self.canh("^Now the polynomial. A constant becomes that constant times the identity matrix. ^Add entry by entry, ^and we get the answer.",
                  [*[FadeOut(m) for m in (A, B, C, bang, hh, cc, t[0]) if m], *[FadeOut(m) for m in self.mobjects if isinstance(m, MathTex)], r"f(A) = A^2 - 3A + 2I"],
                  r"= " + mt("7 2; 3 6") + "-" + mt("3 6; 9 0") + "+" + mt("2 0; 0 2"), (r"f(A) = " + mt("6 -4; -6 8"), LUC), td="Way 1: term by term")
        self.canh("Here is a faster way. ^Factor the polynomial first. ^The same factoring works for A, because powers of A commute with each other.",
                  r"~x^2 - 3x + 2 = (x-1)(x-2)", (r"f(A) = (A - I)(A - 2I)", XANH), td="Way 2: factor first")
        self.canh("^Just subtract on the diagonals, ^and do a single multiplication. Same answer.",
                  r"= " + mt("0 2; 3 -1") + mt("-1 2; 3 -2"), (r"f(A) = " + mt("6 -4; -6 8"), LUC), nghi=0.9)
        self.canh("One more shortcut. ^Suppose you only need the trace of A times B transpose. ^You don't need the product at all. ^Multiply matching entries, and add everything up.",
                  [r"~A = " + mt("2 1 0; 1 -1 3") + r",\;\; B = " + mt("1 4 2; 0 2 1")], r"\mathrm{tr}(AB^T) = \sum a_{ij}\,b_{ij}",
                  [r"= (2 + 4 + 0) + (0 - 2 + 3)", (r"= 7", LUC)], td="Bonus: a trace shortcut", nghi=0.9)
        self.nho([r"(AB)_{ij} = \text{row } i \text{ of } A \cdot \text{column } j \text{ of } B", r"\text{In } f(A), \text{ the constant } c \text{ becomes } cI", r"\text{Factor } f \text{ first when you can}"],
                 "To recap. ^Row times column. ^A constant becomes a multiple of the identity. ^And factor the polynomial first, when you can.")
        self.luyen([r"f(x) = x^2 - 1,\quad A = " + mt("1 2; 0 3")], "Compute f(A).", "Your turn. Compute f of A, with just one multiplication.", 76)
