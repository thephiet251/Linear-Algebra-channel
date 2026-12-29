import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.0", ten="Complex numbers: every basic operation, with its picture",
    bia=("Complex numbers", "you can see", "the basics, in two forms", r"(3+i)(1+2i) = 1+7i"),
    mo_ta="Modulus, conjugate, addition, multiplication and division of complex numbers, each next to its picture. Also the trigonometric form, the exponential form with Euler's formula, how to find the modulus and the argument, the principal argument, and when to use which form.",
    luyen="z = √3 + i and w = 1 − i√3. Find z + w, zw, z/w and z⁸. Choose the easiest form for each one.", dap_an="z = 2e^(iπ/6), w = 2e^(−iπ/3). z + w = (√3 + 1) + (1 − √3)i, zw = 4e^(−iπ/6) = 2√3 − 2i, z/w = e^(iπ/2) = i, z⁸ = 256e^(4πi/3) = −128 − 128√3 i.",
    the="complex numbers, modulus, conjugate, argument, principal argument, trigonometric form, exponential form, euler formula, polar form, complex plane")

RE_IM = (r"\mathrm{Re}", r"\mathrm{Im}")


class Bai1_0(Bai):
    def construct(self):
        self.mo("Complex numbers: the basics", [r"z = 3 + i,\qquad w = 1 + 2i", r"|z|,\;\; \bar z,\;\; z + w,\;\; zw,\;\; \frac zw"],
                "Two complex numbers, and every basic operation. For each one, we look for the easiest way to compute it, with the picture beside it.", 84)
        P = Phang(goc=(1.9, -1.3), u=0.95, x=(-0.8, 4.5), y=(-2.3, 3.8), so=True, ten=RE_IM)
        z = P.vec(3, 1, XANH, "z")
        net = lambda a, b, m=NHAT: DashedLine(P.p(*a), P.p(*b), color=m, stroke_width=4)
        ngang, doc_ = Line(P.p(0, 0), P.p(3, 0), color=CAM, stroke_width=7), Line(P.p(3, 0), P.p(3, 1), color=TIM, stroke_width=7)

        self.canh("^A complex number has a real part, an imaginary part, and one rule: {i²|eye squared} is negative one. ^So z is a point in a plane. ^Its real part says how far to go across: three. ^Its imaginary part says how far to go up: one. ^The arrow from zero to that point is z.",
                  [r"a + bi,\qquad i^2 = -1", P.hinh], [r"z = 3 + i", P.diem(3, 1, XANH)], [(r"\mathrm{Re}\,z = 3", CAM), Create(ngang)], [(r"\mathrm{Im}\,z = 1", TIM), Create(doc_)], z, td="A number is an arrow")
        self.canh("^The modulus is the length of that arrow. ^Pythagoras gives it: three squared plus one squared is ten. So the modulus is root ten.",
                  r"~|z| = \text{length of the arrow}", (r"|z| = \sqrt{3^2 + 1^2} = \sqrt{10}", XANH), td="Modulus")

        self.het_hinh()
        z, w = P.vec(3, 1, XANH, "z"), P.vec(1, 2, DO, "w", (-0.6, 0.8, 0))
        w2, tong = P.vec(1, 2, DO, tu=(3, 1), day=4), P.vec(4, 3, LUC, "z+w", (0.2, 0.9, 0))
        self.canh("To add, ^add the real parts, and add the imaginary parts. ^In the picture, put the second arrow at the tip of the first. ^You land on four plus three {i|eye}.",
                  [P.hinh, z, w, r"z + w = (3+1) + (1+2)i"], w2, [tong, (r"z + w = 4 + 3i", LUC)], td="Addition")
        self.canh("Subtraction is the same, part by part. ^It gives two minus {i|eye}. ^It is the arrow that goes from w to z. ^So the modulus of z minus w is the distance between the two points.",
                  [FadeOut(w2), FadeOut(tong), (r"z - w = 2 - i", CAM)], P.vec(2, -1, CAM, tu=(1, 2)), (r"|z - w| = \sqrt5 = \text{distance}", CAM), td="Subtraction", nghi=0.8)

        self.het_hinh()
        Q = Phang(goc=(3.7, -2.7), u=0.62, x=(-2.4, 4.2), y=(-0.5, 7.8), so=True, ten=RE_IM)
        self.canh("To multiply, ^expand the brackets as usual. ^Then replace {i²|eye squared} with negative one, ^and collect. One plus seven {i|eye}. ^With practice, go straight to the answer. Real part: three times one, minus one times two. ^Imaginary part: three times two, plus one times one.",
                  [r"zw = (3+i)(1+2i)", Q.hinh, Q.vec(3, 1, XANH, "z", (1, 0.2, 0)), Q.vec(1, 2, DO, "w", (1, -0.1, 0))], r"= 3 + 6i + i + 2i^2", [(r"= 1 + 7i", LUC), Q.vec(1, 7, LUC, "zw", (-1.1, 0.1, 0))],
                  (r"\mathrm{Re}:\;\; 3\cdot1 - 1\cdot2 = 1", CAM), (r"\mathrm{Im}:\;\; 3\cdot2 + 1\cdot1 = 7", TIM), td="Multiplication", nghi=0.8)

        self.het_hinh()
        w, wb, gap = P.vec(1, 2, DO, "w", (-0.6, 0.8, 0)), P.vec(1, -2, CAM, r"\bar w", (0.8, -0.2, 0)), net((1, 2), (1, -2))
        self.canh("To divide, we need one more tool: the conjugate. ^It changes the sign of the imaginary part. ^In the picture, it is the reflection across the real axis. ^And w times its conjugate is the modulus squared. That is always a real number.",
                  [r"w = 1 + 2i,\quad \bar w = 1 - 2i", P.hinh, w], [gap, wb], (r"w\bar w = 1^2 + 2^2 = |w|^2 = 5", LUC), td="Conjugate", nghi=0.8)
        self.canh("So to divide, ^multiply the numerator and the denominator by the conjugate of the denominator. ^The denominator is simply the modulus of w squared: five. ^The numerator is five minus five {i|eye}. ^So the quotient is one minus {i|eye}.",
                  [r"~\frac zw = \frac{3+i}{1+2i}\cdot\frac{1-2i}{1-2i}", FadeOut(gap), FadeOut(wb), P.vec(3, 1, XANH, "z")], r"= \frac{(3+i)(1-2i)}{5}", r"= \frac{5 - 5i}{5}", [(r"= 1 - i", LUC), P.vec(1, -1, LUC, r"\frac zw", (0.9, -0.7, 0))], td="Division", nghi=0.8)

        self.het_hinh()
        T = Phang(goc=(3.4, -1.9), u=1.7, x=(-1.0, 1.7), y=(-1.0, 2.2), ten=RE_IM)
        c3 = np.sqrt(3)
        goc_t = T.cung(0, PI / 3, 0.7, CAM, r"\theta")
        self.canh("So far we used the real and imaginary parts. That is the algebraic form. ^Now take a new number, p. An arrow is also fixed by its length and its direction. ^The length r is the modulus. ^The direction theta, measured from the positive real axis, is the argument. ^The real part is r cosine theta, and the imaginary part is r sine theta. ^This is the trigonometric form.",
                  [T.hinh, T.vec(1, c3, XANH, "p")], [(r"r = |p|", XANH), MathTex("r", font_size=40, color=XANH).move_to(T.p(0.33, 1.0))], [(r"\theta = \arg p", CAM), goc_t],
                  [r"a = r\cos\theta,\quad b = r\sin\theta", DashedLine(T.p(1, 0), T.p(1, c3), color=NHAT, stroke_width=4)], (r"p = r(\cos\theta + i\sin\theta)", XANH), td="Trigonometric form", nghi=0.8)
        self.canh("Let's compute them for p, which is one plus {i√3|eye root three}. ^The modulus is the square root of one plus three: two. ^For the argument, divide each part by the modulus. Cosine is one half, and sine is root three over two. ^So theta is pi over three. ^And here is the trigonometric form.",
                  [r"~p = 1 + i\sqrt3", r"r = \sqrt{1^2 + (\sqrt3)^2} = 2"], r"\cos\theta = \tfrac ar = \tfrac12,\quad \sin\theta = \tfrac br = \tfrac{\sqrt3}2", (r"\theta = \tfrac\pi3", CAM), (r"p = 2\left(\cos\tfrac\pi3 + i\sin\tfrac\pi3\right)", XANH), td="Find the modulus and argument", nghi=0.8)
        vong = T.cung(PI / 3, PI / 3 + TAU, 1.45, TIM)
        self.canh("The argument is not unique. ^Add two pi, one full turn, and you get the same arrow. ^So every argument is pi over three, plus a multiple of two pi. ^The principal argument is the only one greater than negative pi, and at most pi. ^Here, it is pi over three.",
                  [r"~\tfrac\pi3 + 2\pi \;\text{ gives the same } p", Create(vong)], r"\arg p = \tfrac\pi3 + 2k\pi,\quad k \in \mathbb{Z}", (r"\text{Principal: } -\pi < \mathrm{Arg}\,p \le \pi", TIM), (r"\mathrm{Arg}\,p = \tfrac\pi3", LUC), td="Principal argument", lau=1.8, nghi=0.8)

        self.het_hinh()
        U = Phang(goc=(3.3, -1.5), u=1.45, x=(-1.3, 1.7), y=(-1.25, 2.2), ten=RE_IM)
        e_ = U.vec(0.5, c3 / 2, LUC, r"e^{i\theta}", (1.9, 0.35, 0))
        self.canh("There is a shorter way to write the trigonometric form. ^Euler's formula says: e to the {i|eye} theta is cosine theta, plus {i|eye} sine theta. ^It is the point on the unit circle with argument theta. ^So p is r times e to the {i|eye} theta. This is the exponential form. ^Our number becomes two, e to the {i|eye} pi over three.",
                  [(r"e^{i\theta} = \cos\theta + i\sin\theta", LUC), U.hinh], [Create(Circle(1.45, color=NHAT, stroke_width=3).move_to(U.p(0, 0))), e_, U.cung(0, PI / 3, 0.6, CAM, r"\theta")],
                  [(r"p = r\,e^{i\theta}", XANH), U.vec(1, c3, XANH, "p", day=4).set_z_index(-1)], (r"p = 2\,e^{i\pi/3}", XANH), td="Exponential form", nghi=0.8)

        self.het_hinh()
        Q2 = Phang(goc=(3.7, -2.7), u=0.62, x=(-2.4, 4.2), y=(-0.5, 7.8), so=True, ten=RE_IM)
        w1, z1 = Q2.vec(1, 2, DO, "w", (1, -0.1, 0)), Q2.vec(3, 1, XANH, "z", (1, 0.2, 0))
        b = np.arctan2(2, 1)
        iw0, quay = Q2.vec(-2, 1, CAM, "iw", (-0.3, 1, 0)), Q2.cung(b, b + PI / 2, 0.75, CAM, r"\tfrac\pi2")
        self.canh("Back to z times w. Why does it land on one plus seven {i|eye}? First, look at {i|eye} times w. ^It is negative two plus {i|eye}. ^The modulus is the same: root five. ^But the argument grows by pi over two. ^In exponential form, {i|eye} is e to the {i|eye} pi over two. So multiplying by {i|eye} is a rotation by pi over two.",
                  [r"~i\,w = i(1+2i) = -2 + i", Q2.hinh, w1], [r"|iw| = |w| = \sqrt5", TransformFromCopy(w1[0], iw0[0], path_arc=PI / 2), FadeIn(iw0[1])], [(r"\arg(iw) = \arg w + \tfrac\pi2", CAM), quay], (r"i = e^{i\pi/2}:\;\; \text{rotate by } \tfrac\pi2", CAM), td="Multiply by i: rotate by π/2", nghi=0.8, lau=1.6)
        w3 = Q2.vec(3, 6, DO, "3w", (1, 0, 0), day=5)
        iw, kq = Q2.vec(-2, 1, CAM, "iw", (2.2, 1.3, 0), tu=(3, 6)), Q2.vec(1, 7, LUC, "zw", (-1.1, 0.1, 0))
        self.canh("^Now, z times w is three copies of w, plus {i w|eye w}. ^Three w: same direction, three times as long. ^Then add {i w|eye w}, which we just found by rotating w by pi over two. ^Together they reach one plus seven {i|eye}.",
                  [r"~zw = (3 + i)\,w = 3\,w + i\,w"], w3, [FadeOut(quay), ReplacementTransform(iw0, iw)], [kq, (r"3w + iw = 1 + 7i", LUC)], td="Why: scale and rotate")
        a = np.arctan2(1, 3)
        self.canh("So multiplying does two things. ^The moduli multiply: root ten times root five is root fifty. ^And the arguments add: alpha plus beta. ^That is exactly the rule for exponents.",
                  [FadeOut(w3), FadeOut(iw), FadeIn(z1), r"~|zw| = \sqrt{10}\,\sqrt5 = \sqrt{50}"],
                  [r"\alpha = \arg z,\quad \beta = \arg w", Q2.cung(0, a, 1.15, XANH, r"\alpha"), Q2.cung(0, b, 0.6, DO, r"\beta"), Q2.cung(0, a + b, 2.1, LUC, r"\alpha+\beta"), (r"\arg(zw) = \alpha + \beta", LUC)],
                  (r"r_1e^{i\alpha}\cdot r_2e^{i\beta} = r_1r_2\,e^{i(\alpha+\beta)}", CAM), nghi=0.9)

        self.het_hinh()
        S = Phang(goc=(3.4, -2.4), u=1.02, x=(-1.2, 2.7), y=(-0.4, 4.4), so=True, ten=RE_IM)
        self.canh("So when the arguments are simple, let the exponents do the work. ^Take p again, and q, with modulus two and argument pi over six. ^To multiply, add the exponents. Pi over three plus pi over six is pi over two. ^And e to the {i|eye} pi over two is {i|eye}. So p q is four {i|eye}.",
                  [r"p = 2\,e^{i\pi/3}", (r"q = 2\,e^{i\pi/6}", DO), S.hinh, S.vec(1, c3, XANH, "p"), S.vec(c3, 1, DO, "q"), S.cung(0, PI / 6, 0.75, DO), S.cung(0, PI / 3, 1.1, XANH)],
                  r"pq = 2\cdot2\,e^{i\left(\frac\pi3+\frac\pi6\right)} = 4\,e^{i\pi/2}", [(r"pq = 4i", LUC), S.vec(0, 4, LUC, "pq", (1, 0, 0)), S.cung(0, PI / 2, 1.45, LUC)], td="Exponents do the work")
        self.canh("^To divide, subtract the exponents. Pi over three minus pi over six is pi over six. ^Go back with Euler's formula: root three over two, plus one half {i|eye}.",
                  r"\frac pq = \frac22\,e^{i\left(\frac\pi3-\frac\pi6\right)} = e^{i\pi/6}", [(r"\frac pq = \cos\tfrac\pi6 + i\sin\tfrac\pi6 = \tfrac{\sqrt3}2 + \tfrac12 i", CAM), S.vec(c3 / 2, 0.5, CAM, day=9)], nghi=0.8)
        self.het_hinh()
        tia = [U.vec(np.cos(k * PI / 3), np.sin(k * PI / 3), LUC if k == 6 else CAM, day=5) for k in range(1, 7)]
        self.canh("And for a power, multiply the exponent. ^Take p to the sixth. Two to the sixth is sixty four. ^And the direction turns by pi over three, six times. That is two pi: a full turn. ^So the answer is just sixty four. Imagine expanding that by hand!",
                  [r"~p^6 = 2^6\,e^{i\,6\cdot\frac\pi3} = 64\,e^{i\,2\pi}", U.hinh, Circle(1.45, color=NHAT, stroke_width=3).move_to(U.p(0, 0))], LaggedStart(*[FadeIn(t) for t in tia], lag_ratio=0.8), (r"(1 + i\sqrt3)^6 = 64", LUC), td="Powers", nghi=0.9, lau=2.4)
        self.nho([r"\text{Add, subtract: } a + bi", r"\text{Multiply, divide, simple } \theta:\;\; r\,e^{i\theta}", r"\text{Multiply, divide, other } \theta:\;\; a + bi \text{ and } \bar w", r"\text{Powers: } (r\,e^{i\theta})^n = r^n e^{in\theta}"],
                 "To recap, always choose the form that makes the computation easy. ^To add or subtract, use the algebraic form. ^To multiply or divide, use the exponential form when the argument is simple, like pi over three. ^Otherwise, stay with the algebraic form, and divide with the conjugate. ^For powers, use the exponential form.")
        self.luyen([r"z = \sqrt3 + i,\qquad w = 1 - i\sqrt3", r"z + w,\quad zw,\quad \frac zw,\quad z^8"], "Choose the easiest form for each one.", "Your turn, with less friendly numbers. Compute the sum, the product, the quotient, and z to the eighth. For each one, choose the easiest form.", 84)
