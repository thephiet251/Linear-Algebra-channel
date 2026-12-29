import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.1", ten="Complex numbers: find Re, Im, modulus and argument",
    bia=("Complex", "numbers", "Re, Im, modulus, Arg", r"z = \frac{(2+i)\,i^{2027}}{1+3i}"),
    mo_ta="Find the four usual quantities of a complex number: real part, imaginary part, modulus and principal argument. First from the definitions, with a check of the quadrant. Then quick notes, so you can see each answer faster.",
    luyen="Find Re w, Im w, |w| and Arg w for w = ((3 − i) / (1 − 2i))³ · i²⁰²⁹.", dap_an="(3 − i)/(1 − 2i) = 1 + i, (1 + i)³ = −2 + 2i, and i²⁰²⁹ = i. So w = −2 − 2i: Re w = −2, Im w = −2, |w| = 2√2, Arg w = −3π/4 (third quadrant).",
    the="complex numbers, real part, imaginary part, modulus, argument, principal argument, quadrant, exponential form, conjugate, powers of i")


class Bai1_1(Bai):
    def construct(self):
        self.mo("Find four quantities", [r"z = \frac{(2+i)\,i^{2027}}{1+3i}", r"\mathrm{Re}\,z,\quad \mathrm{Im}\,z,\quad |z|,\quad \mathrm{Arg}\,z"],
                "For a complex number, we usually need four quantities: the real part, the imaginary part, the modulus, and the principal argument. First we find them from the definitions. Then we look for quick ways to see them.", co=84)
        P = Phang(goc=(3.6, -0.3), u=2.05, x=(-1.35, 1.35), y=(-1.3, 1.3), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        v = P.vec(1, 0, XANH)
        nh = [MathTex(t, font_size=40, color=XANH).move_to(P.p(*q)) for t, q in
              (("1", (1.12, 0.17)), ("i", (0.17, 1.1)), ("-1", (-1.14, 0.17)), ("-i", (0.2, -1.1)))]
        quay = lambda: Rotate(v, PI / 2, about_point=P.p(0, 0))
        self.canh("Start with the power. ^Multiplying by {i|eye} is a rotation by pi over two. ^So the powers go one, ^{i|eye}, ^negative one, ^negative {i|eye}, ^and back to one. They repeat every four.",
                  [P.hinh, v], FadeIn(nh[0]), [quay, FadeIn(nh[1])], [quay, FadeIn(nh[2])], [quay, FadeIn(nh[3])], quay,
                  td="Powers of i")
        self.canh("^Divide the exponent by four. The remainder is three. ^So this power is {i³|eye cubed}, which is negative {i|eye}.",
                  r"2027 = 4\cdot 506 + 3", [(r"i^{2027} = i^3 = -i", XANH), Rotate(v, 3 * PI / 2, about_point=P.p(0, 0))])

        R = Phang(goc=(3.6, -0.3), u=3.3, x=(-0.83, 0.83), y=(-0.82, 0.8), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        z = R.vec(-0.5, -0.5, DO, "z", (-0.6, -0.9, 0))
        self.canh("For the real and imaginary parts, we need the algebraic form. ^First, multiply out the numerator. It is one minus two {i|eye}. ^Then multiply the numerator and the denominator by the conjugate of the denominator.",
                  [r"~(2+i)(-i) = -2i - i^2 = 1 - 2i", FadeOut(v), FadeOut(VGroup(*nh)), FadeOut(P.hinh)], r"z = \frac{1-2i}{1+3i}\cdot\frac{1-3i}{1-3i}", td="Real and imaginary parts")
        self.canh("^The denominator is one squared plus three squared: ten. ^So z is negative one half, minus one half {i|eye}. ^The real part is negative one half, and the imaginary part is negative one half.",
                  r"z = \frac{1 - 3i - 2i + 6i^2}{1^2 + 3^2} = \frac{-5-5i}{10}", [r"~z = -\tfrac12 - \tfrac12 i", R.hinh, z], (r"\mathrm{Re}\,z = -\tfrac12,\qquad \mathrm{Im}\,z = -\tfrac12", LUC), nghi=0.8)
        self.canh("^By definition, the modulus is the square root of the real part squared, plus the imaginary part squared. ^That is one over root two.",
                  r"|z| = \sqrt{(-\tfrac12)^2 + (-\tfrac12)^2}", (r"|z| = \tfrac1{\sqrt2}", LUC), td="Modulus", nghi=0.7)
        g1, g2 = R.cung(0, 5 * PI / 4, 0.7, CAM, r"\tfrac{5\pi}4"), R.cung(0, -3 * PI / 4, 1.25, LUC, r"-\tfrac{3\pi}4")
        self.canh("^For the argument, divide each part by the modulus. Cosine and sine are both negative one over root two. ^Both are negative, so z is in the third quadrant. ^That gives five pi over four. ^It is greater than pi, so subtract two pi. The principal argument is negative three pi over four.",
                  [r"~\cos\theta = \frac{\mathrm{Re}\,z}{|z|} = -\tfrac1{\sqrt2}", r"\sin\theta = \frac{\mathrm{Im}\,z}{|z|} = -\tfrac1{\sqrt2}"], r"\Rightarrow\; \text{third quadrant}", [(r"\theta = \tfrac{5\pi}4", CAM), g1],
                  [(r"\mathrm{Arg}\,z = \tfrac{5\pi}4 - 2\pi = -\tfrac{3\pi}4", LUC), g2], td="Argument", nghi=0.8, lau=1.4)
        self.canh("^So we have all four quantities.", [(r"~\mathrm{Re}\,z = -\tfrac12,\quad \mathrm{Im}\,z = -\tfrac12", LUC), (r"|z| = \tfrac1{\sqrt2},\quad \mathrm{Arg}\,z = -\tfrac{3\pi}4", LUC)], td="All four", nghi=2.2)

        self.het_hinh()
        self.canh("Now, how can we see these faster? Note one: the power. ^One hundred is a multiple of four, so the last two digits are enough. ^Twenty seven leaves remainder three.",
                  r"100 = 4\cdot25 \;\Rightarrow\; i^{2027} = i^{27}", (r"27 = 4\cdot6 + 3 \;\Rightarrow\; i^{27} = -i", XANH), td="Quick note 1: powers of i", nghi=0.6)
        self.canh("Note two: the modulus. You don't need to simplify at all. ^Take the modulus of each factor. A power of {i|eye} always has modulus one. ^So it is root five over root ten: one over root two.",
                  r"~|z| = \frac{|2+i|\cdot|i|^{2027}}{|1+3i|}", (r"|z| = \frac{\sqrt5\cdot1}{\sqrt{10}} = \frac1{\sqrt2}", LUC), td="Quick note 2: modulus", nghi=0.7)
        t = R.vec(0.5, -0.5, XANH, "t", (0.8, -0.6, 0))
        self.canh("Note three: the argument. ^Simplify the fraction first, without the power. It is one half, minus one half {i|eye}. ^The two parts have the same size, so you see the argument at once: negative pi over four.",
                  [r"~t = \frac{2+i}{1+3i} = \frac{5-5i}{10} = \tfrac12 - \tfrac12 i", R.hinh, t], [(r"\mathrm{Arg}\,t = -\tfrac\pi4", XANH), R.cung(0, -PI / 4, 0.9, XANH, r"-\tfrac\pi4")], td="Quick note 3: argument", nghi=0.7)
        z2 = R.vec(-0.5, -0.5, DO, "z", (-0.6, -0.9, 0))
        self.canh("^Multiplying by negative {i|eye} is a rotation by negative pi over two. ^So add the arguments: negative three pi over four.",
                  [(r"-i = e^{-i\pi/2}", CAM), TransformFromCopy(t[0], z2[0], path_arc=-PI / 2), FadeIn(z2[1]), R.cung(-PI / 4, -3 * PI / 4, 1.5, CAM), MathTex(r"-\tfrac\pi2", font_size=36, color=CAM).move_to(R.p(0.13, -0.56))],
                  (r"\mathrm{Arg}\,z = -\tfrac\pi4 - \tfrac\pi2 = -\tfrac{3\pi}4", LUC), nghi=0.8, lau=1.6)
        self.canh("Note four: the real and imaginary parts. ^Multiplying by negative {i|eye} swaps the two parts, and changes the sign of the new imaginary part. ^So from one half and negative one half, we read negative one half, and negative one half.",
                  r"~-i\,(a + bi) = b - ai", [r"t = \tfrac12 - \tfrac12 i", (r"z = -i\,t = -\tfrac12 - \tfrac12 i", LUC)], td="Quick note 4: Re and Im", nghi=0.8)
        self.het_hinh()
        self.canh("Note five. ^Here is a new number, q. Now every factor has a simple argument. So don't simplify the fraction at all. ^Root three plus {i|eye} has modulus two, and argument pi over six. ^One plus {i√3|eye root three} has modulus two, and argument pi over three. ^And the power is negative {i|eye}: modulus one, argument negative pi over two.",
                  r"q = \frac{(\sqrt3+i)\,i^{2027}}{1+i\sqrt3}", (r"\sqrt3 + i = 2\,e^{i\pi/6}", XANH), (r"1 + i\sqrt3 = 2\,e^{i\pi/3}", DO), (r"i^{2027} = -i = e^{-i\pi/2}", CAM), td="Quick note 5: simple arguments", nghi=0.6)
        tron = Circle(2.05, color=NHAT, stroke_width=3).move_to(P.p(0, 0))
        goc = lambda x, m, ten="", nhan=(0, 0, 0): P.vec(np.cos(x), np.sin(x), m, ten, nhan) if ten else P.vec(np.cos(x), np.sin(x), m)
        q1, q2, q3 = goc(PI / 6, XANH), goc(-PI / 6, DO), goc(-2 * PI / 3, LUC, "q", (-0.6, -0.9, 0))
        self.canh("^The modulus is two times one, over two: one. ^For the argument, start at pi over six. ^Divide: subtract pi over three. ^Multiply by the power: subtract pi over two. ^The principal argument is negative two pi over three.",
                  [r"~|q| = \frac{2\cdot1}{2} = 1", P.hinh, tron], [r"\mathrm{Arg}\,q = \tfrac\pi6 - \tfrac\pi3 - \tfrac\pi2", q1], [TransformFromCopy(q1[0], q2[0], path_arc=-PI / 3), P.cung(PI / 6, -PI / 6, 0.8, DO)],
                  [TransformFromCopy(q2[0], q3[0], path_arc=-PI / 2), FadeIn(q3[1]), P.cung(-PI / 6, -2 * PI / 3, 1.2, CAM)], (r"\mathrm{Arg}\,q = -\tfrac{2\pi}3", LUC), nghi=0.6, lau=1.4)
        self.canh("^Now cosine and sine give the two parts: negative one half, and negative root three over two. ^All four quantities, and we never needed the conjugate.",
                  [(r"\mathrm{Re}\,q = \cos\left(-\tfrac{2\pi}3\right) = -\tfrac12", LUC), (r"\mathrm{Im}\,q = \sin\left(-\tfrac{2\pi}3\right) = -\tfrac{\sqrt3}2", LUC)], None, nghi=1.0)
        self.nho([r"\mathrm{Re}, \mathrm{Im}: \text{ write } z = a + bi", r"|z|: \text{ modulus of each factor}", r"\mathrm{Arg}, \text{ simple factors: add and subtract arguments}", r"\mathrm{Arg}, \text{ other factors: simplify the fraction first}"],
                 "To recap. ^For the real and imaginary parts, write z in algebraic form. ^For the modulus, take the modulus of each factor. ^For the argument, if every factor has a simple argument, just add and subtract. ^If not, simplify the fraction first. And always check the quadrant.")
        self.luyen([r"w = \left(\frac{3-i}{1-2i}\right)^3 i^{2029}", r"\mathrm{Re}\,w,\quad \mathrm{Im}\,w,\quad |w|,\quad \mathrm{Arg}\,w"], "Watch the quadrant.", "Your turn, with one more power. Find all four quantities for w, and watch the quadrant.", 84)
