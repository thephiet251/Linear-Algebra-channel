import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="6.1", ten="Eigenvalues and eigenvectors of a 2 by 2 matrix",
    bia=("Eigenvalues", "in 10 seconds", "trace and determinant", r"\lambda^2 - 7\lambda + 10 = 0"),
    mo_ta="See what an eigenvector is, find eigenvalues with the characteristic equation, then get them almost instantly from the trace and determinant. Then find a parameter from a given eigenvector or eigenvalue.",
    luyen="Find the eigenvalues and eigenvectors of [2 1 4; 0 3 1; 0 0 5].", dap_an="det(A − λI) = (2 − λ)(3 − λ)(5 − λ), so λ = 2 with (1, 0, 0), λ = 3 with (1, 1, 0), and λ = 5 with (3, 1, 2).",
    the="eigenvalue, eigenvector, characteristic polynomial, trace, determinant")


class Bai6_1(Bai):
    def construct(self):
        self.mo("Find the eigenvalues and eigenvectors", [r"A = " + mt("4 1; 2 3")], "Eigenvalues and eigenvectors. They sound mysterious, but you can see them. Let's look at this matrix.", 90)
        P = Phang(goc=(3.6, -0.1), u=0.52, x=(-5.4, 5.4), y=(-5.4, 5.4))
        g = P.luoi(n=1, day=3, dam=0.6)
        a, b, c = P.vec(1, 0, CAM), P.vec(1, 1, LUC), P.vec(1, -2, TIM)
        self.canh("^Three vectors. Apply A, and watch their directions. ^The orange one turns. ^But the green and the purple stay on their own lines. They are only stretched.",
                  [P.hinh, g, P.thang(1, 1, LUC, 2), P.thang(1, -2, TIM, 2), a, b, c],
                  lambda: [Transform(g, P.luoi(((4, 1), (2, 3)), n=1, day=3, dam=0.6)), Transform(a, P.vec(4, 2, CAM)), Transform(b, P.vec(5, 5, LUC)), Transform(c, P.vec(2, -4, TIM))], None, td="See it", lau=2.4)
        self.canh("^Those are the eigenvectors: A x is a number times x. ^And the number is the eigenvalue.", r"Ax = \lambda x,\quad x \neq 0", None)
        self.canh("^To compute them, move everything to one side. ^A nonzero solution exists only when this determinant is zero. ^Four minus lambda, times three minus lambda, minus two.",
                  r"(A - \lambda I)x = 0", r"\det(A - \lambda I) = 0", r"(4-\lambda)(3-\lambda) - 2 = 0", td="Way 1: characteristic equation")
        self.canh("^Expand it, ^and the solutions are two and five.", r"\lambda^2 - 7\lambda + 10 = 0", (r"\lambda = 2,\quad \lambda = 5", LUC), nghi=0.8)
        self.canh("The faster way: look at that equation. ^Seven is the trace, four plus three. ^Ten is the determinant, twelve minus two. ^So look for two numbers with sum seven and product ten. Two and five. Done.",
                  r"~\lambda_1 + \lambda_2 = \mathrm{tr}\,A = 7", r"\lambda_1\lambda_2 = \det A = 10", (r"\lambda = 2,\; 5", LUC), td="Way 2: trace and determinant")
        self.canh("Now the vectors. ^For lambda two, subtract two on the diagonal. Both rows say {2x|two x} plus y is zero. ^For lambda five: negative x plus y is zero. ^In two by two, one row is always enough.",
                  [(r"~\lambda = 2:\; " + mt("2 1; 2 1") + r"x = 0", TIM), (r"x = t(1,-2)", TIM)], [(r"\lambda = 5:\; " + mt("-1 1; 2 -2") + r"x = 0", LUC), (r"x = t(1,1)", LUC)], None, td="The eigenvectors", nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("What if you are given the eigenvector? ^For which m is two, one an eigenvector? ^Don't use the determinant. Just multiply. ^The first entry, eight, is four times two. So lambda is four. ^Then two plus m must be four times one. m is two.",
                  r"B = " + mt("3 2; 1 m") + r",\quad x = (2,1)", r"Bx = (8,\; 2+m)", (r"8 = \lambda\cdot2 \;\Rightarrow\; \lambda = 4", XANH), (r"2 + m = 4 \;\Rightarrow\; m = 2", LUC), td="With a parameter", nghi=0.9)
        self.canh("And if you are given the eigenvalue? ^For which m is one an eigenvalue? ^Subtract one on the diagonal. The determinant must be zero. ^Three minus {3m|three m} is zero, so m is one. ^The trace gives the other eigenvalue for free: six minus one is five.",
                  r"~C = " + mt("2 m; 3 4") + r",\quad \lambda = 1", r"\det(C - I) = \begin{vmatrix}1&m\\3&3\end{vmatrix} = 0", (r"3 - 3m = 0 \;\Rightarrow\; m = 1", LUC), (r"\lambda_2 = \mathrm{tr}\,C - 1 = 6 - 1 = 5", XANH), td="Given the eigenvalue", nghi=0.9)
        self.nho([r"Ax = \lambda x,\quad x \neq 0", r"2\times2:\quad \lambda^2 - (\mathrm{tr}\,A)\lambda + \det A = 0", r"\text{Given an eigenvector? Just compute } Ax", r"\text{Given an eigenvalue? } \det(A - \lambda I) = 0"],
                 "To recap. ^An eigenvector keeps its direction. ^For two by two, use the trace and the determinant. ^If you already have the vector, just multiply. ^And if you already have the eigenvalue, set the determinant to zero.")
        self.luyen([mt("2 1 4; 0 3 1; 0 0 5")], "Use the zeros below the diagonal.", "Your turn, with a three by three. Use the zeros below the diagonal. Find the eigenvalues, and the eigenvectors.", 96)
