import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.3", ten="Project a vector onto a plane",
    bia=("Orthogonal", "projection", "remove the normal component", r"p = x - \frac{x\cdot n}{n\cdot n}\,n"),
    mo_ta="Find the orthogonal projection of a vector onto a plane and the distance to it. First with a system, then in one line by removing the normal component. Then the same with a weighted inner product.",
    luyen="Project x = (1, 4, 1, 0) onto F = span{(1, 1, 0, 0), (0, 1, 1, 1)} in R⁴, and find the distance from x to F.", dap_an="2a + b = 5 and a + 3b = 5 give a = 2, b = 1. The projection is (2, 3, 1, 1), and the distance is |(−1, 1, 0, −1)| = √3.",
    the="orthogonal projection, distance to a plane, normal vector, euclidean space")


class Bai4_3(Bai):
    def construct(self):
        self.mo("Find the projection of x onto F", [r"F = \mathrm{span}\{(1,1,0),\,(0,1,1)\},\qquad x = (1,2,4)"], "Drop a perpendicular from the tip of x to the plane F. Where does it land? And how long is it?", 66)
        K = KhongGian(goc=(3.1, -1.2), u=0.8, truc=2.9)
        F_ = K.mat((1, 1, 0), (0, 1, 1), 1.4)
        x, p = K.vec((1, 2, 4), CAM, "x", huong=(-0.7, 0.7, 0)), K.vec((0, 3, 3), LUC, "p", huong=(0.9, -0.4, 0))
        vg = K.vec((1, -1, 1), DO, None, tu=(0, 3, 3))
        self.canh("^Here are F and x. ^The projection p is the point of F closest to x. ^And x minus p is perpendicular to F. That is the key fact.",
                  [K.hinh, F_, K.vec((1, 1, 0), XANH, "f_1", huong=(-0.2, -1, 0)), K.vec((0, 1, 1), XANH, "f_2", huong=(0.2, 1, 0)), x], p, [vg, (r"x - p \perp F", DO)], td="The picture")
        self.canh("^p is in F, so write it as a times {f₁|f one}, plus b times {f₂|f two}. ^Take the dot product with {f₁|f one}: {2a|two a} plus b is three. ^With {f₂|f two}: a plus {2b|two b} is six.",
                  r"p = a f_1 + b f_2", r"p\cdot f_1 = x\cdot f_1:\;\; 2a + b = 3", r"p\cdot f_2 = x\cdot f_2:\;\; a + 2b = 6", td="Way 1: solve for a and b")
        self.canh("^So a is zero, and b is three. ^The projection is zero, three, three.", r"a = 0,\quad b = 3", (r"p = 3f_2 = (0,3,3)", LUC), nghi=0.8)
        self.canh("The faster way looks at the other direction. A plane in space has just one normal direction. ^Find n: it must be orthogonal to {f₁|f one} and {f₂|f two}. ^One, negative one, one works.",
                  None, [r"~n = f_1\times f_2 = (1,-1,1)"], td="Way 2: remove the normal component")
        self.canh("^How much of n is inside x? x dot n is three, and n dot n is three. So exactly one copy. ^Take it away, and what is left is the projection.",
                  r"\frac{x\cdot n}{n\cdot n} = \frac{1 - 2 + 4}{3} = 1", (r"p = x - 1\cdot n = (0,3,3)", LUC))
        self.canh("^The distance comes for free. It is the length of the component we removed: root three.", (r"d(x,F) = |n| = \sqrt3", DO), nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.3)
        self.canh("If the inner product has weights, the steps are the same. ^Here the weights are one, two, one, and the plane is given by an equation. ^Divide each coefficient by its weight: n is one, one, negative one. ^Now use the weighted product. x with n is eight, and n with n is four. ^So remove two copies of n. ^Quick check: three, minus two, minus one is zero, so p is on the plane.",
                  [r"(x,y) = x_1y_1 + 2x_2y_2 + x_3y_3", r"F:\;\; x_1 + 2x_2 - x_3 = 0,\qquad x = (5,1,-1)"], (r"n = (1,1,-1)", DO), r"(x,n) = 5 + 2 + 1 = 8,\qquad (n,n) = 1 + 2 + 1 = 4", (r"p = x - 2n = (3,-1,1)", LUC), (r"3 + 2(-1) - 1 = 0\ \checkmark", LUC), td="With weights", nghi=0.8)
        self.canh("^The distance is twice the length of n. Its length is two, so the distance is four.", (r"d(x,F) = 2\,|n| = 2\cdot2 = 4", DO), nghi=0.9)
        self.nho([r"x - p \;\text{ is orthogonal to } F", r"p = x - \frac{(x,n)}{(n,n)}\,n", r"d(x,F) = |x - p|"],
                 "To recap. ^x minus p is orthogonal to F. ^For a plane, just remove the normal component. ^And the distance is the length of what you removed.")
        self.luyen([r"F = \mathrm{span}\{(1,1,0,0),\,(0,1,1,1)\}", r"x = (1,4,1,0)"], "Find the projection, and the distance from x to F.", "Your turn, in four dimensions. There is no single normal vector here, so which way still works? Find the projection, and the distance.", 80)
