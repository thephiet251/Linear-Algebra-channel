import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.2", ten="When is a complex number real or purely imaginary?",
    bia=("Real or", "imaginary?", "find the parameter", r"z = (3+4i)(a+i)^2"),
    mo_ta="Find every real a that makes z = (3 + 4i)(a + i)² real, and every a that makes it purely imaginary. First by expanding, then with a perfect-square shortcut. Find the sign and the principal argument of each answer. Then do the same for a quotient, w = (a + i) / (2 + i), without the conjugate.",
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
                  r"(a+i)^2 = a^2 - 1 + 2ai", [(r"\mathrm{Re}\,z = 3a^2 - 8a - 3", XANH), (r"\mathrm{Im}\,z = 4a^2 + 6a - 4", DO)], td="Way 1: expand")
        self.canh("^Real means the imaginary part is zero. ^That factors, and gives a equals one half, or negative two.",
                  r"\text{(a)}\;\; 2a^2 + 3a - 2 = 0", [(r"a = \tfrac12 \;\text{ or }\; a = -2", LUC), a.animate.set_value(0.5)])
        self.canh("^Purely imaginary means the real part is zero, ^so a equals three, or negative one third.",
                  r"\text{(b)}\;\; 3a^2 - 8a - 3 = 0", [(r"a = 3 \;\text{ or }\; a = -\tfrac13", LUC), a.animate.set_value(-1 / 3)])
        self.canh("Now the shortcut. ^Notice that {3 + 4i|three plus four eye} is itself a square: {2 + i|two plus eye}, squared. ^So z is the square of one simple number.",
                  r"~3 + 4i = (2+i)^2", [r"z = \big[(2+i)(a+i)\big]^2", (r"z = \big[(2a-1) + (a+2)i\big]^2", XANH)], td="Way 2: spot the square")
        self.canh("A square is real exactly when the inside is real, or purely imaginary. ^So one of the two parts is zero. ^No quadratic needed.",
                  r"\text{(a)}\;\; 2a - 1 = 0 \;\text{ or }\; a + 2 = 0", (r"a = \tfrac12,\; -2", LUC))
        self.canh("A square is purely imaginary when the two parts have the same size. ^Two linear equations, ^and the same answers.",
                  r"\text{(b)}\;\; 2a - 1 = \pm(a+2)", (r"a = 3,\; -\tfrac13", LUC), nghi=1)
        self.het_hinh()
        K = Phang(goc=(3.4, -2.3), u=0.1, x=(-13, 29), y=(-9, 55), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        b = ValueTracker(-2)
        cong2 = ParametricFunction(lambda t: K.p(*f(t)), t_range=[-2.08, 3.05, 0.02], color=NHAT, stroke_width=3)
        d2 = always_redraw(lambda: Dot(K.p(*f(b.get_value())), radius=0.12, color=DO).set_z_index(5))
        nhan = lambda x, y, t, h: VGroup(Dot(K.p(x, y), radius=0.09, color=LUC), MathTex(t, font_size=32, color=LUC).move_to(K.p(x, y) + np.array(h)))
        self.canh("^So we know when z is real. But is it positive or negative? The argument tells us. ^When a is negative two, the inside is negative five. Its square is twenty five, and the argument is zero. ^When a is one half, the inside is five halves {i|eye}. Its square is negative, and the argument is pi.",
                  [K.hinh, cong2, d2], [r"~a = -2:\;\; z = (-5)^2 = 25", (r"\mathrm{Arg}\,z = 0", LUC), nhan(25, 0, "25", (0, 0.35, 0))],
                  [b.animate.set_value(0.5), r"a = \tfrac12:\;\; z = \left(\tfrac52 i\right)^2 = -\tfrac{25}4", (r"\mathrm{Arg}\,z = \pi", LUC), nhan(-6.25, 0, r"-\tfrac{25}4", (-0.55, -0.42, 0))], td="Real: which sign?", nghi=0.8, lau=1.8)
        self.canh("The same question when z is purely imaginary. Squaring doubles the argument. ^When a is three, the inside is five plus five {i|eye}, with argument pi over four. So z has argument pi over two. ^When a is negative one third, the inside has argument three pi over four. Doubled, that is three pi over two, so the principal argument is negative pi over two.",
                  [b.animate.set_value(3), r"~a = 3:\;\; z = (5+5i)^2 = 50i", (r"\mathrm{Arg}\,z = 2\cdot\tfrac\pi4 = \tfrac\pi2", LUC), nhan(0, 50, "50i", (0.45, 0, 0))],
                  [b.animate.set_value(-1 / 3), r"a = -\tfrac13:\;\; z = \left(\tfrac{-5+5i}3\right)^2 = -\tfrac{50}9 i", (r"\mathrm{Arg}\,z = 2\cdot\tfrac{3\pi}4 - 2\pi = -\tfrac\pi2", LUC), nhan(0, -50 / 9, r"-\tfrac{50}9 i", (-0.7, -0.4, 0))], td="Purely imaginary: up or down?", nghi=0.8, lau=1.8)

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
                  [c.animate.set_value(2), (r"\text{(a) same line: } a = 2", LUC)], [c.animate.set_value(-0.5), r"\text{(b) perpendicular:}"], [FadeIn(goc_v), (r"2\cdot a + 1\cdot 1 = 0 \;\Rightarrow\; a = -\tfrac12", LUC)], nghi=1.0, lau=1.8)
        self.nho([r"\text{Real: } \mathrm{Im} = 0, \qquad \mathrm{Arg} = 0 \text{ or } \pi", r"\text{Purely imaginary: } \mathrm{Re} = 0, \qquad \mathrm{Arg} = \pm\tfrac\pi2", r"\text{Look for a perfect square: it doubles the argument}", r"\text{Quotient: same line} \to \text{real, perpendicular} \to \text{imaginary}"],
                 "To recap. ^Real: the imaginary part is zero, and the argument is zero or pi. ^Purely imaginary: the real part is zero, and the argument is plus or minus pi over two. ^Before you expand, look for a perfect square. Squaring doubles the argument. ^And for a quotient, compare the two arrows.")
        self.luyen([r"w = \frac{a+3i}{1+i}"], "(a) real        (b) purely imaginary", "Your turn. For which real a is w a real number? And for which a is it purely imaginary?", 84)
