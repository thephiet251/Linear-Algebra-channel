import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.2", ten="Matrix of a linear map in a new basis",
    bia=("Same map,", "simpler matrix", "choose a better basis", r"P^{-1}AP = \begin{bmatrix}3&0\\0&2\end{bmatrix}"),
    mo_ta="Write a linear map in another basis. First from the definition, then in one row reduction. A good basis can turn a messy matrix into a diagonal one. Then go back from the matrix to the formula, with one basis or two.",
    luyen="f(x) = (x₂ + x₃, x₁ + x₃, x₁ + x₂) and E = {(1, 1, 1), (1, −1, 0), (1, 0, −1)}. Find the matrix of f in E.", dap_an="f(e₁) = 2e₁, f(e₂) = −e₂ and f(e₃) = −e₃, so the matrix is [2 0 0; 0 −1 0; 0 0 −1].",
    the="matrix of a linear map, change of basis, similar matrices")


class Bai5_2(Bai):
    def construct(self):
        self.mo("Find the matrix of f in the basis E", [r"f(x_1,x_2) = (4x_1 - x_2,\; 2x_1 + x_2)", r"E = \{(1,1),\,(1,2)\}"], "A linear map has one matrix for every basis. Let's find the matrix of f in the basis E.", 78)
        self.bang_rong()
        self.canh("In the usual basis, just read the coefficients.  ^That is A. ^In the basis E, column j holds f of {eⱼ|e j}, written in coordinates of E.",
                  r"A = " + mt("4 -1; 2 1"), r"[f]_E = \big[\;[f(e_1)]_E \;\;\; [f(e_2)]_E\;\big]", td="What the columns mean")
        self.canh("^First vector: f of one, one is three, three. That is three times {e₁|e one}, and zero times {e₂|e two}. ^Second: f of one, two is two, four. That is two times {e₂|e two}. ^So the matrix is diagonal.",
                  (r"~f(1,1) = (3,3) = 3e_1 + 0e_2", XANH), (r"f(1,2) = (2,4) = 0e_1 + 2e_2", DO), (r"[f]_E = " + mt("3 0; 0 2"), LUC), td="Way 1: vector by vector", nghi=1.3)
        self.het_hinh()
        P = Phang(goc=(3.0, -1.9), u=0.95, x=(-0.8, 3.7), y=(-0.8, 4.4), ten=("x_1", "x_2"))
        self.bang()
        a, b = P.vec(1, 1, XANH, "e_1", (1, -0.4, 0)), P.vec(1, 2, DO, "e_2", (-1, 0.3, 0))
        self.canh("What does that mean? ^Along {e₁|e one}, f just stretches by three. ^Along {e₂|e two}, it stretches by two. ^In this basis, the map is that simple.",
                  [P.hinh, a, b], lambda: [Transform(a, P.vec(3, 3, XANH, "3e_1", (1, -0.2, 0))), (r"f(e_1) = 3e_1", XANH)], lambda: [Transform(b, P.vec(2, 4, DO, "2e_2", (-1, 0.2, 0))), (r"f(e_2) = 2e_2", DO)], td="See it", nghi=0.8, lau=1.3)
        self.het_hinh()
        self.bang(x=0.9, rong=5.8, y=1.7)
        M = MaTran([r.split() for r in "1 1 3 2;1 2 3 4".split(";")], [-3.5, 0.7, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("E", font_size=40, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("f(E)", font_size=40, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("Usually you can't see the coordinates at a glance. Then do it all at once. ^Basis on the left, images on the right, as columns. ^Row two minus row one. ^Row one minus row two. ^The right side is the answer.",
                  [M, t], self.khu(M, 1, "R_2-R_1", "0 1 0 2"), self.khu(M, 0, "R_1-R_2", "1 0 3 0"), lambda: [FadeOut(M.nhan), (r"[f]_E = " + mt("3 0; 0 2"), LUC)], td="Way 2: reduce [E | f(E)]")
        self.canh("^It is the same as the formula P inverse, A, P. But you never have to compute an inverse.", [r"[f]_E = P^{-1}AP", r"\text{columns of } P:\; e_1, e_2"], nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.26)
        self.canh("Now go backwards. ^You know the matrix in E, and want the formula of f. ^Read the columns. The first says that f of {e₁|e one} is {e₁|e one}. ^The second says that f of {e₂|e two} is {e₁|e one} plus {2e₂|two e two}: three, five.",
                  r"E = \{(1,1),\,(1,2)\},\qquad [f]_E = " + mt("1 1; 0 2"), (r"f(1,1) = 1e_1 + 0e_2 = (1,1)", XANH), (r"f(1,2) = 1e_1 + 2e_2 = (3,5)", DO), td="From the matrix back to f")
        self.canh("Two vectors and their images: we know what to do. ^Subtract the rows. f of zero, one is two, four. ^Subtract again. f of one, zero is negative one, negative three. ^And here is the formula.",
                  (r"f(0,1) = (3,5) - (1,1) = (2,4)", CAM), (r"f(1,0) = (1,1) - (2,4) = (-1,-3)", CAM), (r"f(x_1,x_2) = (-x_1 + 2x_2,\; -3x_1 + 4x_2)", LUC), nghi=0.9)
        self.canh("What if there are two bases, E for the inputs, and F for the outputs? ^Read the columns the same way. But now the numbers are coordinates in F. ^g of {e₁|e one} is one {f₁|f one}, plus two {f₂|f two}. ^g of {e₂|e two} is {f₂|f two} plus {f₃|f three}. ^From here, the steps are the same.",
                  [r"~F = \{(1,0,0),\,(1,1,0),\,(1,1,1)\},\qquad [g]_{E,F} = " + mt("1 0; 2 1; 0 1")], (r"g(1,1) = 1f_1 + 2f_2 = (3,2,0)", XANH), (r"g(1,2) = 1f_2 + 1f_3 = (2,2,1)", DO), (r"g(x_1,x_2) = (4x_1 - x_2,\; 2x_1,\; -x_1 + x_2)", LUC), td="Two bases", nghi=0.9)
        self.nho([r"\text{Column } j \text{ of } [f]_E = [f(e_j)]_E", r"[\,E \mid f(E)\,] \to [\,I \mid [f]_E\,]", r"[f]_E = P^{-1}AP,\quad [f(x)]_E = [f]_E\,[x]_E"],
                 "To recap. ^Column j is the image of {eⱼ|e j}, in coordinates of E. ^Reduce E next to f of E. ^And the formula is P inverse, A, P.")
        self.luyen([r"f(x_1,x_2,x_3) = (x_2 + x_3,\; x_1 + x_3,\; x_1 + x_2)", r"E = \{(1,1,1),\,(1,-1,0),\,(1,0,-1)\}"], "Find the matrix of f in the basis E.", "Your turn, in space. Find the matrix of this map in the basis E.", 80)
