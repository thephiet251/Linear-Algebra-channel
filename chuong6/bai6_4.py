import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="6.4", ten="Diagonalize a matrix and compute its powers",
    bia=("Compute", "A to the n", "diagonalize first", r"A^n = P\,D^n\,P^{-1}"),
    mo_ta="Diagonalize a matrix, compute any power of it, and learn to tell when a matrix cannot be diagonalized. With a shortcut that skips the inverse of P. Then a 3×3 matrix, and a square root of a matrix.",
    luyen="Compute Aⁿ for A = [4 1 −1; 2 5 −2; 1 1 2].", dap_an="λ = 3, 3, 5, and A is diagonalizable. So Aⁿ = aA + bI with 5ⁿ = 5a + b and 3ⁿ = 3a + b: a = (5ⁿ − 3ⁿ)/2 and b = (5 · 3ⁿ − 3 · 5ⁿ)/2.",
    the="diagonalization, matrix power, eigenvalues, geometric multiplicity")


class Bai6_4(Bai):
    def construct(self):
        self.mo("Diagonalize A, then find its powers", [r"A = " + mt("4 1; 2 3") + r",\qquad A^n = \;?"], "How do you raise a matrix to the power n? Not by multiplying n times. We diagonalize it.", 90)
        self.bang_rong()
        self.canh("Start with the eigenvalues and eigenvectors. ^For two, the vector one, negative two. For five, the vector one, one. ^Put the vectors in the columns of P, ^and the eigenvalues on the diagonal of D, in the same order.",
                  [(r"\lambda = 2:\, (1,-2)", XANH), (r"\lambda = 5:\, (1,1)", DO)], r"P = " + mt("1 1; -2 1"), r"D = " + mt("2 0; 0 5") + r",\qquad A = PDP^{-1}", td="Diagonalize", nghi=0.7)
        self.canh("Why does this help? ^In a power, every P inverse P in the middle cancels. ^Only the diagonal matrix gets the power, and that is easy.",
                  r"~A^n = PDP^{-1}\,PDP^{-1}\cdots PDP^{-1} = PD^nP^{-1}", r"D^n = " + mt("2^n 0; 0 5^n"), td="Way 1: P Dⁿ P⁻¹")
        self.canh("^Now multiply. The determinant of P is three. ^And here is the result. ^Always test n equals one: it must give A back.",
                  r"~P^{-1} = \tfrac13" + mt("1 -1; 2 1"), (r"A^n = \tfrac13" + mt(r"2^n+2\cdot5^n -2^n+5^n; -2\cdot2^n+2\cdot5^n 2\cdot2^n+5^n"), LUC), r"n = 1:\;\; \tfrac{2+10}3 = 4,\;\; \tfrac{-2+5}3 = 1\ \checkmark", nghi=1)
        self.canh("There is a faster way that never touches P. ^With two different eigenvalues, {Aⁿ|A to the n} is always a combination of A and the identity. ^Put in the eigenvalues: two, and five. ^Subtract to get a, and then b.",
                  r"~A^n = aA + bI", r"2^n = 2a + b,\qquad 5^n = 5a + b", (r"a = \frac{5^n - 2^n}3,\qquad b = \frac{5\cdot2^n - 2\cdot5^n}3", LUC), td="Way 2: no P at all")
        self.canh("^Top left entry: {4a|four a} plus b. That is {2ⁿ|two to the n} plus two times {5ⁿ|five to the n}, over three. Same as before.",
                  r"4a + b = \frac{2^n + 2\cdot5^n}3\ \checkmark", nghi=0.9)
        self.het_hinh()
        self.bang()
        P = Phang(goc=(3.5, -0.3), u=0.6, x=(-4.6, 4.6), y=(-4.2, 4.2))
        g = P.luoi(n=1, day=3, dam=0.6)
        a, b = P.vec(1, 0, LUC), P.vec(0, 1, DO)
        self.canh("Not every matrix can be diagonalized. ^Here, three is an eigenvalue of algebraic multiplicity two. ^But its eigenspace is only a line. The geometric multiplicity is one. ^That is less than two, so B is not diagonalizable.",
                  [r"B = " + mt("3 1; 0 3"), r"\lambda = 3:\; \text{algebraic mult. } 2", P.hinh, g, a, b], lambda: [Transform(g, P.luoi(((3, 1), (0, 3)), n=1, day=3, dam=0.6)), Transform(a, P.vec(3, 0, LUC)), Transform(b, P.vec(1, 3, DO)), (r"\text{geometric mult.} = \dim E_3 = 1", XANH)],
                  ("#Not diagonalizable, since 1 < 2", DO), td="When it fails", nghi=0.9, lau=1.6)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.27)
        self.canh("Now a three by three. ^Its eigenvalues are four, one and one. ^One counts twice, and its eigenspace is the plane x plus y plus z equals zero, of dimension two. The multiplicities agree, so C is diagonalizable. ^Put three independent eigenvectors in P, ^and the eigenvalues in D, in the same order.",
                  r"C = " + mt("2 1 1; 1 2 1; 1 1 2") + r",\quad \lambda = 4,\,1,\,1", (r"\lambda = 1:\; \dim E_1 = 2 = \text{algebraic mult.}\ \checkmark", XANH), r"P = " + mt("1 1 1; 1 -1 0; 1 0 -1") + r",\quad D = " + mt("4 0 0; 0 1 0; 0 0 1"), None, td="A 3×3 matrix", nghi=0.8)
        self.canh("For the powers, the shortcut still works, because there are only two different eigenvalues. ^Put in four, and one. ^Subtract to get a. Then b is one minus a. ^So this is every power of C, with no inverse of P.",
                  [r"~C^n = aC + bI", r"4^n = 4a + b,\qquad 1 = a + b"], (r"a = \frac{4^n - 1}3,\qquad b = \frac{4 - 4^n}3", XANH), (r"C^n = \frac{4^n - 1}3\,C + \frac{4 - 4^n}3\,I", LUC), td="Powers of a 3×3", nghi=0.9)
        self.canh("The same idea finds a square root. ^We want B squared equal to C. So the eigenvalues of B are square roots: two, and one. ^Put them in: {4a|four a} plus b is two, and a plus b is one. ^So B is C plus {2I|two I}, over three. ^Check the corner of B squared: sixteen plus one plus one, over nine. Two.",
                  r"~B^2 = C:\quad B = aC + bI", r"4a + b = 2,\quad a + b = 1 \;\Rightarrow\; a = \tfrac13,\; b = \tfrac23", (r"B = \tfrac13(C + 2I) = \tfrac13" + mt("4 1 1; 1 4 1; 1 1 4"), LUC), (r"\tfrac{16+1+1}9 = 2\ \checkmark", LUC), td="A square root of a matrix", nghi=1)
        self.nho([r"A = PDP^{-1} \;\Rightarrow\; A^n = PD^nP^{-1}", r"\text{All eigenvalues different} \;\Rightarrow\; \text{diagonalizable}", r"\text{Otherwise: geometric multiplicity} = \text{algebraic multiplicity}"],
                 "To recap. ^Only D gets the power. ^If all eigenvalues are different, you can always diagonalize. ^Otherwise, each geometric multiplicity must equal the algebraic multiplicity.")
        self.luyen([r"A = " + mt("4 1 -1; 2 5 -2; 1 1 2") + r",\qquad A^n = \;?"], "Test your answer with n = 1.", "Your turn, with a three by three. Find {A|eigh} to the n. And test your answer with n equals one.", 90)
