import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.9", ten="Matrix multiplication and matrix polynomials",
    bia=("Polynomial", "of a matrix", "factor it first", r"f(A) = A^2 - 3A + 2I"),
    mo_ta="Compute f(A) = A² − 3A + 2I, step by step and then by factoring the polynomial. Plus matrix sizes, a picture of why AB and BA differ, a shortcut for the trace of ABᵀ, and a high power found from its pattern.",
    luyen="Compute f(A) for f(x) = x² − x − 2 and A = [1 2 0; 0 1 1; 1 0 2].", dap_an="f(A) = (A − 2I)(A + I) = [−1 2 0; 0 −1 1; 1 0 0]·[2 2 0; 0 2 1; 1 0 3] = [−2 2 2; 1 −2 2; 2 2 0].",
    the="matrix multiplication, matrix polynomial, trace, transpose")


class Bai2_9(Bai):
    def construct(self):
        self.mo("Put a matrix into a polynomial", [r"f(x) = x^2 - 3x + 2,\qquad A = " + mt("1 2; 3 0"), r"f(A) = \;?"],
                "Here is a polynomial, and here is a matrix. What does it mean to plug the matrix in? First we need to multiply matrices.", 70)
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

        # ----- Kích thước -----
        self.het_hinh()
        self.bang_rong()
        self.canh("^Row times column only works if the row and the column have the same length. So look at the sizes first. Here are two matrices, both two by three. ^For A times B, the inner numbers are three and two. They are different, so the product does not exist. ^For A times B transpose, the inner numbers are both three, so it works. ^The outer numbers give the size of the answer: two by two.",
                  r"A = " + mt("2 1 0; 1 -1 3") + r",\;\; B = " + mt("1 4 2; 0 2 1"), (r"AB:\;\; (2\times\boxed{3})(\boxed{2}\times3) \quad \times", DO), (r"AB^T:\;\; (2\times\boxed{3})(\boxed{3}\times2) \quad \checkmark", LUC), (r"\text{size of } AB^T = 2\times2", LUC), td="Check the sizes first", nghi=0.8)

        # ----- Thứ tự nhân -----
        self.het_hinh()
        trai, phai = Phang((-3.5, -2.2), 0.95, (-2.4, 2.4), (-0.4, 2.4)), Phang((3.5, -2.2), 0.95, (-2.4, 2.4), (-0.4, 2.4))
        hv = lambda P, a, b: VGroup(P.hinh_binh_hanh(a, b), P.vec(*a, XANH), P.vec(*b, DO))
        ht, hp = hv(trai, (1, 0), (0, 1)), hv(phai, (1, 0), (0, 1))
        dau = lambda P, t, m: chu(t, 30, m, dam=True).move_to([P.goc[0], 2.35, 0])
        d1, d2 = dau(trai, "stretch, then turn", XANH), dau(phai, "turn, then stretch", CAM)
        kq = lambda P, t, m: MathTex(t, font_size=42, color=m).scale_to_fit_width(6.2).move_to([P.goc[0], 1.45, 0])
        k1 = kq(trai, r"RS = " + mt("0 -1; 1 0") + mt("2 0; 0 1") + "=" + mt("0 -1; 2 0"), XANH)
        k2 = kq(phai, r"SR = " + mt("2 0; 0 1") + mt("0 -1; 1 0") + "=" + mt("0 -2; 1 0"), CAM)
        gt = VGroup(MathTex(r"S = " + mt("2 0; 0 1") + r"\ \text{stretch}", font_size=42), MathTex(r"R = " + mt("0 -1; 1 0") + r"\ \text{turn}", font_size=42)).arrange(RIGHT, buff=1.6).move_to([0, 1.45, 0])
        self.canh("^Now a warning: order matters. A picture shows why. Take a unit square. ^The matrix S stretches it to twice its width. The matrix R turns it by {π/2|pi over two}.",
                  [FadeIn(trai.hinh), FadeIn(phai.hinh), FadeIn(ht), FadeIn(hp)], FadeIn(gt), td="Order matters: AB and BA")
        self.canh("^On the left, stretch first, ^then turn. The square ends up tall. ^On the right, turn first, ^then stretch. The square ends up wide.",
                  [FadeOut(gt), FadeIn(d1), Transform(ht, hv(trai, (2, 0), (0, 1)))], lambda: Rotate(ht, PI / 2, about_point=trai.p(0, 0)),
                  lambda: [FadeIn(d2), Rotate(hp, PI / 2, about_point=phai.p(0, 0))], Transform(hp, hv(phai, (0, 1), (-2, 0))), lau=1.4, nghi=0.7)
        self.canh("Now multiply. The matrix on the right acts first. ^Stretch, then turn, is R times S. ^Turn, then stretch, is S times R. ^Two different matrices. And look at the columns: they are exactly the two arrows in the picture.",
                  FadeIn(k1), FadeIn(k2), [Indicate(VGroup(*ht[1:]), color=None, scale_factor=1.15), Indicate(VGroup(*hp[1:]), color=None, scale_factor=1.15)], nghi=0.9)
        self.het_hinh()
        self.canh("^So be careful with formulas from school. A plus B, squared, gives four terms. ^You cannot join A B and B A into two A B, ^unless A and B commute, which means A B equals B A.",
                  r"(A+B)^2 = A^2 + AB + BA + B^2", (r"\ne A^2 + 2AB + B^2 \text{ in general}", DO), (r"\text{equal only when } AB = BA", LUC), td="Order matters: AB and BA", nghi=0.7)

        # ----- Đa thức -----
        self.canh("^Back to our polynomial. A constant becomes that constant times the identity matrix. ^We already have A squared. Add entry by entry, ^and we get the answer.",
                  [r"~f(A) = A^2 - 3A + 2I"], r"= " + mt("7 2; 3 6") + "-" + mt("3 6; 9 0") + "+" + mt("2 0; 0 2"), (r"f(A) = " + mt("6 -4; -6 8"), LUC), td="Way 1: term by term")
        self.canh("Here is a faster way. ^Factor the polynomial first. ^The same factoring works here, because A commutes with itself and with the identity.",
                  r"~x^2 - 3x + 2 = (x-1)(x-2)", (r"f(A) = (A - I)(A - 2I)", XANH), td="Way 2: factor first")
        self.canh("^Just subtract on the diagonals, ^and do a single multiplication. Same answer.",
                  r"= " + mt("0 2; 3 -1") + mt("-1 2; 3 -2"), (r"f(A) = " + mt("6 -4; -6 8"), LUC), nghi=0.9)
        self.canh("One more shortcut. ^Suppose you only need the trace of A times B transpose. ^You don't need the product at all. ^Multiply matching entries, and add everything up.",
                  [r"~A = " + mt("2 1 0; 1 -1 3") + r",\;\; B = " + mt("1 4 2; 0 2 1")], r"\mathrm{tr}(AB^T) = \sum a_{ij}\,b_{ij}",
                  [r"= (2 + 4 + 0) + (0 - 2 + 3)", (r"= 7", LUC)], td="Bonus: a trace shortcut", nghi=0.9)
        self.bang(-6.3, 12.4, 2.3, 54, 0.3)
        self.canh("Last type: a high power. ^Compute the first few, and watch what changes. ^Every multiplication by A adds two in the corner. ^So after n steps, the corner is {2n|two n}. ^With n equal to two thousand twenty seven, there is nothing left to compute.",
                  [r"~A = " + mt("1 2; 0 1") + r",\quad A^2 = " + mt("1 4; 0 1")], r"A^3 = " + mt("1 6; 0 1"), (r"A^n = " + mt("1 2n; 0 1"), LUC), (r"n = 2027:\;\; 2n = 4054", CAM), td="High powers: find the pattern", nghi=0.9)
        self.nho([r"(AB)_{ij} = \text{row } i \text{ of } A \cdot \text{column } j \text{ of } B", r"\text{Order matters: } AB \ne BA \text{ in general}", r"\text{In } f(A), \; c \text{ becomes } cI. \text{ Factor } f \text{ first when you can}", r"\text{High power: compute } A^2,\, A^3 \text{ and find the pattern}"],
                 "To recap. ^Row times column. ^Order matters. ^In a polynomial, a constant becomes a multiple of the identity, and factoring first saves work. ^And for a high power, look for the pattern.")
        self.luyen([r"f(x) = x^2 - x - 2,\quad A = " + mt("1 2 0; 0 1 1; 1 0 2")], "Compute f(A).", "Your turn, with a three by three matrix. Compute f of A, with just one multiplication.", 76)
