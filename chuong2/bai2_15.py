import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.15", ten="Traffic flow: find the cars on every street",
    bia=("Traffic", "flow", "cars in = cars out", r"400 + x_4 = x_1"),
    mo_ta="Four one-way streets around a block, and some of the counts are missing. Write one equation per intersection, see why one street stays free, and find everything from a single camera.",
    luyen="Now 500 cars enter at A, 200 leave at B, 100 enter at C, and the rest leave at D. A camera counts x₄ = 100. Find how many leave at D, and x₁, x₂, x₃.", dap_an="500 + 100 − 200 = 400 cars leave at D. x₁ = 600, x₂ = 400, x₃ = 500.",
    the="traffic flow, network flow, system of linear equations, free variable, application")


class Bai2_15(Bai):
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
        self.canh("Now one equation for each intersection: cars in equals cars out. ^At A, four hundred and {x₄|x four} come in, and {x₁|x one} goes out. ^At B, {x₁|x one} comes in. Three hundred and {x₂|x two} go out. ^At C, {x₂|x two} and two hundred come in, and {x₃|x three} goes out. ^At D, {x₃|x three} comes in. Three hundred and {x₄|x four} go out.",
                  [(r"~\text{A:}\;\; 400 + x_4 = x_1"), Create(vong[0])], [r"\text{B:}\;\; x_1 = 300 + x_2", ReplacementTransform(vong[0], vong[1])], [r"\text{C:}\;\; x_2 + 200 = x_3", ReplacementTransform(vong[1], vong[2])],
                  [r"\text{D:}\;\; x_3 = 300 + x_4", ReplacementTransform(vong[2], vong[3])], td="One equation per intersection", nghi=0.7)
        self.canh("^Four equations and four unknowns. But they are not independent: the last one follows from the other three, because the totals agree. ^So one street stays free. Choose {x₄|x four}, and call it t.",
                  FadeOut(vong[3]), (r"x_4 = t", CAM), td="One street stays free")
        self.canh("No matrix needed. Just drive around the block. ^{x₁|x one} is t plus four hundred. ^Three hundred leave at B, so {x₂|x two} is t plus one hundred. ^Two hundred join at C, so {x₃|x three} is t plus three hundred. ^At D, three hundred leave, and we are back to t. It fits.",
                  (r"~x_1 = t + 400", XANH), (r"x_2 = t + 100", XANH), (r"x_3 = t + 300", XANH), (r"x_4 = t\ \checkmark", CAM), td="Drive around the block")
        nhan = list(ten)

        def doi(k, v, m):
            cu, nhan[k] = nhan[k], MathTex(v, font_size=40, color=m).move_to(cho_ten[k])
            return ReplacementTransform(cu, nhan[k])
        self.canh("So one camera is enough. ^Suppose it counts one hundred fifty cars on {x₄|x four}. ^Then all the others follow: five hundred fifty, two hundred fifty, and four hundred fifty.",
                  [r"t = 150:", doi(3, "150", CAM)], [(r"x = (550,\,250,\,450,\,150)", LUC), doi(0, "550", LUC), doi(1, "250", LUC), doi(2, "450", LUC)], td="One camera is enough", nghi=0.8)
        self.canh("And the streets are one way, so no number may be negative. ^The smallest possible t is zero. ^That is what happens when the street from D to A is closed: four hundred, one hundred, three hundred.",
                  r"~\text{One way:}\;\; t \ge 0", lambda: [(r"t = 0:\;\; x = (400,\,100,\,300,\,0)", LUC), doi(0, "400", LUC), doi(1, "100", LUC), doi(2, "300", LUC), doi(3, "0", NHAT), pho[3].animate.set_opacity(0.2)], td="Close one street", nghi=0.9)
        self.nho([r"\text{Total in} = \text{total out, or no solution}", r"\text{Each intersection: cars in} = \text{cars out}", r"\text{A closed block leaves one street free}"],
                 "To recap. ^First, compare the total in and the total out. ^Then write one equation for each intersection. ^And around a closed block, one street stays free, so you need one more count.")
        self.luyen([r"\text{A: } +500 \quad \text{B: } -200 \quad \text{C: } +100 \quad \text{D: } -\,?", r"x_4 = 100"], "How many cars leave at D? Find the other three streets.", "Your turn. Same block, new numbers, and the camera counts one hundred. How many cars leave at D? And find the other three streets.", 64)
