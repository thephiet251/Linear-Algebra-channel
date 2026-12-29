import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.16", ten="Linear systems 7: with the inverse, determinant and rank",
    bia=("Linear systems", "revisited", "inverse, determinant, rank", r"x = A^{-1}b"),
    mo_ta="Back to linear systems, now with more tools. Solve with the inverse when the right side changes, use the determinant to test for a unique solution, find a single unknown with Cramer's rule, and count solutions with the rank.",
    luyen="For which m does mx + y + z = 1, x + my + z = 1, x + y + mz = −2 have exactly one solution? What happens for the other values of m?", dap_an="det = (m − 1)²(m + 2), so one solution when m ≠ 1 and m ≠ −2. When m = 1, the rows say 1 = −2: no solution. When m = −2, both ranks are 2, so there are infinitely many: (t, t, 1 + t).",
    the="system of linear equations, inverse matrix, determinant, cramer's rule, rank, Rouché–Capelli theorem, homogeneous system")


class Bai2_16(Bai):
    def construct(self):
        self.mo("Linear systems, with new tools", [r"Ax = b", r"A^{-1},\qquad \det A,\qquad r(A)"],
                "You can already solve linear systems by elimination. Now you also know inverses, determinants, and the rank. When does each one save you time?", 84)
        self.bang(-6.3, 12.4, 2.3, 54, 0.3)
        self.canh("First, the inverse. ^A system is one matrix equation: A x equals b. ^Multiply by the inverse on the left, and x is A inverse b. ^For this matrix, we found the inverse in an earlier lesson.",
                  r"Ax = b", (r"x = A^{-1}b", LUC), r"A = " + mt("1 2 1; 2 5 3; 1 3 3") + r",\qquad A^{-1} = " + mt("6 -3 1; -3 2 -1; 1 -1 1"), td="Tool 1: the inverse")
        self.canh("^Take b equal to four, nine, eight. One multiplication gives five, negative two, three. ^Now change the right side to one, zero, two. ^You don't start again. Just multiply: eight, negative five, three.",
                  r"~A^{-1}" + cot(4, 9, 8) + "=" + cot("24-27+8", "-12+18-8", "4-9+8") + "=" + cot(5, -2, 3), None, (r"A^{-1}" + cot(1, 0, 2) + "=" + cot("6-0+2", "-3+0-2", "1-0+2") + "=" + cot(8, -5, 3), LUC), nghi=0.8)
        self.canh("So when is it worth it? ^For one system, elimination is faster. ^Use the inverse when A stays the same, and b keeps changing.",
                  r"~\text{One system: eliminate}", (r"\text{Same } A, \text{ many } b: \text{ use } A^{-1}", LUC), nghi=0.8)
        self.het_hinh()
        self.canh("Second, the determinant. ^If it is not zero, the inverse exists, so there is exactly one solution, whatever b is. ^Remember this system with m? Its determinant is {m²|m squared} minus four. ^So there is one solution exactly when m is neither two nor negative two. No elimination.",
                  r"\det A \neq 0 \iff \text{exactly one solution}", [r"\left\{\begin{aligned} x + y + z &= 2\\ x + 2y + 3z &= 5\\ 2x + 3y + m^2z &= m + 5\end{aligned}\right.\qquad \begin{vmatrix}1&1&1\\1&2&3\\2&3&m^2\end{vmatrix} = m^2 - 4"], (r"\text{One solution} \iff m \neq \pm2", LUC), td="Tool 2: the determinant", nghi=0.8)
        self.canh("But if the determinant is zero, be careful. ^It only says: not exactly one. There may be none, or infinitely many. ^To decide, go back to elimination. ^There is one exception: when every right side is zero. Then all zeros always works, so a zero determinant means infinitely many.",
                  (r"~\det A = 0:\; \text{none, or infinitely many}", DO), r"\text{To decide: eliminate}", (r"Ax = 0,\; \det A = 0:\; \text{infinitely many}", CAM), td="When the determinant is zero", nghi=0.9)
        self.het_hinh()
        self.canh("Sometimes you need only one unknown. ^Here, find only y. ^Cramer's rule: divide two determinants. Below, the determinant of A. ^On top, the same one, but the y column is replaced by the right side. Four minus three is one. Fourteen minus fifteen is negative one. ^So y is negative one, and we never touched x.",
                  r"\left\{\begin{aligned} 2x + 5y &= 1\\ 3x + 7y &= 2\end{aligned}\right.\qquad y = \;?", None, (r"y = \frac{\begin{vmatrix}2&\mathbf{1}\\3&\mathbf{2}\end{vmatrix}}{\begin{vmatrix}2&5\\3&7\end{vmatrix}} = \frac{4 - 3}{14 - 15}", XANH), (r"y = -1", LUC), td="Only one unknown? Cramer's rule", nghi=0.9)
        self.het_hinh()
        self.canh("Third, the rank. It counts the solutions. ^Compare the rank of A with the rank of A next to b. ^If b raises the rank, a row says zero equals something else. No solution. ^If the ranks are equal, there is a solution. ^And the number of free unknowns is n minus the rank.",
                  r"\text{Compare } r(A) \text{ with } r(A|b)", (r"r(A) < r(A|b):\; \text{no solution}", DO), (r"r(A) = r(A|b):\; \text{solutions exist}", LUC), (r"\text{free unknowns} = n - r(A)", XANH), td="Tool 3: the rank", nghi=0.8)
        self.canh("Back to our system with m, after elimination. ^For m equal to two, the last row is zero. Both ranks are two, with three unknowns, so one is free: infinitely many. ^For m equal to negative two, b raises the rank to three. There is no solution.",
                  [r"~\left[\begin{array}{ccc|c}1&1&1&2\\0&1&2&3\\0&0&m^2-4&m-2\end{array}\right]", (r"m = 2:\;\; r(A) = r(A|b) = 2,\;\; 3 - 2 = 1 \text{ free unknown}", LUC)], (r"m = -2:\;\; r(A) = 2,\;\; r(A|b) = 3,\;\; \text{no solution}", DO), nghi=0.9)
        self.nho([r"\text{Solve one system: eliminate}", r"\text{Same } A, \text{ new } b:\; x = A^{-1}b", r"\text{Exactly one solution?}\; \det A \neq 0", r"\text{How many solutions? Compare ranks}"],
                 "To recap, choose the tool by the question. ^To solve one system, eliminate. ^If only the right side changes, use the inverse. ^If you are asked about a unique solution, use the determinant. ^And to count the solutions, compare the ranks.")
        self.luyen([r"\left\{\begin{aligned} mx + y + z &= 1 \\ x + my + z &= 1 \\ x + y + mz &= -2\end{aligned}\right."], "One solution for which m? And the other values?", "Your turn, with m in every equation. For which m is there exactly one solution? And what happens for the other values of m?", 90)
