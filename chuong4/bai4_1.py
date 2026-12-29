import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.1", ten="Length, distance and angle with any inner product",
    bia=("A different", "dot product", "new lengths, new angles", r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2"),
    mo_ta="Change the inner product, and lengths and angles change with it. Compute them term by term, then faster with one symmetric matrix. Then the same in three dimensions, where three products give everything.",
    luyen="With (x, y) = 2x₁y₁ − x₁y₂ − x₂y₁ + 3x₂y₂ + x₃y₃, find the distance and the cosine of the angle between x = (1, 0, 1) and y = (1, 1, 0).", dap_an="(x, y) = 1, and both lengths are √3, so cos = 1/3. The difference is (0, −1, 1), so the distance is √4 = 2.",
    the="inner product, euclidean space, norm, distance, angle, gram matrix")


class Bai4_1(Bai):
    def construct(self):
        self.mo("Find the lengths, the distance and the angle", [r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2", r"u = (1,0),\qquad v = (1,2)"],
                "This is not the usual dot product. It is a different way to measure. So lengths and angles will be different too.", 68)
        P = Phang(goc=(3.6, -0.7), u=1.35, x=(-1.6, 1.8), y=(-1.6, 2.3), ten=("x_1", "x_2"))
        q = lambda t: 1 / np.sqrt(2 * np.cos(t) ** 2 - 2 * np.cos(t) * np.sin(t) + 3 * np.sin(t) ** 2)
        elip = ParametricFunction(lambda t: P.p(q(t) * np.cos(t), q(t) * np.sin(t)), t_range=[0, TAU, 0.05], color=CAM, stroke_width=4)
        tron = Circle(1.35, color=NHAT, stroke_width=3).move_to(P.p(0, 0))
        u, v = P.vec(1, 0, XANH, "u"), P.vec(1, 2, DO, "v")
        self.canh("^With the usual dot product, the vectors of length one form a circle. ^With this one, they form an ellipse. ^Everything is measured against that ellipse.",
                  [P.hinh, tron], ReplacementTransform(tron.copy(), elip), [u, v], td="A new ruler")
        self.canh("Length still means: the square root of the vector times itself. ^For u, only the first term survives, and gives two. ^For v: two, minus two, minus two, plus twelve. That is ten.",
                  (r"|u| = \sqrt{(u,u)} = \sqrt2", XANH), [(r"(v,v) = 2 - 2 - 2 + 12 = 10", DO), (r"|v| = \sqrt{10}", DO)], td="Way 1: term by term")
        self.canh("^Now u with v: two, minus two. Zero! ^So the angle is pi over two, even though it does not look like it. ^It is only the usual dot product that matches what your eyes see.",
                  r"(u,v) = 2 - 2 - 0 + 0 = 0", (r"\cos\theta = \frac{(u,v)}{|u|\,|v|} = 0,\;\; \theta = \tfrac\pi2", LUC), None)
        d = P.vec(0, 2, CAM, tu=(1, 0))
        self.canh("The distance is the length of the difference. ^u minus v is zero, negative two. ^Its square is three times four, twelve.",
                  [r"~u - v = (0,-2)", d], (r"d(u,v) = \sqrt{12} = 2\sqrt3", LUC), td="Distance")
        self.canh("^And because they are perpendicular, Pythagoras works: two plus ten is twelve. A free check.", r"|u|^2 + |v|^2 = 2 + 10 = 12\ \checkmark", nghi=0.8)
        self.canh("The fast way: put the coefficients in a symmetric matrix G. ^The entry in row i, column j, is the coefficient of {xᵢyⱼ|x i, y j}. ^Then every product is a small matrix multiplication.",
                  r"~G = " + mt("2 -1; -1 3"), r"(x,y) = x^T G\,y", td="Way 2: one matrix")
        self.canh("^Compute G v once: zero, five. ^Then dot it with anything. With u: zero. With v: ten.",
                  (r"Gv = " + cot(0, 5), DO), [r"(u,v) = u\cdot Gv = 0", (r"(v,v) = v\cdot Gv = 10", LUC)], nghi=1)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.28)
        self.canh("Now three dimensions, with the same method. ^Here is G, and two vectors. ^Compute G u once: two, zero, three. ^Dot it with u: five. Dot it with v: negative three. ^G v is one, three, negative four. Dot it with v: seven.",
                  r"G = " + mt("2 1 0; 1 2 -1; 0 -1 3") + r",\quad u = (1,0,1),\;\; v = (0,1,-1)", (r"Gu = (2,0,3)", XANH), (r"(u,u) = 5,\qquad (u,v) = -3", XANH), (r"Gv = (1,3,-4),\quad (v,v) = 7", DO), td="Three dimensions")
        self.canh("Those three numbers give everything. ^The cosine is negative three, over root thirty five. ^And the distance squared is five plus seven, minus two times negative three: eighteen. You never compute u minus v.",
                  [r"~(u,u) = 5,\quad (u,v) = -3,\quad (v,v) = 7", (r"\cos\theta = \frac{-3}{\sqrt5\,\sqrt7} = -\frac{3}{\sqrt{35}}", LUC)], (r"d^2 = 5 + 7 - 2(-3) = 18,\quad d = 3\sqrt2", LUC), nghi=1)
        self.nho([r"|x| = \sqrt{(x,x)},\qquad d(x,y) = |x-y|", r"\cos\theta = \frac{(x,y)}{|x|\,|y|}", r"(x,y) = x^TGy:\;\; \text{compute } Gy \text{ once}", r"d(x,y)^2 = (x,x) + (y,y) - 2(x,y)"],
                 "To recap. ^Length and distance come from the inner product. ^So does the angle. ^And with the matrix G, compute G y once, and reuse it. ^And the distance needs no new product.")
        self.luyen([r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2 + x_3y_3", r"x = (1,0,1),\quad y = (1,1,0)"], "Find the distance, and the cosine of the angle.", "Your turn, in three dimensions. Find the distance between these two vectors, and the cosine of the angle.", 64)
