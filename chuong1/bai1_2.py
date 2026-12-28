import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.2", ten="When is a complex number real or purely imaginary?",
    bia=("Real or", "imaginary?", "find the parameter", r"z = (3+4i)(a+i)^2"),
    mo_ta="When is a complex number real, and when is it purely imaginary? Three examples: expand and use the real and imaginary parts, compare the two arrows of a quotient, and solve with arguments when they are simple. We also find the sign and the principal argument of each answer.",
    luyen="For which real a is w = (a + 3i) / (1 + i) real? For which a is it purely imaginary?", dap_an="Real when a = 3, and then w = 3. Purely imaginary when a = −3, and then w = 3i.",
    the="complex numbers, real part, imaginary part, purely imaginary, argument, principal argument, quotient, parameter")


class Bai1_2(Bai):
    def construct(self):
        self.mo("Find the real number a", [r"z = (3+4i)(a+i)^2,\qquad w = \frac{a+i}{2+i}", r"#(a)  real        (b)  purely imaginary"],
                "Here are two numbers, z and w, with a real parameter a inside. When is each one real? And when is it purely imaginary? Let's start with z.", 84)
        P = Phang(goc=(3.6, -0.3), u=0.105, x=(-24, 24), y=(-24, 24), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        f = lambda a: (3 * a * a - 8 * a - 3, 4 * a * a + 6 * a - 4)
        a = ValueTracker(-2.6)
        d = always_redraw(lambda: Dot(P.p(*f(a.get_value())), radius=0.12, color=DO).set_z_index(5))
        so = always_redraw(lambda: MathTex(f"a = {a.get_value():.1f}", font_size=38, color=DO).move_to([5.6, 2.6, 0]))
        duong = ParametricFunction(lambda t: P.p(*f(t)), t_range=[-1.55, 2.2, 0.02], color=KE, stroke_width=5)
        cong = ParametricFunction(lambda t: P.p(*f(t)), t_range=[-2.02, 2.05, 0.02], color=NHAT, stroke_width=3)
        a.set_value(-2.02)
        self.canh("^As a changes, z moves along a curve. ^z is real when it crosses the horizontal axis, and purely imaginary when it crosses the vertical one.",
                  [P.hinh, FadeIn(cong), FadeIn(d), FadeIn(so)], a.animate(rate_func=linear).set_value(2.05), td="The picture", lau=5)
        self.canh("^Expand the square first. ^Then multiply by {3 + 4i|three plus four eye}, and collect the two parts.",
                  r"(a+i)^2 = a^2 - 1 + 2ai", [(r"\mathrm{Re}\,z = 3a^2 - 8a - 3", XANH), (r"\mathrm{Im}\,z = 4a^2 + 6a - 4", DO)], td="Expand z")
        self.canh("^Real means the imaginary part is zero. ^That factors, and gives a equals one half, or negative two.",
                  r"\text{(a)}\;\; 2a^2 + 3a - 2 = 0", [(r"a = \tfrac12 \;\text{ or }\; a = -2", LUC), a.animate.set_value(0.5)])
        self.canh("^Purely imaginary means the real part is zero, ^so a equals three, or negative one third.",
                  r"\text{(b)}\;\; 3a^2 - 8a - 3 = 0", [(r"a = 3 \;\text{ or }\; a = -\tfrac13", LUC), a.animate.set_value(-1 / 3)])
        self.het_hinh()
        K = Phang(goc=(3.4, -2.3), u=0.1, x=(-13, 29), y=(-9, 55), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        b = ValueTracker(-2)
        cong2 = ParametricFunction(lambda t: K.p(*f(t)), t_range=[-2.08, 3.05, 0.02], color=NHAT, stroke_width=3)
        d2 = always_redraw(lambda: Dot(K.p(*f(b.get_value())), radius=0.12, color=DO).set_z_index(5))
        nhan = lambda x, y, t, h: VGroup(Dot(K.p(x, y), radius=0.09, color=LUC), MathTex(t, font_size=32, color=LUC).move_to(K.p(x, y) + np.array(h)))
        self.canh("^So we know when z is real. But is it positive or negative? Put a back into the real part. ^When a is negative two, the real part is twenty five. z is positive, so its argument is zero. ^When a is one half, the real part is negative twenty five over four. z is negative, so its argument is pi.",
                  [r"~\mathrm{Re}\,z = 3a^2 - 8a - 3", K.hinh, cong2, d2], [r"a = -2:\;\; z = 12+16-3 = 25", (r"\mathrm{Arg}\,z = 0", LUC), nhan(25, 0, "25", (0, 0.35, 0))],
                  [b.animate.set_value(0.5), r"a = \tfrac12:\;\; z = \tfrac34 - 4 - 3 = -\tfrac{25}4", (r"\mathrm{Arg}\,z = \pi", LUC), nhan(-6.25, 0, r"-\tfrac{25}4", (-0.55, -0.42, 0))], td="Real: which sign?", nghi=0.8, lau=1.8)
        self.canh("^When z is purely imaginary, put a into the imaginary part. ^When a is three, it is fifty. The arrow points straight up, so the argument is pi over two. ^When a is negative one third, it is negative fifty over nine. The arrow points straight down, so the argument is negative pi over two.",
                  r"~\mathrm{Im}\,z = 4a^2 + 6a - 4", lambda: [b.animate.set_value(3), r"a = 3:\;\; z = (36 + 18 - 4)i = 50i", (r"\mathrm{Arg}\,z = \tfrac\pi2", LUC), nhan(0, 50, "50i", (0.45, 0, 0))],
                  lambda: [b.animate.set_value(-1 / 3), r"a = -\tfrac13:\;\; z = \left(\tfrac49 - 2 - 4\right)i = -\tfrac{50}9 i", (r"\mathrm{Arg}\,z = -\tfrac\pi2", LUC), nhan(0, -50 / 9, r"-\tfrac{50}9 i", (-0.7, -0.4, 0))], td="Purely imaginary: up or down?", nghi=0.8, lau=1.8)

        self.het_hinh()
        self.canh("Now the quotient, w. ^By definition, we multiply by the conjugate, and collect the two parts. ^w is real when the imaginary part is zero: a equals two. ^And purely imaginary when the real part is zero: a equals negative one half.",
                  [r"~w = \frac{a+i}{2+i}\cdot\frac{2-i}{2-i}", r"w = \frac{(2a+1) + (2-a)i}{5}"], (r"\text{(a)}\;\; 2 - a = 0 \;\Rightarrow\; a = 2", LUC), (r"\text{(b)}\;\; 2a + 1 = 0 \;\Rightarrow\; a = -\tfrac12", LUC), td="A quotient, way 1: conjugate", nghi=0.7)
        V = Phang(goc=(3.0, -1.2), u=1.35, x=(-1.5, 2.45), y=(-0.6, 2.2), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        c = ValueTracker(1)
        va = always_redraw(lambda: V.vec(c.get_value(), 1, DO, "a+i", (0, 1.1, 0)))
        self.canh("The faster way is to look at the arguments. ^The argument of w is the difference of these two arguments. ^As a changes, the tip of a plus {i|eye} slides along a horizontal line.",
                  [r"~\arg w = \arg(a+i) - \arg(2+i)", V.hinh, V.vec(2, 1, XANH, "2+i", (0.4, -1.2, 0)), FadeIn(va)],
                  [Create(DashedLine(V.p(-1.5, 1), V.p(2.45, 1), color=NHAT, stroke_width=3)), c.animate.set_value(-1.2)], td="Way 2: compare the arrows", nghi=0.4, lau=2.4)
        goc_v = VGroup(*[Line(V.p(*x), V.p(*y), color=CAM, stroke_width=4) for x, y in (((0.179, 0.089), (0.09, 0.268)), ((0.09, 0.268), (-0.089, 0.179)))])
        self.canh("^w is real when the two arrows lie on the same line. So a equals two. ^It is purely imaginary when the two arrows are perpendicular. ^Their dot product is zero: two a plus one is zero, so a is negative one half. No conjugate needed.",
                  lambda: [c.animate.set_value(2), (r"\text{(a) same line: } a = 2", LUC)], lambda: [c.animate.set_value(-0.5), r"\text{(b) perpendicular:}"], [FadeIn(goc_v), (r"2\cdot a + 1\cdot 1 = 0 \;\Rightarrow\; a = -\tfrac12", LUC)], nghi=1.0, lau=1.8)
        self.het_hinh()
        self.canh("One more example, with simple arguments. ^Here the unknown is an integer, n. ^Don't expand anything. Root three plus {i|eye} has argument pi over six, so its nth power has argument n times pi over six. ^The denominator has argument pi over three. Subtract it, and we get n minus two, times pi over six.",
                  r"p = \frac{(\sqrt3+i)^n}{1+i\sqrt3}", (r"\arg(\sqrt3+i)^n = n\cdot\tfrac\pi6", XANH), [r"\arg p = n\cdot\tfrac\pi6 - \tfrac\pi3", (r"\arg p = (n-2)\,\tfrac\pi6", CAM)], td="Simple arguments", nghi=0.6)
        O = Phang(goc=(3.4, -0.4), u=1.9, x=(-1.35, 1.35), y=(-1.35, 1.35), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        n = ValueTracker(0)
        g = lambda: (n.get_value() - 2) * PI / 6
        tia = VGroup(*[Line(O.p(0.94 * np.cos(k * PI / 6), 0.94 * np.sin(k * PI / 6)), O.p(np.cos(k * PI / 6), np.sin(k * PI / 6)), color=NHAT, stroke_width=3) for k in range(12)])
        kim = always_redraw(lambda: O.vec(np.cos(g()), np.sin(g()), DO))
        so_n = always_redraw(lambda: MathTex(f"n = {int(n.get_value() + 0.5)}", font_size=42, color=DO).move_to([5.8, 2.5, 0]))
        self.canh("^When n grows by one, the direction of p turns by pi over six. ^p is real when its argument is a multiple of pi. So n minus two is a multiple of six. ^It is purely imaginary when its argument is pi over two, plus a multiple of pi. So n minus two is three, plus a multiple of six.",
                  [r"~\arg p = (n-2)\,\tfrac\pi6", O.hinh, Circle(1.9, color=NHAT, stroke_width=3).move_to(O.p(0, 0)), tia, FadeIn(kim), FadeIn(so_n)],
                  lambda: [n.animate.set_value(2), r"\text{(a)}\;\; (n-2)\,\tfrac\pi6 = k\pi", (r"n = 2 + 6k", LUC)], lambda: [n.animate.set_value(5), r"\text{(b)}\;\; (n-2)\,\tfrac\pi6 = \tfrac\pi2 + k\pi", (r"n = 5 + 6k", LUC)], nghi=0.8, lau=1.8)
        self.canh("Check with the modulus: two to the n, over two. ^When n is two, p is two. ^When n is five, p is sixteen {i|eye}.",
                  (r"~n = 2:\;\; p = \tfrac{2^2}{2} = 2", LUC), (r"n = 5:\;\; p = \tfrac{2^5}{2}\,i = 16i", LUC), nghi=0.8)
        self.nho([r"\text{Real: } \mathrm{Im} = 0, \qquad \arg = k\pi", r"\text{Purely imaginary: } \mathrm{Re} = 0, \qquad \arg = \tfrac\pi2 + k\pi", r"\text{Quotient: same line} \to \text{real, perpendicular} \to \text{imaginary}", r"\text{Simple arguments: add and subtract, then solve}"],
                 "To recap. ^Real: the imaginary part is zero, so the argument is a multiple of pi. ^Purely imaginary: the real part is zero, so the argument is pi over two, plus a multiple of pi. ^For a quotient, compare the two arrows. ^And when the arguments are simple, don't expand. Add and subtract them, then solve.")
        self.luyen([r"w = \frac{a+3i}{1+i}"], "(a) real        (b) purely imaginary", "Your turn. For which real a is w a real number? And for which a is it purely imaginary?", 84)
