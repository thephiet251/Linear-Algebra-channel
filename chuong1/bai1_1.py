import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.1", ten="Complex numbers: simplify and find the modulus",
    bia=("Complex", "numbers", "modulus in one line", r"z = \frac{(2-i)\,i^{2027}}{1+3i}"),
    mo_ta="Simplify a complex fraction with a huge power of i, then find its conjugate, real part, imaginary part and modulus. The shortcut gets the modulus without simplifying anything.",
    luyen=r"Find |w| for w = (3 + i) i²⁰³⁰ / (1 − 2i).", dap_an="|w| = √10 / √5 = √2.",
    the="complex numbers, modulus, conjugate, powers of i")


class Bai1_1(Bai):
    def construct(self):
        self.mo("Simplify, then find the modulus", [r"z = \frac{(2-i)\,i^{2027}}{1+3i}"],
                "Here is a complex number with a scary power of {i|eye}. Let's simplify it, then find its modulus.", co=90)
        P = Phang(goc=(3.6, -0.3), u=2.05, x=(-1.35, 1.35), y=(-1.3, 1.3), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        v = P.vec(1, 0, XANH)
        nh = [MathTex(t, font_size=40, color=XANH).move_to(P.p(*q)) for t, q in
              (("1", (1.12, 0.17)), ("i", (0.17, 1.1)), ("-1", (-1.14, 0.17)), ("-i", (0.2, -1.1)))]
        quay = lambda: Rotate(v, PI / 2, about_point=P.p(0, 0))
        self.canh("Start with the power. ^Multiplying by {i|eye} is a rotation by pi over two. ^So the powers go one, ^{i|eye}, ^negative one, ^negative {i|eye}, ^and back to one. They repeat every four.",
                  [P.hinh, v], FadeIn(nh[0]), [quay, FadeIn(nh[1])], [quay, FadeIn(nh[2])], [quay, FadeIn(nh[3])], quay,
                  td="Powers of i")
        self.canh("^{2027|Two thousand twenty seven} divided by four leaves remainder three. ^So this power is {i³|eye cubed}, which is negative {i|eye}.",
                  r"2027 = 4\cdot 506 + 3", [(r"i^{2027} = i^3 = -i", XANH), Rotate(v, 3 * PI / 2, about_point=P.p(0, 0))])
        self.canh("^Multiply out the numerator: {2 − i|two minus eye}, times negative {i|eye}, is {−1 − 2i|negative one minus two eye}.",
                  r"(2-i)(-i) = -2i + i^2 = -1-2i", td="Way 1: simplify")
        self.canh("^Now multiply the numerator and the denominator by the conjugate of the denominator, {1 − 3i|one minus three eye}. ^The denominator becomes ten.",
                  r"z = \frac{-1-2i}{1+3i}\cdot\frac{1-3i}{1-3i}", r"z = \frac{-1+3i-2i+6i^2}{1+9} = \frac{-7+i}{10}")
        z = VGroup(P.vec(-0.7, 0.1, DO, "z", (0, 1, 0)))
        zb = P.vec(-0.7, -0.1, CAM, r"\bar z", (0, -1, 0))
        self.canh("^So the real part is {−7/10|negative seven tenths}, and the imaginary part is {1/10|one tenth}. ^The conjugate just changes the sign of the imaginary part.",
                  [r"~z = -\tfrac{7}{10} + \tfrac{1}{10}i", (r"\mathrm{Re}\,z = -\tfrac{7}{10},\quad \mathrm{Im}\,z = \tfrac{1}{10}", DO), FadeOut(v), FadeOut(VGroup(*nh)), z],
                  [(r"\bar z = -\tfrac{7}{10} - \tfrac{1}{10}i", CAM), zb])
        self.canh("^The modulus is the distance to zero: the square root of {49 plus 1|forty nine plus one}, over ten. ^That is one over root two.",
                  r"~|z| = \sqrt{\tfrac{49}{100}+\tfrac{1}{100}} = \tfrac{\sqrt{50}}{10}", (r"|z| = \tfrac{1}{\sqrt 2}", LUC))
        self.canh("If you only need the modulus, skip all of that. ^The modulus of a product or quotient splits up. ^And any power of {i|eye} has modulus one.",
                  r"~|z| = \frac{|2-i|\cdot|i|^{2027}}{|1+3i|}", (r"|i|^{2027} = 1", XANH), td="Way 2: modulus only")
        self.canh("^Root five over root ten. ^One over root two, in one line.",
                  r"|z| = \frac{\sqrt5\cdot 1}{\sqrt{10}}", (r"|z| = \tfrac{1}{\sqrt 2}", LUC), nghi=1)
        self.nho([r"i^n \text{ depends only on } n \bmod 4", r"\text{Divide: multiply by the conjugate of the denominator}", r"|zw| = |z|\,|w|,\quad \left|\tfrac zw\right| = \tfrac{|z|}{|w|}"],
                 "To recap. ^Powers of {i|eye} repeat every four. ^To divide, multiply by the conjugate of the denominator. ^And the modulus splits over products and quotients.")
        self.luyen([r"w = \frac{(3+i)\,i^{2030}}{1-2i}"], "Find the modulus of w.", "Your turn. Find the modulus of w. One line is enough.", 84)
