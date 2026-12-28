import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.0", ten="Complex numbers: every basic operation, with its picture",
    bia=("Complex numbers", "you can see", "the basics, in two forms", r"(3+i)(1+2i) = 1+7i"),
    mo_ta="Modulus, conjugate, addition, multiplication and division of complex numbers, each next to its picture. Also the trigonometric form, how to find the modulus and the argument, the principal argument, and when to use which form.",
    luyen="z = 1 + i and w = 1 − i. Find z + w, zw and z/w, and draw each one.", dap_an="z + w = 2, zw = 2, z/w = i. The argument of z/w is π/4 − (−π/4) = π/2.",
    the="complex numbers, modulus, conjugate, argument, principal argument, trigonometric form, polar form, complex plane")

RE_IM = (r"\mathrm{Re}", r"\mathrm{Im}")


class Bai1_0(Bai):
    def construct(self):
        self.mo("Complex numbers: the basics", [r"z = 3 + i,\qquad w = 1 + 2i", r"|z|,\;\; \bar z,\;\; z + w,\;\; zw,\;\; \frac zw"],
                "Two complex numbers, and every basic operation. For each one, we do the algebra on the left, and look at the picture on the right.", 84)
        P = Phang(goc=(1.9, -1.3), u=0.95, x=(-0.8, 4.5), y=(-1.7, 3.8), so=True, ten=RE_IM)
        z = P.vec(3, 1, XANH, "z")
        net = lambda a, b, m=NHAT: DashedLine(P.p(*a), P.p(*b), color=m, stroke_width=4)
        ngang, doc_ = Line(P.p(0, 0), P.p(3, 0), color=CAM, stroke_width=7), Line(P.p(3, 0), P.p(3, 1), color=TIM, stroke_width=7)

        self.canh("^A complex number has a real part, an imaginary part, and one rule: {i²|eye squared} is negative one. ^So z is a point in a plane. ^Its real part says how far to go across: three. ^Its imaginary part says how far to go up: one. ^The arrow from zero to that point is z.",
                  [r"a + bi,\qquad i^2 = -1", P.hinh], [r"z = 3 + i", P.diem(3, 1, XANH)], [(r"\mathrm{Re}\,z = 3", CAM), Create(ngang)], [(r"\mathrm{Im}\,z = 1", TIM), Create(doc_)], z, td="A number is an arrow")
        self.canh("^The modulus is the length of that arrow. ^Pythagoras gives it: three squared plus one squared is ten. So the modulus is root ten.",
                  r"~|z| = \text{length of the arrow}", (r"|z| = \sqrt{3^2 + 1^2} = \sqrt{10}", XANH), td="Modulus")
        zb = P.vec(3, -1, DO, r"\bar z")
        self.canh("^The conjugate changes the sign of the imaginary part. ^In the picture, it is the reflection across the real axis. ^And z times its conjugate is the modulus squared. Remember this one, we need it to divide.",
                  (r"~\bar z = 3 - i", DO), [FadeOut(ngang), FadeOut(doc_), net((3, 1), (3, -1)), zb], (r"z\bar z = 3^2 + 1^2 = |z|^2 = 10", LUC), td="Conjugate", nghi=0.8)

        self.het_hinh()
        z, w = P.vec(3, 1, XANH, "z"), P.vec(1, 2, DO, "w", (-0.6, 0.8, 0))
        w2, tong = P.vec(1, 2, DO, tu=(3, 1), day=4), P.vec(4, 3, LUC, "z+w", (0.2, 0.9, 0))
        self.canh("To add, ^add the real parts, and add the imaginary parts. ^In the picture, put the second arrow at the tip of the first. ^You land on four plus three {i|eye}.",
                  [P.hinh, z, w, r"z + w = (3+1) + (1+2)i"], w2, [tong, (r"z + w = 4 + 3i", LUC)], td="Addition")
        self.canh("Subtraction is the same, part by part. ^It gives two minus {i|eye}. ^It is the arrow that goes from w to z. ^So the modulus of z minus w is the distance between the two points.",
                  [FadeOut(w2), FadeOut(tong), (r"z - w = 2 - i", CAM)], P.vec(2, -1, CAM, tu=(1, 2)), (r"|z - w| = \sqrt5 = \text{distance}", CAM), td="Subtraction", nghi=0.8)

        self.het_hinh()
        T = Phang(goc=(3.4, -1.9), u=1.7, x=(-1.0, 1.7), y=(-1.0, 2.2), ten=RE_IM)
        c3 = np.sqrt(3)
        goc_t = T.cung(0, PI / 3, 0.7, CAM, r"\theta")
        self.canh("So far we used the real and imaginary parts. ^But an arrow is also fixed by its length and its direction. ^The length r is the modulus. ^The direction theta, measured from the positive real axis, is the argument. ^The real part is r cosine theta, and the imaginary part is r sine theta. ^This is the trigonometric form.",
                  [T.hinh, T.vec(1, c3, XANH, "z")], [(r"r = |z|", XANH), MathTex("r", font_size=40, color=XANH).move_to(T.p(0.33, 1.0))], [(r"\theta = \arg z", CAM), goc_t],
                  [r"a = r\cos\theta,\quad b = r\sin\theta", DashedLine(T.p(1, 0), T.p(1, c3), color=NHAT, stroke_width=4)], (r"z = r(\cos\theta + i\sin\theta)", XANH), td="Trigonometric form", nghi=0.8)
        self.canh("Let's compute them for one plus {i√3|eye root three}. ^The modulus is the square root of one plus three: two. ^For the argument, divide each part by the modulus. Cosine is one half, and sine is root three over two. ^So theta is pi over three. ^And here is the trigonometric form.",
                  [r"~z = 1 + i\sqrt3", r"r = \sqrt{1^2 + (\sqrt3)^2} = 2"], r"\cos\theta = \tfrac ar = \tfrac12,\quad \sin\theta = \tfrac br = \tfrac{\sqrt3}2", (r"\theta = \tfrac\pi3", CAM), (r"z = 2\left(\cos\tfrac\pi3 + i\sin\tfrac\pi3\right)", XANH), td="Find the modulus and argument", nghi=0.8)
        vong = T.cung(PI / 3, PI / 3 + TAU, 1.45, TIM)
        self.canh("The argument is not unique. ^Add two pi, one full turn, and you get the same arrow. ^So every argument is pi over three, plus a multiple of two pi. ^The principal argument is the only one greater than negative pi, and at most pi. ^Here, it is pi over three.",
                  [r"~\tfrac\pi3 + 2\pi \;\text{ gives the same } z", Create(vong)], r"\arg z = \tfrac\pi3 + 2k\pi,\quad k \in \mathbb{Z}", (r"\text{Principal: } -\pi < \mathrm{Arg}\,z \le \pi", TIM), (r"\mathrm{Arg}\,z = \tfrac\pi3", LUC), td="Principal argument", lau=1.8, nghi=0.8)

        self.het_hinh()
        V = Phang(goc=(3.7, -0.3), u=1.5, x=(-1.6, 1.6), y=(-1.6, 1.5), ten=RE_IM)
        g1, g2 = V.cung(0, 5 * PI / 4, 0.7, CAM, r"\tfrac{5\pi}4"), V.cung(0, -3 * PI / 4, 1.1, LUC, r"-\tfrac{3\pi}4")
        self.canh("^Now a trap. Take u, negative one minus {i|eye}. ^The modulus is root two. ^The tangent is one, and that suggests pi over four. But u is in the third quadrant! ^So always use both signs: cosine and sine are both negative. ^That gives five pi over four. ^It is greater than pi, so subtract two pi. The principal argument is negative three pi over four.",
                  [r"u = -1 - i", V.hinh, V.vec(-1, -1, XANH, "u")], [r"r = \sqrt{(-1)^2 + (-1)^2} = \sqrt2"], [(r"\tan\theta = 1 \;\not\Rightarrow\; \theta = \tfrac\pi4", DO)], r"\cos\theta = \sin\theta = -\tfrac1{\sqrt2}",
                  [(r"\theta = \tfrac{5\pi}4", CAM), g1], [(r"\mathrm{Arg}\,u = \tfrac{5\pi}4 - 2\pi = -\tfrac{3\pi}4", LUC), g2], td="Check the quadrant", nghi=0.9, lau=1.4)

        self.het_hinh()
        Q = Phang(goc=(3.7, -2.7), u=0.62, x=(-2.4, 4.2), y=(-0.5, 7.8), so=True, ten=RE_IM)
        w1, z1 = Q.vec(1, 2, DO, "w", (1, -0.1, 0)), Q.vec(3, 1, XANH, "z", (1, 0.2, 0))
        self.canh("To multiply, ^expand the brackets as usual. ^Then replace {i²|eye squared} with negative one, ^and collect. One plus seven {i|eye}.",
                  [r"zw = (3+i)(1+2i)", Q.hinh, z1, w1], r"= 3 + 6i + i + 2i^2", (r"= 1 + 7i", LUC), td="Multiplication")
        b = np.arctan2(2, 1)
        iw0, quay = Q.vec(-2, 1, CAM, "iw", (-0.3, 1, 0)), Q.cung(b, b + PI / 2, 0.75, CAM, r"\tfrac\pi2")
        self.canh("Why does it land there? First, look at {i|eye} times w. ^It is negative two plus {i|eye}. ^The modulus is the same: root five. ^But the argument grows by pi over two. ^So multiplying by {i|eye} is a rotation by pi over two.",
                  [r"~i\,w = i(1+2i) = -2 + i", FadeOut(z1)], [r"|iw| = |w| = \sqrt5", TransformFromCopy(w1[0], iw0[0], path_arc=PI / 2), FadeIn(iw0[1])], [(r"\arg(iw) = \arg w + \tfrac\pi2", CAM), quay], (r"\times\, i \;=\; \text{rotate by } \tfrac\pi2", CAM), td="Multiply by i: rotate by π/2", nghi=0.8, lau=1.6)
        w3 = Q.vec(3, 6, DO, "3w", (1, 0, 0), day=5)
        iw, kq = Q.vec(-2, 1, CAM, "iw", (2.2, 1.3, 0), tu=(3, 6)), Q.vec(1, 7, LUC, "zw", (-1.1, 0.1, 0))
        self.canh("^Now, z times w is three copies of w, plus {i w|eye w}. ^Three w: same direction, three times as long. ^Then add {i w|eye w}, which we just found by rotating w by pi over two. ^Together they reach one plus seven {i|eye}.",
                  [r"~zw = (3 + i)\,w = 3\,w + i\,w"], w3, [FadeOut(quay), ReplacementTransform(iw0, iw)], [kq, (r"3w + iw = 1 + 7i", LUC)], td="Why: scale and rotate")
        a, b = np.arctan2(1, 3), np.arctan2(2, 1)
        self.canh("So multiplying does two things. ^The moduli multiply: root ten times root five is root fifty. ^And the arguments add: alpha plus beta.",
                  [FadeOut(w3), FadeOut(iw), FadeIn(z1), r"|zw| = \sqrt{10}\,\sqrt5 = \sqrt{50}"],
                  [r"\alpha = \arg z,\quad \beta = \arg w", Q.cung(0, a, 1.15, XANH, r"\alpha"), Q.cung(0, b, 0.6, DO, r"\beta"), Q.cung(0, a + b, 2.1, LUC, r"\alpha+\beta"), (r"\arg(zw) = \arg z + \arg w", LUC)], nghi=0.9)

        self.het_hinh()
        self.canh("To divide, ^multiply the numerator and the denominator by the conjugate of the denominator. ^The denominator becomes a real number: five. ^The numerator is five minus five {i|eye}. ^So the quotient is one minus {i|eye}.",
                  [r"\frac zw = \frac{3+i}{1+2i}\cdot\frac{1-2i}{1-2i}", P.hinh, P.vec(3, 1, XANH, "z"), P.vec(1, 2, DO, "w", (-0.6, 0.8, 0))], r"= \frac{3 - 6i + i - 2i^2}{1^2 + 2^2}", r"= \frac{5 - 5i}{5}", (r"= 1 - i", LUC), td="Division")
        self.canh("^The picture runs backwards. ^The moduli divide: root ten over root five is root two. ^And the arguments subtract: we turn back by the argument of w.",
                  r"~\frac zw = 1 - i", [P.vec(1, -1, LUC, r"\frac zw", (0.9, -0.7, 0)), (r"\left|\tfrac zw\right| = \tfrac{\sqrt{10}}{\sqrt5} = \sqrt2", LUC)],
                  [P.cung(0, a, 1.3, XANH, r"\alpha"), P.cung(a, a - b, 0.75, DO, r"\beta"), (r"\arg\tfrac zw = \arg z - \arg w", LUC)], nghi=0.9)

        self.het_hinh()
        S = Phang(goc=(3.4, -2.4), u=1.02, x=(-1.2, 2.7), y=(-0.4, 4.4), so=True, ten=RE_IM)
        self.canh("In trigonometric form, multiplying is easy. ^Take one plus {i√3|eye root three} again, and a new w, with modulus two and argument pi over six. ^Two times two is four. Pi over three plus pi over six is pi over two. ^So z w is four {i|eye}. No expanding.",
                  [r"z = 2\left(\cos\tfrac\pi3 + i\sin\tfrac\pi3\right)", (r"w = 2\left(\cos\tfrac\pi6 + i\sin\tfrac\pi6\right)", DO), S.hinh, S.vec(1, c3, XANH, "z"), S.vec(c3, 1, DO, "w"),
                   S.cung(0, PI / 6, 0.75, DO), S.cung(0, PI / 3, 1.1, XANH)],
                  r"zw = 4\left(\cos\tfrac\pi2 + i\sin\tfrac\pi2\right)", [(r"zw = 4i", LUC), S.vec(0, 4, LUC, "zw", (1, 0, 0)), S.cung(0, PI / 2, 1.45, LUC)], td="Multiply and divide in trigonometric form")
        self.canh("^To divide: two over two is one. Pi over three minus pi over six is pi over six. ^The quotient has modulus one, and argument pi over six.",
                  r"\frac zw = 1\left(\cos\tfrac\pi6 + i\sin\tfrac\pi6\right)", [(r"\frac zw = \tfrac{\sqrt3}2 + \tfrac12 i", CAM), S.vec(c3 / 2, 0.5, CAM, day=9)], nghi=0.9)
        self.nho([r"|z| = \sqrt{a^2+b^2} \text{: distance to } 0,\quad \bar z \text{: reflection}", r"z = r(\cos\theta + i\sin\theta),\quad -\pi < \mathrm{Arg}\,z \le \pi", r"\text{Add, subtract: } a+bi.\quad \text{Multiply, divide: } r, \theta", r"|zw| = |z|\,|w|,\qquad \arg(zw) = \arg z + \arg w"],
                 "To recap. ^The modulus is the distance to zero, and the conjugate is a reflection. ^The modulus and the argument give the trigonometric form. Check the quadrant. ^To add or subtract, use the algebraic form. To multiply, divide, or take powers, the trigonometric form is faster, ^because moduli multiply, and arguments add.")
        self.luyen([r"z = 1 + i,\qquad w = 1 - i", r"z + w,\quad zw,\quad \frac zw"], "Compute each one, and draw it.", "Your turn. Compute the sum, the product and the quotient. And draw each one.", 84)
