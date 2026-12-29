import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.3", ten="Coordinates of a vector in another basis",
    bia=("Coordinates in", "a new basis", "same arrow, new numbers", r"[v]_E = \begin{bmatrix}2\\3\end{bmatrix}"),
    mo_ta="The same vector has different coordinates in a different basis. Find them in the plane, then for a polynomial, by matching the easiest coefficient first. And go back from coordinates to the vector.",
    luyen="E = {(1, 1, 0), (0, 1, 1), (1, 0, 1)}. Find the coordinates of v = (3, 4, 5).", dap_an="a + c = 3, a + b = 4, b + c = 5. Add all three: a + b + c = 6, so [v]_E = (1, 3, 2).",
    the="coordinates, basis, vector space, polynomials")


class Bai3_3(Bai):
    def construct(self):
        self.mo("Find the coordinates of v in the basis E", [r"E = \{(2,1),\,(-1,1)\},\qquad v = (1,5)"], "Coordinates depend on the basis you choose. Same arrow, different numbers. Let's find them.", 76)
        P = Phang(goc=(3.4, -2.4), u=0.85, x=(-3, 3.4), y=(-0.8, 5.6))
        l1, l2 = P.luoi(((1, 0), (0, 1)), 3, NHAT, 0.0), None
        g = VGroup()
        for k in range(-3, 7):
            for a, b in ((np.array([2, 1]), np.array([-1, 1])), (np.array([-1, 1]), np.array([2, 1]))):
                diem = []
                lo, hi = -99., 99.
                for i, (l, h) in enumerate((P.x, P.y)):
                    q = sorted(((l - k * a[i]) / b[i], (h - k * a[i]) / b[i]))
                    lo, hi = max(lo, q[0]), min(hi, q[1])
                if lo < hi:
                    g.add(Line(P.p(*(k * a + lo * b)), P.p(*(k * a + hi * b))))
        g.set_stroke(XANH, 2, 0.35).set_z_index(-5)
        v = P.vec(1, 5, LUC, "v", (0.3, 1, 0))
        self.canh("^In the usual basis, v means one step right, and five steps up. ^But E has its own directions, and its own grid. ^How many steps of each reach v?",
                  [P.hinh, v], [FadeIn(g), P.vec(2, 1, XANH, "e_1"), P.vec(-1, 1, DO, "e_2")], r"v = a\,e_1 + b\,e_2", td="A different grid")
        self.canh("^Write it as a system. {2a|Two a} minus b is one, and a plus b is five. ^Add the equations: {3a|three a} is six. So a is two, and b is three.",
                  r"\left\{\begin{aligned}2a - b &= 1\\ a + b &= 5\end{aligned}\right.", (r"a = 2,\quad b = 3", LUC), td="Solve for the coordinates")
        self.canh("^Two steps along {e₁|e one}, ^then three steps along {e₂|e two}. ^So the coordinates of v in E are two, three.",
                  P.vec(4, 2, XANH, day=9), P.vec(-3, 3, DO, tu=(4, 2), day=9), (r"[v]_E = " + cot(2, 3), LUC), nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.3)
        self.canh("The same idea works for polynomials. ^Here is a basis, and a polynomial f.",
                  [r"E = \{x^2+1,\;\; x+1,\;\; 1\}", r"f = 2x^2 + 3x + 8"], td="Polynomials too")
        self.canh("^You could write a three by three system. ^But look: only the first one contains {x²|x squared}. So a is two. ^Only the second contains x. So b is three. ^The constants: two plus three plus c is eight. So c is three.",
                  r"f = a(x^2+1) + b(x+1) + c", (r"x^2:\;\; a = 2", XANH), (r"x:\;\; b = 3", DO), [(r"1:\;\; a + b + c = 8 \;\Rightarrow\; c = 3", CAM)])
        self.canh("^The coordinates are two, three, three. ^Always match the coefficient that involves only one unknown first.", (r"[f]_E = (2,\,3,\,3)^T", LUC), None, nghi=0.8)
        self.canh("The other direction is easier. ^You know the coordinates, and want the polynomial. ^Just multiply and add: one, negative two, and four. ^That gives {x²|x squared} minus {2x|two x} plus three.",
                  r"~[g]_E = (1,\,-2,\,4)^T,\qquad g = \;?", r"g = 1(x^2+1) - 2(x+1) + 4\cdot1", (r"g = x^2 - 2x + 3", LUC), td="From coordinates to the vector", nghi=0.8)
        self.nho([r"[v]_E = (a,b)^T \iff v = a\,e_1 + b\,e_2", r"\text{The order of the basis vectors matters}", r"\text{Match the easiest coefficient first}"],
                 "To recap. ^Coordinates are the weights of the basis vectors. ^Their order matters. ^And match the easiest coefficient first.")
        self.luyen([r"E = \{(1,1,0),\,(0,1,1),\,(1,0,1)\}", r"v = (3,4,5)"], "Find the coordinates of v in E.", "Your turn, in space. Find the coordinates of v in this basis.", 84)
