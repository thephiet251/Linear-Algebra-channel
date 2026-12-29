import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.8", ten="Linear systems 6: currents in a two-loop circuit",
    bia=("Circuit", "currents", "three equations", r"I_1 = I_2 + I_3"),
    mo_ta="Use Kirchhoff's laws to turn a two-loop circuit into a linear system. Walk around each loop, stop at every element, and see whether the voltage rises or drops. Then solve it by elimination, and check the answer with equivalent resistance.",
    luyen="Same circuit, but the right branch also has a 10 V battery in series with the 2 Ω resistor, plus side on top. What are the currents?", dap_an="The node gives I₁ = I₂ + I₃. Left loop: 10 − 2I₁ − 4I₃ = 0. Right loop: −2I₂ − 10 + 4I₃ = 0. So I₁ = 1, I₂ = −1, I₃ = 2 amps. The minus sign means that I₂ really flows the other way.",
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
        nut = Dot([x1, y1, 0], radius=0.13, color=LUC)
        vong = Circle(0.42, color=VANG, stroke_width=8).move_to(nut)
        c = np.array([-4.6, 1.2, 0])
        to = VGroup(Dot(c, radius=0.16, color=LUC), *[VGroup(Arrow(c + np.array([*a, 0]), c + np.array([*b, 0]), buff=0, color=m, stroke_width=9, tip_length=0.28), MathTex(t, font_size=48, color=m).move_to(c + np.array([*h, 0])))
                      for a, b, t, m, h in (((-1.5, 0), (-0.25, 0), "I_1", XANH, (-0.95, 0.4)), ((0.25, 0), (1.5, 0), "I_2", DO, (0.95, 0.4)), ((0, -0.25), (0, -1.15), "I_3", CAM, (0.45, -0.75)))])
        khung = RoundedRectangle(corner_radius=0.2, width=6.5, height=3.0, color=VANG, stroke_width=5, fill_color=GIAY, fill_opacity=1).move_to([-3.35, 1.1, 0]).set_z_index(-1)
        chu_nut = VGroup(chu("in", 32, LUC, dam=True), MathTex("I_1", font_size=48, color=XANH), chu("out", 32, DO, dam=True), MathTex("I_2 + I_3", font_size=48, color=DO)).arrange(DOWN, buff=0.18).move_to([-1.5, 1.1, 0])
        dong = lambda k: -0.95 - 0.75 * k  # độ cao ba phương trình dưới khung phóng to
        pt = lambda tex, k, m: MathTex(*tex, font_size=39, color=m).move_to([-6.45, dong(k), 0], aligned_edge=LEFT)
        e1 = pt(["I_1 = I_2 + I_3"], 0, LUC)
        self.canh("^First law: at a node, what flows in must flow out. ^Zoom in on this node. {I₁|I one} comes in. {I₂|I two} and {I₃|I three} go out. ^So {I₁|I one} equals {I₂|I two} plus {I₃|I three}.",
                  [FadeIn(nut), Create(vong)], [FadeIn(khung), GrowFromPoint(to, nut.get_center()), FadeIn(chu_nut)], e1, td="Node: current in = current out", nghi=0.8)

        # ----- Quy tắc tăng, giảm -----
        self.bang(-6.4, 6.4, 1.95, 44, 0.4)
        self.canh("The second law is about voltage. ^Walk once around a loop, and write down every change. You come back to the same point, so the changes add up to zero. ^A battery, from minus to plus, lifts the voltage. That is a rise. ^In a resistor, the current flows from high voltage to low voltage. So if you walk with the current, the voltage drops by R times I. ^If you walk against the current, it rises by R times I.",
                  lambda: [FadeOut(VGroup(khung, to, chu_nut, e1)), FadeOut(vong), "#Around a loop: total change = 0"], (r"\text{Battery, } - \text{ to } +: \text{ rise } +V", LUC), (r"\text{Resistor, with the current: drop } -RI", DO), (r"\text{Resistor, against it: rise } +RI", LUC), td="Loop: voltage rises and drops", nghi=0.9)

        # ----- Phóng to một phần tử -----
        def phong(cho, huong, loai, nhan, dong_dien, mau, so_hang, cau):
            """Khung phóng to: cho là vị trí trên mạch, huong là chiều đi, dong_dien = +1 cùng chiều, -1 ngược chiều, 0 là pin."""
            h = np.array([*huong, 0.0])
            ngang = abs(h[0]) > 0
            c = np.array([-4.85 if ngang else -5.15, 1.35 if ngang else 1.1, 0])
            day_ = Line(c - 1.3 * h, c + 1.3 * h, color=MUC, stroke_width=7)
            if loai == "pin":  # đi lên, cực dương ở trên
                than = VGroup(Rectangle(width=1.0, height=0.36, stroke_width=0, fill_color=GIAY, fill_opacity=1).move_to(c),
                              Line(c + [-0.65, 0.18, 0], c + [0.65, 0.18, 0], color=MUC, stroke_width=8), Line(c + [-0.35, -0.18, 0], c + [0.35, -0.18, 0], color=MUC, stroke_width=8),
                              MathTex(nhan, font_size=34).move_to(c + [-1.05, 0, 0]))
                vao, ra = "-", "+"
            else:
                than = VGroup(Rectangle(width=1.3 if ngang else 0.55, height=0.55 if ngang else 1.1, color=mau, stroke_width=6, fill_color=GIAY, fill_opacity=1).move_to(c),
                              MathTex(nhan, font_size=40, color=mau).move_to(c + ([0, 0.55, 0] if ngang else [-0.75, 0, 0])))
                vao, ra = ("+", "-") if dong_dien > 0 else ("-", "+")
            ben = np.array([0, 0.36, 0]) if ngang else np.array([-0.36, 0, 0])
            xa = 0.95 if ngang else 0.85
            dau = VGroup(*[MathTex(t, font_size=56, color=LUC if t == "+" else DO).move_to(c + k * xa * h + ben) for t, k in ((vao, -1), (ra, 1))])
            g = VGroup(day_, than)
            if dong_dien:
                d = h * dong_dien
                a = Arrow(c - 1.28 * d, c - 0.78 * d, buff=0, color=mau, stroke_width=9, tip_length=0.26)
                g.add(a, MathTex(dong_dien_ten[mau], font_size=40, color=mau).move_to(a.get_center() + ([0, -0.38, 0] if ngang else [0.4, 0, 0])))
            leo = np.array([0, -0.95, 0]) if ngang else np.array([0.95, 0, 0])
            di = VGroup(Arrow(c + leo - 0.75 * h, c + leo + 0.75 * h, buff=0, color=TIM, stroke_width=8, tip_length=0.26))
            di.add(chu("walk", 26, TIM, dam=True).next_to(di[0], DOWN if ngang else RIGHT, 0.1))
            tang = so_hang.startswith("+")
            kl = VGroup(chu(cau, 25, MUC), chu("voltage rise" if tang else "voltage drop", 34, LUC if tang else DO, dam=True), MathTex(so_hang, font_size=64, color=LUC if tang else DO)).arrange(DOWN, buff=0.25)
            kl.scale(min(1, 2.75 / kl.width)).move_to([-1.55, 1.1, 0])
            rong, lech = (1.8, 0.3) if loai == "pin" else (1.35, 0) if ngang else (1.5, 0.17)  # khung vàng ôm cả nhãn
            vien = RoundedRectangle(corner_radius=0.2, width=rong, height=1.35, color=VANG, stroke_width=8).move_to([cho[0] + lech, cho[1], 0]).set_z_index(3)
            return VGroup(g, dau), di, kl, vien
        dong_dien_ten = {XANH: "I_1", DO: "I_2", CAM: "I_3"}
        nguoi = Dot([x0, y0, 0], radius=0.16, color=TIM).set_z_index(6)

        def di_den(*diem):
            return MoveAlongPath(nguoi, VMobject().set_points_as_corners([nguoi.get_center(), *[np.array([*q, 0.0]) for q in diem]]))
        cu = []

        def buoc(cho, huong, loai, nhan, dd, mau, so_hang, cau, truoc, sau, o):
            """Ba bước hình: phóng to và đi tới phần tử; đi qua nó; ghi số hạng vào phương trình."""
            to_, di, kl, vien = phong(cho, huong, loai, nhan, dd, mau, so_hang, cau)

            def b1():
                ra = [FadeOut(m) for m in cu]
                cu[:] = [to_, di, kl, vien]
                return [*ra, GrowFromPoint(to_, np.array([*cho, 0])), Create(vien), di_den(*truoc)]
            return b1, lambda: [FadeIn(di), di_den(sau)], [FadeIn(kl), FadeIn(o)]

        # ----- Vòng trái -----
        v1 = Arc(0.55, PI * 0.9, -1.6 * PI, arc_center=[2.35, -0.7, 0], color=XANH, stroke_width=5).add_tip(tip_length=0.2, tip_width=0.2)
        v2 = Arc(0.4, PI * 0.9, -1.6 * PI, arc_center=[4.95, -1.0, 0], color=DO, stroke_width=5).add_tip(tip_length=0.2, tip_width=0.2)
        L1, k1 = pt(["+10", "-2I_1", "-4I_3", "= 0"], 1, XANH), pt([r"\Rightarrow\; 2I_1 + 4I_3 = 10"], 1, XANH)
        L2, k2 = pt(["-2I_2", "+4I_3", "= 0"], 2, DO), pt([r"\Rightarrow\; 2I_2 - 4I_3 = 0"], 2, DO)
        for k, L in ((k1, L1), (k2, L2)):
            k.next_to(L, RIGHT, 0.2)
        self.canh("Now the left loop. ^Start at the bottom corner, and walk clockwise. ^We will stop at every element, and ask one question: does the voltage rise, or drop?",
                  lambda: [*self.xoa(), FadeIn(e1), FadeIn(khung), FadeIn(nguoi), Create(v1)], None, td="Left loop, step by step")
        self.canh("^First, the battery. ^We enter at the minus side, and leave at the plus side. ^So the voltage rises by ten volts. Write plus ten.",
                  *buoc((x0, -0.15), (0, 1), "pin", r"10\text{ V}", 0, MUC, "+10", "from − to +", [(x0, -0.95)], (x0, 0.6), L1[0]), td="Left loop: the battery", lau=1.5, nghi=0.7)
        self.canh("^Next, the two ohm resistor. ^{I₁|I one} flows to the right, and we walk to the right too. ^We walk with the current, so the voltage drops. Write minus {2I₁|two I one}.",
                  *buoc((2.2, y1), (1, 0), "tro", r"2\,\Omega", 1, XANH, "-2I_1", "with the current", [(x0, y1), (1.45, y1)], (2.95, y1), L1[1]), td="Left loop: the 2 Ω resistor", lau=1.5, nghi=0.7)
        self.canh("^Then down, through the four ohm resistor. ^{I₃|I three} flows down, and we walk down. ^With the current again, so it is a drop. Write minus {4I₃|four I three}.",
                  *buoc((x1, -0.15), (0, -1), "tro", r"4\,\Omega", 1, CAM, "-4I_3", "with the current", [(x1, y1), (x1, 0.75)], (x1, -1.05), L1[2]), td="Left loop: the 4 Ω resistor", lau=1.5, nghi=0.7)
        self.canh("^The wire at the bottom changes nothing, and we are back at the start. So the total is zero. ^One rise and two drops. {2I₁|Two I one} plus {4I₃|four I three} equals ten.",
                  [di_den((x1, y0), (x0, y0)), FadeIn(L1[3])], FadeIn(k1), td="Left loop: total = 0", lau=1.6, nghi=0.8)

        # ----- Vòng phải -----
        self.canh("^Now the right loop. Start at the top node, and walk clockwise again.", lambda: [*[FadeOut(m) for m in cu], cu.clear(), FadeOut(v1), Create(v2), nguoi.animate.move_to([x1, y1, 0])], td="Right loop, step by step")
        self.canh("^The first element is the two ohm resistor on the right. ^{I₂|I two} flows down, and we walk down. ^With the current, so the voltage drops. Write minus {2I₂|two I two}.",
                  *buoc((x2, -0.15), (0, -1), "tro", r"2\,\Omega", 1, DO, "-2I_2", "with the current", [(x2, y1), (x2, 0.75)], (x2, -1.05), L2[0]), td="Right loop: the 2 Ω resistor", lau=1.5, nghi=0.7)
        self.canh("^Now the four ohm resistor again. But look: this time we walk up. ^{I₃|I three} still flows down, so we walk against the current. ^From low voltage to high voltage. That is a rise. Write plus {4I₃|four I three}.",
                  *buoc((x1, -0.15), (0, 1), "tro", r"4\,\Omega", -1, CAM, "+4I_3", "against the current", [(x2, y0), (x1, y0), (x1, -1.05)], (x1, 0.75), L2[1]), td="Right loop: the 4 Ω resistor", lau=1.6, nghi=0.9)
        self.canh("^Back at the start, so the total is zero. ^{2I₂|Two I two} minus {4I₃|four I three} equals zero. ^Notice: the same resistor was a drop in one loop, and a rise in the other. Only your walking direction changed.",
                  [di_den((x1, y1)), FadeIn(L2[2])], FadeIn(k2), Indicate(VGroup(L1[2], L2[1]), color=CAM, scale_factor=1.25), td="Right loop: total = 0", nghi=0.8)
        self.canh("^Three equations. Move every current to the left side. ^Then divide the loop equations by two, to get small numbers. ^{I₁|I one} plus two {I₃|I three} is five. ^{I₂|I two} minus two {I₃|I three} is zero.",
                  lambda: [*[FadeOut(m) for m in cu], FadeOut(VGroup(khung, e1, L1, L2, k1, k2)), FadeOut(nguoi), FadeOut(v2), self.bang(), (r"I_1 - I_2 - I_3 = 0", LUC)], None, (r"I_1 + 2I_3 = 5", XANH), (r"I_2 - 2I_3 = 0", DO), td="Unknowns on the left")
        M = MaTran([r.split() for r in "1 -1 -1 0;1 0 2 5;0 1 -2 0".split(";")], [-4.1, 0.95, 0], cot=1.0, hang=0.95, co=50)
        dau = [MathTex(f"I_{k + 1}", font_size=36, color=NHAT).move_to([M.cho(0, k)[0], 2.65, 0]) for k in range(3)]
        self.canh("^Now the matrix. ^Row two minus row one. ^Row three minus row two.",
                  lambda: [*self.xoa(), M, *dau], self.khu(M, 1, "R_2-R_1", "0 1 3 5"), self.khu(M, 2, "R_3-R_2", "0 0 -5 -5"), td="Eliminate", nghi=0.8)
        self.bang(-6.3, 6.3, -1.0, 46, 0.26)
        self.canh("^Every column has a pivot, so there is exactly one solution. Read from the bottom. {I₃|I three} is one. ^{I₂|I two} plus three is five, so {I₂|I two} is two. ^{I₁|I one}, minus two, minus one, is zero, so {I₁|I one} is three amps.",
                  lambda: [FadeOut(M.nhan), *[FadeIn(M.tru(k, k)) for k in range(3)], (r"-5I_3 = -5 \;\Rightarrow\; I_3 = 1", CAM)], (r"I_2 + 3 = 5 \;\Rightarrow\; I_2 = 2", DO), (r"I_1 - 2 - 1 = 0 \;\Rightarrow\; I_1 = 3", XANH), nghi=0.9)
        muc = lambda v: -2.6 + v * 0.42
        o_ = lambda x, v: np.array([x, muc(v), 0])
        bac = VGroup(*[Line(o_(-6.2 + 1.5 * k, v), o_(-4.9 + 1.5 * k, v), color=MUC, stroke_width=7) for k, v in enumerate((0, 10, 4, 0))])
        so_ = VGroup(*[MathTex(f"{v}" + r"\text{ V}", font_size=36).next_to(bac[k], UP, 0.1) for k, v in enumerate((0, 10, 4, 0))])
        nac = [VGroup(Arrow(o_(-4.8 + 1.5 * k, a), o_(-4.8 + 1.5 * k, b), buff=0, color=m, stroke_width=7, tip_length=0.22), MathTex(t, font_size=36, color=m).move_to(o_(-4.8 + 1.5 * k, (a + b) / 2) + h * RIGHT))
               for k, (a, b, t, m, h) in enumerate(((0, 10, "+10", LUC, -0.42), (10, 4, "-6", DO, 0.38), (4, 0, "-4", DO, 0.38)))]
        self.canh("Check it by walking the left loop with the numbers. ^The battery lifts the voltage from zero to ten. ^The two ohm resistor takes two times three, six volts. ^The four ohm resistor takes four times one, four volts. ^We are back at zero. It works.",
                  lambda: [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m.get_center()[0] < 0 and m not in self.dong], *self.xoa(), FadeIn(bac[0]), FadeIn(so_[0]), FadeIn(nac[0]), FadeIn(bac[1]), FadeIn(so_[1])],
                  [FadeIn(nac[1]), FadeIn(bac[2]), FadeIn(so_[2])], [FadeIn(nac[2]), FadeIn(bac[3])], FadeIn(so_[3]), td="Check: walk with the numbers", nghi=0.8)
        self.canh("With a single battery you can check it fast. ^Two and four ohms in parallel make four thirds. ^Add two in series: ten thirds. ^Ten volts over ten thirds is three amps. It matches.",
                  lambda: [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m.get_center()[0] < 0 and m not in self.dong], *self.xoa(), self.bang(), r"\frac{2\cdot4}{2+4} = \tfrac43\ \Omega"], r"2 + \tfrac43 = \tfrac{10}{3}\ \Omega", (r"I_1 = 10 : \tfrac{10}{3} = 3 \text{ A}\ \checkmark", LUC), td="Check: equivalent resistance", nghi=0.8)
        self.nho([r"\text{Node: current in} = \text{current out}", r"\text{Loop: all voltage changes add up to } 0", r"\text{Battery from } - \text{ to } +:\; +V", r"\text{Resistor: } -RI \text{ with the current, } +RI \text{ against it}"],
                 "To recap. ^At a node, current in equals current out. ^Around a loop, all the voltage changes add up to zero. ^A battery, from minus to plus, is a rise. ^A resistor is a drop when you walk with the current, and a rise when you walk against it.")
        self.luyen([r"\text{Right branch: add a } 10 \text{ V battery, } + \text{ on top}", r"I_1,\quad I_2,\quad I_3 = \;?"], "Walk around the right loop again: rise or drop?", "Your turn. Put a second ten volt battery in the right branch, with the plus side on top. Walk around the right loop again. Is the new battery a rise, or a drop? Then find the three currents.", 64)
