import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.1", ten="Complex numbers: simplify, then find modulus and argument",
    bia=("Complex", "numbers", "modulus and argument", r"z = \frac{(2+i)\,i^{2027}}{1+3i}"),
    mo_ta="Simplify a complex fraction with a huge power of i, then find its modulus, its principal argument and its exponential form. First step by step, with a check of the quadrant. Then a faster way: simplify the fraction first, and rotate.",
    luyen="Find the modulus and the principal argument of w = (3 − i) i²⁰²⁹ / (1 − 2i).", dap_an="(3 − i)/(1 − 2i) = 1 + i and i²⁰²⁹ = i, so w = −1 + i. The modulus is √2 and the principal argument is 3π/4.",
    the="complex numbers, modulus, argument, principal argument, quadrant, exponential form, conjugate, powers of i")


class Bai1_1(Bai):
    def construct(self):
        self.mo("Find the modulus and the argument", [r"z = \frac{(2+i)\,i^{2027}}{1+3i}"],
                "Here is a complex number with a huge power of {i|eye}. Let's simplify it, then find its modulus, its argument, and its exponential form.", co=90)
        P = Phang(goc=(3.6, -0.3), u=2.05, x=(-1.35, 1.35), y=(-1.3, 1.3), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        v = P.vec(1, 0, XANH)
        nh = [MathTex(t, font_size=40, color=XANH).move_to(P.p(*q)) for t, q in
              (("1", (1.12, 0.17)), ("i", (0.17, 1.1)), ("-1", (-1.14, 0.17)), ("-i", (0.2, -1.1)))]
        quay = lambda: Rotate(v, PI / 2, about_point=P.p(0, 0))
        self.canh("Start with the power. ^Multiplying by {i|eye} is a rotation by pi over two. ^So the powers go one, ^{i|eye}, ^negative one, ^negative {i|eye}, ^and back to one. They repeat every four.",
                  [P.hinh, v], FadeIn(nh[0]), [quay, FadeIn(nh[1])], [quay, FadeIn(nh[2])], [quay, FadeIn(nh[3])], quay,
                  td="Powers of i")
        self.canh("So we only need the remainder when we divide by four. ^And one hundred is a multiple of four, so the last two digits are enough. Twenty seven leaves remainder three. ^So this power is {i³|eye cubed}, which is negative {i|eye}.",
                  r"27 = 4\cdot 6 + 3", [(r"i^{2027} = i^3 = -i", XANH), Rotate(v, 3 * PI / 2, about_point=P.p(0, 0))])

        self.canh("Now the rest. ^Two plus {i|eye}, and one plus three {i|eye}, do not have simple arguments. So we stay with the algebraic form. ^Multiply out the numerator. It is one minus two {i|eye}.",
                  [r"~z = \frac{(2+i)(-i)}{1+3i}", FadeOut(v), FadeOut(VGroup(*nh)), FadeOut(P.hinh)], r"(2+i)(-i) = -2i - i^2 = 1 - 2i", td="Way 1: step by step")
        R = Phang(goc=(3.6, -0.3), u=3.3, x=(-0.83, 0.83), y=(-0.82, 0.8), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        z = R.vec(-0.5, -0.5, DO, "z", (-0.6, -0.9, 0))
        self.canh("^Then multiply the numerator and the denominator by the conjugate of the denominator. ^The denominator is one squared plus three squared: ten. ^So z is negative one half, minus one half {i|eye}.",
                  r"~z = \frac{1-2i}{1+3i}\cdot\frac{1-3i}{1-3i}", r"= \frac{1 - 3i - 2i + 6i^2}{1^2 + 3^2} = \frac{-5-5i}{10}", [(r"z = -\tfrac12 - \tfrac12 i", DO), R.hinh, z], nghi=0.8)
        self.canh("^The modulus is the square root of one quarter plus one quarter. That is one over root two.",
                  r"~|z| = \sqrt{\tfrac14 + \tfrac14} = \tfrac1{\sqrt2}", td="Modulus")
        g1, g2 = R.cung(0, 5 * PI / 4, 0.7, CAM, r"\tfrac{5\pi}4"), R.cung(0, -3 * PI / 4, 1.25, LUC, r"-\tfrac{3\pi}4")
        self.canh("Now the argument. Be careful here. ^The tangent is one, and that suggests pi over four. But look at the picture: z is in the third quadrant! ^So use cosine and sine. Both are negative. ^That gives five pi over four. ^It is greater than pi, so subtract two pi. The principal argument is negative three pi over four.",
                  (r"\tan\theta = 1 \;\not\Rightarrow\; \theta = \tfrac\pi4", DO), r"\cos\theta = \sin\theta = \frac{-1/2}{1/\sqrt2} = -\tfrac1{\sqrt2}", [(r"\theta = \tfrac{5\pi}4", CAM), g1],
                  [(r"\mathrm{Arg}\,z = \tfrac{5\pi}4 - 2\pi = -\tfrac{3\pi}4", LUC), g2], td="Argument: check the quadrant", nghi=0.8, lau=1.4)
        self.canh("^So here is the exponential form.", (r"~z = \tfrac1{\sqrt2}\,e^{-i\,3\pi/4}", LUC), td="Exponential form", nghi=0.8)

        self.het_hinh()
        t = R.vec(0.5, -0.5, XANH, "t", (0.8, -0.6, 0))
        self.canh("Can we choose an easier order? Yes. ^Leave the power for the end, and simplify the fraction first. ^It is one half, minus one half {i|eye}. ^This one has a simple argument: negative pi over four. And its modulus is one over root two.",
                  [r"t = \frac{2+i}{1+3i} = \frac{(2+i)(1-3i)}{10}", R.hinh], [r"t = \frac{5-5i}{10} = \tfrac12 - \tfrac12 i", t], [(r"t = \tfrac1{\sqrt2}\,e^{-i\pi/4}", XANH), R.cung(0, -PI / 4, 0.9, XANH, r"-\tfrac\pi4")], td="Way 2: fraction first, then rotate", nghi=0.8)
        z2 = R.vec(-0.5, -0.5, DO, "z", (-0.6, -0.9, 0))
        self.canh("^Now multiply by negative {i|eye}. That is just a rotation by negative pi over two. ^The modulus stays the same. The arguments add: negative three pi over four. ^Same answer, with less work.",
                  [(r"-i = e^{-i\pi/2}", CAM), TransformFromCopy(t[0], z2[0], path_arc=-PI / 2), FadeIn(z2[1]), R.cung(-PI / 4, -3 * PI / 4, 1.5, CAM), MathTex(r"-\tfrac\pi2", font_size=36, color=CAM).move_to(R.p(0.13, -0.56))],
                  (r"z = \tfrac1{\sqrt2}\,e^{-i\left(\frac\pi4+\frac\pi2\right)} = \tfrac1{\sqrt2}\,e^{-i\,3\pi/4}", LUC), None, nghi=0.8, lau=1.6)
        self.canh("And if you only need the modulus, ^take the modulus of each factor. Root five times one, over root ten. ^One over root two, in one line.",
                  r"~|z| = \frac{|2+i|\cdot|i|^{2027}}{|1+3i|} = \frac{\sqrt5\cdot1}{\sqrt{10}}", (r"|z| = \tfrac1{\sqrt2}", LUC), td="Modulus only", nghi=0.8)
        self.nho([r"i^n: \text{ last two digits of } n, \text{ remainder mod } 4", r"\text{Argument: signs of } \cos\theta \text{ and } \sin\theta, \text{ not only } \tan\theta", r"\text{Simplify the fraction first, then rotate by } i^n", r"|zw| = |z|\,|w|,\qquad \left|\tfrac zw\right| = \tfrac{|z|}{|w|}"],
                 "To recap. ^For a power of {i|eye}, use the last two digits, and the remainder by four. ^For the argument, always check the quadrant. ^Simplify the fraction first, then rotate. ^And for the modulus alone, take the modulus of each factor.")
        self.luyen([r"w = \frac{(3-i)\,i^{2029}}{1-2i}"], "Find the modulus and the principal argument.", "Your turn. Find the modulus and the principal argument of w.", 84)
