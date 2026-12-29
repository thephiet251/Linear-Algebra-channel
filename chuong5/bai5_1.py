import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.1", ten="Kernel and image of a linear map",
    bia=("Kernel and", "image", "what vanishes, what remains", r"\dim\ker f + \dim\mathrm{im}\,f = n"),
    mo_ta="What does a linear map send to zero, and what can it reach? See the kernel and the image, test vectors with a parameter, and get both dimensions from one rank. Then an image question in three dimensions: solve two equations, test the third.",
    luyen="f(x) = (x₁ + 2x₂ + x₄, 2x₁ + 4x₂ + x₃ + x₄, 3x₁ + 6x₂ + x₃ + 2x₄). Find the dimensions of the kernel and the image, and m so that (1, 1, m) is in the image.", dap_an="Row three is row one plus row two, so the rank is 2: dim im f = 2 and dim ker f = 4 − 2 = 2. The kernel is spanned by (−2, 1, 0, 0) and (−1, 0, 1, 1). And m = 1 + 1 = 2.",
    the="linear transformation, kernel, image, rank nullity theorem")


class Bai5_1(Bai):
    def construct(self):
        self.mo("What vanishes? What can be reached?", [r"f(x_1,x_2) = (x_1 + 2x_2,\; -x_1 - 2x_2)", r"(m,1) \in \ker f \,?\qquad (3,m) \in \mathrm{im}\,f \,?"],
                "A linear map moves the whole plane. Two questions: which vectors go to zero, and which vectors can come out?", 68)
        P = Phang(goc=(3.6, 0), u=0.45, x=(-6, 6), y=(-6, 6), ten=("x_1", "x_2"))
        A = ((1, 2), (-1, -2))
        g = P.luoi(n=2, day=3, dam=0.6)
        k = P.vec(-2, 1, DO, day=7)
        self.canh("Watch what this map does. ^Here is the grid, and one special vector. ^Everything collapses onto a single line, and the red vector disappears.",
                  [P.hinh, g, k], lambda: [Transform(g, P.luoi(A, n=2, day=5, dam=0.9)), k.animate.scale(0.01, about_point=P.p(0, 0)).set_opacity(0)], td="See it", nghi=0.8, lau=2.2)
        self.canh("^The kernel is everything that is sent to zero. ^The image is everything that comes out: here, this line.",
                  [(r"\ker f = \{x : f(x) = 0\}", DO), P.thang(-2, 1, DO)], (r"\mathrm{im}\,f = \{f(x)\}", XANH))
        self.canh("Kernel question: ^just plug it in, and ask for zero. ^m plus two is zero, so m is negative two.",
                  r"~f(m,1) = (m+2,\; -m-2)", (r"m + 2 = 0 \;\Rightarrow\; m = -2", DO), td="Test the kernel")
        self.canh("Image question: can f of x equal three, m? ^The second output is always the opposite of the first. ^So m must be negative three.",
                  r"~\text{outputs look like } (t, -t)", (r"(3,m) \in \mathrm{im}\,f \;\Rightarrow\; m = -3", XANH), td="Test the image", nghi=0.8)
        self.het_hinh()
        self.bang(x=0.7, rong=6.0, y=1.75)
        self.canh("Now a bigger one, from three dimensions to two. ^Find the dimension of the kernel and of the image.",
                  FadeIn(MathTex(r"f(x_1,x_2,x_3) = (x_1 + x_2 - 2x_3,\;\; 2x_1 - x_2 - x_3)", font_size=54).move_to([-6.3, 2.5, 0], aligned_edge=LEFT)), td="One rank, two dimensions")
        M = MaTran([r.split() for r in "1 1 -2;2 -1 -1".split(";")], [-3.7, 0.7, 0], cot=1.25, hang=1.1, vach=0)
        self.canh("^Write the coefficients as a matrix. ^One step, and we see two pivots. The rank is two.",
                  M, self.khu(M, 1, "R_2-2R_1", "0 -3 3"))
        self.canh("^The image has dimension two. That is all of {R²|R two}, so f is onto. ^The kernel gets whatever is left: three minus two is one.",
                  (r"\dim\mathrm{im}\,f = r(A) = 2", XANH), (r"\dim\ker f = 3 - 2 = 1", DO))
        self.canh("^Is m, two, two in the kernel? Row two says yes for the last two entries. ^Row one: m plus two minus four is zero. So m is two.",
                  r"(m,2,2):\;\; -3\cdot2 + 3\cdot2 = 0\ \checkmark", (r"m + 2 - 4 = 0 \;\Rightarrow\; m = 2", LUC), nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.32)
        self.canh("One more image question, from two dimensions to three. ^For which m can this vector come out? ^Three equations, but only two unknowns. ^Solve the two easiest: {x₂|x two} is one, and {x₁|x one} is two. ^The third equation is a test. It gives three, so m is three.",
                  r"f(x_1,x_2) = (x_1 + x_2,\;\; x_1 + 2x_2,\;\; 2x_1 - x_2)", r"(3,4,m) \in \mathrm{im}\,f \,?", (r"x_1 + x_2 = 3,\quad x_1 + 2x_2 = 4 \;\Rightarrow\; x_2 = 1,\; x_1 = 2", XANH), (r"m = 2\cdot2 - 1 = 3", LUC), td="Solve two, test the third", nghi=0.9)
        self.nho([r"x \in \ker f:\; \text{plug in and get } 0", r"y \in \mathrm{im}\,f:\; \text{the system } f(x) = y \text{ has a solution}", r"\dim\ker f + \dim\mathrm{im}\,f = n,\quad \dim\mathrm{im}\,f = r(A)"],
                 "To recap. ^For the kernel, plug in and get zero. ^For the image, a system must have a solution. ^And find only the rank. The other dimension is a subtraction.")
        self.luyen([r"A = " + mt("1 2 0 1; 2 4 1 1; 3 6 1 2") + r",\qquad f(x) = Ax", r"(1,1,m) \in \mathrm{im}\,f \,?"], "Find both dimensions, and m.", "Your turn, from four dimensions to three. What are the dimensions of the kernel and the image? And for which m is this vector in the image?", 72)
