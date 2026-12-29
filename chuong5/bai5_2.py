import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.2", ten="Find a linear map from the images of a basis",
    bia=("Two arrows", "tell you everything", "then compose maps", r"f(1,1),\; f(1,2) \;\Rightarrow\; f"),
    mo_ta="If you know where a basis goes, you know the whole linear map. Find one value, then the full formula by row reduction, then compose two maps, and add them.",
    luyen="f: R³ → R² with f(1, 0, 0) = (1, 2), f(1, 1, 0) = (3, 1), f(1, 1, 1) = (4, 4). Find f(x₁, x₂, x₃).", dap_an="f(e₂) = (3, 1) − (1, 2) = (2, −1) and f(e₃) = (4, 4) − (3, 1) = (1, 3), so f(x) = (x₁ + 2x₂ + x₃, 2x₁ − x₂ + 3x₃).",
    the="linear transformation, matrix of a linear map, composition")


class Bai5_2(Bai):
    def construct(self):
        self.mo("Find the linear map f", [r"f(1,1) = (3,1),\qquad f(1,2) = (4,3)", r"f(3,1) = \;?\qquad f(x_1,x_2) = \;?"],
                "We only know what f does to two vectors. Because f is linear, that is enough to know everything.", 78)
        self.bang(-6.3, 12.4, 2.3, 58, 0.3)
        self.canh("Start with one value. ^Write three, one using the two vectors we know. ^The two equations give a equals five, and b equals negative two.",
                  r"(3,1) = a(1,1) + b(1,2)", r"\left\{\begin{aligned}a + b &= 3\\ a + 2b &= 1\end{aligned}\right. \;\Rightarrow\; a = 5,\; b = -2", td="Way 1: one value")
        self.canh("^Linear means that f goes through sums and numbers. ^Five times three, one, minus two times four, three. ^That is seven, negative one.",
                  r"f(3,1) = 5f(1,1) - 2f(1,2)", r"= 5(3,1) - 2(4,3)", (r"= (7,-1)", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(x=0.9, rong=5.8, y=1.9)
        M = MaTran([r.split() for r in "1 1 3 1;1 2 4 3".split(";")], [-3.5, 0.7, 0], cot=1.2, hang=1.1, vach=2)
        t = VGroup(MathTex("x", font_size=40, color=NHAT).move_to((M.cho(0, 0) + M.cho(0, 1)) / 2 + UP * 0.95), MathTex("f(x)", font_size=40, color=NHAT).move_to((M.cho(0, 2) + M.cho(0, 3)) / 2 + UP * 0.95))
        self.canh("If you want the whole formula, use rows. ^Input on the left, output on the right. ^Row operations keep every row true, because f is linear. ^Row two minus row one. ^Row one minus row two.",
                  [M, t], None, self.khu(M, 1, "R_2-R_1", "0 1 1 2"), self.khu(M, 0, "R_1-R_2", "1 0 2 -1"), td="Way 2: the whole formula")
        self.canh("^Now read it: f of {e₁|e one} is two, negative one. And f of {e₂|e two} is one, two. ^So here is the formula. ^Check three, one: seven, negative one.",
                  [(r"f(e_1) = (2,-1)", XANH), (r"f(e_2) = (1,2)", DO)], [(r"f(x_1,x_2) =", LUC), (r"(2x_1 + x_2,\; -x_1 + 2x_2)", LUC)], r"f(3,1) = (7,-1)\ \checkmark", nghi=0.9)
        self.het_hinh()
        self.bang_rong()
        self.canh("Now compose. ^Take a second map g. ^f after g means g acts first, then f.",
                  r"g(x_1,x_2) = (x_1 - x_2,\; x_1)", r"(f\circ g)(x) = f(g(x))", td="Composition")
        self.canh("^For one vector, just do two steps. One, two goes to negative one, one, ^and then to negative one, three.",
                  r"(1,2) \xrightarrow{\;g\;} (-1,1)", (r"(-1,1) \xrightarrow{\;f\;} (-1,3)", LUC))
        self.canh("^For the whole map, multiply the matrices, in the same order as the letters. ^And the order matters: G F is a different matrix.",
                  r"~FG = " + mt("2 1; -1 2") + mt("1 -1; 1 0") + r" = " + mt("3 -2; 1 1"), (r"GF = " + mt("3 -1; 2 1") + r" \neq FG", DO), nghi=0.9)
        self.canh("Sums are simpler. ^f plus two g: just add the outputs, with their numbers. ^At one, two: f gives four, three, and g gives negative one, one. ^So the answer is two, five. ^And its matrix is F plus {2G|two G}.",
                  r"~(f + 2g)(x) = f(x) + 2g(x)", r"f(1,2) = (4,3),\qquad g(1,2) = (-1,1)", (r"(f+2g)(1,2) = (4,3) + 2(-1,1) = (2,5)", LUC), (r"F + 2G = " + mt("2 1; -1 2") + "+" + mt("2 -2; 2 0") + "=" + mt("4 -1; 1 2"), XANH), td="Sums of maps", nghi=0.9)
        self.nho([r"\text{A basis and its images determine } f", r"[\,\text{inputs} \mid \text{outputs}\,] \to [\,I \mid \text{images of } e_1, e_2\,]", r"f\circ g \;\text{ has matrix }\; FG\; (g \text{ first})"],
                 "To recap. ^The images of a basis determine the map. ^Put inputs and outputs in rows, and reduce. ^And f after g has the matrix F times G.")
        self.luyen([r"f(1,0,0) = (1,2)", r"f(1,1,0) = (3,1)", r"f(1,1,1) = (4,4)"], "Find the formula of f.", "Your turn, from space to the plane. Find the formula of f.", 84)
