import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="4.2", ten="Orthogonal complement in a weighted inner product",
    bia=("Orthogonal", "complement", "one product, all zeros", r"\dim F^\perp = n - \dim F"),
    mo_ta="What the orthogonal complement F⊥ is, its dimension, and the m that puts a vector in it. Put a basis of F in rows, multiply by the matrix G and by the column u, and set every entry to zero. The same product works for a span, for an equation, with weights and with mixed terms.",
    luyen="With (x, y) = x₁y₁ + 2x₂y₂ + x₃y₃ + 2x₄y₄ and F: x₁ + 2x₂ = 0, x₃ − 2x₄ = 0, find dim F⊥, and m, k so that (3, m, 2, k) is in F⊥.", dap_an="Two independent equations, so dim F = 2 and dim F⊥ = 2. A basis of F is (−2, 1, 0, 0), (0, 0, 2, 1). Rows times G times u gives −6 + 2m = 0 and 4 + 2k = 0. So m = 3 and k = −2.",
    the="orthogonal complement, inner product, euclidean space, dimension")


class Bai4_2(Bai):
    def construct(self):
        self.mo("Which vectors are orthogonal to all of F?", [r"(x,y) = 2x_1y_1 + x_2y_2 + x_3y_3", r"F = \mathrm{span}\{(1,1,0),\,(0,1,1)\},\quad u = (1,-2,m)", r"\dim F^\perp = \;?\qquad u \in F^\perp \text{ for } m = \;?"],
                "The orthogonal complement of F contains every vector that is orthogonal to all of F. Here the inner product has weights, so be careful.", 60)

        # ----- 1. Phần bù vuông góc là gì -----
        self.bang(-6.3, 7.0, 2.3, 50, 0.4)
        K = KhongGian(goc=(3.9, -0.3), u=1.0, truc=2.1)
        F_ = K.mat((1, 1, 0), (0, 1, 1), 1.0)
        thang = Line(K.p(0.95, -1.9, 1.9), K.p(-0.95, 1.9, -1.9), color=LUC, stroke_width=5).set_z_index(-3)
        self.canh("F is the span of two vectors. ^They are independent, so F is a plane. ^A vector is in the orthogonal complement if its inner product with every vector of F is zero. ^All these vectors together form a line. We write F, with this small symbol, perp. ^As in the last lesson, it may not look perpendicular, because our inner product is not the usual one.",
                  [K.hinh, F_, K.vec((1, 1, 0), XANH, "f_1"), K.vec((0, 1, 1), DO, "f_2"), (r"F:\; \text{a plane}", XANH)], r"u \in F^\perp \iff (u,f) = 0 \;\text{ for all } f \in F", [Create(thang), FadeIn(MathTex(r"F^\perp", font_size=40, color=LUC).move_to(K.p(-0.95, 1.9, -1.9) + np.array([0.05, 0.4, 0]))), (r"F^\perp:\; \text{a line}", LUC)], None, td="What is the orthogonal complement?", nghi=0.9)
        self.canh("The dimension comes first, because it needs no inner product at all. ^The two dimensions always add up to n, the dimension of the whole space. ^Here, F has dimension two. So the complement has dimension three minus two: one.",
                  (r"~\dim F + \dim F^\perp = n", CAM), (r"\dim F^\perp = 3 - 2 = 1", LUC), td="Dimension first", nghi=0.9)
        self.het_hinh()

        # ----- 2. F là span: hàng · G · cột -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("Now find the number m. ^F has infinitely many vectors, but you only need to test two of them. Every f is a combination of {f₁|f one} and {f₂|f two}. ^So if both products are zero, all the others are zero too. ^And from the last lesson, each product is a row, times G, times a column.",
                  r"f = a f_1 + b f_2 \;\Rightarrow\; (f,u) = a\,(f_1,u) + b\,(f_2,u)", (r"u \in F^\perp \iff (f_1,u) = 0 \;\text{ and }\; (f_2,u) = 0", LUC), (r"(f_1,u) = f_1^T\,G\,u,\qquad (f_2,u) = f_2^T\,G\,u", CAM), td="Kind 1: F is a span", nghi=0.8)
        self.het_hinh()
        y0 = 0.8
        R = MaTran([["1", "1", "0"], ["0", "1", "1"]], [-4.4, y0, 0], cot=0.8, hang=0.9, vach=0)
        G = MaTran([["2", "0", "0"], ["0", "1", "0"], ["0", "0", "1"]], [-0.95, y0, 0], cot=0.8, hang=0.9, vach=0)
        U = MaTran([["1"], ["-2"], ["m"]], [1.6, y0, 0], hang=0.9, vach=0)
        KQ = MaTran([["0"], ["m-2"]], [4.6, y0, 0], cot=1.5, hang=0.9, vach=0)
        for M_, c_ in ((G, MUC), (U, TIM), (KQ, LUC)):
            VGroup(*[o for h in M_.o for o in h]).set_color(c_)
        chu = lambda t, x, y, m, f=40: MathTex(t, font_size=f, color=m).move_to([x, y, 0])
        nh = VGroup(chu("f_1", -6.35, R.cho(0, 0)[1], XANH), chu("f_2", -6.35, R.cho(1, 0)[1], DO))
        self.bang(-6.3, 12.4, -1.4, 50, 0.32)
        self.canh("So do both at once, with one product. ^Put {f₁|f one} and {f₂|f two} in rows. ^Then G, with the weights two, one, one. ^Then u, as a column. ^Multiply from the left. The rows times G are numbers only: two, one, zero, and zero, one, one. ^Then multiply by u. The first row gives two minus two: zero. ^The second row gives negative two plus m. ^These entries are the inner products of u with {f₁|f one} and {f₂|f two}. Both must be zero, so m is two.",
                  [FadeIn(R), FadeIn(nh)], [FadeIn(G), FadeIn(chu("G", -0.95, y0 + 1.7, MUC))], [FadeIn(U), FadeIn(chu("u", 1.6, y0 + 1.7, TIM))], r"= " + mt("2 1 0; 0 1 1") + cot(1, -2, "m"), [FadeIn(chu("=", 2.95, y0, MUC, 56)), FadeIn(KQ.ngoac), FadeIn(KQ.o[0][0])], FadeIn(KQ.o[1][0]),
                  [FadeIn(chu("(f_1,u)", 6.2, KQ.cho(0, 0)[1], XANH, 36)), FadeIn(chu("(f_2,u)", 6.2, KQ.cho(1, 0)[1], DO, 36)), FadeIn(chu(r"m - 2 = 0 \;\Rightarrow\; m = 2", 2.6, -2.2, LUC, 54))], td="Rows × G × column = 0", nghi=1, lau=1.1)
        self.het_hinh()

        # ----- 3. F cho bằng phương trình -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.36)
        self.canh("In the second kind, F is given by an equation. ^Same inner product. For which m is u in the complement? ^F is a plane again, so the complement is a line. ^First, find a basis of F. The free variables are {x₂|x two} and {x₃|x three}. ^Set one, zero, and then zero, one.",
                  r"F:\;\; x_1 + x_2 - 2x_3 = 0,\quad u = (1, 2, m)", r"\dim F = 3 - 1 = 2,\quad \dim F^\perp = 1", (r"x_1 = -x_2 + 2x_3", CAM), (r"b_1 = (-1,1,0),\quad b_2 = (2,0,1)", CAM), td="Kind 2: F is given by an equation", nghi=0.9)
        self.canh("Then it is the same product. ^The basis in rows, times G, times u. ^Rows times G: negative two, one, zero, and four, zero, one. ^Times u: negative two plus two is zero, and four plus m. ^Both entries must be zero. So m is negative four.",
                  r"~" + mt("-1 1 0; 2 0 1") + mt("2 0 0; 0 1 0; 0 0 1") + cot(1, 2, "m"), r"= " + mt("-2 1 0; 4 0 1") + cot(1, 2, "m") + r" = " + cot("0", "4 + m"), None, (r"4 + m = 0 \;\Rightarrow\; m = -4", LUC), td="The same product", nghi=1)

        # ----- 4. Có số hạng chéo -----
        self.canh("With mixed terms, only G changes. ^Take the inner product from the last lesson. ^F has the equation {x₁|x one}, minus {3x₂|three x two}, plus {7x₃|seven x three}, equals zero. ^So {x₁|x one} is {3x₂|three x two} minus {7x₃|seven x three}, and here is a basis.",
                  r"~G = " + mt("2 1 0; 1 2 -1; 0 -1 3") + r",\quad u = (1,-1,m)", r"F:\;\; x_1 - 3x_2 + 7x_3 = 0", (r"b_1 = (3,1,0),\quad b_2 = (-7,0,1)", CAM), td="With mixed terms", nghi=0.8)
        self.canh("^Rows, times G, times the column. ^Rows times G gives seven, five, negative one, and negative fourteen, negative eight, three. ^Times u: the entries are two minus m, and negative six plus {3m|three m}. ^Both are zero when m is two. ^If the two entries asked for different values, no m would work.",
                  r"~" + mt("3 1 0; -7 0 1") + mt("2 1 0; 1 2 -1; 0 -1 3") + cot(1, -1, "m"), r"= " + mt("7 5 -1; -14 -8 3") + cot(1, -1, "m") + r" = " + cot("2 - m", "-6 + 3m"), None, (r"2 - m = 0,\;\; -6 + 3m = 0 \;\Rightarrow\; m = 2", LUC), None, nghi=1)
        self.het_hinh()

        # ----- Tóm tắt -----
        self.bang(-6.3, 12.4, 2.3, 50, 0.42)
        self.canh("Here is the summary. ^First, get vectors that span F. In a span, they are given. For equations, use the free variables. ^Put them in the rows of a matrix. Multiply by G, and by the column u. ^Every entry is an inner product, and every entry must be zero. ^The dimension of the complement is n minus the dimension of F.",
                  (r"\text{span: given vectors} \qquad \text{equations: free variables} \to \text{basis}", CAM), (r"\big[\,\text{vectors of } F \text{ in rows}\,\big]\;G\;u = 0", LUC), r"\text{each entry} = (f_i,\,u)", (r"\dim F^\perp = n - \dim F", XANH), td="Summary", nghi=1.1)
        self.nho([r"\dim F + \dim F^\perp = n", r"\text{Test only the vectors that span } F", r"[\text{rows of } F]\; G\; u = 0", r"\text{Equation: find a basis first}"],
                 "To recap. ^The dimensions add up to n. ^Test only the vectors that span F. ^Do it in one product: rows, times G, times the column u, equals zero. ^If F is given by an equation, find a basis first.")
        self.luyen([r"(x,y) = x_1y_1 + 2x_2y_2 + x_3y_3 + 2x_4y_4", r"F:\; x_1 + 2x_2 = 0,\;\; x_3 - 2x_4 = 0", r"\dim F^\perp = \;?\qquad u = (3,m,2,k) \in F^\perp \,?"], "Find the dimension, then m and k.", "Your turn, in four dimensions, with two equations. Find the dimension of the orthogonal complement. Then find m and k, so that u is in it.", 66)
