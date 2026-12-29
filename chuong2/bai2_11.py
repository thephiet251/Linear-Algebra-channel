import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.11", ten="Inverse of a 3×3 matrix by row operations",
    bia=("Inverse of", "a 3×3", "one clean sweep", r"[\,A \mid I\,] \to [\,I \mid A^{-1}]"),
    mo_ta="Find the inverse of a 3×3 matrix by reducing [A | I] to [I | A⁻¹], see why the method works, and check the answer in seconds. Then find an inverse from an equation such as A² − 3A + 2I = 0.",
    luyen="Find the inverse of [2 3 1; 1 1 1; 3 4 1].", dap_an="[−3 1 2; 2 −1 −1; 1 1 −1]. Swap the first two rows first, so that the pivot is 1.",
    the="inverse matrix, row operations, gauss jordan")


class Bai2_11(Bai):
    def construct(self):
        self.mo("Find the inverse", [r"A = " + mt("1 2 1; 2 5 3; 1 3 3")], "How do you find the inverse of a three by three matrix? One idea does it: do the same row operations to A, and to the identity.", 84)
        M = MaTran([r.split() for r in "1 2 1 1 0 0;2 5 3 0 1 0;1 3 3 0 0 1".split(";")], [-2.4, 0.6, 0], cot=1.05, hang=1.05, vach=3)
        ten = VGroup(MathTex("A", font_size=44, color=NHAT).move_to(M.cho(0, 1) + UP * 0.95), MathTex("I", font_size=44, color=NHAT).move_to(M.cho(0, 4) + UP * 0.95))
        self.canh("^Write A on the left, and the identity on the right. The goal: turn the left side into the identity. ^Then the right side is the inverse.", [M, ten], None, td="Set up [A | I]")
        self.canh("^Clear the first column. Row two minus twice row one, ^and row three minus row one.",
                  self.khu(M, 1, "R_2-2R_1", "0 1 1 -2 1 0"), self.khu(M, 2, "R_3-R_1", "0 1 2 -1 0 1"), td="Down: clear below the diagonal")
        self.canh("^Row three minus row two. Now the left side is triangular, with ones on the diagonal.", self.khu(M, 2, "R_3-R_2", "0 0 1 1 -1 1"))
        self.canh("Now go up. ^Row two minus row three. ^Row one minus row three. ^And row one minus twice row two.",
                  self.khu(M, 1, "R_2-R_3", "0 1 0 -3 2 -1"), self.khu(M, 0, "R_1-R_3", "1 2 0 0 1 -1"), self.khu(M, 0, "R_1-2R_2", "1 0 0 6 -3 1"), td="Up: clear above the diagonal")
        ten2 = VGroup(MathTex("I", font_size=44, color=NHAT).move_to(ten[0]), MathTex("A^{-1}", font_size=44, color=LUC).move_to(ten[1]))
        khung = SurroundingRectangle(VGroup(*[M.o[i][j] for i in range(3) for j in (3, 4, 5)]), color=LUC, buff=0.18, stroke_width=4)
        self.canh("^The left side is the identity. So the right side is the inverse.", lambda: [FadeOut(M.nhan), FadeOut(ten), ten2, Create(khung)])
        self.canh("Why does this work? ^Every row operation multiplies from the left by some matrix. Call them all together E. ^E turns A into the identity, so E is A inverse. ^And A inverse times the identity is A inverse.",
                  *[FadeIn(MathTex(t, font_size=46, color=c).move_to([-5.6 + dx, -2.2, 0], aligned_edge=LEFT)) for t, dx, c in ((r"E\,[\,A \mid I\,]", 0, MUC), (r"= [\,EA \mid E\,]", 2.6, MUC), (r"= [\,I \mid A^{-1}\,]", 6.2, LUC))], td="Why it works")
        self.het_hinh()
        self.bang_rong()
        self.canh("Always check. You do not need all nine entries. ^Multiply A by the first column of your answer. ^You should get one, zero, zero. ^A mistake almost always shows up here.",
                  r"A\cdot" + cot(6, -3, 1) + "=" + cot("6-6+1", "12-15+3", "6-9+3"), (r"=" + cot(1, 0, 0) + r"\ \checkmark", LUC), None, td="A quick check", nghi=0.6)
        self.canh("And for a two by two, skip the row operations. ^Swap the diagonal, change two signs, and divide by the determinant.",
                  r"~\begin{bmatrix}a&b\\c&d\end{bmatrix}^{-1} = \frac{1}{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}", td="Faster for 2×2", nghi=1.2)
        self.canh("Sometimes you are not given A, only an equation for it. ^For example, A squared minus {3A|three A} plus {2I|two I} is zero. ^Move the identity to the other side, and take A out as a factor. ^So A times something is the identity. That something is the inverse.",
                  r"~A^2 - 3A + 2I = 0", r"A\,(3I - A) = 2I", (r"A^{-1} = \tfrac12(3I - A)", LUC), td="Inverse from an equation", nghi=0.8)
        self.canh("And three rules you will use all the time. ^For a product, the order is reversed. ^The transpose can be done before or after. ^And a number k becomes one over k.",
                  r"~(AB)^{-1} = B^{-1}A^{-1}", r"(A^T)^{-1} = (A^{-1})^T", r"(kA)^{-1} = \tfrac1k\,A^{-1}", td="Rules for inverses", nghi=0.8)
        self.nho([r"[\,A \mid I\,] \longrightarrow [\,I \mid A^{-1}\,]", r"\text{Go down first, then up}", r"\text{A zero row on the left means: no inverse}", r"(AB)^{-1} = B^{-1}A^{-1}"],
                 "To recap. ^Turn A into the identity, and the identity turns into the inverse. ^Go down first, then up. ^If a zero row appears on the left, there is no inverse. ^And the inverse of a product reverses the order.")
        self.luyen([mt("2 3 1; 1 1 1; 3 4 1") + "^{-1}"], "Which row would you put first?", "Your turn. Find this inverse. Before you start: which row would you put first?", 96)
