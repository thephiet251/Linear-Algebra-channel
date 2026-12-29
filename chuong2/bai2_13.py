import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.13", ten="Leslie matrix: predict a population",
    bia=("Leslie", "matrix", "three years ahead", r"L = " + mt("0 2 3; 0.5 0 0; 0 0.4 0")),
    mo_ta="Write a Leslie matrix straight from the arrows between age groups, then predict the size of a population after three years, one multiplication at a time. Then go back one year without inverting the matrix.",
    luyen="Four age groups. Births: 2, 4 and 1 daughters for each female in groups 2, 3 and 4. Survival: 50%, 50% and 40%. Start with (80, 40, 20, 10). Write L, and find the population after two years.", dap_an="L = [0 2 4 1; 0.5 0 0 0; 0 0.5 0 0; 0 0 0.4 0]. x₁ = (170, 40, 20, 8), x₂ = (168, 85, 20, 8), so the total is 281.",
    the="leslie matrix, population model, application")


class Bai2_13(Bai):
    def construct(self):
        self.mo("How many females after 3 years?", [r"\text{Births: group 2 has 2 daughters each, group 3 has 3.}", r"\text{Survival: } 50\% \text{ of group 1, } 40\% \text{ of group 2.}", r"\text{Now: } 100,\; 60,\; 40"],
                "A population has three age groups. Each year, a female in group two has two daughters, and a female in group three has three. Half of group one grows into group two, and forty percent of group two grows into group three. How many females are there after three years?", 54)

        # ----- Sơ đồ chuyển và ma trận, cùng cách với bài 2.12 -----
        mau = (XANH, DO, CAM)
        nut = lambda k, r, co: VGroup(Circle(r, color=mau[k], stroke_width=5, fill_color=GIAY, fill_opacity=1), chu(str(k + 1), co, mau[k], dam=True))
        px, py = (1.9, 3.9, 5.9), -0.5
        nuts = [nut(k, 0.45, 36).move_to([px[k], py, 0]) for k in range(3)]
        nhom = VGroup(*[chu(f"Group {k + 1}", 26, mau[k]).move_to([px[k], py - 1.25, 0]) for k in range(3)])
        cong = lambda d, c, goc, k, tex, cho_: VGroup(CurvedArrow(np.array([*d, 0]), np.array([*c, 0]), angle=goc, color=mau[k], stroke_width=6, tip_length=0.24), MathTex(tex, font_size=42, color=mau[k]).move_to([*cho_, 0]))
        ngang = lambda k, tex: VGroup(Arrow([px[k] + 0.5, py, 0], [px[k + 1] - 0.5, py, 0], buff=0, color=mau[k], stroke_width=6, tip_length=0.24), MathTex(tex, font_size=42, color=mau[k]).move_to([px[k] + 1, py - 0.4, 0]))
        s2 = cong((3.75, -0.04), (2.12, -0.06), 1.1, 1, "2", (2.93, 0.48))
        s3 = cong((5.85, -0.03), (1.8, -0.03), 2.4, 2, "3", (3.83, 1.72))
        l1, l2 = ngang(0, "0.5"), ngang(1, "0.4")
        T = np.array([-2.75, -0.35, 0])
        K = MaTran([[r"\cdot"] * 3] * 3, T, cot=1.3, hang=1.05, vach=0, mau=(NHAT, NHAT, NHAT))
        ten_cot = VGroup(*[nut(j, 0.27, 26).move_to(K.cho(0, j) + UP * 1.02) for j in range(3)])
        ten_hang = VGroup(*[nut(i, 0.27, 26).move_to(K.cho(i, 0) + LEFT * 1.3) for i in range(3)])
        tu = chu("from", 30, TIM, dam=True).move_to([T[0], ten_cot.get_y() + 0.55, 0])
        den = chu("to", 30, TIM, dam=True).move_to([ten_hang.get_x() - 0.68, T[1], 0])
        cu = [None]
        ghi_o = lambda i, j, v, m: [FadeOut(K.o[i][j]), FadeIn(MathTex(v, font_size=52, color=m).move_to(K.cho(i, j)))]

        def dien(i, j, v, mui):
            """Đi từ tên cột xuống ô (i, j) rồi sang tên hàng, và ghi tỉ lệ."""
            def chay():
                o, d, c = K.cho(i, j), ten_cot[j].get_bottom() + DOWN * 0.06, ten_hang[i].get_right() + RIGHT * 0.08
                L = VGroup(VMobject().set_points_as_corners([d, o, o + LEFT * 0.05]).set_stroke("#FBE09A", 13), Arrow(o, [c[0], o[1], 0], buff=0, color="#FBE09A", stroke_width=13, tip_length=0.3, max_stroke_width_to_length_ratio=99)).set_z_index(-1)
                ra = [Create(L), *ghi_o(i, j, v, mau[j]), Indicate(mui, color=None, scale_factor=1.15)] + ([FadeOut(cu[0])] if cu[0] else [])
                cu[0] = L
                return ra
            return chay
        self.canh("^Draw the three groups, and one arrow for each change. ^Survival moves females to the next group: zero point five, ^and zero point four. ^Births always go back to group one: two daughters from each female in group two, ^and three from each in group three.",
                  [*[FadeIn(n) for n in nuts], FadeIn(nhom)], FadeIn(l1), FadeIn(l2), FadeIn(s2), FadeIn(s3), td="Draw the arrows")
        self.canh("Now write the matrix the same way as for a Markov chain. ^On top of the columns: from which group. ^Next to the rows: to which group.",
                  [FadeIn(K), FadeIn(ten_cot), FadeIn(tu)], [FadeIn(ten_hang), FadeIn(den)], td="Write L from the arrows")
        self.canh("^From one to two: column one, row two, zero point five. ^From two to three: column two, row three, zero point four. ^From two to one: column two, row one, two births. ^From three to one: column three, row one, three births.",
                  dien(1, 0, "0.5", l1), dien(2, 1, "0.4", l2), dien(0, 1, "2", s2), dien(0, 2, "3", s3), lau=1.4, nghi=0.6)
        self.canh("^No arrow means zero, and the matrix is complete. It is called a Leslie matrix.",
                  lambda: [FadeOut(cu[0]), *[a for i, j in ((0, 0), (1, 1), (1, 2), (2, 0), (2, 2)) for a in ghi_o(i, j, "0", NHAT)]], nghi=0.4)
        o_sinh = RoundedRectangle(corner_radius=0.15, width=3.8, height=0.9, stroke_width=0, fill_color="#BFD3F7", fill_opacity=1).move_to(K.cho(0, 1)).set_z_index(-1)
        self.canh("^Births fill the top row. ^Survival sits just below the diagonal. ^Careful: here the columns do not add up to one, because some females die, and new ones are born.",
                  [FadeIn(o_sinh), FadeIn(chu("births", 28, XANH, dam=True).next_to(K.cho(0, 2), RIGHT, 1.0))], [FadeIn(K.tru(1, 0)), FadeIn(K.tru(2, 1)), FadeIn(chu("survival", 28, CAM, dam=True).move_to([T[0], T[1] - 1.95, 0]))], None, nghi=0.8)
        self.het_hinh()

        # ----- Từng năm -----
        M = MaTran([["0", "2", "3"], ["0.5", "0", "0"], ["0", "0.4", "0"]], [-3.9, 0.7, 0], cot=1.25, hang=1.1, vach=0, mau=(MUC, MUC, MUC))
        self.bang(y=-1.4)
        hinh = RoundedRectangle(corner_radius=0.15, width=3.7, height=0.95, stroke_width=0, fill_color="#BFD3F7", fill_opacity=1).move_to(M.cho(0, 1)).set_z_index(-1)
        nam = [(100, 60, 40), (240, 50, 24), (172, 120, 20), (300, 86, 48)]
        t = ValueTracker(0)
        gt = lambda k: np.interp(t.get_value(), range(4), [n[k] for n in nam])
        day, cao, xs, mau = -2.6, 0.0145, (2.2, 4.0, 5.8), (XANH, DO, CAM)
        hv = [always_redraw(lambda k=k: Rectangle(width=1.15, height=gt(k) * cao, stroke_width=0, fill_color=mau[k], fill_opacity=0.85).move_to([xs[k], day, 0], aligned_edge=DOWN)) for k in range(3)]
        so = [always_redraw(lambda k=k: MathTex(f"{gt(k):.0f}", font_size=40, color=mau[k]).move_to([xs[k], day + gt(k) * cao + 0.28, 0])) for k in range(3)]
        ten = VGroup(Line([1.4, day, 0], [6.6, day, 0], color=NHAT, stroke_width=3), *[chu(f"Group {k + 1}", 26, mau[k]).move_to([xs[k], day - 0.33, 0]) for k in range(3)])
        nh = [chu(f"Year {k}", 32, NHAT).move_to([4, 2.9, 0]) for k in range(4)]
        self.canh("^Start with one hundred, sixty, and forty.", [*[FadeIn(x) for x in hv + so], ten, nh[0], FadeIn(M), FadeIn(hinh), FadeIn(M.tru(1, 0)), FadeIn(M.tru(2, 1))], td="Year by year")
        B = lambda k: [t.animate.set_value(k), FadeOut(nh[k - 1]), FadeIn(nh[k])]
        self.canh("Year one. ^Births: two times sixty, plus three times forty, is two hundred forty. ^Half of one hundred is fifty. ^Forty percent of sixty is twenty four.",
                  [r"2\cdot60 + 3\cdot40 = 240", *B(1)], r"0.5\cdot100 = 50", r"0.4\cdot60 = 24")
        self.canh("Year two, the same way. ^One hundred seventy two, one hundred twenty, and twenty.",
                  [r"~2\cdot50 + 3\cdot24 = 172", r"0.5\cdot240 = 120", r"0.4\cdot50 = 20", *B(2)])
        self.canh("Year three. ^Three hundred, eighty six, and forty eight. ^The total is four hundred thirty four.",
                  [r"~2\cdot120 + 3\cdot20 = 300", r"0.5\cdot172 = 86", r"0.4\cdot120 = 48", *B(3)], (r"300 + 86 + 48 = 434", LUC))
        self.canh("One tip. The answer is L cubed times {x₀|x zero}. ^But don't compute L cubed. ^Multiply the vector three times: that is twenty seven products, instead of sixty three.",
                  r"~x_3 = L^3x_0", (r"x_3 = L\,(L\,(L\,x_0))", LUC), td="Faster: keep it a vector", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.32)
        self.canh("One more question: go back a year. ^Suppose this is the population now. What was it last year? ^You don't need the inverse of L. Start with the survival rows. ^Half of group one is fifty, so group one had one hundred. ^Forty percent of group two is twenty four, so group two had sixty. ^Then the births give group three: forty.",
                  r"L\,x = " + cot(240, 50, 24) + r",\qquad x = " + cot("a", "b", "c") + r"= \;?", None, (r"0.5a = 50 \;\Rightarrow\; a = 100", XANH), (r"0.4b = 24 \;\Rightarrow\; b = 60", DO), (r"2\cdot60 + 3c = 240 \;\Rightarrow\; c = 40", CAM), td="Go back one year", nghi=0.9)
        self.nho([r"\text{Entry of } L: \text{ column = from, row = to}", r"\text{First row: births. Below the diagonal: survival}", r"\text{Multiply the vector, not the matrix}", r"\text{Going back: start with the survival rows}"],
                 "To recap. ^Column is from, row is to. ^So births fill the first row, and survival rates sit below the diagonal. ^Multiply the vector, not the matrix. ^And to go back, start with the survival rows.")
        self.luyen([r"\text{Births from groups 2, 3, 4: } 2,\; 4,\; 1", r"\text{Survival from groups 1, 2, 3: } 0.5,\; 0.5,\; 0.4", r"x_0 = (80,\; 40,\; 20,\; 10)"], "Write L. What is the total after 2 years?", "Your turn, with four age groups. Draw the arrows, write the matrix, and find the total population after two years.", 64)
