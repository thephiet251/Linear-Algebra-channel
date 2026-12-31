import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.3", ten="Project a vector onto a plane",
    bia=("Orthogonal", "projection", "remove the normal component", r"p = x - \frac{x\cdot n}{n\cdot n}\,n"),
    mo_ta="Find the orthogonal projection of a vector onto a subspace, and the distance to it. One matrix product gives the whole system, in any dimension. For a plane in space, remove the normal component instead. Then the same with a weighted inner product.",
    luyen="Project x = (1, 4, 1, 0) onto F = span{(1, 1, 0, 0), (0, 1, 1, 1)} in R⁴, and find the distance from x to F.", dap_an="There is no single normal vector in R⁴, so use the product: rows times [f₁ f₂ | x] = [2 1 | 5; 1 3 | 5]. This gives a = 2, b = 1. The projection is (2, 3, 1, 1), and the distance is |(−1, 1, 0, −1)| = √3.",
    the="orthogonal projection, distance to a plane, normal vector, euclidean space")


class Bai4_3(Bai):
    def construct(self):
        self.mo("Find the projection of x onto F", [r"F = \mathrm{span}\{(1,1,0),\,(0,1,1)\},\qquad x = (2,2,3)"], "Drop a perpendicular from the tip of x to the plane F. Where does it land? And how long is it?", 66)

        # ----- 1. Hình -----
        self.bang(-6.3, 6.8, 2.3, 52, 0.4)
        K = KhongGian(goc=(3.7, -0.7), u=0.95, truc=2.6)
        F_ = K.mat((1, 1, 0), (0, 1, 1), 1.2)
        x, p = K.vec((2, 2, 3), CAM, "x", huong=(-0.3, 1, 0)), K.vec((1, 3, 2), LUC, "p", huong=(0.9, -0.5, 0))
        vg = K.vec((1, -1, 1), DO, None, tu=(1, 3, 2))
        self.canh("First, the picture. ^Here are F and x. ^The projection p is the point of F closest to x. ^The vector from p to x is perpendicular to F. That is the key fact. ^Its length is the distance from x to F.",
                  [K.hinh, F_, K.vec((1, 1, 0), XANH, "f_1", huong=(-0.2, -1, 0)), K.vec((0, 1, 1), TIM, "f_2", huong=(0.75, 0.75, 0)), x], [p, (r"p = \mathrm{pr}_F(x) \in F", LUC)], [vg, (r"x - p \,\perp\, F", DO)], (r"d(x,F) = |x - p|", CAM), td="The picture", nghi=0.9)
        self.het_hinh()

        # ----- 2. Cách 1: một tích ra cả hệ -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.38)
        self.canh("Way one works in every dimension. ^p is in F, so it is a combination of {f₁|f one} and {f₂|f two}. We need a and b. ^x minus p is orthogonal to {f₁|f one} and {f₂|f two}. So p and x have the same inner product with each of them. ^Put in the combination. Now we have two equations, for a and b.",
                  (r"p = a\,f_1 + b\,f_2", LUC), [r"(f_1,\,x-p) = 0 \;\Rightarrow\; (f_1,p) = (f_1,x)", r"(f_2,\,x-p) = 0 \;\Rightarrow\; (f_2,p) = (f_2,x)"], (r"\left\{\begin{aligned} a\,(f_1,f_1) + b\,(f_1,f_2) &= (f_1,x) \\ a\,(f_2,f_1) + b\,(f_2,f_2) &= (f_2,x) \end{aligned}\right.", CAM), td="Way 1: find a and b", nghi=0.9)
        self.het_hinh()
        y0 = 0.9
        R = MaTran([["1", "1", "0"], ["0", "1", "1"]], [-4.5, y0, 0], cot=0.8, hang=0.95, vach=0)
        C = MaTran([["1", "0", "2"], ["1", "1", "2"], ["0", "1", "3"]], [-0.95, y0, 0], cot=0.9, hang=0.9, vach=2)
        Q = MaTran([["2", "1", "4"], ["1", "2", "5"]], [3.3, y0, 0], cot=0.95, hang=0.95, vach=2)
        R.o[1].set_color(TIM) if hasattr(R.o[1], "set_color") else [o.set_color(TIM) for o in R.o[1]]
        for r in range(3):
            for c, m in enumerate((XANH, TIM, CAM)):
                C.o[r][c].set_color(m)
        chu = lambda t, x, y, m, f=40: MathTex(t, font_size=f, color=m).move_to([x, y, 0])
        nh = VGroup(chu("f_1", -6.4, R.cho(0, 0)[1], XANH), chu("f_2", -6.4, R.cho(1, 0)[1], TIM))
        nc = VGroup(*[chu(t, C.cho(0, k)[0], C.cho(0, k)[1] + 0.8, m) for k, (t, m) in enumerate((("f_1", XANH), ("f_2", TIM), ("x", CAM)))])
        nq = VGroup(*[chu(t, Q.cho(0, k)[0], Q.cho(0, k)[1] + 0.8, MUC) for k, t in enumerate(("a", "b"))])
        self.canh("All these inner products come from one matrix product. ^{f₁|f one} and {f₂|f two} in rows, on the left. ^{f₁|f one}, {f₂|f two} and x in columns, on the right. Here it is the usual dot product, so there is no G in the middle. ^Multiply, and you have the whole system. Row two starts with one, the easier pivot. ^So take row one minus twice row two. ^Negative three b is negative six, so b is two. Then a plus four is five, so a is one.",
                  [FadeIn(R), FadeIn(nh)], [FadeIn(C), FadeIn(nc)], [FadeIn(chu("=", 1.2, y0, MUC, 56)), FadeIn(Q), FadeIn(nq)], self.khu(Q, 0, "R_1-2R_2", "0 -3 -6"),
                  [FadeIn(chu(r"-3b = -6 \;\Rightarrow\; b = 2", -3.6, -1.6, DO, 52)), FadeIn(chu(r"a + 2b = 5 \;\Rightarrow\; a = 1", 2.6, -1.6, XANH, 52))], td="One product gives the system", nghi=1)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.42)
        self.canh("Now the projection. ^p is {f₁|f one}, plus two {f₂|f two}. That is one, three, two. ^x minus p is one, negative one, one. ^So the distance is root three. ^Quick check: x minus p is orthogonal to both vectors.",
                  (r"p = 1\,(1,1,0) + 2\,(0,1,1) = (1,3,2)", LUC), r"x - p = (2,2,3) - (1,3,2) = (1,-1,1)", (r"d(x,F) = |x-p| = \sqrt3", DO), r"(1,-1,1)\cdot f_1 = 0,\quad (1,-1,1)\cdot f_2 = 0\ \checkmark", td="The projection and the distance", nghi=1)

        # ----- 3. Cách 2: bỏ thành phần pháp tuyến -----
        self.canh("Way two is faster, but only when the complement of F is a line, like a plane in space. ^Then there is one normal vector n. It is orthogonal to {f₁|f one} and {f₂|f two}: {n₁|n one} plus {n₂|n two} is zero, and {n₂|n two} plus {n₃|n three} is zero. ^So n is one, negative one, one. ^x is p, plus some multiple of n. We only need k.",
                  r"~n_1 + n_2 = 0,\quad n_2 + n_3 = 0", (r"n = (1,-1,1)", DO), r"x = p + k\,n", td="Way 2: remove the normal part", nghi=0.8)
        self.canh("^Take the product of both sides with n. p disappears, because it is orthogonal to n. ^So k is x with n, over n with n. Here, three over three: one. ^Remove it from x, and you have p. The same answer.",
                  r"(x,n) = 0 + k\,(n,n)", (r"k = \frac{(x,n)}{(n,n)} = \frac{2-2+3}{3} = 1", CAM), (r"p = x - 1\cdot n = (1,3,2)", LUC), nghi=1)
        self.het_hinh()

        # ----- 4. Có trọng số -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("Now with weights, and with F given by an equation. ^The weights are one, two, one. ^We want n orthogonal to F: the row n, times G, times y, is zero for every y in F. ^But the equation already says: the row one, two, negative one, times y, is zero. ^So make the two rows equal. n is one, one, negative one.",
                  [r"(x,y) = x_1y_1 + 2x_2y_2 + x_3y_3", r"F:\;\; x_1 + 2x_2 - x_3 = 0,\qquad x = (5,1,-1)"], r"n^T G\,y = 0 \quad\text{for } y \in F", r"\begin{bmatrix}1 & 2 & -1\end{bmatrix} y = 0 \quad\text{for } y \in F", (r"n^T G = (n_1,\,2n_2,\,n_3) = (1,\,2,\,-1) \;\Rightarrow\; n = (1,1,-1)", DO), td="With weights: find n", nghi=1)
        self.canh("Now find k. ^x with n is the row n G, times x. That is five, plus two, plus one: eight. ^n with n is the same row, times n. One, plus two, plus one: four. ^So k is two. Remove two copies of n. ^Check the equation: three, minus two, minus one, is zero. So p is on the plane. ^The distance is two times the length of n. That is two times two: four.",
                  r"~(x,n) = \begin{bmatrix}1 & 2 & -1\end{bmatrix} x = 5 + 2 + 1 = 8", r"(n,n) = \begin{bmatrix}1 & 2 & -1\end{bmatrix} n = 1 + 2 + 1 = 4", (r"k = 2,\quad p = x - 2n = (3,-1,1)", LUC), r"3 + 2\cdot(-1) - 1 = 0\ \checkmark", (r"d(x,F) = |2n| = 2\sqrt{(n,n)} = 2\cdot2 = 4", DO), td="With weights: find p", nghi=1)
        self.nho([r"x - p \;\text{ is orthogonal to } F,\quad d(x,F) = |x-p|", r"[\text{rows } f_i]\;G\;[\,f_1\;\;f_2 \mid x\,] \;\text{ gives the system}", r"\text{One normal } n:\;\; p = x - \frac{(x,n)}{(n,n)}\,n"],
                 "To recap. ^x minus p is orthogonal to F, and its length is the distance. ^In any dimension, one product, with G in the middle, gives the system for a and b. ^If there is only one normal direction, just remove the normal part.")
        self.luyen([r"F = \mathrm{span}\{(1,1,0,0),\,(0,1,1,1)\}", r"x = (1,4,1,0)"], "Find the projection, and the distance from x to F.", "Your turn, in four dimensions. There is no single normal vector here, so which way still works? Find the projection, and the distance.", 80)
