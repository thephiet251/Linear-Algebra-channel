import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.1", ten="Linear independence and linear combinations",
    bia=("Dependent or", "independent?", "one elimination, two answers", r"v = au_1 + bu_2 + cu_3 \;?"),
    mo_ta="Are three vectors independent? Is v a combination of them? See the meaning in a picture, answer both questions with one elimination, and read the coefficients from the RREF. Then the determinant test, a parameter, and vectors given without any numbers.",
    luyen="u₁ = (1, 1, 0, 2), u₂ = (0, 1, 1, 1), u₃ = (2, 1, −1, 3). Are they independent? For which m is v = (1, 3, 2, m) a combination of them?", dap_an="No: u₃ = 2u₁ − u₂. The first three entries force v = u₁ + 2u₂, so the last entry must be 2 + 2 = 4: m = 4.",
    the="linear independence, linear combination, span, vector space")


class Bai3_1(Bai):
    def construct(self):
        self.mo("Two questions about three vectors", [r"u_1 = (1,2,1),\;\; u_2 = (2,3,4),\;\; u_3 = (1,1,3)", r"v = (1,0,5)", "#Are they independent?  Is v a combination of them?"],
                "Three vectors in space. Are they independent? And can you build v out of them?", 64)
        K = KhongGian(goc=(3.4, -1.5), u=0.85, truc=3.1)
        u1, u2, u3 = K.vec((1, 2, 1), XANH, "u_1"), K.vec((2, 3, 4), DO, "u_2"), K.vec((1, 1, 3), CAM, "u_3")
        self.bang(rong=6.6, y=2.3, co=50, buff=0.4)
        ngoai = VGroup(K.net((1.9, -0.6, 1.7), (0.4, 0, 2)), K.vec((1.9, -0.6, 1.7), LUC, "w"))
        self.canh("What does independent mean? ^Take {u₁|u one} and {u₂|u two}. ^All their combinations fill a plane. ^If a third vector leaves this plane, the three are independent. You cannot build it from the other two. ^But if it lies inside the plane, it is a combination of the other two. Then the three are dependent.",
                  [K.hinh, u1, u2], K.mat((1, 2, 1), (2, 3, 4), 1.3), [ngoai, ("#Outside the plane: independent", LUC)], [FadeOut(ngoai), u3, ("#Inside the plane: dependent", DO)], td="What it means", nghi=0.8)
        self.canh("^To test this with numbers, look for a combination that gives zero. ^If the only way is a, b and c all zero, the vectors are independent. ^If there is another way, they are dependent.",
                  r"~a\,u_1 + b\,u_2 + c\,u_3 = 0", (r"\text{only } a=b=c=0:\;\text{ independent}", LUC), (r"\text{another solution: } \text{dependent}", DO), td="The test with numbers", nghi=0.8)
        self.het_hinh()

        # ----- Cách 1: một lần khử, đọc cả hai câu -----
        M = MaTran([r.split() for r in "1 2 1 1;2 3 1 0;1 4 3 5".split(";")], [-3.9, 0.6, 0], cot=1.1, hang=1.05)
        t = VGroup(*[MathTex(x, font_size=40, color=m).move_to(M.cho(0, j) + UP * 0.95) for j, (x, m) in enumerate((("u_1", XANH), ("u_2", DO), ("u_3", CAM), ("v", LUC)))])
        self.canh("Both questions are linear systems with the same left side. So solve them together. ^Put the vectors in columns, with v on the right. ^Row two minus twice row one. ^Row three minus row one. ^Then row three plus twice row two. The last row is zero.",
                  [M, t], self.khu(M, 1, "R_2-2R_1", "0 -1 -1 -2"), self.khu(M, 2, "R_3-R_1", "0 2 2 4"), self.khu(M, 2, "R_3+2R_2", "0 0 0 0"), td="Way 1: one elimination")
        self.bang(x=1.0, rong=5.8, y=2.3, co=48, buff=0.32)
        self.canh("^Two pivots, for three vectors. Column three has no pivot, so c is free, and the vectors are dependent. ^On the right, there is no contradiction. So v is a combination.",
                  lambda: [FadeOut(M.nhan), M.tru(0, 0), M.tru(1, 1), ("#No pivot for c: dependent", DO)], ("#v is a combination", LUC), nghi=0.7)
        self.canh("To find the numbers, go on to the reduced form. ^Row one plus twice row two. ^Then change the sign of row two.",
                  lambda: [*self.xoa(), *self.khu(M, 0, "R_1+2R_2", "1 0 -1 -3")()], self.khu(M, 1, "-R_2", "0 1 1 2"), td="Find the coefficients", nghi=0.5)
        o_cot = lambda k, m: SurroundingRectangle(VGroup(*[M.o[r][k] for r in range(3)]), color=m, buff=0.12, stroke_width=4)
        hang = lambda r, k: VGroup(*[SurroundingRectangle(M.o[r][c], color=XANH, buff=0.1, stroke_width=4) for c in (0, 1, k)])
        nay = [None]

        def doc_hang(r, k, tex):
            def chay():
                cu, nay[0] = nay[0], hang(r, k)
                return ([FadeOut(cu)] if cu else []) + [Create(nay[0]), tex]
            return chay
        self.canh("How do we build {u₃|u three} from {u₁|u one} and {u₂|u two}? ^We need a times {u₁|u one}, plus b times {u₂|u two}, equal to {u₃|u three}. ^That is a system, and it is already solved. The first two columns are the coefficients of a and b, and column three is the right side. ^Row one: one a, plus zero b, is negative one. So a is negative one. ^Row two: zero a, plus one b, is one. So b is one. ^So {u₃|u three} is negative {u₁|u one}, plus {u₂|u two}.",
                  (r"a\,u_1 + b\,u_2 = u_3 \;?", CAM), lambda: [FadeOut(M.nhan), Create(o_cot(2, CAM))], doc_hang(0, 2, r"1a + 0b = -1 \;\Rightarrow\; a = -1"), doc_hang(1, 2, r"0a + 1b = 1 \;\Rightarrow\; b = 1"),
                  lambda: [FadeOut(nay[0]), (r"u_3 = -u_1 + u_2", CAM)], td="Find the coefficients", nghi=0.8)
        N0 = MaTran([r.split() for r in "1 2 1;2 3 1;1 4 3".split(";")], [-3.9, 0.6, 0], cot=1.1, hang=1.05, vach=2)
        t0 = VGroup(*[MathTex(x, font_size=40, color=m).move_to(N0.cho(0, j) + UP * 0.95) for j, (x, m) in enumerate((("u_1", XANH), ("u_2", DO), ("u_3", CAM)))])
        cu = [m for m in self.mobjects if m.z_index > -10 and m is not self.td and m not in self.dong]
        self.canh("But we changed the rows. Why are a and b still right? ^Go back to the start. Each row is an equation in a and b. ^Row one: a plus {2b|two b} is one. ^Row two: {2a|two a} plus {3b|three b} is one. ^Row two minus twice row one is just one equation minus twice the other: negative b is negative one. ^The same a and b still work. And you can add the row back, so no solution is lost, and none is added. ^The columns change. But the link between them does not: column three is always negative column one, plus column two.",
                  [*[FadeOut(m) for m in cu], *self.xoa(), N0, t0], r"R_1:\;\; a + 2b = 1", r"R_2:\;\; 2a + 3b = 1", [self.khu(N0, 1, "R_2-2R_1", "0 -1 -1"), (r"R_2 - 2R_1:\;\; -b = -1", XANH)], (r"\text{same solutions } a, b", LUC),
                  (r"\text{always: } u_3 = -u_1 + u_2", CAM), td="Why row moves are safe", nghi=0.8)
        self.canh("^Quick check with the numbers: {u₂|u two} minus {u₁|u one} gives one, one, three. Correct. ^For v, use the last column in the same way: a is negative three, and b is two. ^So v is negative three {u₁|u one}, plus two {u₂|u two}.",
                  lambda: [FadeOut(N0), FadeOut(N0.nhan), FadeOut(t0), *[FadeIn(m) for m in cu], *self.xoa(), (r"(2,3,4) - (1,2,1) = (1,1,3)\ \checkmark", LUC)], lambda: [Create(o_cot(3, LUC)), *self.xoa(), (r"u_3 = -u_1 + u_2", CAM), r"\text{column } v:\;\; a = -3,\;\; b = 2"], (r"v = -3u_1 + 2u_2", LUC), td="Check, then the same for v", nghi=0.8)
        self.canh("^Since c is free, call it t. Then a is t minus three, and b is two minus t. ^So there are infinitely many ways to build v. With t equal to zero, you get the one above.",
                  r"c = t:\;\; a = -3 + t,\;\; b = 2 - t", (r"v = (-3+t)u_1 + (2-t)u_2 + t\,u_3", XANH), td="How many ways?", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.2, 56, 0.45)
        self.canh("A common mistake. ^Look at our three vectors. No two of them are parallel. ^That does not make them independent. ^{u₃|u three} is still {u₂|u two} minus {u₁|u one}. Checking pairs is not enough. You must test all three together.",
                  r"u_1 = (1,2,1),\;\; u_2 = (2,3,4),\;\; u_3 = (1,1,3)", sai("#No two are parallel, so independent"), (r"u_3 = u_2 - u_1", LUC), td="Pairs are not enough", nghi=0.8)
        self.het_hinh()

        # ----- Tóm tắt kỹ thuật: cột, ERO, REF, rank -----
        self.bang(-6.3, 12.4, 2.3, 54, 0.42)
        self.canh("So here is the full technique, for any set of n vectors. ^Step one: put the vectors in the columns of a matrix A, one column for each vector. ^Step two: use elementary row operations, until you reach row echelon form. You don't need the reduced form. ^Step three: count the pivots. That number is the rank of A. ^Then compare the rank with n, the number of vectors.",
                  r"\text{1. Columns: } A = \left[\,u_1 \;\; u_2 \;\; \cdots \;\; u_n\,\right]", (r"\text{2. ERO: } A \;\longrightarrow\; \text{REF}", XANH), (r"\text{3. } r(A) = \text{number of pivots in the REF}", CAM), (r"\text{Compare } r(A) \text{ with } n = \text{number of vectors}", TIM), td="Summary: the independence test", nghi=0.8)
        self.het_hinh()
        P1 = MaTran([r.split() for r in r"\blacksquare * *;0 \blacksquare *;0 0 \blacksquare;0 0 0".split(";")], [-3.7, 0.75, 0], cot=1.05, hang=0.85, vach=0, mau=(MUC,) * 4)
        P2 = MaTran([r.split() for r in r"\blacksquare * *;0 \blacksquare *;0 0 0;0 0 0".split(";")], [3.3, 0.75, 0], cot=1.05, hang=0.85, vach=0, mau=(MUC,) * 4)
        duoi = lambda x, *d: VGroup(*[MathTex(a, font_size=46, color=m) if a[0] != "#" else chu(a[1:], 34, m, dam=True) for a, m in d]).arrange(DOWN, buff=0.28).move_to([x, -2.1, 0])
        self.canh("Here are the two possible pictures, for three vectors. ^On the left, every column has a pivot. ^The rank is three, equal to the number of vectors. So a, b and c must all be zero: the set is independent. ^On the right, column three has no pivot. ^The rank is two, less than three. There is a free variable, so the set is dependent. ^And the column with no pivot shows which vector is a combination of the ones before it.",
                  [P1, *[FadeIn(P1.tru(a, a)) for a in range(3)]], FadeIn(duoi(-3.7, (r"r(A) = 3 = n", MUC), ("#INDEPENDENT", LUC))), [P2, *[FadeIn(P2.tru(a, a)) for a in range(2)]], FadeIn(duoi(3.3, (r"r(A) = 2 < n = 3", MUC), ("#DEPENDENT", DO))),
                  Create(SurroundingRectangle(VGroup(*[P2.o[a][2] for a in range(4)]), color=DO, buff=0.16, stroke_width=4)), td="Read the REF", nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.42)
        self.canh("^In our example, the rank was two, for three vectors. Dependent. ^And one shortcut: the rank is never larger than the number of rows. ^So four vectors in three dimensions are always dependent. No computation needed.",
                  (r"r(A) = 2 < 3 \;\Rightarrow\; u_1, u_2, u_3 \text{ are dependent}", DO), r"r(A) \le \text{number of rows}", (r"\text{4 vectors in } \mathbb{R}^3:\;\; r(A) \le 3 < 4 \;\Rightarrow\; \text{dependent}", DO), td="Use the rank", nghi=0.8)
        self.het_hinh()

        # ----- Cách 2: định thức và véctơ pháp tuyến -----
        D = dt([[1, 2, 1], [2, 3, 1], [1, 4, 3]], [-4.0, 0.5, 0], cot=1.1, hang=1.05)
        self.bang(x=0.6, rong=6.2, y=1.6, co=52, buff=0.4)
        self.canh("If you have three vectors in three dimensions, and you only need yes or no, use the determinant. ^Same columns. ^Row two minus twice row one, and row three minus row one. ^The two by two that is left gives negative two plus two. Zero. ^The volume is zero, so the vectors are flat: dependent.",
                  D, [self.khu(D, 1, "R_2-2R_1", "0 -1 -1"), lambda: self.khu(D, 2, "R_3-R_1", "0 2 2")()[1:]], [FadeIn(D.tru(0, 0)), r"\det = (-1)\cdot2 - (-1)\cdot2 = 0"], (r"\det = 0 \;\Rightarrow\; \text{dependent}", DO), td="Way 2: the determinant", nghi=0.8)
        self.het_hinh()
        self.bang(rong=7.2, y=2.3, co=48, buff=0.4)
        K = KhongGian(goc=(4.0, -1.6), u=0.72, truc=3.0)
        d, e = np.array([1, 0, 5.0]), np.array([-0.358, -0.931, 0.0716])
        mat = Polygon(*[K.p(*(a * d + b * e)) for a, b in ((-0.3, -3.6), (1.12, -3.6), (1.12, 2.4), (-0.3, 2.4))], stroke_color=XANH, stroke_width=2, fill_color=XANH, fill_opacity=0.18).set_z_index(-4)
        self.canh("^Now suppose you must test many vectors v. ^One normal vector of the plane is enough. Take the cross product of {u₁|u one} and {u₂|u two}: five, negative two, negative one. ^A vector is in the plane exactly when its dot product with n is zero. ^For v: five, minus zero, minus five. Zero. So v is a combination. ^For one, one, one, you get two. So this one is not.",
                  [K.hinh, mat, K.vec((1, 2, 1), XANH, "u_1"), K.vec((2, 3, 4), DO, "u_2")], r"n = u_1\times u_2 = (5,-2,-1)", (r"x \in \text{plane} \iff 5x_1 - 2x_2 - x_3 = 0", XANH),
                  [(r"v = (1,0,5):\;\; 5 - 0 - 5 = 0\ \checkmark", LUC), K.vec((1, 0, 5), LUC, "v")], (r"(1,1,1):\;\; 5 - 2 - 1 = 2 \neq 0", DO), td="Many vectors v? Use a normal vector", nghi=0.9)
        self.het_hinh()

        # ----- Tham số -----
        E = dt([[1, 2, 1], [2, "m", 1], [1, 4, 3]], [-4.0, 0.3, 0], cot=1.3, hang=1.05)
        self.bang(x=0.6, rong=6.2, y=1.6, co=52, buff=0.4)
        self.canh("With a parameter, the determinant is the best tool. ^Replace the three in {u₂|u two} by m. For which m are the vectors dependent? ^Clear the first column, exactly as before. ^What is left is two times m minus four, plus two. That is {2m|two m} minus six. ^So they are dependent only when m is three, which was our first example. ^For any other m, they are independent.",
                  [E, FadeIn(MathTex(r"u_1 = (1,2,1),\;\; u_2 = (2,m,4),\;\; u_3 = (1,1,3)", font_size=46).move_to([-6.3, 2.35, 0], aligned_edge=LEFT))], [self.khu(E, 1, "R_2-2R_1", "0 m-4 -1"), lambda: self.khu(E, 2, "R_3-R_1", "0 2 2")()[1:]],
                  [FadeIn(E.tru(0, 0)), r"\det = 2(m-4) + 2 = 2m - 6"], (r"\text{dependent} \iff m = 3", DO), (r"m \neq 3:\;\text{ independent}", LUC), td="With a parameter", nghi=0.8)
        self.het_hinh()

        # ----- Không có số -----
        G = dt([[1, 0, 1], [1, 1, 0], [0, 1, 1]], [-3.9, -0.35, 0], cot=1.35, hang=1.05)
        self.bang(x=0.6, rong=6.2, y=1.6, co=52, buff=0.4)
        cot_ = VGroup(*[MathTex(x, font_size=34, color=NHAT).move_to(G.cho(0, k) + UP * 0.95) for k, x in enumerate(("u+v", "v+w", "w+u"))])
        self.canh("Sometimes there are no numbers at all. ^Suppose u, v and w are independent. What about these three sums? ^Write their coordinates in u, v, w, as columns. The first sum is one u, one v, zero w. ^Row two minus row one. ^Expand along the first column: one plus one is two. ^Not zero, so the sums are independent.",
                  FadeIn(MathTex(r"u,v,w \text{ independent.}\quad u+v,\;\; v+w,\;\; w+u\;?", font_size=48).move_to([-6.3, 2.35, 0], aligned_edge=LEFT)), [G, cot_], self.khu(G, 1, "R_2-R_1", "0 1 -1"), [FadeIn(G.tru(0, 0)), r"\det = 1\cdot1 - (-1)\cdot1 = 2"], (r"\neq 0 \;\Rightarrow\; \text{independent}", LUC), td="No numbers at all", nghi=0.7)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.2, 60, 0.5)
        self.canh("With differences, you can see it at once. ^Add all three, and everything cancels. ^That is a combination equal to zero, with coefficients one, one, one. So they are dependent.",
                  [r"u - v,\quad v - w,\quad w - u", (r"(u-v) + (v-w) + (w-u) = 0", XANH)], (r"a = b = c = 1 \;\Rightarrow\; \text{dependent}", DO), td="Differences", nghi=0.8)
        self.nho([r"\text{Columns} \to \text{ERO} \to \text{REF}:\;\; r(A) = n \iff \text{independent}", r"\text{No contradiction in } [\,U \mid v\,]:\; v \text{ is a combination}", r"\text{RREF: read the coefficients in the columns}", r"n \text{ vectors in } \mathbb{R}^n:\;\; \det = 0 \iff \text{dependent}"],
                 "To recap. ^Put the vectors in columns, and row reduce. If the rank equals the number of vectors, they are independent. ^No contradiction on the right means v is a combination. ^In the reduced form, read the coefficients in the columns. ^And in the square case, just check the determinant.")
        self.luyen([r"u_1 = (1,1,0,2),\quad u_2 = (0,1,1,1)", r"u_3 = (2,1,-1,3),\quad v = (1,3,2,m)"], "Are the u’s independent? For which m is v a combination of them?", "Your turn, in four dimensions. Are these three vectors independent? And for which m is v a combination of them?", 72)
