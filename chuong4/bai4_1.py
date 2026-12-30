import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.1", ten="Length, distance and angle with any inner product",
    bia=("A different", "dot product", "new lengths, new angles", r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2"),
    mo_ta="What an inner product is, and how it changes lengths, distances and angles. Compute them term by term, then faster with one symmetric matrix built from the coefficients. Then the same in three dimensions, where three numbers give everything.",
    luyen="With (x, y) = x₁y₁ − x₁y₂ − x₂y₁ + 3x₂y₂ + x₂y₃ + x₃y₂ + 2x₃y₃, find m so that u = (2, 1, 0) and v = (1, m, 2) are orthogonal. Then find the distance between them.", dap_an="Gu = (1, 1, 1), so (u, v) = 1 + m + 2 = 0 and m = −3. Then (u, u) = 3, Gv = (4, −8, 1) and (v, v) = 30. By Pythagoras, the distance is √33.",
    the="inner product, euclidean space, norm, distance, angle, gram matrix")


class Bai4_1(Bai):
    def construct(self):
        self.mo("Find the lengths, the distance and the angle", [r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2", r"u = (1,0),\qquad v = (1,2)"],
                "This is not the usual dot product. It is a different way to measure. So lengths and angles will be different too.", 68)

        # ----- 1. Tích trong là gì -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.4)
        self.canh("What is an inner product? ^It takes two vectors, and gives a number. The usual dot product is one example. ^Three rules make it work. The order does not matter. ^It is linear, so you can expand it like a product. ^And a vector with itself always gives a positive number, unless the vector is zero. ^That last rule lets us take a square root. So we get lengths, distances and angles.",
                  (r"\text{dot product:}\quad (x,y) = x_1y_1 + x_2y_2", XANH), r"(x,y) = (y,x)", r"(ax + by,\; z) = a\,(x,z) + b\,(y,z)", (r"(x,x) > 0 \;\text{ if } x \neq 0", CAM), (r"|x| = \sqrt{(x,x)}", LUC), td="What is an inner product?", nghi=0.9)
        self.het_hinh()

        # ----- 2. Hình: đường các véctơ độ dài 1 -----
        self.bang(-6.3, 6.6, 2.2, 52, 0.4)
        P = Phang(goc=(3.6, -0.7), u=1.35, x=(-1.6, 1.8), y=(-1.6, 2.3), ten=("x_1", "x_2"))
        q = lambda t: 1 / np.sqrt(2 * np.cos(t) ** 2 - 2 * np.cos(t) * np.sin(t) + 3 * np.sin(t) ** 2)
        elip = ParametricFunction(lambda t: P.p(q(t) * np.cos(t), q(t) * np.sin(t)), t_range=[0, TAU, 0.05], color=CAM, stroke_width=4)
        tron = Circle(1.35, color=NHAT, stroke_width=3).move_to(P.p(0, 0))
        u, v = P.vec(1, 0, XANH, "u"), P.vec(1, 2, DO, "v")
        self.canh("The usual dot product is not the only ruler. ^With it, the vectors of length one form a circle. ^With our inner product, they form an ellipse. ^So the same arrows get new lengths, and new angles.",
                  [P.hinh, tron, (r"\text{dot product: a circle}", NHAT)], [ReplacementTransform(tron.copy(), elip), (r"\text{ours: an ellipse}", CAM)], [u, v, r"u = (1,0),\;\; v = (1,2)"], td="A new ruler")

        # ----- 3. Cách 1: từng số hạng -----
        self.canh("Start with the lengths. Put the vector in twice, and go term by term. ^For u, the second entry is zero, so only the first term stays. It gives two. So u has length root two. ^For v, all four terms count. They are two, minus two, minus two, plus twelve. ^That is ten. So v has length root ten.",
                  [(r"~(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2", NHAT), (r"(u,u) = 2\cdot1\cdot1 = 2,\quad |u| = \sqrt2", XANH)], (r"(v,v) = 2\cdot1\cdot1 - 1\cdot2 - 2\cdot1 + 3\cdot2\cdot2", DO), (r"= 2 - 2 - 2 + 12 = 10,\quad |v| = \sqrt{10}", DO), td="Lengths, term by term", nghi=0.9)
        self.canh("Now the angle. ^We need u with v. That gives two, minus two. The other terms are zero. ^The cosine is the product, divided by the two lengths. Here it is zero. ^So the angle is pi over two. For this inner product, u and v are orthogonal, even though the picture does not look like it.",
                  [(r"~(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2", NHAT), r"(u,v) = 2\cdot1\cdot1 - 1\cdot2 - 0 + 0 = 0"], r"\cos\theta = \frac{(u,v)}{|u|\,|v|} = 0", (r"\theta = \tfrac\pi2:\quad u \perp v", LUC), td="The angle", nghi=0.9)
        d = P.vec(0, -2, CAM, tu=(1, 2))
        self.canh("The distance is the length of the difference. ^u minus v is zero, negative two. ^Only the last term stays: three times four, twelve. ^So the distance is root twelve, or two root three. ^And since u and v are orthogonal, Pythagoras works: two plus ten is twelve.",
                  [r"~u - v = (0,-2)", d], r"(u-v,\,u-v) = 3\cdot(-2)\cdot(-2) = 12", (r"d(u,v) = \sqrt{12} = 2\sqrt3", LUC), (r"|u|^2 + |v|^2 = 2 + 10 = 12\ \checkmark", XANH), td="The distance", nghi=1)
        self.het_hinh()

        # ----- 4. Ma trận G: hệ số x_i y_j vào hàng i, cột j -----
        def lap(ct, vi, tam, cot, f=54, y=2.35):
            """Công thức tích trong tách số hạng, và ma trận G trống để các hệ số bay vào."""
            c = MathTex(*ct, font_size=f).move_to([-6.3, y, 0], aligned_edge=LEFT)
            n = max(max(v) for v in vi) + 1
            o = [["0"] * n for _ in range(n)]
            for t, (a, b) in zip(ct[1:], vi):
                k = t.replace(" ", "").split("x_")[0].replace("+", "")
                o[a][b] = {"": "1", "-": "-1"}.get(k, k)
            G = MaTran(o, tam, cot=cot, hang=0.95, vach=0)
            nh = VGroup(*[MathTex(f"y_{j + 1}", font_size=38, color=CAM).move_to(G.cho(0, j) + UP * 0.85) for j in range(n)],
                        *[MathTex(f"x_{i + 1}", font_size=38, color=TIM).move_to([G.ngoac.get_left()[0] - 0.4, G.cho(i, 0)[1], 0]) for i in range(n)])
            return c, G, nh
        c, G, nh = lap(["(x,y) =", "2x_1y_1", "- x_1y_2", "- x_2y_1", "+ 3x_2y_2"], [(0, 0), (0, 1), (1, 0), (1, 1)], [-3.2, 0.1, 0], 1.2)
        ten = MathTex("G =", font_size=54).move_to([-5.75, 0.1, 0])
        self.canh("There is a faster way. Put the coefficients in a matrix, called G. ^Rows are for x, columns are for y. ^{x₁y₁|x one y one} goes in row one, column one. ^{x₁y₂|x one y two} goes in row one, column two. ^{x₂y₁|x two y one}: row two, column one. ^And {x₂y₂|x two y two}: row two, column two. ^The matrix is always symmetric.",
                  [FadeIn(c), FadeIn(ten.shift(LEFT * 0.35)), FadeIn(G.ngoac), FadeIn(nh)], *[TransformFromCopy(c[k + 1], G.o[a][b]) for k, (a, b) in enumerate([(0, 0), (0, 1), (1, 0), (1, 1)])], (Indicate(VGroup(G.o[0][1], G.o[1][0]), color=CAM)), td="The matrix of the inner product", nghi=0.8)
        self.bang(x=0.4, rong=6.4, y=1.3, co=50, buff=0.36)
        self.canh("^Now the inner product is a row, times G, times a column. ^Compute G v once. Zero, five. ^Then use the usual dot product. With u, you get zero. With v, you get ten. The same answers, with less writing.",
                  (r"(x,y) = x^T G\,y", LUC), (r"Gv = " + mt("2 -1; -1 3") + cot(1, 2) + " = " + cot(0, 5), DO), [r"(u,v) = u\cdot Gv = 0", r"(v,v) = v\cdot Gv = 10"], nghi=1)
        self.het_hinh()

        # ----- 5. Ba chiều -----
        vi3 = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (2, 2)]
        c, G, nh = lap(["(x,y) =", "2x_1y_1", "+ x_1y_2", "+ x_2y_1", "+ 2x_2y_2", "- x_2y_3", "- x_3y_2", "+ 3x_3y_3"], vi3, [-3.7, -0.45, 0], 1.05, f=44)
        self.canh("Now three dimensions. ^The diagonal comes from {x₁y₁|x one y one}, {x₂y₂|x two y two} and {x₃y₃|x three y three}: two, two, three. ^{x₁|x one} and {x₂|x two} mix with coefficient one, so one goes in two places. ^{x₂|x two} and {x₃|x three} mix with negative one, also in two places. ^{x₁|x one} and {x₃|x three} never meet, so there we write zero.",
                  [FadeIn(c), FadeIn(G.ngoac), FadeIn(nh), TransformFromCopy(c[1], G.o[0][0]), TransformFromCopy(c[4], G.o[1][1]), TransformFromCopy(c[7], G.o[2][2])], [TransformFromCopy(c[2], G.o[0][1]), TransformFromCopy(c[3], G.o[1][0])], [TransformFromCopy(c[5], G.o[1][2]), TransformFromCopy(c[6], G.o[2][1])], [FadeIn(G.o[0][2]), FadeIn(G.o[2][0])], td="Three dimensions: build G", nghi=0.8)
        self.bang(x=0.1, rong=6.8, y=1.4, co=46, buff=0.34)
        self.canh("^Take these two vectors. ^G u is a combination of the columns: column one plus column three. Two, zero, three. ^Dot it with u: five. Dot it with v: negative three. ^G v is column two minus column three: one, three, negative four. ^Dot it with v: seven.",
                  r"u = (1,0,1),\quad v = (0,1,-1)", (r"Gu = c_1 + c_3 = (2,0,3)", XANH), (r"(u,u) = 5,\quad (u,v) = -3", XANH), (r"Gv = c_2 - c_3 = (1,3,-4)", DO), (r"(v,v) = 7", DO), nghi=1)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.4)
        self.canh("Those three numbers give everything. ^The lengths are root five and root seven. ^The cosine is negative three, over root thirty five. It is negative, so the angle is more than pi over two. ^For the distance, expand the product. ^Five, plus seven, minus two times negative three. That is eighteen. You never compute u minus v.",
                  [r"(u,u) = 5,\quad (u,v) = -3,\quad (v,v) = 7", (r"|u| = \sqrt5,\quad |v| = \sqrt7", XANH)], (r"\cos\theta = \frac{-3}{\sqrt5\,\sqrt7} = -\frac{3}{\sqrt{35}},\quad \theta \approx 2.10 > \tfrac\pi2", LUC), r"d^2 = (u-v,\,u-v) = (u,u) + (v,v) - 2\,(u,v)", (r"d^2 = 5 + 7 + 6 = 18,\quad d = 3\sqrt2", LUC), td="Three numbers give everything", nghi=1)
        self.nho([r"|x| = \sqrt{(x,x)},\qquad d(x,y) = |x-y|", r"\cos\theta = \frac{(x,y)}{|x|\,|y|}", r"(x,y) = x^TGy:\;\; \text{compute } Gy \text{ once}", r"d(x,y)^2 = (x,x) + (y,y) - 2(x,y)"],
                 "To recap. ^Length and distance come from the inner product. ^So does the angle. ^And with the matrix G, compute G y once, and reuse it. ^And the distance needs no new product.")
        self.luyen([r"(x,y) = x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2 + x_2y_3 + x_3y_2 + 2x_3y_3", r"u = (2,1,0),\quad v = (1,m,2)"], "Find m so that u ⊥ v. Then find d(u, v).", "Your turn, in three dimensions. Find m, so that u and v are orthogonal. Then find the distance between them.", 56)
