import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.12", ten="Markov chains: where do the customers end up?",
    bia=("Markov", "steady state", "inflow = outflow", r"M = " + mt("0.8 0.1; 0.2 0.9")),
    mo_ta="Two coffee shops trade customers every month. Build the Markov matrix, watch the numbers settle, and find the steady state two ways. Then do the same for three shops.",
    luyen="Each month 30% of A's customers move to B, and 10% of B's move to A. There are 800 in total. What is the steady state?", dap_an="0.3a = 0.1b and a + b = 800, so a = 200 and b = 600.",
    the="markov chain, transition matrix, steady state, application")


class Bai2_12(Bai):
    def construct(self):
        self.mo("Two coffee shops, 12,000 customers", [r"\text{Each month } 20\% \text{ of A's customers move to B,}", r"\text{and } 10\% \text{ of B's customers move to A.}"],
                "Two coffee shops share twelve thousand customers. Every month, twenty percent of A's customers switch to B, and ten percent of B's switch to A. Where does this settle?", 58)
        day, cao = -2.6, 0.42
        a = ValueTracker(9)
        cot_ = lambda x, v, m: Rectangle(width=1.5, height=max(v * cao, 0.02), stroke_width=0, fill_color=m, fill_opacity=0.85).move_to([x, day, 0], aligned_edge=DOWN)
        so = lambda x, v, m: MathTex(f"{v:.2f}", font_size=40, color=m).move_to([x, day + v * cao + 0.3, 0])
        A, B = always_redraw(lambda: cot_(2.6, a.get_value(), XANH)), always_redraw(lambda: cot_(5.2, 12 - a.get_value(), DO))
        sA, sB = always_redraw(lambda: so(2.6, a.get_value(), XANH)), always_redraw(lambda: so(5.2, 12 - a.get_value(), DO))
        ten = VGroup(chu("Shop A", 28, XANH).move_to([2.6, day - 0.35, 0]), chu("Shop B", 28, DO).move_to([5.2, day - 0.35, 0]), Line([1.5, day, 0], [6.3, day, 0], color=NHAT, stroke_width=3))
        thang = [chu(f"Month {k}", 30, NHAT).move_to([3.9, 2.75, 0]) for k in range(5)]
        self.canh("^Say A starts with nine thousand, and B with three. ^A keeps eighty percent, and gains ten percent of B. ^In matrix form, each column says where one shop's customers go.",
                  [FadeIn(A), FadeIn(B), FadeIn(sA), FadeIn(sB), ten, thang[0]], [r"a' = 0.8a + 0.1b", r"b' = 0.2a + 0.9b"], (r"M = " + mt("0.8 0.1; 0.2 0.9"), XANH), td="The Markov matrix")
        gt = [9]
        for _ in range(4):
            gt.append(0.8 * gt[-1] + 0.1 * (12 - gt[-1]))
        buoc = [lambda k=k: [a.animate.set_value(gt[k]), FadeOut(thang[k - 1]), FadeIn(thang[k])] for k in range(1, 5)]
        self.canh("Multiply by M once for each month. ^A drops to seven and a half. ^Then further. ^And further. ^But each step is smaller. The numbers are settling.", *buoc, td="Month by month")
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
        self.canh("With three shops, the same idea works. ^Here is the matrix, for the same twelve thousand customers. ^Look at C. It loses half of c, and gains ten percent of {a|eigh} and of b. ^But a plus b is twelve minus c. So c is two.",
                  r"M = " + mt("0.7 0.1 0.3; 0.2 0.8 0.2; 0.1 0.1 0.5") + r",\qquad a + b + c = 12", (r"\text{C:}\;\; 0.5c = 0.1a + 0.1b", CAM), (r"0.5c = 0.1(12 - c) \;\Rightarrow\; c = 2", CAM), td="Three shops")
        self.canh("^Now A. It loses thirty percent, and gains ten percent of b and thirty percent of c. ^Replace b by ten minus a, and a is four. ^So b is six.",
                  (r"\text{A:}\;\; 0.3a = 0.1b + 0.3c", XANH), (r"0.3a = 0.1(10 - a) + 0.6 \;\Rightarrow\; a = 4", XANH), (r"(a,b,c) = (4,\,6,\,2)", LUC), nghi=0.9)
        self.nho([r"\text{Each column of } M \text{ adds up to } 1", r"\text{After } n \text{ steps: } M^n x_0", r"\text{Steady state: } Mx = x, \text{ or inflow} = \text{outflow}"],
                 "To recap. ^Each column of a Markov matrix adds up to one. ^After n steps, multiply by M to the n. ^And at the steady state, inflow equals outflow.")
        self.luyen([r"\text{A} \to \text{B}: 30\% \qquad \text{B} \to \text{A}: 10\%", r"\text{Total: } 800"], "Find the steady state.", "Your turn. Thirty percent move from A to B, ten percent from B to A, and there are eight hundred customers. Find the steady state.", 64)
