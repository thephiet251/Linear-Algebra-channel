import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.2", ten="When is a complex number real or purely imaginary?",
    bia=("Real or", "imaginary?", "find the parameter", r"z = (3+4i)(a+i)^2"),
    mo_ta="Find every real a that makes z = (3 + 4i)(a + i)² real, and every a that makes it purely imaginary. First by expanding, then with a perfect-square shortcut.",
    luyen="Find a so that z = (1 + 3i)(a + i) is real.", dap_an="z = (a − 3) + (3a + 1)i, so z is real when a = −1/3.",
    the="complex numbers, real part, imaginary part, parameter")


class Bai1_2(Bai):
    def construct(self):
        self.mo("Find the real number a", [r"z = (3+4i)(a+i)^2", r"#(a)  z is real        (b)  z is purely imaginary"],
                "Here is z, with a real parameter a inside. When is z a real number? And when is it purely imaginary?", 84)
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
        self.nho([r"z \text{ real} \iff \mathrm{Im}\,z = 0", r"z \text{ purely imaginary} \iff \mathrm{Re}\,z = 0", r"\text{Before expanding, look for a perfect square}"],
                 "To recap. ^Real: the imaginary part is zero. ^Purely imaginary: the real part is zero. ^And before you expand, look for a perfect square.")
        self.luyen([r"z = (1+3i)(a+i)"], "For which real a is z a real number?", "Your turn. For which real a is z a real number?", 84)
