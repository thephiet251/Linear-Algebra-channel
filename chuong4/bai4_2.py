import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.2", ten="Orthogonal complement in a weighted inner product",
    bia=("Orthogonal", "complement", "compute Gu once", r"\dim F^\perp = n - \dim F"),
    mo_ta="What the orthogonal complement F⊥ is, its dimension, and the m that puts a vector in it. For a span, test only the spanning vectors. For an equation, compare Gu with the coefficients. The same method works with weights and with mixed terms.",
    luyen="With (x, y) = x₁y₁ + 2x₂y₂ + x₃y₃ + 2x₄y₄ and F: x₁ + 2x₂ = 0, x₃ − 2x₄ = 0, find dim F⊥, and m, k so that (3, m, 2, k) is in F⊥.", dap_an="Two independent equations, so dim F⊥ = 2. Gu = (3, 2m, 2, 2k) must be a combination of the coefficient rows: 3(1, 2, 0, 0) + 2(0, 0, 1, −2) = (3, 6, 2, −4). So m = 3 and k = −2.",
    the="orthogonal complement, inner product, euclidean space, dimension")


class Bai4_2(Bai):
    def construct(self):
        self.mo("Which vectors are orthogonal to all of F?", [r"(x,y) = 2x_1y_1 + x_2y_2 + x_3y_3", r"F = \mathrm{span}\{(1,1,0),\,(0,1,1)\},\quad u = (1,-2,m)", r"\dim F^\perp = \;?\qquad u \in F^\perp \text{ for } m = \;?"],
                "The orthogonal complement of F contains every vector that is orthogonal to all of F. Here the inner product has weights, so be careful.", 60)

        # ----- 1. Phần bù vuông góc là gì -----
        self.bang(-6.3, 7.0, 2.3, 50, 0.4)
        K = KhongGian(goc=(3.9, -0.3), u=1.0, truc=2.1)
        F_ = K.mat((1, 1, 0), (0, 1, 1), 1.0)
        thang = Line(K.p(0.95, -1.9, 1.9), K.p(-0.95, 1.9, -1.9), color=LUC, stroke_width=5).set_z_index(-3)
        self.canh("F is the span of two vectors. ^They are independent, so F is a plane. ^A vector is in the orthogonal complement if its inner product with every vector of F is zero. ^All these vectors together form a line. We write F, with this small symbol, perp. ^As in the last lesson, it may not look perpendicular, because our inner product is not the usual one.",
                  [K.hinh, F_, K.vec((1, 1, 0), XANH, "f_1"), K.vec((0, 1, 1), DO, "f_2"), (r"F:\; \text{a plane}", XANH)], r"u \in F^\perp \iff (u,f) = 0 \;\text{ for all } f \in F", [Create(thang), FadeIn(MathTex(r"F^\perp", font_size=40, color=LUC).move_to(K.p(-0.95, 1.9, -1.9) + np.array([0.05, 0.4, 0]))), (r"F^\perp:\; \text{a line}", LUC)], None, td="What is the orthogonal complement?", nghi=0.9)
        self.canh("The dimension comes first, because it needs no inner product at all. ^The two dimensions always add up to n, the dimension of the whole space. ^Here, F has dimension two. So the complement has dimension three minus two: one.",
                  (r"~\dim F + \dim F^\perp = n", CAM), (r"\dim F^\perp = 3 - 2 = 1", LUC), td="Dimension first", nghi=0.9)
        self.het_hinh()

        # ----- 2. F là span -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("Now find the number m. ^F has infinitely many vectors, but you only need to test two of them. Every f is a combination of {f₁|f one} and {f₂|f two}. ^So if both products are zero, all the others are zero too.",
                  r"f = a f_1 + b f_2 \;\Rightarrow\; (u,f) = a\,(u,f_1) + b\,(u,f_2)", (r"u \in F^\perp \iff (u,f_1) = 0 \;\text{ and }\; (u,f_2) = 0", LUC), td="Kind 1: F is a span", nghi=0.8)
        self.canh("As in the last lesson, use the matrix G, and compute G u once. ^G is diagonal, with the weights two, one, one. So G u is two, negative two, and m. ^Dot it with {f₁|f one}: two minus two is zero. Good. ^Dot it with {f₂|f two}: negative two plus m must be zero. ^So m is two.",
                  [(r"~(x,y) = 2x_1y_1 + x_2y_2 + x_3y_3", NHAT), r"Gu = " + mt("2 0 0; 0 1 0; 0 0 1") + cot(1, -2, "m") + " = " + cot(2, -2, "m")], (r"Gu\cdot f_1 = (2,-2,m)\cdot(1,1,0) = 0\ \checkmark", XANH), (r"Gu\cdot f_2 = (2,-2,m)\cdot(0,1,1) = -2 + m = 0", DO), (r"m = 2", LUC), td="Compute Gu once", nghi=1)
        self.het_hinh()

        # ----- 3. F cho bằng phương trình -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.34)
        self.canh("In the second kind, F is given by an equation. ^Same inner product. For which m is u in the complement? ^F is a plane again, so the complement is a line.",
                  [r"F:\;\; x_1 + x_2 - 2x_3 = 0,\quad u = (1, 2, m)"], (r"\dim F = 3 - 1 = 2,\quad \dim F^\perp = 1", MUC), td="Kind 2: F is given by an equation")
        self.canh("Way one: find a basis of F, then test it. ^The free variables are {x₂|x two} and {x₃|x three}. Setting one, zero, and then zero, one, gives two basis vectors. ^G u is two, two, and m. ^With the first vector: negative two plus two is zero. ^With the second: four plus m is zero. So m is negative four.",
                  (r"\text{basis of } F:\;\; b_1 = (-1,1,0),\;\; b_2 = (2,0,1)", CAM), r"G = \mathrm{diag}(2,1,1):\;\; Gu = (2,\,2,\,m)", (r"Gu\cdot b_1 = -2 + 2 = 0\ \checkmark", XANH), (r"Gu\cdot b_2 = 4 + m = 0 \;\Rightarrow\; m = -4", LUC), nghi=1)
        self.canh("Way two needs no basis. ^Read the equation as a dot product. The coefficients, one, one, negative two, dotted with x, give zero. ^And u is in the complement when G u dotted with x is zero, for the same x. ^So G u must be a multiple of the coefficients. ^Two, two, and m, is k times one, one, negative two. ^The first entry gives k equals two. So m is negative four. The same answer.",
                  (r"~(1,1,-2)\cdot x = 0 \quad\text{on } F", CAM), r"Gu\cdot x = 0 \quad\text{on } F", (r"Gu = k\,(1,\,1,\,-2)", XANH), r"(2,\,2,\,m) = (k,\,k,\,-2k)", (r"k = 2 \;\Rightarrow\; m = -4", LUC), td="Way 2: compare Gu with the coefficients", nghi=1)
        self.canh("The same method works with mixed terms. ^Take the inner product from the last lesson, with this matrix G. ^F has the coefficients one, negative three, seven. ^Compute G u: one, negative one minus m, and one plus {3m|three m}. ^It must be k times the coefficients. The first entry gives k equals one. ^Then negative one minus m is negative three, so m is two. ^Check the last entry: one plus six is seven.",
                  r"~G = " + mt("2 1 0; 1 2 -1; 0 -1 3") + r",\quad u = (1,-1,m)", r"F:\;\; x_1 - 3x_2 + 7x_3 = 0", (r"Gu = (1,\; -1-m,\; 1+3m)", XANH), (r"Gu = k\,(1,-3,7),\quad k = 1", CAM), (r"-1 - m = -3 \;\Rightarrow\; m = 2", LUC), r"1 + 3\cdot2 = 7\ \checkmark", td="With mixed terms", nghi=1)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 50, 0.42)
        self.canh("Here is the summary. Compute G u first. ^If F is a span, the dot product of G u with each spanning vector must be zero. ^And the complement has dimension n minus the rank of these vectors. ^If F is given by equations, G u must be a combination of the rows of coefficients. ^And the dimension of the complement is just the rank of the equations.",
                  (r"\textbf{Span:}\;\; Gu\cdot f_i = 0 \;\text{ for each } f_i", XANH), (r"\qquad\dim F^\perp = n - r(f_1, \dots, f_k)", XANH), (r"\textbf{Equations } Ax = 0\textbf{:}\;\; Gu \text{ is a combination of the rows of } A", CAM), (r"\qquad\dim F^\perp = n - (n - r(A)) = r(A)", CAM), td="Summary", nghi=1.1)
        self.nho([r"\dim F + \dim F^\perp = n", r"\text{Compute } Gu \text{ once}", r"\text{Span: test only the spanning vectors}", r"\text{Equation: } Gu = k \times \text{the coefficients}"],
                 "To recap. ^The dimensions add up to n. ^Compute G u once. ^For a span, test only the spanning vectors. ^For an equation, G u is a multiple of the coefficients.")
        self.luyen([r"(x,y) = x_1y_1 + 2x_2y_2 + x_3y_3 + 2x_4y_4", r"F:\; x_1 + 2x_2 = 0,\;\; x_3 - 2x_4 = 0", r"\dim F^\perp = \;?\qquad u = (3,m,2,k) \in F^\perp \,?"], "Find the dimension, then m and k.", "Your turn, in four dimensions, with two equations. Find the dimension of the orthogonal complement. Then find m and k, so that u is in it.", 66)
