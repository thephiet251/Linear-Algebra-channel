import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.12", ten="Markov chains: where do the customers end up?",
    bia=("Markov", "steady state", "inflow = outflow", r"M = " + mt("0.8 0.1; 0.2 0.9")),
    mo_ta="Two coffee shops trade customers every month. Build the Markov matrix, learn to write it straight from the arrows, watch the numbers settle, and find the steady state two ways. Then do the same for three shops.",
    luyen="Three shops, 1500 customers. Each month 20% of A move to B, 10% of B move to A, 10% of B move to C, 10% of C move to A, and 30% of C move to B. Write M and find the steady state.", dap_an="M = [0.8 0.1 0.1; 0.2 0.8 0.3; 0 0.1 0.6]. Balance C: 0.4c = 0.1b, so b = 4c. Balance A: 0.2a = 0.1b + 0.1c, so a = 2.5c. The total is 1500, so (a, b, c) = (500, 800, 200).",
    the="markov chain, transition matrix, steady state, application")


class Bai2_12(Bai):
    def construct(self):
        self.mo("Two coffee shops, 12,000 customers", [r"\text{Each month } 20\% \text{ of A's customers move to B,}", r"\text{and } 10\% \text{ of B's customers move to A.}"],
                "Two coffee shops share twelve thousand customers. Every month, twenty percent of A's customers switch to B, and ten percent of B's switch to A. Where does this settle?", 58)
        # ----- Sơ đồ chuyển và ma trận -----
        pA, pB = np.array([2.7, 0.2, 0]), np.array([5.3, 0.2, 0])
        nutA, nutB = (VGroup(Circle(0.5, color=m, stroke_width=6, fill_color=GIAY, fill_opacity=1), chu(t, 38, m, dam=True)).move_to(q) for q, t, m in ((pA, "A", XANH), (pB, "B", DO)))
        def cong(d, c, goc, m, tex, cho_):
            """Mũi tên cong có ghi tỉ lệ."""
            return VGroup(CurvedArrow(np.array([*d, 0]), np.array([*c, 0]), angle=goc, color=m, stroke_width=6, tip_length=0.24), MathTex(tex, font_size=42, color=m).move_to([*cho_, 0]))
        ab = cong((3.1, 0.62), (4.9, 0.62), -1.1, XANH, "0.2", (4.0, 1.45))
        ba = cong((4.9, -0.22), (3.1, -0.22), -1.1, DO, "0.1", (4.0, -1.05))
        aa = cong((2.45, 0.72), (2.2, 0.35), 4.3, XANH, "0.8", (1.5, 1.4))
        bb = cong((5.8, 0.35), (5.55, 0.72), 4.3, DO, "0.9", (6.5, 1.4))
        self.canh("^Draw the two shops. ^Twenty percent of A goes to B, ^and ten percent of B goes to A. ^Everyone else stays: eighty percent of A, and ninety percent of B.",
                  [FadeIn(nutA), FadeIn(nutB)], FadeIn(ab), FadeIn(ba), [FadeIn(aa), FadeIn(bb)], td="The Markov matrix")
        self.canh("^So next month, A keeps eighty percent of its own, and gains ten percent of B. ^B gains twenty percent of A, and keeps ninety percent. ^In matrix form, this is M.",
                  r"a' = 0.8a + 0.1b", r"b' = 0.2a + 0.9b", (r"M = " + mt("0.8 0.1; 0.2 0.9"), TIM))
        T = np.array([-2.7, -0.35, 0])
        K = MaTran([[r"\cdot"] * 2] * 2, T, cot=1.6, hang=1.25, vach=0, mau=(NHAT, NHAT))
        ten_cot = VGroup(*[chu(t, 40, m, dam=True).move_to(K.cho(0, j) + UP * 1.15) for j, (t, m) in enumerate((("A", XANH), ("B", DO)))])
        ten_hang = VGroup(*[chu(t, 40, m, dam=True).move_to(K.cho(i, 0) + LEFT * 1.5) for i, (t, m) in enumerate((("A", XANH), ("B", DO)))])
        tu = VGroup(chu("from", 30, TIM, dam=True).move_to([T[0], ten_cot[0].get_y() + 0.6, 0]))
        den = VGroup(chu("to", 30, TIM, dam=True).move_to([ten_hang[0].get_x() - 0.75, T[1], 0]))
        cu = [None]

        def dien(i, j, v, m, mui):
            """Đi từ tên cột xuống ô (i, j) rồi sang tên hàng, và ghi tỉ lệ."""
            def chay():
                o, d, c = K.cho(i, j), ten_cot[j].get_bottom() + DOWN * 0.08, ten_hang[i].get_right() + RIGHT * 0.1
                L = VGroup(VMobject().set_points_as_corners([d, o, o + LEFT * 0.05]).set_stroke("#FBE09A", 13), Arrow(o, [c[0], o[1], 0], buff=0, color="#FBE09A", stroke_width=13, tip_length=0.3, max_stroke_width_to_length_ratio=99)).set_z_index(-1)
                ra = [Create(L), FadeOut(K.o[i][j]), FadeIn(MathTex(v, font_size=56, color=m).move_to(o)), Indicate(mui, color=None, scale_factor=1.2)] + ([FadeOut(cu[0])] if cu[0] else [])
                cu[0] = L
                return ra
            return chay
        self.canh("^Here is a tip to write M faster, with no equations. ^Put {A|eigh} and B on top of the columns. That is where customers come from. ^Put {A|eigh} and B next to the rows. That is where they go.",
                  lambda: [*self.xoa(), FadeIn(K)], [FadeIn(ten_cot), FadeIn(tu)], [FadeIn(ten_hang), FadeIn(den)], td="Tip: write M from the arrows", nghi=0.5)
        self.canh("Now follow the arrows. ^From A to B, twenty percent: column A, row B. ^From B to A, ten percent: column B, row A.",
                  dien(1, 0, "0.2", XANH, ab), dien(0, 1, "0.1", DO, ba), lau=1.4, nghi=0.6)
        tong = chu("each column adds up to 1", 32, LUC, dam=True).move_to([T[0], T[1] - 1.85, 0])
        self.canh("^Each column adds up to one, because every customer goes somewhere. ^So for {A|eigh}, one minus zero point two is zero point eight. ^For B, one minus zero point one is zero point nine. ^M is done.",
                  FadeIn(tong), dien(0, 0, "0.8", XANH, aa), dien(1, 1, "0.9", DO, bb), lambda: FadeOut(cu[0]), lau=1.4, nghi=0.8)
        self.het_hinh()

        # ----- Từng tháng -----
        day, cao = -2.6, 0.42
        a = ValueTracker(9)
        cot_ = lambda x, v, m: Rectangle(width=1.5, height=max(v * cao, 0.02), stroke_width=0, fill_color=m, fill_opacity=0.85).move_to([x, day, 0], aligned_edge=DOWN)
        so = lambda x, v, m: MathTex(f"{v:.2f}", font_size=40, color=m).move_to([x, day + v * cao + 0.3, 0])
        A, B = always_redraw(lambda: cot_(2.6, a.get_value(), XANH)), always_redraw(lambda: cot_(5.2, 12 - a.get_value(), DO))
        sA, sB = always_redraw(lambda: so(2.6, a.get_value(), XANH)), always_redraw(lambda: so(5.2, 12 - a.get_value(), DO))
        ten = VGroup(chu("Shop A", 28, XANH).move_to([2.6, day - 0.35, 0]), chu("Shop B", 28, DO).move_to([5.2, day - 0.35, 0]), Line([1.5, day, 0], [6.3, day, 0], color=NHAT, stroke_width=3))
        thang = [chu(f"Month {k}", 30, NHAT).move_to([3.9, 2.75, 0]) for k in range(5)]
        self.canh("^Say A starts with nine thousand, and B with three.", [FadeIn(A), FadeIn(B), FadeIn(sA), FadeIn(sB), ten, thang[0], (r"M = " + mt("0.8 0.1; 0.2 0.9"), TIM)], td="Month by month")
        gt = [9]
        for _ in range(4):
            gt.append(0.8 * gt[-1] + 0.1 * (12 - gt[-1]))
        buoc = [lambda k=k: [a.animate.set_value(gt[k]), FadeOut(thang[k - 1]), FadeIn(thang[k])] for k in range(1, 5)]
        self.canh("Multiply by M once for each month. ^A drops to seven and a half. ^Then further. ^And further. ^But each step is smaller. The numbers are settling.", *buoc)
        self.canh("At the steady state, one more month changes nothing. ^So M x equals x. ^Move everything to one side, and solve.",
                  r"~Mx = x", [r"(M - I)x = 0", r"\left\{\begin{aligned}-0.2a + 0.1b &= 0\\ 0.2a - 0.1b &= 0\end{aligned}\right.", ], td="Way 1: solve Mx = x")
        self.canh("^Both rows say the same thing: b is twice a. ^Together with the total of twelve, A has four thousand customers, and B has eight.",
                  r"b = 2a,\quad a + b = 12", [(r"a = 4,\quad b = 8", LUC), a.animate.set_value(4), FadeOut(thang[4])])
        m1 = Arrow([3.45, 0.55, 0], [4.35, 0.55, 0], buff=0, color=XANH, stroke_width=7)
        m2 = Arrow([4.35, -0.35, 0], [3.45, -0.35, 0], buff=0, color=DO, stroke_width=7)
        self.canh("The faster way uses no matrix at all. ^When nothing changes, the flow from A to B ^must balance the flow from B to A. ^One equation, and b is twice a.",
                  [*self.xoa(), m1, MathTex("0.2a", font_size=34, color=XANH).next_to(m1, UP, 0.08)], [m2, MathTex("0.1b", font_size=34, color=DO).next_to(m2, DOWN, 0.08), r"\text{out of A} = \text{into A}"],
                  [r"0.2a = 0.1b", (r"b = 2a \;\Rightarrow\; a = 4,\; b = 8", LUC)], td="Way 2: balance the flow")
        self.canh("^And notice: the starting numbers did not matter. Only the total did.", "#Any starting split settles here.", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 50, 0.24)
        self.canh("With three shops, the same idea works. ^Here is the matrix, for the same twelve thousand customers. Columns say from, rows say to. ^Look at row C. It loses half of c, and gains ten percent of {a|eigh} and of b. ^But a plus b is twelve minus c. So c is two.",
                  r"M = \begin{array}{c@{\;}c} & \begin{array}{ccc} \hspace{0.28em}A\hspace{0.28em} & \hspace{0.28em}B\hspace{0.28em} & \hspace{0.28em}C\hspace{0.28em} \end{array} \\ \begin{array}{c} A \\ B \\ C \end{array} & " + mt("0.7 0.1 0.3; 0.2 0.8 0.2; 0.1 0.1 0.5") + r" \end{array} \qquad a + b + c = 12", (r"\text{C:}\;\; 0.5c = 0.1a + 0.1b", CAM), (r"0.5c = 0.1(12 - c) \;\Rightarrow\; c = 2", CAM), td="Three shops")
        self.canh("^Now row A. It loses thirty percent, and gains ten percent of b and thirty percent of c. ^Replace b by ten minus a, and a is four. ^So b is six.",
                  (r"\text{A:}\;\; 0.3a = 0.1b + 0.3c", XANH), (r"0.3a = 0.1(10 - a) + 0.6 \;\Rightarrow\; a = 4", XANH), (r"(a,b,c) = (4,\,6,\,2)", LUC), nghi=0.9)
        self.nho([r"\text{Entry of } M: \text{ column = from, row = to}", r"\text{Each column of } M \text{ adds up to } 1", r"\text{After } n \text{ steps: } M^n x_0", r"\text{Steady state: } Mx = x, \text{ or inflow} = \text{outflow}"],
                 "To recap. ^Column is from, row is to. ^Each column of a Markov matrix adds up to one. ^After n steps, multiply by M to the n. ^And at the steady state, inflow equals outflow.")
        self.luyen([r"\text{A} \to \text{B}: 20\% \qquad \text{B} \to \text{A}: 10\% \qquad \text{B} \to \text{C}: 10\%", r"\text{C} \to \text{A}: 10\% \qquad \text{C} \to \text{B}: 30\%", r"\text{Total: } 1500"], "Write M from the arrows, then find the steady state.", "Your turn, with three shops. Write the matrix from the arrows, and then find the steady state for fifteen hundred customers.", 64)
