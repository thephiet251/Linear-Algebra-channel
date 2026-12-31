import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.3", ten="Project a vector onto a plane",
    bia=("Orthogonal", "projection", "any inner product, one matrix product", r"[f_i]\;G\;[\,f_1\;\,f_2 \mid x\,]"),
    mo_ta="Find the orthogonal projection of a vector onto a subspace, and the distance to it, with a general inner product (x, y) = xᵀGy. One matrix product, rows times G times columns, gives the whole system in any dimension. If there is only one normal direction, remove the normal part instead.",
    luyen="With (x, y) = x₁y₁ + x₁y₂ + x₂y₁ + 3x₂y₂ + x₃y₃ + 2x₄y₄ in R⁴, project x = (0, 4, 0, 1) onto F = span{(1, 1, 0, 0), (0, 1, 1, 1)}, and find the distance from x to F.", dap_an="Rows times G is [2 4 0 0; 1 3 1 2]. Times the columns [f₁ f₂ | x] gives [6 4 | 16; 4 6 | 14], so a = 2 and b = 1. The projection is p = (2, 3, 1, 1). Then x − p = (−2, 1, −1, 0), (x − p, x − p) = 4, and the distance is 2.",
    the="orthogonal projection, distance to a plane, normal vector, euclidean space")


class GocNhin(KhongGian):
    """Nhìn từ phía khác để mặt phẳng F không bị thấy nghiêng cạnh."""

    def p(self, x, y, z):
        return self.goc + self.u * np.array([-0.65 * x + 0.78 * y, -0.5 * x - 0.17 * y + z, 0.0])


class Bai4_3(Bai):
    def construct(self):
        self.mo("Find the projection of x onto F", [r"(x,y) = x_1y_1 + x_1y_2 + x_2y_1 + 3x_2y_2 + x_3y_3", r"F = \mathrm{span}\{(1,0,1),\,(1,1,0)\},\qquad x = (1,3,2)"], "Which vector in F is closest to x? And how far is x from F? We do it with a general inner product, so the method works for all of them.", 60)

        # ----- 1. Hình -----
        self.bang(-6.3, 6.8, 2.3, 50, 0.36)
        K = GocNhin(goc=(3.4, 0.3), u=1.1, truc=2.2)
        q = lambda a, b: K.p(a + b, b, a)
        F_ = Polygon(q(-0.5, -0.5), q(1.6, -0.5), q(1.6, 2.5), q(-0.5, 2.5), color=XANH, fill_color=XANH, fill_opacity=0.16, stroke_width=2).set_z_index(-4)
        x, p = K.vec((1, 3, 2), CAM, "x", huong=(0.6, 0.8, 0)), K.vec((3, 2, 1), LUC, "p", huong=(-0.9, -0.4, 0))
        vg = K.vec((-2, 1, 1), DO, None, tu=(3, 2, 1))
        self.canh("First, the picture. ^Here are F and x. ^The projection p is the point of F closest to x. ^The vector from p to x is orthogonal to F. That is the key fact. ^It may not look like a right angle, because our inner product is not the usual one. What counts is that the inner product is zero. ^And the length of this vector is the distance from x to F.",
                  [K.hinh, F_, K.vec((1, 0, 1), XANH, "f_1", huong=(-0.8, 0.5, 0)), K.vec((1, 1, 0), TIM, "f_2", huong=(0.95, 0.1, 0)), x], [p, (r"p = \mathrm{pr}_F(x) \in F", LUC)], [vg, (r"x - p \,\perp\, F", DO)], (r"(x-p,\,f) = 0 \;\text{ for } f \in F", DO), (r"d(x,F) = |x - p|", CAM), td="The picture", nghi=0.9)
        self.het_hinh()

        # ----- 2. Cách 1: hàng · G · cột -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.38)
        self.canh("Way one works in every dimension. ^p is in F, so it is a combination of {f₁|f one} and {f₂|f two}. We need a and b. ^x minus p is orthogonal to {f₁|f one} and {f₂|f two}. So p and x have the same inner product with each of them. ^Put in the combination. Now we have two equations, for a and b.",
                  (r"p = a\,f_1 + b\,f_2", LUC), [r"(f_1,\,x-p) = 0 \;\Rightarrow\; (f_1,p) = (f_1,x)", r"(f_2,\,x-p) = 0 \;\Rightarrow\; (f_2,p) = (f_2,x)"], (r"\left\{\begin{aligned} a\,(f_1,f_1) + b\,(f_1,f_2) &= (f_1,x) \\ a\,(f_2,f_1) + b\,(f_2,f_2) &= (f_2,x) \end{aligned}\right.", CAM), td="Way 1: find a and b", nghi=0.9)
        self.het_hinh()
        y0, y1 = 0.75, -2.3
        R = MaTran([["1", "0", "1"], ["1", "1", "0"]], [-3.9, y0, 0], cot=0.8, hang=0.85, vach=0)
        G = MaTran([["1", "1", "0"], ["1", "3", "0"], ["0", "0", "1"]], [-0.45, y0, 0], cot=0.8, hang=0.85, vach=0)
        C = MaTran([["1", "1", "1"], ["0", "1", "3"], ["1", "0", "2"]], [3.2, y0, 0], cot=0.9, hang=0.85, vach=2)
        RG = MaTran([["1", "1", "1"], ["2", "4", "0"]], [-3.1, y1, 0], cot=0.8, hang=0.85, vach=0)
        Q0 = MaTran([["2", "2", "6"], ["2", "6", "14"]], [3.0, y1, 0], cot=0.95, hang=0.85, vach=2)
        mau = lambda M_, *c: [M_.o[r][k].set_color(m) for r in range(len(M_.o)) for k, m in enumerate(c)]
        mau(C, XANH, TIM, CAM); mau(G, MUC, MUC, MUC); mau(Q0, MUC, MUC, CAM)
        for M_ in (R, RG):
            for k in range(3):
                M_.o[0][k].set_color(XANH); M_.o[1][k].set_color(TIM)
        chu = lambda t, x, y, m, f=40: MathTex(t, font_size=f, color=m).move_to([x, y, 0])
        nh = VGroup(chu("f_1", -5.75, R.cho(0, 0)[1], XANH), chu("f_2", -5.75, R.cho(1, 0)[1], TIM))
        nc = VGroup(*[chu(t, C.cho(0, k)[0], y0 + 1.65, m) for k, (t, m) in enumerate((("f_1", XANH), ("f_2", TIM), ("x", CAM)))])
        nq = VGroup(*[chu(t, Q0.cho(0, k)[0], Q0.cho(0, k)[1] + 0.68, MUC, 36) for k, t in enumerate(("a", "b"))])
        self.canh("All six inner products come from one matrix product: rows, times G, times columns. ^{f₁|f one} and {f₂|f two} go in rows, on the left. ^G goes in the middle. ^{f₁|f one}, {f₂|f two} and x go in columns, on the right. ^Multiply from the left. The rows times G: one, one, one, and two, four, zero. ^Then times the columns. This is the whole system: two, two, six, and two, six, fourteen.",
                  [FadeIn(R), FadeIn(nh)], [FadeIn(G), FadeIn(chu("G", -0.45, y0 + 1.65, MUC))], [FadeIn(C), FadeIn(nc)], [FadeIn(chu(r"\text{rows}\cdot G =", -5.6, y1, MUC, 36)), FadeIn(RG)], [FadeIn(chu(r"\text{system: }", 0.6, y1, MUC, 36)), FadeIn(Q0), FadeIn(nq)], td="Rows × G × columns gives the system", nghi=1.2, lau=1)
        self.het_hinh()
        Q = MaTran([["2", "2", "6"], ["2", "6", "14"]], [-4.4, 1.3, 0], cot=0.95, hang=0.95, vach=2)
        self.bang(-6.3, 12.4, -0.3, 50, 0.36)
        self.canh("Now solve it. ^Here is the system. ^Row two minus row one. ^{4b|four b} is eight, so b is two. Then {2a|two a} plus four is six, so a is one. ^The projection is {f₁|f one}, plus two {f₂|f two}: three, two, one.",
                  FadeIn(Q), self.khu(Q, 1, "R_2-R_1", "0 4 8"), [FadeIn(chu(r"4b = 8 \;\Rightarrow\; b = 2", 3.6, 1.8, DO, 50)), FadeIn(chu(r"2a + 2b = 6 \;\Rightarrow\; a = 1", 3.6, 0.9, XANH, 50))], (r"p = 1\,(1,0,1) + 2\,(1,1,0) = (3,2,1)", LUC), td="Solve, then build p", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.42)
        self.canh("The distance is the length of x minus p, and you need G here as well. ^x minus p is negative two, one, one. ^Row, times G, times column. The row times G is negative one, one, one, and the result is four. ^So the distance is two. With the usual length you would get root six, and that is wrong here.",
                  r"x - p = (1,3,2) - (3,2,1) = (-2,1,1)", [r"(x-p,\,x-p) = " + mt("-2 1 1") + mt("1 1 0; 1 3 0; 0 0 1") + cot(-2, 1, 1), r"\phantom{(x-p,\,x-p)} = \begin{bmatrix}-1 & 1 & 1\end{bmatrix}(x-p) = 2 + 1 + 1 = 4"], (r"d(x,F) = \sqrt4 = 2", DO), td="The distance uses G too", nghi=1)
        self.het_hinh()

        # ----- 3. Cách 2: chỉ có một hướng pháp tuyến -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("Way two is for a plane in space, or whenever there is only one normal direction. ^Find n, orthogonal to F: rows, times G, times n, equals zero. ^We already have the rows times G. ^The second row gives {n₁|n one} equal to negative two {n₂|n two}. Then the first row gives {n₃|n three} equal to {n₂|n two}. ^{n₂|n two} is free. Take one: n is negative two, one, one.",
                  (r"[\text{rows of } F]\;G\;n = 0", DO), mt("1 1 1; 2 4 0") + cot("n_1", "n_2", "n_3") + " = " + cot(0, 0), r"n_1 = -2n_2,\qquad n_3 = -n_1 - n_2 = n_2", (r"n_2 = 1:\;\; n = (-2,1,1)", DO), td="Way 2: find the normal n", nghi=0.9)
        self.canh("^Now, x is p plus some multiple of n. ^Take the inner product of both sides with n. p disappears, because it is orthogonal to n. ^So k is x with n, over n with n. ^Both use the same row, n times G: negative one, one, one. ^With x it gives four. With n it gives four. So k is one. ^Remove n from x, and you have p. The same answer.",
                  r"~x = p + k\,n", r"(n,x) = 0 + k\,(n,n)", (r"k = \frac{(n,x)}{(n,n)}", CAM), r"n^T G = \begin{bmatrix}-1 & 1 & 1\end{bmatrix}", r"(n,x) = -1 + 3 + 2 = 4,\quad (n,n) = 2 + 1 + 1 = 4 \;\Rightarrow\; k = 1", (r"p = x - 1\cdot n = (3,2,1)", LUC), td="Way 2: remove the normal part", nghi=1)

        # ----- 4. F cho bằng phương trình -----
        self.canh("Way two is really fast when F is given by an equation. ^Keep the same inner product. Here is a new plane, and a new x. ^n is orthogonal to F when the row n G, times y, is zero for every y in F. ^And the equation says: the row one, negative one, one, times y, is zero. ^So make the two rows equal. ^That is a small system for n. Subtract the first two equations: two {n₂|n two} is negative two. So n is two, negative one, one.",
                  r"~F:\;\; x_1 - x_2 + x_3 = 0,\qquad x = (5,-1,2)", r"n^T G\,y = 0 \quad\text{for } y \in F", r"\begin{bmatrix}1 & -1 & 1\end{bmatrix} y = 0 \quad\text{for } y \in F", (r"n^T G = \begin{bmatrix}1 & -1 & 1\end{bmatrix}", CAM), [r"n_1 + n_2 = 1,\quad n_1 + 3n_2 = -1,\quad n_3 = 1", (r"n = (2,-1,1)", DO)], td="F is given by an equation", nghi=1)
        self.canh("Now find k. ^The row n G is the row of coefficients. So x with n means: put x into the equation. Five, plus one, plus two: eight. ^Do the same with n: two, plus one, plus one: four. ^So k is two. Remove two copies of n. ^Check the equation: one, minus one, plus zero, is zero. So p is on the plane. ^The distance is two times the length of n. That is two times two: four.",
                  r"~(n,x) = \begin{bmatrix}1 & -1 & 1\end{bmatrix} x = 5 + 1 + 2 = 8", r"(n,n) = \begin{bmatrix}1 & -1 & 1\end{bmatrix} n = 2 + 1 + 1 = 4", (r"k = 2,\quad p = x - 2n = (1,1,0)", LUC), r"1 - 1 + 0 = 0\ \checkmark", (r"d(x,F) = |2n| = 2\sqrt{(n,n)} = 2\cdot2 = 4", DO), td="Put x into the equation", nghi=1)
        self.nho([r"x - p \;\text{ is orthogonal to } F,\quad d(x,F) = |x-p|", r"[\text{rows } f_i]\;G\;[\,f_1\;\;f_2 \mid x\,] \;\text{ gives the system}", r"\text{One normal } n:\;\; p = x - \frac{(n,x)}{(n,n)}\,n", r"\text{Usual dot product: } G = \text{identity}"],
                 "To recap. ^x minus p is orthogonal to F, and its length is the distance. ^In any dimension, rows, times G, times columns, gives the system for a and b. ^If there is only one normal direction, just remove the normal part. ^And for the usual dot product, G is the identity, so just leave it out.")
        self.luyen([r"(x,y) = x_1y_1 + x_1y_2 + x_2y_1 + 3x_2y_2 + x_3y_3 + 2x_4y_4", r"F = \mathrm{span}\{(1,1,0,0),\,(0,1,1,1)\}", r"x = (0,4,0,1)"], "Find the projection, and the distance from x to F.", "Your turn, in four dimensions. There is no single normal vector here, so which way still works? Find the projection, and the distance.", 62)
