import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.5", ten="Basis and dimension of a subspace",
    bia=("Basis of a", "subspace", "span and null space", r"\dim F = n - r"),
    mo_ta="Two kinds of subspaces: a span and the solutions of a homogeneous system. Find a basis and the dimension of each, and test whether a vector belongs. Then a null space in four dimensions, and how to tell that a set is a subspace.",
    luyen="In R⁵, find a basis of the solutions of x₁ + x₂ + x₅ = 0, x₃ − x₄ + x₅ = 0, x₁ + x₂ + x₃ − x₄ + 2x₅ = 0.", dap_an="The third equation is the sum of the first two, so the rank is 2 and the dimension is 5 − 2 = 3. A basis is (−1, 1, 0, 0, 0), (0, 0, 1, 1, 0), (−1, 0, −1, 0, 1).",
    the="subspace, span, null space, basis, dimension")


class Bai3_5(Bai):
    def construct(self):
        self.mo("Find a basis and the dimension", [r"F = \mathrm{span}\{(1,1,0,2),\,(2,3,1,3),\,(3,4,1,5)\}", r"G = \{x \in \mathbb{R}^3 : x_1 + 2x_2 - x_3 = 0\}"],
                "Subspaces come in two flavors. F is described by vectors that build it. G is described by an equation. We want a basis for each.", 64)
        A = MaTran([r.split() for r in "1 1 0 2;2 3 1 3;3 4 1 5".split(";")], [-3.5, 0.5, 0], cot=1.1, hang=1.05, vach=0)
        self.canh("Start with F. ^Put the vectors in rows. ^Row two minus twice row one. ^Row three minus three times row one. ^And row three minus row two.",
                  A, self.khu(A, 1, "R_2-2R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-3R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-R_2", "0 0 0 0"), td="A span: row reduce")
        self.bang(x=1.4, rong=5.4, y=1.6)
        self.canh("^The nonzero rows are a basis. ^Two of them, so the dimension is two.",
                  lambda: [FadeOut(A.nhan), Create(SurroundingRectangle(VGroup(*A.o[0], *A.o[1]), color=LUC, buff=0.18, stroke_width=4)), (r"(1,1,0,2),\;(0,1,1,-1)", LUC)], (r"\dim F = 2", LUC))
        self.canh("A common question: ^for which m is x in F? ^Use the simple basis. The first coordinate forces one copy of row one. ^The third forces two copies of row two. ^Then the second coordinate must be one plus two. So m is three.",
                  r"x = (1, m, 2, 0) \in F \,?", r"x = 1\cdot b_1 + c\cdot b_2", r"c = 2", [(r"m = 1 + 2 = 3", LUC), r"\text{last: } 2 - 2 = 0\ \checkmark"], td="Is x in F?", nghi=0.8)
        self.het_hinh()
        self.bang()
        K = KhongGian(goc=(3.4, -0.9), u=1.05, truc=2.2)
        b1, b2 = K.vec((1, 0, 1), XANH, "b_1", huong=(-0.8, 0.8, 0)), K.vec((0, 1, 2), DO, "b_2")
        self.canh("Now G. ^One equation in three unknowns. It is a plane through the origin. ^There is one pivot, so two free variables. ^Solve for {x₃|x three}, because its coefficient is the simplest.",
                  [K.hinh, K.mat((1, 0, 1), (0, 1, 2), 1.0), r"x_1 + 2x_2 - x_3 = 0"], (r"\dim G = 3 - 1 = 2", LUC), r"x_3 = x_1 + 2x_2", td="Solutions of an equation")
        self.canh("^Set one free variable to one, and the other to zero. ^First: one, zero, one. ^Then: zero, one, two. That is a basis.",
                  None, [(r"b_1 = (1,0,1)", XANH), b1], [(r"b_2 = (0,1,2)", DO), b2], nghi=0.9)
        self.canh("Here is the time saver. ^If you only need the dimension, don't solve anything. ^It is the number of unknowns, minus the rank.",
                  r"~\dim = \text{unknowns} - \text{rank}", (r"\dim G = 3 - 1 = 2", LUC), td="Dimension only", nghi=0.8)
        self.het_hinh()
        A = MaTran([r.split() for r in "1 2 1 1;1 3 2 0".split(";")], [-3.6, 1.0, 0], cot=1.1, hang=1.05, vach=0)
        self.bang(x=1.0, rong=5.6, y=1.7)
        self.canh("Two equations in four unknowns. ^Write the coefficients. ^Row two minus row one. ^Two pivots, so the dimension is four minus two: two.",
                  A, self.khu(A, 1, "R_2-R_1", "0 1 1 -1"), lambda: [FadeOut(A.nhan), A.tru(0, 0), A.tru(1, 1), (r"\dim = 4 - 2 = 2", LUC)], td="A null space in four dimensions")
        self.canh("^{x₃|x three} and {x₄|x four} are free. Solve for the other two. ^Row two gives {x₂|x two}. ^Then row one gives {x₁|x one}: {x₃|x three} minus {3x₄|three x four}.",
                  None, r"x_2 = -x_3 + x_4", r"x_1 = x_3 - 3x_4")
        self.canh("^Set one free variable to one, the other to zero, and read both basis vectors.",
                  [(r"b_1 = (1,-1,1,0)", XANH), (r"b_2 = (-3,1,0,1)", DO)], nghi=1.2)
        self.het_hinh()
        self.bang_rong()
        self.canh("How do you show that a set is a subspace? ^Check that it contains zero, ^that it keeps sums, ^and that it keeps multiples. ^A homogeneous equation always passes. ^But with a one on the right, zero fails. So this is not a subspace.",
                  r"0 \in F", r"x, y \in F \;\Rightarrow\; x + y \in F", r"x \in F \;\Rightarrow\; kx \in F", (r"x_1 + 2x_2 - x_3 = 0 \quad \checkmark", LUC), sai(r"x_1 + 2x_2 - x_3 = 1", "NOT A SUBSPACE"), td="Is it a subspace?", nghi=0.9)
        self.nho([r"\text{Span: row reduce, keep the nonzero rows}", r"AX = 0:\; \text{one basis vector per free variable}", r"\dim \mathrm{Null}(A) = n - r(A)"],
                 "To recap. ^For a span, row reduce, and keep the nonzero rows. ^For a homogeneous system, you get one basis vector per free variable. ^The dimension is n minus the rank.")
        self.luyen([r"\left\{\begin{aligned} x_1 + x_2 + x_5 &= 0 \\ x_3 - x_4 + x_5 &= 0 \\ x_1 + x_2 + x_3 - x_4 + 2x_5 &= 0\end{aligned}\right.", r"x \in \mathbb{R}^5"], "What is the dimension? Give a basis.", "Your turn, in five dimensions. What is the dimension of this subspace? Be careful, count the pivots, not the equations. And can you give a basis?", 72)
