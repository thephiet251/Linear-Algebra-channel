import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.1", ten="Length, distance and angle with any inner product",
    bia=("A different", "dot product", "new lengths, new angles", r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2"),
    mo_ta="Change the inner product, and lengths and angles change with it. Compute them term by term, then faster with one symmetric matrix.",
    luyen="With the same inner product, find the cosine of the angle between (1, 0) and (0, 1).", dap_an="(x, y) = −1, the lengths are √2 and √3, so cos = −1/√6.",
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
        self.canh("^Now u with v: two, minus two. Zero! ^So the angle is ninety degrees, even though it does not look like it. ^It is only the usual dot product that matches what your eyes see.",
                  r"(u,v) = 2 - 2 - 0 + 0 = 0", (r"\cos\theta = \frac{(u,v)}{|u|\,|v|} = 0,\;\; \theta = 90^\circ", LUC), None)
        d = P.vec(0, 2, CAM, tu=(1, 0))
        self.canh("The distance is the length of the difference. ^u minus v is zero, negative two. ^Its square is three times four, twelve.",
                  [r"~u - v = (0,-2)", d], (r"d(u,v) = \sqrt{12} = 2\sqrt3", LUC), td="Distance")
        self.canh("^And because they are perpendicular, Pythagoras works: two plus ten is twelve. A free check.", r"|u|^2 + |v|^2 = 2 + 10 = 12\ \checkmark", nghi=0.8)
        self.canh("The fast way: put the coefficients in a symmetric matrix G. ^The entry in row i, column j, is the coefficient of {xᵢyⱼ|x i, y j}. ^Then every product is a small matrix multiplication.",
                  r"~G = " + mt("2 -1; -1 3"), r"(x,y) = x^T G\,y", td="Way 2: one matrix")
        self.canh("^Compute G v once: zero, five. ^Then dot it with anything. With u: zero. With v: ten.",
                  (r"Gv = " + cot(0, 5), DO), [r"(u,v) = u\cdot Gv = 0", (r"(v,v) = v\cdot Gv = 10", LUC)], nghi=1)
        self.nho([r"|x| = \sqrt{(x,x)},\qquad d(x,y) = |x-y|", r"\cos\theta = \frac{(x,y)}{|x|\,|y|}", r"(x,y) = x^TGy:\;\; \text{compute } Gy \text{ once}"],
                 "To recap. ^Length and distance come from the inner product. ^So does the angle. ^And with the matrix G, compute G y once, and reuse it. It works the same in three dimensions.")
        self.luyen([r"(x,y) = 2x_1y_1 - x_1y_2 - x_2y_1 + 3x_2y_2", r"x = (1,0),\quad y = (0,1)"], "Find the cosine of the angle between x and y.", "Your turn. Same inner product. Find the cosine of the angle between these two.", 64)
