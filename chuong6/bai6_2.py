import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="6.2", ten="Eigenvalues of a 3 by 3 matrix, long way and shortcut",
    bia=("3×3 eigenvalues", "without the cubic", "look at A − I", r"\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}"),
    mo_ta="Find the eigenvalues and eigenspaces of a 3 by 3 matrix. First with a determinant that factors nicely, then with a shortcut that never writes a cubic. Plus matrices with zeros in a column, and triangular ones.",
    luyen="Find the eigenvalues and eigenspaces of [4 1 −1; 2 5 −2; 1 1 2].", dap_an="A − 3I has rank 1, so 3 counts twice, and its eigenspace is the plane x + y − z = 0. The trace is 11, so the last one is 5, with eigenvector (1, 2, 1).",
    the="eigenvalue, eigenspace, characteristic polynomial, 3x3 matrix, trace")


class Bai6_2(Bai):
    def construct(self):
        self.mo("Find the eigenvalues and eigenspaces", [r"A = " + mt("2 1 1; 1 2 1; 1 1 2")], "For a three by three matrix, the characteristic equation is a cubic. Let's see how to avoid solving one.", 84)
        self.bang_rong()
        self.canh("The standard way. ^We need this determinant to be zero. ^Don't expand it yet. Add rows two and three to row one. Every entry becomes four minus lambda.",
                  r"\begin{vmatrix}2-\lambda&1&1\\1&2-\lambda&1\\1&1&2-\lambda\end{vmatrix} = 0", r"R_1 + R_2 + R_3:\;\; (4-\lambda,\; 4-\lambda,\; 4-\lambda)", td="Way 1: determinant")
        self.canh("^Take it out as a factor. ^Then subtract the row of ones from the others, and the matrix becomes triangular. ^So lambda is four, or one, and one counts twice.",
                  r"~(4-\lambda)\begin{vmatrix}1&1&1\\1&2-\lambda&1\\1&1&2-\lambda\end{vmatrix} = 0", r"(4-\lambda)(1-\lambda)^2 = 0", (r"\lambda = 4,\quad \lambda = 1 \text{ (twice)}", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(x=-6.3, rong=6.4, y=2.3)
        K = KhongGian(goc=(3.7, -0.5), u=1.1, truc=2.1)
        self.canh("Now the eigenspaces. ^For lambda one, all three rows say the same thing: x plus y plus z is zero. ^That is a whole plane of eigenvectors, of dimension two.",
                  r"\lambda = 1:\;\; x + y + z = 0", [K.hinh, K.mat((1, -1, 0), (1, 1, -2), 1.0), K.vec((1, -1, 0), XANH, "u_1"), K.vec((1, 0, -1), XANH, "u_2", huong=(-0.5, -0.9, 0)), (r"u_1 = (1,-1,0),\; u_2 = (1,0,-1)", XANH)], td="Eigenspaces")
        self.canh("^For lambda four, every row of A adds up to four. So one, one, one works. ^It is a line, perpendicular to the plane.",
                  [(r"\lambda = 4:\;\; u_3 = (1,1,1)", DO), K.vec((1, 1, 1), DO, "u_3", huong=(0.6, 0.8, 0))], None, nghi=0.9)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now the shortcut, with no determinant at all. ^Subtract one on the diagonal. Every row is one, one, one. ^The rank is one, so the solutions have dimension two. Lambda one counts at least twice. ^The trace is six, and the eigenvalues add up to six. ^So the last one is six minus one minus one. Four.",
                  r"A - I = " + mt("1 1 1; 1 1 1; 1 1 1"), (r"r = 1 \;\Rightarrow\; \dim = 3 - 1 = 2 \;\Rightarrow\; \lambda = 1, 1", XANH), r"\mathrm{tr}\,A = 6", (r"\lambda_3 = 6 - 1 - 1 = 4", LUC), td="Way 2: no cubic", nghi=1)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.3)
        self.canh("Another shape to recognize: zeros. ^In the first column, only the top entry is not zero. ^So one is an eigenvalue. ^The rest comes from the two by two block: trace seven, determinant ten. ^Two and five. No cubic again.",
                  r"B = " + mt("1 1 3; 0 4 1; 0 2 3"), (r"\lambda_1 = 1", XANH), r"\begin{bmatrix}4&1\\2&3\end{bmatrix}:\;\; \mathrm{tr} = 7,\;\; \det = 10", (r"\lambda = 1,\; 2,\; 5", LUC), td="Zeros in a column")
        self.canh("Now one eigenvector, for lambda two. ^Subtract two on the diagonal. ^The last two rows are the same: {2y|two y} plus z is zero. Take y equal to one, so z is negative two. ^The first row gives x: y plus {3z|three z}, which is negative five.",
                  r"~B - 2I = " + mt("-1 1 3; 0 2 1; 0 2 1"), (r"2y + z = 0:\;\; y = 1,\; z = -2", XANH), (r"x = y + 3z = -5:\quad (-5,\,1,\,-2)", LUC), td="Its eigenvector", nghi=0.9)
        self.canh("^And if a matrix is triangular, the eigenvalues are simply the diagonal entries.", "~" + mt("2 7 1; 0 5 4; 0 0 3") + r":\;\; \lambda = 2,\, 5,\, 3", nghi=0.8)
        self.nho([r"\text{Factor before you expand}", r"\lambda_1 + \lambda_2 + \lambda_3 = \mathrm{tr}\,A,\quad \lambda_1\lambda_2\lambda_3 = \det A", r"\text{All rows add up to } s \;\Rightarrow\; s \text{ is an eigenvalue, with } (1,1,1)", r"\text{Zeros below a corner: that entry, plus a } 2\times2 \text{ block}"],
                 "To recap. ^Factor before you expand. ^The trace gives the last eigenvalue for free. ^If every row has the same sum, that sum is an eigenvalue. ^And zeros in a column leave only a two by two block.")
        self.luyen([mt("4 1 -1; 2 5 -2; 1 1 2")], "Find the eigenvalues and the eigenspaces.", "Your turn. This one is not symmetric. Find the eigenvalues without a cubic, and then the eigenspaces.", 84)
