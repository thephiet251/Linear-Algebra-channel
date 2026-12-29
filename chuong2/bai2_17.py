import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.17", ten="Matrix equations: solve AX = 2X + B",
    bia=("Matrix", "equations", "no inverse needed", r"AX = 2X + B"),
    mo_ta="Solve AX = 2X + B. Avoid the two classic mistakes, then find X without ever computing an inverse. Then solve AX − XB = C, where X cannot be factored out.",
    luyen="Solve XA = X + B for A = [2 1 0; 0 2 1; 0 0 2], B = [2 3 3; 1 0 1].", dap_an="X(A − I) = B, so X = B(A − I)⁻¹ = [2 1 2; 1 −1 2]. X is 2×3, and the inverse goes on the right.",
    the="matrix equation, inverse matrix, row reduction")


class Bai2_17(Bai):
    def construct(self):
        self.mo("Find the matrix X", [r"AX = 2X + B", r"A = " + mt("3 1; 2 5") + r",\quad B = " + mt("4 1; 9 4")], "This looks like an ordinary equation. But with matrices, two habits from algebra will get you into trouble.", 76)
        self.bang(-6.3, 12.4, 2.3, 68, 0.4)
        self.canh("^Collect the X terms on the left. ^Now factor out X. ^The first mistake is to write A minus two. You cannot subtract a number from a matrix. ^It must be two times the identity.",
                  r"AX - 2X = B", None, (r"(A - 2)X = B \quad \times", DO), (r"(A - 2I)X = B", LUC), td="Isolate X")
        self.canh("^The second mistake is about sides. ^X is on the right of A minus {2I|two I}, so the inverse goes on the left. The order matters.",
                  (r"X = B(A-2I)^{-1} \quad \times", DO), (r"X = (A-2I)^{-1}B", LUC))
        self.bang(-6.3, 12.4, 2.3)
        self.canh("^Compute A minus {2I|two I}. Its determinant is one. ^The inverse: swap the diagonal, and change the other two signs. ^Then multiply.",
                  r"~A - 2I = " + mt("1 1; 2 3") + r",\quad \det = 1", r"(A-2I)^{-1} = " + mt("3 -1; -2 1"), [r"X = " + mt("3 -1; -2 1") + mt("4 1; 9 4"), (r"X = " + mt("3 -1; 1 2"), LUC)], td="Way 1: use the inverse")
        M = MaTran([r.split() for r in "1 1 4 1;2 3 9 4".split(";")], [-3.2, 0.9, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("A-2I", font_size=36, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("B", font_size=36, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("The faster way never finds the inverse. ^Write A minus {2I|two I} next to B, and row reduce both together.", [*self.xoa(), M, t], td="Way 2: reduce [A − 2I | B]")
        self.canh("^Row two minus twice row one. ^Row one minus row two. ^The left side is the identity, so the right side is X.",
                  self.khu(M, 1, "R_2-2R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 3 -1"),
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*[M.o[i][j] for i in (0, 1) for j in (2, 3)]), color=LUC, buff=0.2, stroke_width=4)), FadeIn(MathTex("X = " + mt("3 -1; 1 2"), font_size=60, color=LUC).move_to([3.6, 0.9, 0]))])
        self.canh("^Two row operations, and no inverse. It works because every row operation acts on both sides at once.", FadeIn(MathTex(r"[\,M \mid B\,] \to [\,I \mid M^{-1}B\,]", font_size=54).move_to([0, -1.6, 0])), nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.27)
        self.canh("What if X has a matrix on each side? ^Then you cannot factor X out, and no inverse helps. ^Name the four entries, and compare. ^Each entry of the matrix gives one equation. ^Start with the ones that have a single unknown.",
                  r"AX - XB = C:\quad A = " + mt("1 1; 0 2") + r",\; B = " + mt("3 0; 1 4") + r",\; C = " + mt("-5 -5; 0 -2"), r"X = " + mt("a b; c d"),
                  (mt("-2a+c-b -3b+d; -c-d -2d") + "=" + mt("-5 -5; 0 -2"), XANH), None, td="X between two matrices")
        self.canh("^{−2d|Negative two d} is negative two, so d is one. ^Then c is negative one. ^{−3b|Negative three b} plus one is negative five, so b is two. ^And a is one.",
                  [(r"~" + mt("-2a+c-b -3b+d; -c-d -2d") + "=" + mt("-5 -5; 0 -2"), XANH), (r"-2d = -2 \;\Rightarrow\; d = 1", LUC)], (r"c = -d = -1", LUC), (r"-3b + 1 = -5 \;\Rightarrow\; b = 2", LUC), (r"-2a - 1 - 2 = -5 \;\Rightarrow\; a = 1", LUC), nghi=1)
        self.nho([r"AX - 2X = (A - 2I)X", r"MX = B:\; X = M^{-1}B \qquad XM = B:\; X = BM^{-1}", r"\text{Faster: } [\,M \mid B\,] \to [\,I \mid X\,]", r"AX - XB = C:\; \text{compare the entries of } X"],
                 "To recap. ^A number becomes a multiple of the identity. ^Keep track of the side. ^Reduce M next to B, instead of finding an inverse. ^And if X has matrices on both sides, compare entries.")
        self.luyen([r"XA = X + B", r"A = " + mt("2 1 0; 0 2 1; 0 0 2") + r",\quad B = " + mt("2 3 3; 1 0 1")], "What is the size of X? Which side does the inverse go on?", "Your turn. Find X. First, what is its size? And which side does the inverse go on?", 76)
