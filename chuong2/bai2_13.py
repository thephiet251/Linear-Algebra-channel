import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.13", ten="Leslie matrix: predict a population",
    bia=("Leslie", "matrix", "three years ahead", r"L = " + mt("0 2 3; 0.5 0 0; 0 0.4 0")),
    mo_ta="Read a Leslie matrix, then predict the size of a population after three years, one multiplication at a time. Then go back one year without inverting the matrix.",
    luyen="With L = [0 4; 0.5 0] and x₀ = (10, 20), find the population after two years.", dap_an="x₁ = (80, 5), x₂ = (20, 40), so the total is 60.",
    the="leslie matrix, population model, application")


class Bai2_13(Bai):
    def construct(self):
        self.mo("How many females after 3 years?", [r"L = " + mt("0 2 3; 0.5 0 0; 0 0.4 0") + r",\quad x_0 = " + cot(100, 60, 40)],
                "A population has three age groups. This matrix says how it changes each year. How many females are there after three years?", 76)
        M = MaTran([["0", "2", "3"], ["0.5", "0", "0"], ["0", "0.4", "0"]], [-3.9, 0.7, 0], cot=1.25, hang=1.1, vach=0, mau=(MUC, MUC, MUC))
        self.bang(y=-1.4)
        hinh = RoundedRectangle(corner_radius=0.15, width=3.7, height=0.95, stroke_width=0, fill_color="#BFD3F7", fill_opacity=1).move_to(M.cho(0, 1)).set_z_index(-1)
        self.canh("^Read it by rows. ^The top row is births: each female in group two has two daughters a year, and each in group three has three. ^Below the diagonal is survival: half of group one reaches group two, ^and forty percent of group two reaches group three.",
                  M, [hinh, "#Top row: births"], [M.tru(1, 0), "#Below the diagonal: survival"], M.tru(2, 1), td="Read the matrix")
        nam = [(100, 60, 40), (240, 50, 24), (172, 120, 20), (300, 86, 48)]
        t = ValueTracker(0)
        gt = lambda k: np.interp(t.get_value(), range(4), [n[k] for n in nam])
        day, cao, xs, mau = -2.6, 0.0145, (2.2, 4.0, 5.8), (XANH, DO, CAM)
        hv = [always_redraw(lambda k=k: Rectangle(width=1.15, height=gt(k) * cao, stroke_width=0, fill_color=mau[k], fill_opacity=0.85).move_to([xs[k], day, 0], aligned_edge=DOWN)) for k in range(3)]
        so = [always_redraw(lambda k=k: MathTex(f"{gt(k):.0f}", font_size=40, color=mau[k]).move_to([xs[k], day + gt(k) * cao + 0.28, 0])) for k in range(3)]
        ten = VGroup(Line([1.4, day, 0], [6.6, day, 0], color=NHAT, stroke_width=3), *[chu(f"Group {k + 1}", 26, mau[k]).move_to([xs[k], day - 0.33, 0]) for k in range(3)])
        nh = [chu(f"Year {k}", 32, NHAT).move_to([4, 2.9, 0]) for k in range(4)]
        self.canh("^Start with one hundred, sixty, and forty.", [*[FadeIn(x) for x in hv + so], ten, nh[0], *self.xoa()], td="Year by year")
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
        self.nho([r"\text{First row: daughters per female}", r"\text{Below the diagonal: survival rates}", r"\text{Multiply the vector, not the matrix}", r"\text{Going back: start with the survival rows}"],
                 "To recap. ^The first row holds the births. ^Below the diagonal are the survival rates. ^Multiply the vector, not the matrix. ^And to go back, start with the survival rows.")
        self.luyen([r"L = " + mt("0 4; 0.5 0") + r",\quad x_0 = " + cot(10, 20)], "What is the total after 2 years?", "Your turn. What is the total population after two years?", 80)
