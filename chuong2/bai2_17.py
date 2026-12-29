import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.17", ten="Matrix equations: solve AX = 2X + B",
    bia=("Matrix", "equations", "no inverse needed", r"AX = 2X + B"),
    mo_ta="Three kinds of matrix equations. Case 1, AX = 2X + B, with every step written out. Case 2, XA = 2X + B, the fast way, with the inverse on the other side. Case 3, AX − XB = C, where X cannot be factored out, so we compare entries.",
    luyen="Solve XA = X + B for A = [2 1 0; 0 2 1; 0 0 2], B = [2 3 3; 1 0 1].", dap_an="X(A − I) = B, so X = B(A − I)⁻¹ = [2 1 2; 1 −1 2]. X is 2×3, and the inverse goes on the right.",
    the="matrix equation, inverse matrix, row reduction")


class Bai2_17(Bai):
    def construct(self):
        self.mo("Three kinds of matrix equations", [r"\text{Case 1:}\quad AX = 2X + B", r"\text{Case 2:}\quad XA = 2X + B", r"\text{Case 3:}\quad AX - XB = C"],
                "Three equations, and in each one we want the matrix X. What changes is where X stands: on the right, on the left, or both. That decides the method.", 72)

        # ----- Trường hợp 1: AX -----
        self.bang(-6.3, 12.4, 2.3, 58, 0.36)
        self.canh("^Case one. X is on the right of A. ^Step one: collect the X terms on the left side.",
                  r"AX = 2X + B,\qquad A = " + mt("3 1; 2 5") + r",\;\; B = " + mt("4 1; 9 4"), r"AX - 2X = B", td="Case 1: AX")
        self.canh("^Step two: factor out X. But you cannot write A minus two, because a matrix minus a number makes no sense. ^Write two X as two I times X. The identity changes nothing. ^Now both terms have a matrix on the left of X, and X comes out on the right.",
                  (r"(A - 2)X = B \quad \times", DO), (r"AX - 2I\,X = B", CAM), (r"(A - 2I)X = B", LUC), nghi=0.8)
        self.canh("Step three: remove A minus {2I|two I}. ^It stands on the left of X, so multiply by its inverse on the left, on both sides. ^On the left side they cancel, and X is alone. ^If you multiply on the right instead, X is in the middle, and nothing cancels.",
                  [r"~(A - 2I)X = B", (r"(A-2I)^{-1}(A - 2I)X = (A-2I)^{-1}B", XANH)], (r"X = (A-2I)^{-1}B", LUC), (r"(A - 2I)\,X\,(A-2I)^{-1} \quad \text{no cancellation}", DO), td="Case 1: which side?", nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 50, 0.26)
        self.canh("^Now the numbers. Subtract two on the diagonal only: three minus two is one, five minus two is three. ^The determinant is three minus two, which is one. ^For the inverse, swap the diagonal, and change the other two signs.",
                  r"A - 2I = " + mt("3 1; 2 5") + "-" + mt("2 0; 0 2") + "=" + mt("1 1; 2 3"), r"\det = 1\cdot3 - 1\cdot2 = 1", r"(A-2I)^{-1} = " + mt("3 -1; -2 1"), td="Case 1: compute")
        self.canh("^Multiply by B, with the inverse on the left. ^Three times four minus nine is three. Three minus four is negative one. ^Negative eight plus nine is one. Negative two plus four is two.",
                  r"~X = " + mt("3 -1; -2 1") + mt("4 1; 9 4"), r"= \begin{bmatrix}3\cdot4 - 1\cdot9 & 3\cdot1 - 1\cdot4\\[5pt] -2\cdot4 + 1\cdot9 & -2\cdot1 + 1\cdot4\end{bmatrix}", (r"X = " + mt("3 -1; 1 2"), LUC), nghi=0.7)
        self.canh("^Check it in the first equation. ^{AX|A X}, and two X plus B, are the same matrix. It works.",
                  r"~AX = " + mt("3 1; 2 5") + mt("3 -1; 1 2") + "=" + mt("10 -1; 11 8"), (r"2X + B = " + mt("6 -2; 2 4") + "+" + mt("4 1; 9 4") + "=" + mt("10 -1; 11 8") + r"\ \checkmark", LUC), td="Case 1: check", nghi=0.8)
        self.het_hinh()
        M = MaTran([r.split() for r in "1 1 4 1;2 3 9 4".split(";")], [-3.2, 0.9, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("A-2I", font_size=36, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("B", font_size=36, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("^You can also skip the inverse. Write A minus {2I|two I} next to B, and row reduce both together. ^Row two minus twice row one. ^Row one minus row two. ^The left side is the identity, so the right side is X.",
                  [M, t], self.khu(M, 1, "R_2-2R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 3 -1"),
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*[M.o[i][j] for i in (0, 1) for j in (2, 3)]), color=LUC, buff=0.2, stroke_width=4)), FadeIn(MathTex("X = " + mt("3 -1; 1 2"), font_size=60, color=LUC).move_to([3.6, 0.9, 0])), FadeIn(MathTex(r"[\,A-2I \mid B\,] \to [\,I \mid X\,]", font_size=50).move_to([0, -1.6, 0]))], td="Case 1: without the inverse", nghi=0.9)
        self.het_hinh()

        # ----- Trường hợp 2: XA -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.34)
        self.canh("^Case two. Same A, same B, but now X is on the left of A. ^The steps are the same, so go fast: X times A minus {2I|two I} is B. ^This time the inverse goes on the right. ^We already have it, so one multiplication is enough. ^X is ten, negative three, nineteen, negative five.",
                  r"XA = 2X + B", r"X(A - 2I) = B", (r"X = B(A-2I)^{-1}", LUC), r"X = " + mt("4 1; 9 4") + mt("3 -1; -2 1"), (r"X = " + mt("10 -3; 19 -5"), LUC), td="Case 2: XA, the fast way", nghi=0.8)
        self.canh("Compare the two cases. ^With the same A and the same B, the answers are completely different. ^So the inverse always goes on the side where the matrix was.",
                  [r"~AX = 2X + B:\;\; X = (A-2I)^{-1}B = " + mt("3 -1; 1 2"), r"XA = 2X + B:\;\; X = B(A-2I)^{-1} = " + mt("10 -3; 19 -5")], (r"\text{Matrix on the left} \to \text{inverse on the left. Same for the right.}", LUC), td="Case 1 and case 2", nghi=0.9)
        self.het_hinh()

        # ----- Trường hợp 3: AX và XB -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.32)
        self.canh("^Case three. X has a matrix on its left in one term, and on its right in the other. ^You cannot factor X out. A minus B, times X, would be wrong, because {XB|X B} is not {BX|B X}. ^So no inverse helps. Instead, name the four entries of X, and compare.",
                  r"AX - XB = C:\quad A = " + mt("1 1; 0 2") + r",\; B = " + mt("3 0; 1 4") + r",\; C = " + mt("-5 -5; 0 -2"), (r"(A - B)X = C \quad \times", DO), (r"X = " + mt("a b; c d"), LUC), td="Case 3: AX and XB")
        self.canh("^First, {A|eigh} times X. ^Then X times B. ^Subtract, entry by entry.",
                  r"~AX = " + mt("1 1; 0 2") + mt("a b; c d") + "=" + mt("a+c b+d; 2c 2d"), r"XB = " + mt("a b; c d") + mt("3 0; 1 4") + "=" + mt("3a+b 4b; 3c+d 4d"),
                  (r"AX - XB = " + mt("-2a-b+c -3b+d; -c-d -2d"), XANH), td="Case 3: two products", nghi=0.7)
        T = MaTran([["-2a-b+c", "-3b+d"], ["-c-d", "-2d"]], [-3.9, 1.2, 0], cot=2.5, hang=1.05, co=48, vach=0, mau=(MUC, MUC))
        U = MaTran([["-5", "-5"], ["0", "-2"]], [1.3, 1.2, 0], cot=1.2, hang=1.05, co=48, vach=0, mau=(MUC, MUC))
        o_ = [None]
        self.bang(-6.3, 12.4, -0.55, 46, 0.22)

        def o(i, j, tex):
            def chay():
                g = VGroup(T.tru(i, j), U.tru(i, j))
                ra = [FadeIn(g)] + ([FadeOut(o_[0])] if o_[0] else [])
                o_[0] = g
                return [*ra, (tex, LUC)]
            return chay
        self.canh("This must equal C. Four entries, four small equations. ^Start with the entry that has a single unknown. Negative two d is negative two, so d is one. ^Next, negative c minus d is zero, so c is negative one. ^Negative three b plus one is negative five, so b is two. ^Last, negative {2a|two a}, minus two, minus one, is negative five, so {a|eigh} is one.",
                  lambda: [*self.xoa(), FadeIn(T), FadeIn(U), FadeIn(MathTex("=", font_size=56).move_to([-0.5, 1.2, 0])), *o(1, 1, r"-2d = -2 \;\Rightarrow\; d = 1")()], o(1, 0, r"-c - 1 = 0 \;\Rightarrow\; c = -1"), o(0, 1, r"-3b + 1 = -5 \;\Rightarrow\; b = 2"),
                  o(0, 0, r"-2a - 2 - 1 = -5 \;\Rightarrow\; a = 1"), td="Case 3: compare entries")
        self.canh("^So X is one, two, negative one, one.", lambda: [FadeOut(o_[0]), FadeIn(MathTex(r"X = " + mt("1 2; -1 1"), font_size=60, color=LUC).move_to([4.7, -1.6, 0]))], nghi=1)
        self.nho([r"AX - 2X = (A - 2I)X, \;\text{ never } A - 2", r"MX = B:\;\; X = M^{-1}B", r"XM = B:\;\; X = BM^{-1}", r"AX - XB = C:\;\; \text{compare the entries of } X"],
                 "To recap. ^A number becomes a multiple of the identity. ^If the matrix is on the left of X, the inverse goes on the left. ^If it is on the right, the inverse goes on the right. ^And if X has a matrix on both sides, compare entries.")
        self.luyen([r"XA = X + B", r"A = " + mt("2 1 0; 0 2 1; 0 0 2") + r",\quad B = " + mt("2 3 3; 1 0 1")], "What is the size of X? Which side does the inverse go on?", "Your turn. Find X. First, what is its size? And which side does the inverse go on?", 76)
