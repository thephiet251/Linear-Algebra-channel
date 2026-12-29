import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.2", ten="Orthogonal complement in a weighted inner product",
    bia=("Orthogonal", "complement", "divide by the weights", r"\dim F^\perp = n - \dim F"),
    mo_ta="Find the dimension of F⊥ and the m that puts a vector in it, for a span and for a plane given by an equation. The shortcut: divide the coefficients by the weights, or use the matrix of the inner product when there are mixed terms.",
    luyen="With (x, y) = x₁y₁ + 2x₂y₂ + x₃y₃ + 2x₄y₄ and F: x₁ + 2x₂ = 0, x₃ − 2x₄ = 0, find dim F⊥, and m, k so that (3, m, 2, k) is in F⊥.", dap_an="F has dimension 2, so F⊥ has dimension 2. Divide by the weights: F⊥ is spanned by (1, 1, 0, 0) and (0, 0, 1, −1). So m = 3 and k = −2.",
    the="orthogonal complement, inner product, euclidean space, dimension")


class Bai4_2(Bai):
    def construct(self):
        self.mo("Which vectors are orthogonal to all of F?", [r"(x,y) = 2x_1y_1 + x_2y_2 + x_3y_3", r"F = \mathrm{span}\{(1,1,0),\,(0,1,1)\},\quad u = (1,-2,m)", r"\dim F^\perp = \;?\qquad u \in F^\perp \text{ for } m = \;?"],
                "The orthogonal complement of F contains every vector that is orthogonal to all of F. Here the inner product has weights, so be careful.", 60)
        K = KhongGian(goc=(3.5, -0.3), u=1.0, truc=2.1)
        F_ = K.mat((1, 1, 0), (0, 1, 1), 1.0)
        self.canh("^F is spanned by two independent vectors, so it is a plane. ^The dimensions of F and its complement always add up to three. ^So the complement is a line, of dimension one.",
                  [K.hinh, F_, K.vec((1, 1, 0), XANH, "f_1"), K.vec((0, 1, 1), DO, "f_2")], r"\dim F + \dim F^\perp = 3", (r"\dim F^\perp = 3 - 2 = 1", LUC), td="Dimension first")
        self.canh("Now find m. ^You don't have to test every vector of F. The spanning vectors are enough. ^With {f₁|f one}: two times one, minus two. Zero. Good. ^With {f₂|f two}: negative two, plus m. So m is two.",
                  r"u \perp f_1 \;\text{ and }\; u \perp f_2", (r"(u,f_1) = 2\cdot1\cdot1 + (-2)\cdot1 = 0\ \checkmark", XANH), [(r"(u,f_2) = -2 + m = 0", DO), (r"m = 2", LUC), K.vec((0.8, -1.6, 1.6), LUC, "u")], td="Test the spanning vectors", nghi=0.8)
        self.canh("Don't forget the weight, two, on the first coordinate. ^With the usual dot product you would get one minus two, and wrongly say that u never works.",
                  [(r"~(u,f_1) = 2\cdot1\cdot1 + (-2)\cdot1 = 0\ \checkmark", LUC), sai(r"1\cdot1 + (-2)\cdot1 = -1")])
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.3)
        self.canh("Second type: F is given by an equation. ^Same inner product. For which m is one, two, m in the complement?",
                  [r"F:\;\; x_1 + x_2 - 2x_3 = 0", r"u = (1, 2, m) \in F^\perp \,?"], td="F given by an equation")
        self.canh("^The standard way: find a basis of F, then test both vectors. ^The first gives negative two plus two: fine. ^The second gives four plus m. So m is negative four.",
                  r"(-1,1,0),\;\; (2,0,1)", (r"-2 + 2 = 0\ \checkmark", XANH), (r"4 + m = 0 \;\Rightarrow\; m = -4", LUC), nghi=0.8)
        self.canh("The faster way: no basis at all. ^The equation says that a certain vector n is orthogonal to F. ^Match the coefficients: weight times {nᵢ|n i} equals the coefficient. ^So divide each coefficient by its weight.",
                  None, r"~2n_1x_1 + n_2x_2 + n_3x_3 = x_1 + x_2 - 2x_3", (r"n = \left(\tfrac12,\; 1,\; -2\right)", XANH), td="Shortcut: divide by the weights")
        self.canh("^Double it: one, two, negative four. ^And there is m.", (r"2n = (1,\,2,\,-4)", XANH), (r"m = -4", LUC), nghi=1)
        self.canh("And if the product also has mixed terms? ^Use its matrix G. ^F is given by an equation with coefficients one, negative three, seven. ^Compute G u. The product of u with x is just G u dot x. ^So u is in the complement exactly when G u is a multiple of the coefficients. ^Here, m must be two.",
                  r"~G = " + mt("2 1 0; 1 2 -1; 0 -1 3") + r",\quad u = (1,-1,m)", r"F:\;\; x_1 - 3x_2 + 7x_3 = 0", (r"Gu = (1,\; -1-m,\; 1+3m)", XANH), (r"Gu = k\,(1,-3,7)", CAM), (r"k = 1,\quad m = 2", LUC), td="Mixed terms: use G", nghi=1)
        self.nho([r"\dim F^\perp = n - \dim F", r"\text{Test only the spanning vectors}", r"F: ax_1+bx_2+cx_3 = 0 \;\Rightarrow\; n = \left(\tfrac a{w_1}, \tfrac b{w_2}, \tfrac c{w_3}\right)", r"\text{Mixed terms: } Gu \text{ is a multiple of } (a,b,c)"],
                 "To recap. ^The dimensions add up to n. ^Test only the spanning vectors. ^For a plane given by an equation, divide each coefficient by its weight. ^And with mixed terms, compare G u with the coefficients.")
        self.luyen([r"(x,y) = x_1y_1 + 2x_2y_2 + x_3y_3 + 2x_4y_4", r"F:\; x_1 + 2x_2 = 0,\;\; x_3 - 2x_4 = 0", r"\dim F^\perp = \;?\qquad u = (3,m,2,k) \in F^\perp \,?"], "Find the dimension, then m and k.", "Your turn, in four dimensions, with two equations. Find the dimension of the orthogonal complement. Then find m and k, so that u is in it.", 66)
