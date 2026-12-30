import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.5", ten="Basis and dimension of a subspace",
    bia=("Basis of a", "subspace", "span and null space", r"\dim F = n - r"),
    mo_ta="What makes a set a subspace, and how to find a basis and the dimension of the two usual kinds: a span, and the solutions of a homogeneous system. Free variables give the general solution, and the general solution gives the basis. Then the shortcut when you only need the dimension.",
    luyen="In R⁵, find a basis of the solutions of x₁ + x₂ + x₅ = 0, x₃ − x₄ + x₅ = 0, x₁ + x₂ + x₃ − x₄ + 2x₅ = 0.", dap_an="The third equation is the sum of the first two, so the rank is 2 and the dimension is 5 − 2 = 3. A basis is (−1, 1, 0, 0, 0), (0, 0, 1, 1, 0), (−1, 0, −1, 0, 1).",
    the="subspace, span, null space, basis, dimension")


class Bai3_5(Bai):
    def construct(self):
        self.mo("Find a basis and the dimension", [r"F = \mathrm{span}\{(1,1,0,2),\,(2,3,1,3),\,(3,4,1,5)\}", r"G = \{x \in \mathbb{R}^3 : x_1 + 2x_2 - x_3 = 0\}"],
                "Subspaces come in two kinds. F is described by vectors that build it. G is described by an equation. We want a basis and the dimension of each.", 64)

        # ----- 1. Không gian con là gì -----
        self.bang(-6.3, 6.6, 2.3, 50, 0.36)
        K = KhongGian(goc=(3.6, -0.5), u=1.0, truc=2.3)
        b1, b2 = (-2, 1, 0), (1, 0, 1)
        mat = K.mat(b1, b2, 1.05)
        goc = Dot(K.p(0, 0, 0), radius=0.09, color=DO)
        lech = mat.copy().set_fill(DO, 0.16).set_stroke(DO, 2).shift(K.p(0, 0, -1) - K.p(0, 0, 0))
        self.canh("First, what is a subspace? ^It contains the zero vector. ^If you add two of its vectors, you stay inside. ^If you multiply one by a number, you stay inside. ^In space, think of a plane through the origin. An equation with zero on the right always passes. ^With a one on the right, the plane misses the origin. So it is not a subspace.",
                  [K.hinh, goc, r"0 \in F"], r"x, y \in F \;\Rightarrow\; x + y \in F", r"x \in F \;\Rightarrow\; kx \in F", [mat, (r"x_1 + 2x_2 - x_3 = 0 \quad \checkmark", LUC)], [lech, K.net((0, 0, 0), (0, 0, -1), DO), Dot(K.p(0, 0, -1), radius=0.06, color=DO), sai(r"x_1 + 2x_2 - x_3 = 1", "NOT A SUBSPACE")], td="What is a subspace?", nghi=0.9)
        self.het_hinh()

        # ----- 2. Span: xếp hàng -----
        A = MaTran([r.split() for r in "1 1 0 2;2 3 1 3;3 4 1 5".split(";")], [-3.5, 0.5, 0], cot=1.1, hang=1.05, vach=0)
        self.canh("Now F. It is a span, so use rows. ^Put the vectors in rows. ^Row two minus twice row one. ^Row three minus three times row one. ^Row three minus row two.",
                  A, self.khu(A, 1, "R_2-2R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-3R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-R_2", "0 0 0 0"), td="Kind 1: a span")
        self.bang(x=0.9, rong=5.8, y=1.6, co=50, buff=0.4)
        self.canh("^Row operations keep the span. So the nonzero rows are a basis. ^Two of them, so the dimension is two.",
                  lambda: [FadeOut(A.nhan), Create(SurroundingRectangle(VGroup(*A.o[0], *A.o[1]), color=LUC, buff=0.18, stroke_width=4)), (r"b_1 = (1,1,0,2)", XANH), (r"b_2 = (0,1,1,-1)", DO)], (r"\dim F = 2", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 50, 0.34)
        self.canh("A common question: for which m is x in F? ^Way one: write x as a combination of the basis. ^First entry: only {b₁|b one} counts, so a is one. ^Third entry: only {b₂|b two} counts, so c is two. ^Second entry: m is a plus c, so m is three. ^Check the last entry: two minus two is zero. It works.",
                  cot(1, "m", 2, 0) + r" = a" + cot(1, 1, 0, 2) + r" + c" + cot(0, 1, 1, -1), (r"\text{entry 1: } a = 1", XANH), (r"\text{entry 3: } c = 2", DO), (r"\text{entry 2: } m = a + c = 3", LUC), r"\text{entry 4: } 2a - c = 2 - 2 = 0\ \checkmark", td="Is x = (1, m, 2, 0) in F?", nghi=0.9)
        self.het_hinh()

        A = MaTran([r.split() for r in "1 1 0 2;0 1 1 -1;1 m 2 0".split(";")], [-3.3, 0.4, 0], cot=1.35, hang=1.05, vach=0)
        ten = VGroup(*[MathTex(x, font_size=40, color=m).move_to([-6.6, A.cho(r, 0)[1], 0]) for r, (x, m) in enumerate((("b_1", XANH), ("b_2", DO), ("x", CAM)))])
        self.canh("Way two uses rows again. ^Put x in the last row, under the basis. If x is in F, it adds nothing new. So row operations can turn it into zero. ^Row three minus row one. ^Row three minus twice row two. We choose two, because it clears the third entry.",
                  [A, FadeIn(ten)], self.khu(A, 2, "R_3-R_1", "0 m-1 2 -2"), self.khu(A, 2, "R_3-2R_2", "0 m-3 0 0"), td="Way 2: x as the last row", nghi=0.8)
        self.bang(x=1.3, rong=5.6, y=1.6, co=50, buff=0.4)
        self.canh("^The last row must be zero. So m minus three is zero, and m is three. ^For any other m, this row is not zero, so x is not in F. ^And look at what we subtracted: one times {b₁|b one}, and two times {b₂|b two}. The same weights as before.",
                  lambda: [FadeOut(A.nhan), Create(SurroundingRectangle(VGroup(*A.o[2]), color=LUC, buff=0.18, stroke_width=4)), (r"m - 3 = 0 \;\Rightarrow\; m = 3", LUC)], (r"m \neq 3:\;\; x \notin F", DO), r"x = 1\,b_1 + 2\,b_2", nghi=1)
        self.het_hinh()

        # ----- 3. Nghiệm của một phương trình -----
        self.bang(-6.3, 7.4, 2.3, 48, 0.32)
        K = KhongGian(goc=(4.3, -0.5), u=0.95, truc=2.2)
        self.canh("Now G. It is the set of solutions of one equation. ^The pivot is {x₁|x one}. The other two variables have no pivot, so they are free. ^Call them s and t. ^Then {x₁|x one} is negative two s plus t. ^Write the general solution, and separate s from t. ^So every solution is a combination of these two vectors. They are a basis of G. ^Two free variables, so the dimension is two: a plane.",
                  [K.hinh, K.mat(b1, b2, 1.05), r"x_1 + 2x_2 - x_3 = 0"], (r"\text{free: } x_2 = s,\;\; x_3 = t", CAM), r"x_1 = -2s + t", r"x = " + cot("-2s + t", "s", "t") + r" = s" + cot(-2, 1, 0) + r" + t" + cot(1, 0, 1),
                  [K.vec(b1, XANH, "b_1"), K.vec(b2, DO, "b_2"), (r"b_1 = (-2,1,0),\;\; b_2 = (1,0,1)", XANH)], (r"\dim G = 2", LUC), td="Kind 2: solutions of an equation", nghi=0.9)
        self.het_hinh()

        # ----- 4. Hệ hai phương trình, bốn ẩn -----
        A = MaTran([r.split() for r in "1 2 1 1;1 3 2 0".split(";")], [-3.7, 0.9, 0], cot=1.1, hang=1.05, vach=0)
        de = FadeIn(MathTex(r"x_1 + 2x_2 + x_3 + x_4 = 0,\quad x_1 + 3x_2 + 2x_3 = 0", font_size=46).move_to([-6.3, 2.45, 0], aligned_edge=LEFT))
        self.canh("The same with two equations, and four unknowns. ^Write the coefficients. The right side is zero, and it stays zero. ^Row two minus row one. ^Row one minus twice row two. ^The pivots are in columns one and two. So {x₃|x three} and {x₄|x four} are free.",
                  [de, A], self.khu(A, 1, "R_2-R_1", "0 1 1 -1"), self.khu(A, 0, "R_1-2R_2", "1 0 -1 3"), lambda: [FadeOut(A.nhan), A.tru(0, 0), A.tru(1, 1)], td="A system in four dimensions")
        self.bang(x=0.7, rong=6.2, y=1.75, co=46, buff=0.32)
        self.canh("^Call them s and t. ^Row one says {x₁|x one}, minus s, plus {3t|three t}, is zero. So {x₁|x one} is s minus {3t|three t}. ^Row two says {x₂|x two}, plus s, minus t, is zero. So {x₂|x two} is negative s plus t. ^Separate s from t, and you have the basis.",
                  (r"x_3 = s,\;\; x_4 = t", CAM), (r"x_1 - s + 3t = 0 \;\Rightarrow\; x_1 = s - 3t", XANH), (r"x_2 + s - t = 0 \;\Rightarrow\; x_2 = -s + t", DO), (r"x = s" + cot(1, -1, 1, 0) + r" + t" + cot(-3, 1, 0, 1), LUC), nghi=1)
        self.het_hinh()

        # ----- 5. Nhanh hơn -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.4)
        self.canh("When you are comfortable, skip s and t. ^Set the first free variable to one, and the other to zero. Compute the pivot variables, and you have the first basis vector. ^Then zero and one, for the second. ^And if you only need the dimension, do not solve at all. It is the number of unknowns, minus the rank. ^For G, three minus one is two. For the system, four minus two is two.",
                  (r"x_3 = 1,\; x_4 = 0:\quad b_1 = (1,\,-1,\,1,\,0)", XANH), (r"x_3 = 0,\; x_4 = 1:\quad b_2 = (-3,\,1,\,0,\,1)", DO), (r"\dim = \text{free variables} = \text{unknowns} - \text{rank} = n - r(A)", LUC), r"3 - 1 = 2,\qquad 4 - 2 = 2", td="Faster", nghi=1)
        self.nho([r"\text{Subspace: contains } 0 \text{, closed under } x + y \text{ and } kx", r"\text{Span: rows} \to \text{ERO} \to \text{nonzero rows}", r"AX = 0:\; \text{one basis vector per free variable}", r"\dim\{X : AX = 0\} = n - r(A)"],
                 "To recap. ^A subspace contains zero, and you never leave it by adding or scaling. ^For a span, put the vectors in rows, reduce, and keep the nonzero rows. ^For a homogeneous system, you get one basis vector per free variable. ^So the dimension is n minus the rank.")
        self.luyen([r"\left\{\begin{aligned} x_1 + x_2 + x_5 &= 0 \\ x_3 - x_4 + x_5 &= 0 \\ x_1 + x_2 + x_3 - x_4 + 2x_5 &= 0\end{aligned}\right.", r"x \in \mathbb{R}^5"], "What is the dimension? Give a basis.", "Your turn, in five dimensions. What is the dimension of this subspace? Be careful, count the pivots, not the equations. And can you give a basis?", 72)
