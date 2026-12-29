import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="6.3", ten="Eigenvalues of A², A⁻¹ and any polynomial in A",
    bia=("Skip the", "matrix algebra", "just plug in λ", r"\lambda \;\to\; \lambda^2 - 2\lambda + \frac{10}{\lambda}"),
    mo_ta="Need the eigenvalues of A² − 2A + 10A⁻¹? Don't compute that matrix. Put each eigenvalue into the same expression, and keep the eigenvectors. Then high powers, the determinant and the trace come for free.",
    luyen="A is 3 by 3 with eigenvalues 1, 2 and −1, and B = A² + 2A⁻¹. Find det B and tr B.", dap_an="λ² + 2/λ gives 3, 5 and −1. So det B = −15 and tr B = 7.",
    the="eigenvalue properties, matrix polynomial, inverse, eigenvector")


class Bai6_3(Bai):
    def construct(self):
        self.mo("Find the eigenvalues of B", [r"A = " + mt("4 1; 2 3") + r",\qquad B = A^2 - 2A + 10A^{-1}"], "B is built from A. We could compute it. But there is a much better way.", 84)
        self.bang(-6.3, 12.4, 2.3, 54, 0.25)
        self.canh("The long way: ^square A, ^invert A, ^combine everything, ^and then solve a new characteristic equation. It works, but every step is a chance to slip.",
                  r"A^2 = " + mt("18 7; 14 11"), r"10A^{-1} = " + mt("3 -1; -2 4"), r"B = " + mt("13 4; 8 9"), (r"\lambda^2 - 22\lambda + 85 = 0 \;\Rightarrow\; \lambda = 5,\; 17", LUC), td="Way 1: compute B", nghi=0.8)
        self.bang_rong()
        self.canh("Now the idea. ^If A x is lambda x, apply A again: lambda squared. ^And going backwards divides by lambda. ^So the same eigenvector x works for B, and you just put lambda into the expression.",
                  r"~Ax = \lambda x \;\Rightarrow\; A^2x = \lambda^2x", r"A^{-1}x = \tfrac1\lambda\,x", (r"Bx = \left(\lambda^2 - 2\lambda + \tfrac{10}\lambda\right)x", LUC), td="Way 2: plug in λ")
        self.canh("^The eigenvalues of A are two and five: sum seven, product ten. ^Two gives four minus four plus five. Five. ^Five gives twenty five minus ten plus two. Seventeen. ^Same answers, in two lines.",
                  r"~\lambda_A = 2,\; 5", (r"2:\;\; 4 - 4 + 5 = 5", XANH), (r"5:\;\; 25 - 10 + 2 = 17", DO), (r"\lambda_B = 5,\; 17", LUC), nghi=0.8)
        self.het_hinh()
        self.bang()
        P = Phang(goc=(2.3, -1.2), u=0.46, x=(-2, 8.6), y=(-4.4, 7.4), ten=("x", "y"))
        # 2u + 3v với u = (1,-2)/2, v = (1,1)/3 cho hình gọn: (1,-2) + (1,1) -> (2,-4) + (5,5)
        a, b, c = P.vec(1, -2, TIM, "2u", (-1, -0.2, 0)), P.vec(1, 1, LUC, "3v", (1, 0, 0)), P.vec(2, -1, CAM)
        self.canh("Here is another favorite question. ^u and v are eigenvectors, for two and for five. Find A of {2u|two u} plus {3v|three v}. ^You don't need the matrix. Each part is just stretched by its own number. ^{2u|Two u} becomes {4u|four u}, and {3v|three v} becomes {15v|fifteen v}.",
                  [r"Au = 2u,\quad Av = 5v", r"A(2u + 3v) = \;?", P.hinh, a, b, c], r"= 2\,Au + 3\,Av",
                  lambda: [Transform(a, P.vec(2, -4, TIM, "4u", (-1, -0.2, 0))), Transform(b, P.vec(5, 5, LUC, "15v", (-0.6, 0.8, 0))), Transform(c, P.vec(7, 1, CAM)), (r"= 4u + 15v", LUC)], td="Combining eigenvectors", nghi=1, lau=1.6)
        self.het_hinh()
        self.bang_rong()
        self.canh("The same works for any power. ^Apply A ten times. ^u is multiplied by two to the tenth, and v by five to the tenth. ^And you can also get the determinant and the trace of B, without B. ^Multiply its eigenvalues: eighty five. ^Add them: twenty two.",
                  r"A^{10}(2u + 3v) = \;?", (r"= 2\cdot2^{10}u + 3\cdot5^{10}v", LUC), r"\lambda_B = 5,\; 17", (r"\det B = 5\cdot17 = 85", XANH), (r"\mathrm{tr}\,B = 5 + 17 = 22", DO), td="Powers, determinant, trace", nghi=0.9)
        self.nho([r"p(A) \text{ has eigenvalues } p(\lambda) \text{, with the same eigenvectors}", r"A^k \to \lambda^k,\qquad A^{-1} \to \tfrac1\lambda,\qquad A + cI \to \lambda + c", r"A(au + bv) = a\lambda_1u + b\lambda_2v"],
                 "To recap. ^Put lambda into the same expression, and keep the eigenvectors. ^Powers, inverses and shifts all follow this rule. ^And each eigenvector is stretched by its own number.")
        self.luyen([r"A \text{ is } 3\times3 \text{ with } \lambda = 1,\, 2,\, -1", r"B = A^2 + 2A^{-1},\qquad \det B,\quad \mathrm{tr}\,B"], "Find the eigenvalues of B first.", "Your turn, with three eigenvalues. Find the eigenvalues of B, and then its determinant and its trace.", 80)
