import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.3", ten="Kernel and image of a linear map",
    bia=("Kernel and", "image", "what goes to zero, what comes out", r"\dim\ker f + \dim\mathrm{im}\,f = n"),
    mo_ta="What a linear map is, how to write its matrix, and what the kernel and the image mean. Test a vector in the kernel with one product. Test a vector in the image with one row reduction, and read both dimensions from the same reduction.",
    luyen="f(x) = (x₁ + 2x₂ + x₄, 2x₁ + 4x₂ + x₃ + x₄, 3x₁ + 6x₂ + x₃ + 2x₄). Find the dimensions of the kernel and the image, k so that (k, 1, 2, 2) is in the kernel, and m so that (1, 1, m) is in the image.", dap_an="Reduce [A | y]: the rows become (1, 2, 0, 1 | 1), (0, 0, 1, −1 | −1), (0, 0, 0, 0 | m − 2). The rank is 2, so dim im f = 2 and dim ker f = 4 − 2 = 2. The last row gives m = 2. For the kernel, k + 2 + 2 = 0 gives k = −4, and the other two entries are zero too.",
    the="linear transformation, kernel, image, rank nullity theorem")


class Bai5_3(Bai):
    def construct(self):
        self.mo("What goes to zero? What can come out?", [r"f(x_1,x_2,x_3) = (x_1 + 2x_2 - x_3,\;\; 2x_1 + x_2 + x_3,\;\; x_1 - x_2 + 2x_3)", r"(m,2,2) \in \ker f \,?\qquad (4,5,m) \in \mathrm{im}\,f \,?", r"\dim\ker f = \;?\qquad \dim\mathrm{im}\,f = \;?"],
                "Here is a linear map. Which vectors go to zero? Which vectors can come out? And what are the two dimensions?", 56)

        # ----- 1. Ánh xạ tuyến tính là gì -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("First, what is a linear map? ^It takes a vector in, gives a vector out, and it respects sums. ^And it respects multiplication by a number. ^In practice, look at the formula. Every output is a sum of numbers times the variables. This one is linear. ^With an extra plus one, or a square, it is not linear.",
                  r"f(x + y) = f(x) + f(y)", r"f(kx) = k\,f(x)", (r"f(x_1,x_2) = (x_1 + 2x_2,\; 3x_1 - x_2) \quad\checkmark", LUC), [sai(r"f(x_1,x_2) = (x_1 + 1,\; x_2^2)", "NOT LINEAR")], td="What is a linear map?", nghi=0.9)
        self.canh("Now the matrix of our map. ^The coefficients of each output go in one row. Then f of x is A times x. ^And from chapter three, a matrix times a column is a combination of the columns of A. ^So the first column is f of {e₁|e one}, the second is f of {e₂|e two}, and the third is f of {e₃|e three}.",
                  r"~f(x) = Ax = " + mt("1 2 -1; 2 1 1; 1 -1 2") + cot("x_1", "x_2", "x_3"), r"= x_1" + cot(1, 2, 1) + r" + x_2" + cot(2, 1, -1) + r" + x_3" + cot(-1, 1, 2), (r"\text{columns of } A:\;\; f(e_1),\; f(e_2),\; f(e_3)", CAM), td="The matrix of f", nghi=1)
        self.het_hinh()

        # ----- 2. Hình trong mặt phẳng -----
        self.bang(-6.3, 6.6, 2.3, 48, 0.4)
        P = Phang(goc=(3.6, 0), u=0.45, x=(-6, 6), y=(-6, 6), ten=("x_1", "x_2"))
        A = ((1, 2), (-1, -2))
        g = P.luoi(n=2, day=3, dam=0.6)
        k = P.vec(-2, 1, DO, day=7)
        k2 = P.vec(4, -2, DO, day=7)
        self.canh("To see the kernel and the image, take a small map of the plane. ^Here is the grid, and two red vectors on one line. ^Apply f. Everything lands on a single line, and the red vectors go to zero. ^The kernel is every vector that goes to zero. Here, it is the red line. ^The image is every vector that can come out. Here, it is the blue line. ^One dimension is lost in the kernel, and one is left in the image. Together, two.",
                  [r"f(x_1,x_2) = (x_1 + 2x_2,\; -x_1 - 2x_2)", P.hinh, g, k, k2], lambda: [Transform(g, P.luoi(A, n=2, day=5, dam=0.9)), k.animate.scale(0.01, about_point=P.p(0, 0)).set_opacity(0), k2.animate.scale(0.01, about_point=P.p(0, 0)).set_opacity(0)],
                  [(r"\ker f = \{x : f(x) = 0\}", DO), P.thang(-2, 1, DO)], (r"\mathrm{im}\,f = \{f(x)\}", XANH), (r"1 + 1 = 2", LUC), td="See the kernel and the image", nghi=0.9, lau=1.8)
        self.het_hinh()

        # ----- 3. Kernel -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.4)
        self.canh("Back to our map. For which m is this vector in the kernel? ^Just multiply by A, and ask for zero. ^Row by row: m plus two, {2m|two m} plus four, and m plus two. ^All three must be zero. Here m equal to negative two works for all of them. ^If two entries asked for different values, no m would work.",
                  mt("1 2 -1; 2 1 1; 1 -1 2") + cot("m", 2, 2) + r" = " + cot(0, 0, 0), cot("m + 4 - 2", "2m + 2 + 2", "m - 2 + 4") + r" = " + cot("m + 2", "2m + 4", "m + 2") + r" = " + cot(0, 0, 0), (r"m = -2:\quad (-2,2,2) \in \ker f", LUC), None, td="Test the kernel: A × column = 0", nghi=0.9)
        self.het_hinh()

        # ----- 4. Image: khử [A | y] -----
        self.bang(x=1.4, rong=5.2, y=1.9, co=46, buff=0.38)
        M = MaTran([r.split() for r in "1 2 -1 4;2 1 1 5;1 -1 2 m".split(";")], [-3.6, 0.5, 0], cot=1.15, hang=1.1, vach=3)
        self.canh("Now the image. ^A vector y is in the image if f of x equals y has a solution. So it is a linear system. ^Write A, and y on the right. ^Row two minus twice row one. ^Row three minus row one. ^Row three minus row two.",
                  [r"y \in \mathrm{im}\,f", r"\iff Ax = y \text{ has a solution}"], M, self.khu(M, 1, "R_2-2R_1", "0 -3 3 -3"), self.khu(M, 2, "R_3-R_1", "0 -3 3 m-4"), self.khu(M, 2, "R_3-R_2", "0 0 0 m-1"), td="Test the image: reduce [A | y]", nghi=0.8)
        self.canh("^The last row says zero equals m minus one. So m is one. ^For any other m, there is no solution, so y is not in the image.",
                  lambda: [FadeOut(M.nhan), Create(SurroundingRectangle(VGroup(*M.o[2]), color=LUC, buff=0.18, stroke_width=4)), (r"m - 1 = 0 \;\Rightarrow\; m = 1", LUC)], (r"m \neq 1:\;\; y \notin \mathrm{im}\,f", DO), nghi=0.9)

        # ----- 5. Hai số chiều -----
        o = VGroup(*[SurroundingRectangle(M.o[r][c], color=XANH, buff=0.14, stroke_width=4) for r, c in ((0, 0), (1, 1))])
        self.canh("The same reduction gives both dimensions. ^Look at the left side only. Two pivots, so the rank is two. ^The image is the span of the columns of A. So its dimension is the rank: two. A plane. ^For the kernel, solve A x equals zero. The third column has no pivot, so {x₃|x three} is free. ^One free variable: the kernel has dimension one. A line. ^Pivots plus free variables give all the variables. So the two dimensions add up to n, the number of columns.",
                  [Create(o), (r"~r(A) = 2", XANH)], (r"\dim\mathrm{im}\,f = r(A) = 2", XANH), (r"\text{free variable: } x_3", DO), (r"\dim\ker f = 3 - 2 = 1", DO), (r"\dim\ker f + \dim\mathrm{im}\,f = n", LUC), td="Both dimensions from the rank", nghi=1)
        self.het_hinh()

        # ----- 6. Ma trận không vuông -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.4)
        self.canh("The matrix does not have to be square. ^This map goes from three dimensions to two. ^Row two minus twice row one. Two pivots, so the rank is two. ^The image has dimension two, inside {R²|R two}. So it is all of {R²|R two}, and every y is in the image. No test is needed. ^The kernel: three columns minus two. Dimension one.",
                  r"f(x_1,x_2,x_3) = (x_1 + x_2 - 2x_3,\;\; 2x_1 - x_2 - x_3)", mt("1 1 -2; 2 -1 -1") + r"\;\to\;" + mt("1 1 -2; 0 -3 3") + r",\qquad r(A) = 2", (r"\dim\mathrm{im}\,f = 2 \;\Rightarrow\; \mathrm{im}\,f = \mathbb{R}^2", XANH), (r"\dim\ker f = 3 - 2 = 1", DO), td="Rank = number of rows", nghi=1)
        self.nho([r"x \in \ker f:\;\; Ax = 0", r"y \in \mathrm{im}\,f:\;\; [A \mid y] \text{ has a solution}", r"\dim\mathrm{im}\,f = r(A)", r"\dim\ker f = n - r(A)"],
                 "To recap. ^For the kernel, multiply by A and get zero. ^For the image, reduce A with y on the right, and check that a solution exists. ^The dimension of the image is the rank. ^The dimension of the kernel is the number of columns minus the rank.")
        self.luyen([r"f(x) = " + mt("1 2 0 1; 2 4 1 1; 3 6 1 2") + r"x", r"(k,1,2,2) \in \ker f \,?\qquad (1,1,m) \in \mathrm{im}\,f \,?"], "Find both dimensions, then k and m.", "Your turn, from four dimensions to three. Find the dimensions of the kernel and the image. Then find k and m.", 66)
