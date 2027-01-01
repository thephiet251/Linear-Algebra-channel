import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.1", ten="Find a linear map from the images of a basis",
    bia=("Two arrows", "tell you everything", "the images of a basis give the map", r"f(1,1),\; f(1,2) \;\Rightarrow\; f"),
    mo_ta="What a linear map is, and why the images of a basis are enough to know it. Find one value with a combination, then the whole formula with row operations, or faster with an inverse matrix. Then add two maps and compose them.",
    luyen="f: R³ → R³ with f(1, 1, 1) = (2, 3, 0), f(1, 2, 1) = (1, 3, 1), f(1, 1, 2) = (4, 4, −1). Find f(x₁, x₂, x₃) and f(2, 1, 3).", dap_an="Subtract row one from the others: f(e₂) = (−1, 0, 1) and f(e₃) = (2, 1, −1). Then f(e₁) = (2, 3, 0) − f(e₂) − f(e₃) = (1, 2, 0). So f(x) = (x₁ − x₂ + 2x₃, 2x₁ + x₃, x₂ − x₃), and f(2, 1, 3) = (7, 7, −2).",
    the="linear transformation, linear map, basis, composition of linear maps")


class Bai5_1(Bai):
    def construct(self):
        self.mo("Find the linear map f", [r"f(1,1) = (3,1),\qquad f(1,2) = (4,3)", r"f(3,1) = \;?\qquad f(x_1,x_2) = \;?"],
                "We only know what f does to two vectors. Because f is linear, that is enough to know everything.", 78)

        # ----- 1. Ánh xạ tuyến tính là gì -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.4)
        self.canh("First, what is a linear map? ^It takes a vector in, gives a vector out, and it respects sums. ^And it respects multiplication by a number. ^Together: the image of a combination is the same combination of the images. ^In a formula, every output is a sum of numbers times the variables. This one is linear. ^With an extra plus one, or a square, it is not linear.",
                  r"f(u + v) = f(u) + f(v)", r"f(k\,u) = k\,f(u)", (r"f(a\,u + b\,v) = a\,f(u) + b\,f(v)", CAM), (r"f(x_1,x_2) = (x_1 + 2x_2,\; 3x_1 - x_2) \quad\checkmark", LUC), [sai(r"f(x_1,x_2) = (x_1 + 1,\; x_2^2)", "NOT LINEAR")], td="What is a linear map?", nghi=0.9)
        self.het_hinh()

        # ----- 2. Hình -----
        self.bang(-6.3, 5.9, 2.3, 48, 0.4)
        P = Phang(goc=(3.8, -0.5), u=0.55, x=(-5.6, 5.8), y=(-5.6, 5.6), ten=("x_1", "x_2"))
        A = ((2, 1), (-1, 2))
        g = P.luoi(n=2, day=2, dam=0.5)
        a, b = P.vec(1, 1, XANH, "v_1", (0.9, -0.5, 0)), P.vec(1, 2, DO, "v_2", (-0.9, 0.3, 0))
        self.canh("Why are two vectors enough? ^Here they are. They are independent, so they are a basis of the plane. ^Move each one to its image. ^The whole grid has to follow, because every vector is a combination of these two.",
                  [P.hinh, g, a, b, r"v_1 = (1,1),\quad v_2 = (1,2)"],
                  lambda: [Transform(g, P.luoi(A, n=2, day=2, dam=0.5)), Transform(a, P.vec(3, 1, XANH, "f(v_1)", (0.6, -0.8, 0))), Transform(b, P.vec(4, 3, DO, "f(v_2)", (-0.3, 1, 0))), (r"f(v_1) = (3,1),\quad f(v_2) = (4,3)", CAM)],
                  [(r"x = a\,v_1 + b\,v_2", XANH), (r"f(x) = a\,f(v_1) + b\,f(v_2)", LUC)], td="A basis decides the whole map", nghi=0.9, lau=1.8)
        self.het_hinh()

        # ----- 3. Một giá trị -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.36)
        self.canh("Question one: just one value, f of three, one. ^Write three, one as a combination of the two vectors we know. ^That is a system for a and b. Subtract the equations: b is negative two, so a is five. ^Now apply f. The same numbers, five and negative two, go with the images. ^That gives seven, negative one.",
                  r"(3,1) = a\,(1,1) + b\,(1,2)", r"\left\{\begin{aligned}a + b &= 3\\ a + 2b &= 1\end{aligned}\right. \;\Rightarrow\; b = -2,\;\; a = 5", (r"f(3,1) = 5\,f(1,1) - 2\,f(1,2) = 5\,(3,1) - 2\,(4,3)", CAM), (r"f(3,1) = (7,-1)", LUC), td="One value", nghi=0.9)
        self.het_hinh()

        # ----- 4. Cả công thức: khử theo hàng -----
        self.bang(x=1.1, rong=5.6, y=1.9, co=48, buff=0.38)
        nhan = lambda M_, n: VGroup(MathTex(r"\text{input}", font_size=36, color=NHAT).move_to((M_.cho(0, 0) + M_.cho(0, n - 1)) / 2 + UP * 0.9), MathTex(r"\text{image}", font_size=36, color=NHAT).move_to((M_.cho(0, n) + M_.cho(0, n + 1)) / 2 + UP * 0.9))
        M = MaTran([r.split() for r in "1 1 3 1;1 2 4 3".split(";")], [-3.6, 0.7, 0], cot=1.2, hang=1.1, vach=2)
        self.canh("Question two: the whole formula. ^Each row holds an input, and its image. ^If you subtract two inputs, the images subtract too, because f is linear. So row operations keep every row true. ^The goal is {e₁|e one} and {e₂|e two} on the left. Row two minus row one. ^Row one minus row two.",
                  [M, nhan(M, 2)], [(r"f(v_2 - v_1) = f(v_2) - f(v_1)", CAM)], self.khu(M, 1, "R_2-R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 2 -1"), td="The whole formula: row operations")
        self.canh("^Now read the rows: f of {e₁|e one} is two, negative one. And f of {e₂|e two} is one, two. ^Any x is {x₁|x one} times {e₁|e one}, plus {x₂|x two} times {e₂|e two}. ^So here is the formula. ^Check three, one: seven, negative one. The same as before.",
                  lambda: [FadeOut(M.nhan), (r"~f(e_1) = (2,-1),\;\; f(e_2) = (1,2)", XANH)], r"f(x) = x_1\,(2,-1) + x_2\,(1,2)", [(r"f(x_1,x_2)", LUC), (r"= (2x_1 + x_2,\; -x_1 + 2x_2)", LUC)], r"f(3,1) = (7,-1)\ \checkmark", nghi=0.9)
        self.het_hinh()

        # ----- 4b. Tính nhanh bằng ma trận nghịch đảo -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.38)
        self.canh("There is a faster way, with an inverse matrix. ^Any linear map is a matrix times a column: f of x is A x. The rows of A are the coefficients that we want. ^So A times the first input is the first image, and A times the second input is the second image. ^Put them side by side, as columns. A times the matrix of inputs is the matrix of images. ^To get A alone, multiply by the inverse of the input matrix, on the right.",
                  r"f(x) = A\,x", r"A" + cot(1, 1) + r" = " + cot(3, 1) + r",\qquad A" + cot(1, 2) + r" = " + cot(4, 3), (r"A\," + mt("1 1; 1 2") + r" = " + mt("3 4; 1 3"), CAM), (r"A = \big[\,\text{images}\,\big]\,\big[\,\text{inputs}\,\big]^{-1}", LUC), td="Faster: the inverse matrix", nghi=1)
        self.canh("Two by two inverses are quick. ^The determinant is two minus one: one. Swap the diagonal, change the other two signs, and divide by the determinant. ^Now multiply: images, times the inverse. ^The result is two, one, and negative one, two. ^Read the rows. They are the coefficients of the formula. The same answer, in one product.",
                  r"~\det" + mt("1 1; 1 2") + r" = 1,\qquad " + mt("1 1; 1 2") + r"^{-1} = " + mt("2 -1; -1 1"), (r"A = " + mt("3 4; 1 3") + mt("2 -1; -1 1"), CAM), (r"A = " + mt("2 1; -1 2"), LUC), (r"f(x_1,x_2) = (2x_1 + x_2,\; -x_1 + 2x_2)", LUC), td="One inverse, one product", nghi=1)
        self.het_hinh()

        # ----- 5. Từ R^3 vào R^2 -----
        self.bang(x=1.5, rong=5.2, y=1.9, co=46, buff=0.4)
        M = MaTran([r.split() for r in "1 1 0 3 1;0 1 1 1 0;1 1 1 2 2".split(";")], [-3.4, 0.4, 0], cot=1.05, hang=1.05, vach=3)
        self.canh("Now from three dimensions to two. A three by three inverse takes longer, so here we use rows. ^Three inputs, and three images. ^You can follow the standard order. But here, look for rows that are almost the same. Row three minus row one gives {e₃|e three} at once. ^Row two minus row three gives {e₂|e two}. ^And row one minus row two gives {e₁|e one}.",
                  [M, nhan(M, 3)], self.khu(M, 2, "R_3-R_1", "0 0 1 -1 1"), self.khu(M, 1, "R_2-R_3", "0 1 0 2 -1"), self.khu(M, 0, "R_1-R_2", "1 0 0 1 2"), td="From three dimensions to two", nghi=0.8)
        self.canh("^Read the three images. ^And write the formula: {x₁|x one} times the first, plus {x₂|x two} times the second, plus {x₃|x three} times the third.",
                  lambda: [FadeOut(M.nhan), (r"f(e_1) = (1,2)", XANH), (r"f(e_2) = (2,-1)", DO), (r"f(e_3) = (-1,1)", CAM)], [(r"f(x_1,x_2,x_3) =", LUC), (r"(x_1 + 2x_2 - x_3,\; 2x_1 - x_2 + x_3)", LUC)], nghi=1)
        self.het_hinh()

        # ----- 6. Tổng và hợp -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.42)
        self.canh("Linear maps can be added. ^Take our first f, and a second map g. ^For f plus two g, add the outputs, with their numbers. ^First output: {2x₁|two x one} plus {x₂|x two}, plus twice {x₁|x one} minus {x₂|x two}. That is {4x₁|four x one} minus {x₂|x two}. The second works the same way.",
                  [r"f(x_1,x_2) = (2x_1 + x_2,\; -x_1 + 2x_2)", r"g(x_1,x_2) = (x_1 - x_2,\; x_1)"], (r"(f + 2g)(x) = f(x) + 2\,g(x)", CAM), [r"= (2x_1 + x_2 + 2x_1 - 2x_2,\;\; -x_1 + 2x_2 + 2x_1)", (r"= (4x_1 - x_2,\;\; x_1 + 2x_2)", LUC)], td="Add two maps", nghi=0.9)
        self.canh("And they can be composed. ^f after g means: g acts first, then f. ^So put the outputs of g into the formula of f. ^And simplify. ^In the other order, you get a different map. So the order matters. ^In the next lesson, matrices will make this much faster.",
                  (r"~(f\circ g)(x) = f(g(x)) = f(x_1 - x_2,\; x_1)", CAM), r"= (2(x_1 - x_2) + x_1,\;\; -(x_1 - x_2) + 2x_1)", (r"= (3x_1 - 2x_2,\;\; x_1 + x_2)", LUC), (r"(g\circ f)(x) = (3x_1 - x_2,\;\; 2x_1 + x_2) \;\neq\; (f\circ g)(x)", DO), None, td="Compose two maps", nghi=0.9)
        self.nho([r"\text{The images of a basis determine } f", r"[\,\text{inputs} \mid \text{images}\,]: \text{ rows to } e_1, e_2, \dots", r"\text{Columns: } A = [\,\text{images}\,]\,[\,\text{inputs}\,]^{-1}", r"(f\circ g)(x) = f(g(x)): \; g \text{ first}"],
                 "To recap. ^A linear map respects combinations. So the images of a basis determine the whole map. ^Put inputs and images in rows, and reduce until {e₁|e one}, {e₂|e two} and so on are on the left. ^Or put them in columns: A is the images, times the inverse of the inputs. ^And in f after g, g goes first.")
        self.luyen([r"f(1,1,1) = (2,3,0)", r"f(1,2,1) = (1,3,1)", r"f(1,1,2) = (4,4,-1)"], "Find the formula of f, then f(2, 1, 3).", "Your turn, from space to space. Find the formula of f. Then find f of two, one, three.", 80)
