import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.8", ten="Linear systems 6: currents in a two-loop circuit",
    bia=("Circuit", "currents", "three equations", r"I_1 = I_2 + I_3"),
    mo_ta="Use Kirchhoff's laws to turn a two-loop circuit into a linear system, solve it by elimination, and check the answer with equivalent resistance.",
    luyen="Same circuit, but with a 20 V battery. What are the currents?", dap_an="Everything doubles: I₁ = 6, I₂ = 4, I₃ = 2 amps.",
    the="kirchhoff laws, electric circuit, system of linear equations, application")


class Bai2_8(Bai):
    def construct(self):
        x0, x1, x2, y0, y1 = 0.9, 3.6, 6.1, -1.9, 1.6
        L = lambda a, b: Line([*a, 0], [*b, 0], color=MUC, stroke_width=5)
        day = VGroup(L((x0, y0), (x2, y0)), L((x0, y1), (x2, y1)), L((x0, y0), (x0, y1)), L((x1, y0), (x1, y1)), L((x2, y0), (x2, y1)))

        def dt(x, y, t, ngang=True, m=MUC):
            r = Rectangle(width=1.0 if ngang else 0.42, height=0.42 if ngang else 1.0, color=m, stroke_width=4, fill_color=GIAY, fill_opacity=1).move_to([x, y, 0])
            n = MathTex(t, font_size=34, color=m)
            return VGroup(r, n.next_to(r, UP if ngang else RIGHT, 0.14))
        pin = VGroup(Rectangle(width=0.7, height=0.26, stroke_width=0, fill_color=GIAY, fill_opacity=1).move_to([x0, -0.15, 0]), L((x0 - 0.42, -0.02), (x0 + 0.42, -0.02)), L((x0 - 0.22, -0.28), (x0 + 0.22, -0.28)),
                     MathTex(r"10\text{ V}", font_size=34).move_to([x0 + 0.72, 0.28, 0]))
        mach = VGroup(day, pin, dt(2.2, y1, r"2\,\Omega", m=XANH), dt(x2, -0.15, r"2\,\Omega", False, DO), dt(x1, -0.15, r"4\,\Omega", False, CAM))
        self.play(FadeIn(mach.copy().shift(LEFT * 3.5 + DOWN * 0.3), run_time=0.01))
        giua = self.mobjects[-1]
        self.moc.append((0, "The problem"))
        self.canh("One battery, three resistors. What is the current through each resistor? Kirchhoff's laws turn the picture into a linear system.", td="Find the three currents")
        mui = lambda a, b, t, m, h: VGroup(Arrow([*a, 0], [*b, 0], buff=0, color=m, stroke_width=7, tip_length=0.2), MathTex(t, font_size=36, color=m).move_to([*h, 0]))
        i1, i2, i3 = mui((2.85, y1), (3.4, y1), "I_1", XANH, (3.15, y1 + 0.38)), mui((4.5, y1), (5.05, y1), "I_2", DO, (4.8, y1 + 0.38)), mui((x1, 1.35), (x1, 0.8), "I_3", CAM, (x1 - 0.42, 1.05))
        self.canh("^Name the currents and choose a direction for each. If a guess is wrong, the answer simply comes out negative.", [FadeOut(giua), mach, i1, i2, i3], td="Name the currents")
        self.canh("^First law: at a node, what flows in must flow out. ^So {I₁|I one} equals {I₂|I two} plus {I₃|I three}.",
                  FadeIn(Dot([x1, y1, 0], radius=0.13, color=LUC)), r"I_1 = I_2 + I_3", td="Kirchhoff's two laws")
        v1 = Arc(0.55, PI * 0.9, -1.6 * PI, arc_center=[2.35, -0.7, 0], color=XANH, stroke_width=5).add_tip(tip_length=0.2, tip_width=0.2)
        v2 = Arc(0.4, PI * 0.9, -1.6 * PI, arc_center=[4.95, -1.0, 0], color=DO, stroke_width=5).add_tip(tip_length=0.2, tip_width=0.2)
        self.canh("Second law: around a loop, the voltages balance. ^Left loop: {2I₁|two I one} plus {4I₃|four I three} equals ten. ^Right loop: {2I₂|two I two} minus {4I₃|four I three} is zero, because we go through the middle resistor backwards.",
                  [Create(v1), (r"2I_1 + 4I_3 = 10", XANH)], [Create(v2), (r"2I_2 - 4I_3 = 0", DO)])
        self.canh("Move every current to the left side. ^Then divide the loop equations by two, to get small numbers. ^{I₁|I one} plus two {I₃|I three} is five. ^{I₂|I two} minus two {I₃|I three} is zero.",
                  r"~I_1 - I_2 - I_3 = 0", (r"I_1 + 2I_3 = 5", XANH), (r"I_2 - 2I_3 = 0", DO), td="Unknowns on the left")
        M = MaTran([r.split() for r in "1 -1 -1 0;1 0 2 5;0 1 -2 0".split(";")], [-4.1, 0.95, 0], cot=1.0, hang=0.95, co=50)
        dau = [MathTex(f"I_{k + 1}", font_size=36, color=NHAT).move_to([M.cho(0, k)[0], 2.65, 0]) for k in range(3)]
        self.canh("^Now the matrix. ^Row two minus row one. ^Row three minus row two.",
                  lambda: [*self.xoa(), M, *dau], self.khu(M, 1, "R_2-R_1", "0 1 3 5"), self.khu(M, 2, "R_3-R_2", "0 0 -5 -5"), td="Eliminate", nghi=0.8)
        self.bang(-6.3, 6.3, -1.0, 46, 0.26)
        self.canh("^Every column has a pivot, so there is exactly one solution. Read from the bottom. {I₃|I three} is one. ^{I₂|I two} plus three is five, so {I₂|I two} is two. ^{I₁|I one}, minus two, minus one, is zero, so {I₁|I one} is three amps.",
                  lambda: [FadeOut(M.nhan), *[FadeIn(M.tru(k, k)) for k in range(3)], (r"-5I_3 = -5 \;\Rightarrow\; I_3 = 1", CAM)], (r"I_2 + 3 = 5 \;\Rightarrow\; I_2 = 2", DO), (r"I_1 - 2 - 1 = 0 \;\Rightarrow\; I_1 = 3", XANH), nghi=0.9)
        self.canh("With a single battery you can check it fast. ^Two and four ohms in parallel make four thirds. ^Add two in series: ten thirds. ^Ten volts over ten thirds is three amps. It matches.",
                  lambda: [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m.get_center()[0] < 0 and m not in self.dong], *self.xoa(), self.bang(), r"\frac{2\cdot4}{2+4} = \tfrac43\ \Omega"], r"2 + \tfrac43 = \tfrac{10}{3}\ \Omega", (r"I_1 = 10 : \tfrac{10}{3} = 3 \text{ A}\ \checkmark", LUC), td="Check: equivalent resistance", nghi=0.8)
        self.nho([r"\text{Node: current in} = \text{current out}", r"\text{Loop: sum of } RI = \text{battery voltage}", r"\text{Against your direction: minus sign}"],
                 "To recap. ^At a node, current in equals current out. ^Around a loop, the voltage drops add up to the battery. ^And going against a current gives a minus sign.")
        self.luyen([r"10 \text{ V} \;\longrightarrow\; 20 \text{ V}"], "What are the three currents now?", "Your turn. Change the battery to twenty volts. What are the currents now? You can answer without solving again.", 90)
