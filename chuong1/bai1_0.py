import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.0", ten="Complex numbers: every basic operation, with its picture",
    bia=("Complex numbers", "you can see", "the basics, in two forms", r"(3+i)(1+2i) = 1+7i"),
    mo_ta="Modulus, conjugate, addition, multiplication and division of complex numbers, each next to its picture. Then the trigonometric form, and when to use which form.",
    luyen="z = 1 + i and w = 1 − i. Find z + w, zw and z/w, and draw each one.", dap_an="z + w = 2, zw = 2, z/w = i. Dividing by w turns z by 45° more, to 90°.",
    the="complex numbers, modulus, conjugate, argument, trigonometric form, polar form, complex plane")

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
        self.canh("^The conjugate changes the sign of the imaginary part. ^In the picture, it is the mirror image across the real axis. ^And z times its conjugate is the modulus squared. Remember this one, we need it to divide.",
                  (r"~\bar z = 3 - i", DO), [FadeOut(ngang), FadeOut(doc_), net((3, 1), (3, -1)), zb], (r"z\bar z = 3^2 + 1^2 = |z|^2 = 10", LUC), td="Conjugate", nghi=0.8)

        self.het_hinh()
        z, w = P.vec(3, 1, XANH, "z"), P.vec(1, 2, DO, "w", (-0.6, 0.8, 0))
        w2, tong = P.vec(1, 2, DO, tu=(3, 1), day=4), P.vec(4, 3, LUC, "z+w", (0.2, 0.9, 0))
        self.canh("To add, ^add the real parts, and add the imaginary parts. ^In the picture, put the second arrow at the tip of the first. ^You land on four plus three {i|eye}.",
                  [P.hinh, z, w, r"z + w = (3+1) + (1+2)i"], w2, [tong, (r"z + w = 4 + 3i", LUC)], td="Addition")
        self.canh("Subtraction is the same, part by part. ^It gives two minus {i|eye}. ^It is the arrow that goes from w to z. ^So the modulus of z minus w is the distance between the two points.",
                  [FadeOut(w2), FadeOut(tong), (r"z - w = 2 - i", CAM)], P.vec(2, -1, CAM, tu=(1, 2)), (r"|z - w| = \sqrt5 = \text{distance}", CAM), td="Subtraction", nghi=0.8)

        self.het_hinh()
        Q = Phang(goc=(3.7, -2.7), u=0.62, x=(-2.4, 4.2), y=(-0.5, 7.8), so=True, ten=RE_IM)
        w1, z1 = Q.vec(1, 2, DO, "w", (1, -0.1, 0)), Q.vec(3, 1, XANH, "z", (1, 0.2, 0))
        self.canh("To multiply, ^expand the brackets as usual. ^Then replace {i²|eye squared} with negative one, ^and collect. One plus seven {i|eye}.",
                  [r"zw = (3+i)(1+2i)", Q.hinh, z1, w1], r"= 3 + 6i + i + 2i^2", (r"= 1 + 7i", LUC), td="Multiplication")
        w3 = Q.vec(3, 6, DO, "3w", (1, 0, 0), day=5)
        iw, kq = Q.vec(-2, 1, CAM, "iw", (2.2, 1.3, 0), tu=(3, 6)), Q.vec(1, 7, LUC, "zw", (-1.1, 0.1, 0))
        self.canh("Why does it land there? ^z times w is three copies of w, plus one copy of {i w|eye w}. ^Three copies: just stretch. ^Times {i|eye}: a quarter turn. ^Together they reach one plus seven {i|eye}.",
                  [r"~zw = 3\,w + i\,w", FadeOut(z1)], w3, iw, [kq, (r"3w + iw = 1 + 7i", LUC)], td="Why: stretch and turn")
        a, b = np.arctan2(1, 3), np.arctan2(2, 1)
        self.canh("So multiplying does two things. ^The lengths multiply: root ten times root five is root fifty. ^And the angles add: the angle of z, plus the angle of w.",
                  [FadeOut(w3), FadeOut(iw), FadeIn(z1), r"|zw| = \sqrt{10}\,\sqrt5 = \sqrt{50}"],
                  [Q.cung(0, a, 1.15, XANH, r"\alpha"), Q.cung(0, b, 0.6, DO, r"\beta"), Q.cung(0, a + b, 2.1, LUC, r"\alpha+\beta"), (r"\text{angle} = \alpha + \beta", LUC)], nghi=0.9)

        self.het_hinh()
        self.canh("To divide, ^multiply top and bottom by the conjugate of the bottom. ^The bottom becomes a real number: five. ^The top is five minus five {i|eye}. ^So the quotient is one minus {i|eye}.",
                  [r"\frac zw = \frac{3+i}{1+2i}\cdot\frac{1-2i}{1-2i}", P.hinh, P.vec(3, 1, XANH, "z"), P.vec(1, 2, DO, "w", (-0.6, 0.8, 0))], r"= \frac{3 - 6i + i - 2i^2}{1^2 + 2^2}", r"= \frac{5 - 5i}{5}", (r"= 1 - i", LUC), td="Division")
        self.canh("^The picture runs backwards. ^Lengths divide: root ten over root five is root two. ^And angles subtract: we turn back by the angle of w.",
                  r"~\frac zw = 1 - i", [P.vec(1, -1, LUC, r"\frac zw", (0.9, -0.7, 0)), (r"\left|\tfrac zw\right| = \tfrac{\sqrt{10}}{\sqrt5} = \sqrt2", LUC)],
                  [P.cung(0, a, 1.3, XANH, r"\alpha"), P.cung(a, a - b, 0.75, DO, r"\beta"), (r"\text{angle} = \alpha - \beta", LUC)], nghi=0.9)

        self.het_hinh()
        T = Phang(goc=(3.0, -2.0), u=1.7, x=(-0.4, 1.9), y=(-0.35, 2.3), ten=RE_IM)
        c3 = np.sqrt(3)
        self.canh("Lengths and angles do all the work, so let's write a number with them. ^r is the modulus, and theta is the angle from the positive real axis. ^Across is r cosine theta. Up is r sine theta. ^This is the trigonometric form.",
                  [T.hinh, T.vec(1, c3, XANH, "z"), T.cung(0, PI / 3, 0.7, CAM, r"\theta"), MathTex("r", font_size=40, color=XANH).move_to(T.p(0.33, 1.0))],
                  [r"x = r\cos\theta,\quad y = r\sin\theta", DashedLine(T.p(1, 0), T.p(1, c3), color=NHAT, stroke_width=4)], (r"z = r(\cos\theta + i\sin\theta)", XANH), td="Trigonometric form")
        self.canh("Convert one plus {i√3|eye root three}. ^The modulus is root of one plus three: two. ^Cosine is one half, and sine is root three over two. ^So theta is sixty degrees, or pi over three. ^Check both signs, so you pick the correct quadrant.",
                  [r"~z = 1 + i\sqrt3", r"r = \sqrt{1 + 3} = 2"], r"\cos\theta = \tfrac12,\quad \sin\theta = \tfrac{\sqrt3}2", [(r"\theta = 60^\circ = \tfrac\pi3", CAM), (r"z = 2\left(\cos\tfrac\pi3 + i\sin\tfrac\pi3\right)", XANH)], None, td="Convert", nghi=0.8)

        self.het_hinh()
        S = Phang(goc=(3.4, -2.4), u=1.02, x=(-1.2, 2.7), y=(-0.4, 4.4), so=True, ten=RE_IM)
        self.canh("Now multiplying is easy. ^Take w, with modulus two and angle thirty degrees. ^Two times two is four. Sixty plus thirty is ninety. ^So z w is four {i|eye}. No expanding.",
                  [r"z = 2\left(\cos60^\circ + i\sin60^\circ\right)", (r"w = 2\left(\cos30^\circ + i\sin30^\circ\right)", DO), S.hinh, S.vec(1, c3, XANH, "z"), S.vec(c3, 1, DO, "w"),
                   S.cung(0, PI / 6, 0.75, DO), S.cung(0, PI / 3, 1.1, XANH)],
                  r"zw = 4\left(\cos90^\circ + i\sin90^\circ\right)", [(r"zw = 4i", LUC), S.vec(0, 4, LUC, "zw", (1, 0, 0)), S.cung(0, PI / 2, 1.45, LUC)], td="Multiply and divide again")
        self.canh("^To divide: two over two is one. Sixty minus thirty is thirty. ^The quotient has length one, and points at thirty degrees.",
                  r"\frac zw = 1\left(\cos30^\circ + i\sin30^\circ\right)", [(r"\frac zw = \tfrac{\sqrt3}2 + \tfrac12 i", CAM), S.vec(c3 / 2, 0.5, CAM, day=9)], nghi=0.9)
        self.nho([r"|z| = \sqrt{a^2+b^2} \text{: length},\quad \bar z \text{: mirror image}", r"\text{Add, subtract: use } a + bi", r"\text{Multiply, divide, powers: use } r(\cos\theta + i\sin\theta)", r"\text{Lengths multiply, angles add}"],
                 "To recap. ^The modulus is a length, and the conjugate is a mirror image. ^To add or subtract, use the algebraic form. ^To multiply, divide, or take powers, the trigonometric form is faster, ^because lengths multiply, and angles add.")
        self.luyen([r"z = 1 + i,\qquad w = 1 - i", r"z + w,\quad zw,\quad \frac zw"], "Compute each one, and draw it.", "Your turn. Compute the sum, the product and the quotient. And draw each one.", 84)
