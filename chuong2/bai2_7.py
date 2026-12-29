import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.7", ten="Linear systems 5: traffic flow around a block",
    bia=("Traffic", "flow", "cars in = cars out", r"x_1 - x_4 = 400"),
    mo_ta="Four one-way streets around a block, and some of the counts are missing. Write one equation per intersection, move every unknown to the left, and eliminate: every coefficient is 1 or −1. The matrix shows which street stays free, and a single camera gives the rest.",
    luyen="Now 500 cars enter at A, 200 leave at B, 100 enter at C, and the rest leave at D. There is no camera, but each street carries at most 800 cars. Find how many leave at D, the general solution, and the possible values of x₄.", dap_an="500 + 100 − 200 = 400 cars leave at D. With x₄ = t: x₁ = t + 500, x₂ = t + 300, x₃ = t + 400. Every flow is between 0 and 800, so 0 ≤ t ≤ 300.",
    the="traffic flow, network flow, system of linear equations, free variable, application")


class Bai2_7(Bai):
    def dat_lai(self):
        self.dong = []
        self.bang()

    def construct(self):
        x0, x1, y0, y1 = 2.3, 5.0, -1.9, 0.8
        goc = dict(A=(x0, y1), B=(x1, y1), C=(x1, y0), D=(x0, y0))
        mt_ = lambda a, b, m, day=7: Arrow([*a, 0], [*b, 0], buff=0.3, color=m, stroke_width=day, tip_length=0.24, max_stroke_width_to_length_ratio=99)
        nut = VGroup(*[VGroup(Circle(0.3, color=MUC, stroke_width=4, fill_color=GIAY, fill_opacity=1), MathTex(k, font_size=34)).move_to([*v, 0]) for k, v in goc.items()])
        pho = VGroup(mt_(goc["A"], goc["B"], XANH), mt_(goc["B"], goc["C"], XANH), mt_(goc["C"], goc["D"], XANH), mt_(goc["D"], goc["A"], CAM))
        cho_ten = ([3.65, 1.15, 0], [5.4, -0.55, 0], [3.65, -2.25, 0], [1.9, -0.55, 0])
        ten = VGroup(*[MathTex(f"x_{k + 1}", font_size=40, color=CAM if k == 3 else XANH).move_to(cho_ten[k]) for k in range(4)])
        ngoai = VGroup(mt_((x0, 2.4), goc["A"], LUC), mt_(goc["B"], (x1, 2.4), DO), mt_((6.7, y0), goc["C"], LUC), mt_(goc["D"], (0.6, y0), DO),
                       MathTex("400", font_size=36, color=LUC).move_to([x0 - 0.5, 1.75, 0]), MathTex("300", font_size=36, color=DO).move_to([x1 + 0.5, 1.75, 0]),
                       MathTex("200", font_size=36, color=LUC).move_to([6.0, y0 + 0.35, 0]), MathTex("300", font_size=36, color=DO).move_to([1.3, y0 + 0.35, 0]))
        hinh = VGroup(pho, nut, ten, ngoai)
        self.moc.append((0, "The problem"))
        self.canh("^Four one way streets around a block. The numbers are cars per hour going in and out. How many cars are on each side of the block?", [hinh, "#Cars per hour", "#Find x₁, x₂, x₃, x₄."], td="Find the traffic on every street")
        self.canh("Check one thing first. ^Everything that enters must leave. Four hundred plus two hundred is six hundred. Three hundred plus three hundred is six hundred. Good. ^If these two were different, there would be no solution at all.",
                  [(r"~\text{in:}\;\; 400 + 200 = 600", LUC), (r"\text{out:}\;\; 300 + 300 = 600\ \checkmark", DO)], None, td="Total in = total out")
        o = lambda k: Circle(0.42, color=VANG, stroke_width=8).move_to([*goc[k], 0])
        vong = [o(k) for k in "ABCD"]
        self.bang(-6.4, 6.7, 2.45, 42, 0.42)
        self.canh("Now one equation for each intersection: cars in equals cars out. ^At A, four hundred and {x₄|x four} come in, and {x₁|x one} goes out. ^At B, {x₁|x one} comes in. Three hundred and {x₂|x two} go out. ^At C, {x₂|x two} and two hundred come in, and {x₃|x three} goes out. ^At D, {x₃|x three} comes in. Three hundred and {x₄|x four} go out.",
                  [(r"~\text{A:}\;\; 400 + x_4 = x_1"), Create(vong[0])], [r"\text{B:}\;\; x_1 = 300 + x_2", ReplacementTransform(vong[0], vong[1])], [r"\text{C:}\;\; x_2 + 200 = x_3", ReplacementTransform(vong[1], vong[2])],
                  [r"\text{D:}\;\; x_3 = 300 + x_4", ReplacementTransform(vong[2], vong[3])], td="One equation per intersection", nghi=0.7)
        gon = [r"x_1 - x_4 = 400", r"x_1 - x_2 = 300", r"x_2 - x_3 = -200", r"x_3 - x_4 = 300"]

        def sang_trai(k):
            """Viết lại phương trình k bên phải dòng cũ, mọi ẩn ở vế trái."""
            d = self.dong[k]
            return FadeIn(MathTex(r"\Rightarrow\;\; " + gon[k], font_size=42, color=(XANH, DO, CAM, TIM)[k]).move_to([-2.75, d.get_center()[1], 0], aligned_edge=LEFT))
        self.canh("^Now move every unknown to the left side, and leave the number on the right. ^{x₁|x one} minus {x₄|x four} is four hundred. ^{x₁|x one} minus {x₂|x two} is three hundred. ^{x₂|x two} minus {x₃|x three} is negative two hundred. ^And {x₃|x three} minus {x₄|x four} is three hundred.",
                  FadeOut(vong[3]), lambda: sang_trai(0), lambda: sang_trai(1), lambda: sang_trai(2), lambda: sang_trai(3), td="Unknowns on the left", nghi=0.9)

        # ----- Khử trên ma trận -----
        M = MaTran([r.split() for r in "1 0 0 -1 400;1 -1 0 0 300;0 1 -1 0 -200;0 0 1 -1 300".split(";")], [-3.95, 0.65, 0], cot=1.0, hang=0.78, co=44)
        dau = [MathTex(f"x_{k + 1}", font_size=34, color=NHAT).move_to([M.cho(0, k)[0], 2.5, 0]) for k in range(4)]
        self.canh("Write the matrix. ^Look at the coefficients: only one, negative one, and zero. So the elimination is very easy.",
                  lambda: [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m not in (hinh, *hinh, *pho, *nut, *ten, *ngoai) and m.get_center()[0] < 0.2], M, *dau], td="Eliminate")
        self.dong = []
        self.canh("^Row two minus row one. ^Then row three plus row two. ^Then row four plus row three. The whole last row becomes zero.",
                  self.khu(M, 1, "R_2-R_1", "0 -1 0 1 -100"), self.khu(M, 2, "R_3+R_2", "0 0 -1 1 -300"), self.khu(M, 3, "R_4+R_3", "0 0 0 0 0"), nghi=0.8)
        self.bang(-6.4, 6.4, -1.3, 42, 0.24)
        self.canh("^Zero equals zero: the fourth equation brings nothing new. It follows from the other three. ^If the totals did not agree, this row would say zero equals something else, and there would be no solution.",
                  lambda: [FadeOut(M.nhan), (r"0 = 0:\; \text{equation D is not new}", TIM)], None, nghi=0.5)
        cotx = RoundedRectangle(corner_radius=0.15, width=0.86, height=3.1, stroke_width=0, fill_color="#F6DDB8", fill_opacity=1).move_to([M.cho(0, 3)[0], 0.65, 0]).set_z_index(-2)
        self.canh("Now the free variable is easy to see. ^The pivots are in columns one, two and three. ^Column four has no pivot, so {x₄|x four} is free. ^Four unknowns, minus three pivots: one free variable. Call it t.",
                  [FadeIn(M.tru(k, k)) for k in range(3)], [FadeIn(cotx), Indicate(ten[3], color=CAM, scale_factor=1.4)], [(r"~4 - 3 = 1 \text{ free variable:}\;\; x_4 = t", CAM)], td="Which street is free?", nghi=0.7)
        self.canh("Read the rows. ^Row three: negative {x₃|x three} plus t is negative three hundred, so {x₃|x three} is t plus three hundred. ^Row two: {x₂|x two} is t plus one hundred. ^Row one: {x₁|x one} is t plus four hundred.",
                  (r"-x_3 + t = -300 \;\Rightarrow\; x_3 = t + 300", CAM), (r"-x_2 + t = -100 \;\Rightarrow\; x_2 = t + 100", DO), (r"x_1 - t = 400 \;\Rightarrow\; x_1 = t + 400", XANH), td="Solve for the pivot variables", nghi=0.8)
        self.canh("^Here is the general solution. ^And you can check it on the map: around the block, add what comes in, and subtract what goes out.",
                  lambda: [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m.get_center()[0] < 0.2 and m not in (hinh, *hinh, *pho, *nut, *ten, *ngoai)], self.dat_lai(), (r"(x_1, x_2, x_3, x_4)", LUC), (r"= (t + 400,\; t + 100,\; t + 300,\; t)", LUC)], None, td="General solution", nghi=0.8)
        nhan = list(ten)

        def doi(k, v, m):
            cu, nhan[k] = nhan[k], MathTex(v, font_size=40, color=m).move_to(cho_ten[k])
            return ReplacementTransform(cu, nhan[k])
        self.canh("So one camera is enough. ^Suppose it counts one hundred fifty cars on {x₄|x four}. ^Then all the others follow: five hundred fifty, two hundred fifty, and four hundred fifty.",
                  [r"t = 150:", doi(3, "150", CAM)], [(r"x = (550,\,250,\,450,\,150)", LUC), doi(0, "550", LUC), doi(1, "250", LUC), doi(2, "450", LUC)], td="One camera is enough", nghi=0.8)
        self.canh("And the streets are one way, so no number may be negative. ^The smallest possible t is zero. ^That is what happens when the street from D to A is closed: four hundred, one hundred, three hundred.",
                  r"~\text{One way:}\;\; t \ge 0", lambda: [(r"t = 0:\;\; x = (400,\,100,\,300,\,0)", LUC), doi(0, "400", LUC), doi(1, "100", LUC), doi(2, "300", LUC), doi(3, "0", NHAT), pho[3].animate.set_opacity(0.2)], td="Close one street", nghi=0.9)
        self.nho([r"\text{Each intersection: cars in} = \text{cars out}", r"\text{Unknowns on the left: coefficients } 1 \text{ and } -1", r"\text{Column without a pivot: free street}"],
                 "To recap. ^Write one equation for each intersection. ^Move the unknowns to the left. The coefficients are just one and negative one, so elimination is quick. ^The column without a pivot is the free street. One count there gives all the others.")
        self.luyen([r"\text{A: } +500 \quad \text{B: } -200 \quad \text{C: } +100 \quad \text{D: } -\,?", r"0 \le x_i \le 800"], "Find the general solution. Which values of x₄ are possible?", "Your turn. Same block, new numbers, and no camera. But each street carries at most eight hundred cars. Find the general solution. And which values of the last street are possible?", 64)
