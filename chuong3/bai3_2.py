import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.2", ten="Spanning sets, bases and rank",
    bia=("Does it span?", "Is it a basis?", "count first", r"r(M) = 3"),
    mo_ta="What span and basis mean, in a picture. Then four vectors in three dimensions: put them in columns, row reduce, read the rank, decide whether they span the space, and pull out a basis. With a common mistake, a summary of how to read the rank, and a parameter.",
    luyen="For which m is {(1, 1, 0, 1), (1, 2, 1, m), (0, 1, m, 1), (2, 3, 1, 3)} a basis of R⁴?", dap_an="In columns, R₂ − R₁, R₄ − R₁, R₃ − R₂ and R₄ − (m − 1)R₂ give the determinant (m − 1)(2 − m), so it is a basis for every m except 1 and 2.",
    the="spanning set, basis, dimension, rank, vector space")


class Bai3_2(Bai):
    def construct(self):
        self.mo("Do they span? Are they a basis?", [r"M = \{(1,1,2),\,(2,3,3),\,(1,2,1),\,(1,0,1)\} \subset \mathbb{R}^3"],
                "Four vectors in three dimensional space. Do they span the space? Are they a basis?", 64)
        # ----- Ý nghĩa: span, basis -----
        self.bang(rong=6.4, y=2.3, co=48, buff=0.4)
        K = KhongGian(goc=(3.4, -1.1), u=0.95, truc=2.7)
        thang = Line(K.p(-1.4, -1.4, -2.8), K.p(1.45, 1.45, 2.9), color=XANH, stroke_width=4).set_opacity(0.45)
        mat = K.mat((1, 1, 2), (2, 3, 3), 1.2)
        u4 = VGroup(K.net((1, 0, 1), (0.455, 0.182, 1.182)), K.vec((1, 0, 1), TIM, "u_4"))
        self.canh("The span of some vectors is everything you can build from them. ^One vector gives a line. ^Two vectors, in different directions, give a plane. ^To fill the whole space, you need a third vector that leaves the plane.",
                  [K.hinh, thang, K.vec((1, 1, 2), XANH, "u_1"), r"\text{1 vector: a line}"], [FadeOut(thang), mat, K.vec((2, 3, 3), DO, "u_2"), r"\text{2 vectors: a plane}"], [u4, (r"\text{1 more, outside: all of } \mathbb{R}^3", LUC)], td="What does span mean?", nghi=0.7)
        self.canh("^A basis is a set that spans the space, ^and has no extra vector. That means it is also independent.",
                  (r"~\text{Basis: it spans } \mathbb{R}^3", XANH), (r"\text{and it is independent}", CAM), td="What is a basis?", nghi=0.8)
        self.het_hinh()

        # ----- Đếm trước -----
        self.bang_rong()
        self.canh("Back to our four vectors. Count first. ^A basis of {R³|R three} has exactly three vectors. ^We have four, so they are dependent. This is not a basis. ^But four vectors might still span the space. For that, we need the rank.",
                  r"\dim \mathbb{R}^3 = 3", sai(r"\text{4 vectors in } \mathbb{R}^3", "NOT A BASIS"), (r"\text{Does it span } \mathbb{R}^3 \text{? Find the rank}", XANH), td="Count before you compute", nghi=0.6)
        self.het_hinh()

        # ----- Xếp cột, ERO, REF -----
        A = MaTran([r.split() for r in "1 2 1 1;1 3 2 0;2 3 1 1".split(";")], [-3.7, 0.5, 0], cot=1.1, hang=1.05, vach=0)
        t = VGroup(*[MathTex(f"u_{k + 1}", font_size=40, color=m).move_to(A.cho(0, k) + UP * 0.95) for k, m in enumerate((XANH, DO, CAM, TIM))])
        self.canh("Use the same technique as in the last video. ^Vectors in columns. ^Row two minus row one. ^Row three minus twice row one. ^Row three plus row two. This is the echelon form.",
                  [A, t], self.khu(A, 1, "R_2-R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-2R_1", "0 -1 -1 -1"), self.khu(A, 2, "R_3+R_2", "0 0 0 -2"), td="Columns, row operations, REF")
        self.bang(x=0.9, rong=5.9, y=2.2, co=50, buff=0.34)
        self.canh("^Three pivots, in columns one, two and four. The rank is three. ^Every row has a pivot. So whatever vector you put on the right, you never get a contradiction. ^That is why the four vectors span the space.",
                  lambda: [FadeOut(A.nhan), A.tru(0, 0), A.tru(1, 1), A.tru(2, 3), (r"r(A) = 3", CAM)], r"\text{A pivot in every row}", (r"\text{They span } \mathbb{R}^3", LUC), td="Does it span?", nghi=0.8)
        self.canh("Now pull out a basis. ^Column three has no pivot. So {u₃|u three} is built from the vectors before it. It is extra. ^Keep the pivot columns: {u₁|u one}, {u₂|u two} and {u₄|u four}. Take the original vectors, not the columns of the echelon form.",
                  [Create(SurroundingRectangle(VGroup(*[A.o[k][2] for k in range(3)]), color=DO, buff=0.14, stroke_width=4)), (r"u_3 \text{ is extra: remove it}", DO)], (r"\text{Basis: } \{u_1,\, u_2,\, u_4\}", LUC), td="Pull out a basis", nghi=0.9)
        self.het_hinh()
        self.bang(rong=6.4, y=2.3, co=48, buff=0.4)
        K = KhongGian(goc=(3.4, -1.3), u=0.95, truc=2.6)
        self.canh("Here is the picture. ^{u₁|u one}, {u₂|u two} and {u₃|u three} all lie in one plane, because {u₃|u three} is {u₂|u two} minus {u₁|u one}. ^{u₄|u four} points out of the plane. That is what gives the third dimension.",
                  [K.hinh, K.mat((1, 1, 2), (2, 3, 3), 1.2), K.vec((1, 1, 2), XANH, "u_1"), K.vec((2, 3, 3), DO, "u_2"), K.vec((1, 2, 1), CAM, "u_3"), (r"u_3 = u_2 - u_1", CAM)],
                  [K.net((1, 0, 1), (0.455, 0.182, 1.182)), K.vec((1, 0, 1), TIM, "u_4"), (r"u_4 \text{ is outside the plane}", TIM)], td="See it")
        self.canh("So another basis is {u₄|u four}, with any two of the other three. ^But never remove {u₄|u four}. The rest only gives a plane.", (r"\{u_1, u_2, u_3\}:\; \text{only a plane}", DO), nghi=0.8)
        self.het_hinh()

        # ----- Lỗi hay gặp -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.42)
        self.canh("A common mistake. ^Four vectors, more than three, so they must span the space? ^No. Take {u₁|u one}, {u₂|u two}, {u₃|u three}, and three, four, five, which is {u₁|u one} plus {u₂|u two}. ^All four are in the same plane. The rank is only two. ^Counting can say no. Only the rank can say yes.",
                  sai(r"\text{4 vectors in } \mathbb{R}^3, \text{ so they span } \mathbb{R}^3"), r"u_1,\;\; u_2,\;\; u_3 = u_2 - u_1,\;\; (3,4,5) = u_1 + u_2", (r"r = 2:\;\text{ only a plane}", DO), (r"\text{Few vectors: cannot span. Many vectors: check the rank}", LUC), td="Counting is not enough", nghi=0.8)
        self.het_hinh()

        # ----- Tóm tắt kỹ thuật -----
        self.bang(-6.3, 12.4, 2.3, 52, 0.45)
        self.canh("Here is the summary. Take k vectors in {Rⁿ|R n}. ^Put them in columns, use row operations, and find the rank. ^Rank equal to k, the number of vectors: a pivot in every column. They are independent. ^Rank equal to n, the dimension: a pivot in every row. They span. ^Both at once: k equals n, and the rank is n. Then it is a basis.",
                  r"k \text{ vectors in } \mathbb{R}^n:\;\; \text{Columns} \to \text{ERO} \to \text{REF} \to r(A)", (r"r(A) = k:\;\; \text{pivot in every column} \;\to\; \text{independent}", XANH), (r"r(A) = n:\;\; \text{pivot in every row} \;\to\; \text{spans } \mathbb{R}^n", CAM), (r"r(A) = k = n:\;\; \text{basis}", LUC), td="Summary: read the rank", nghi=1)
        self.het_hinh()

        # ----- Tham số -----
        A = MaTran([r.split() for r in "1 2 3;1 3 4;2 3 m".split(";")], [-3.7, 0.2, 0], cot=1.3, hang=1.05, vach=0)
        self.canh("Now with a parameter. ^For which m are these three vectors a basis? Columns again. ^Row two minus row one. ^Row three minus twice row one. ^Then row three plus row two.",
                  [A, FadeIn(MathTex(r"\{(1,1,2),\; (2,3,3),\; (3,4,m)\}", font_size=48).move_to([-6.3, 2.3, 0], aligned_edge=LEFT))], self.khu(A, 1, "R_2-R_1", "0 1 1"), self.khu(A, 2, "R_3-2R_1", "0 -1 m-6"), self.khu(A, 2, "R_3+R_2", "0 0 m-5"), td="With a parameter")
        self.bang(x=0.9, rong=5.8, y=1.5, co=50, buff=0.34)
        self.canh("^Everything depends on the last corner. ^If m is not five, there are three pivots. It is a basis. ^If m is five, the rank is two. They only span a plane. ^With exactly three vectors, the determinant gives the same answer: one, times one, times m minus five.",
                  lambda: [FadeOut(A.nhan), A.tru(0, 0), A.tru(1, 1), A.tru(2, 2).scale(1.15)], (r"m \neq 5:\;\; r = 3,\; \text{a basis}", LUC), (r"m = 5:\;\; r = 2,\; \text{only a plane}", DO), (r"\det = 1\cdot1\cdot(m-5)", XANH), nghi=0.9)
        self.nho([r"\text{Fewer than } n \text{ vectors never span } \mathbb{R}^n", r"\text{More than } n \text{ vectors are always dependent}", r"\text{Exactly } n:\; \text{basis} \iff r(A) = n \iff \det \neq 0", r"\text{To pull out a basis, keep the pivot columns}"],
                 "To recap, for {Rⁿ|R n}. ^Fewer than n vectors never span. ^More than n are always dependent. ^With exactly n, one check is enough: the rank is n, or the determinant is not zero. ^And to pull out a basis, keep the original vectors in the pivot columns.")
        self.luyen([r"u_1 = (1,1,0,1),\quad u_2 = (1,2,1,m)", r"u_3 = (0,1,m,1),\quad u_4 = (2,3,1,3)"], "For which m is it a basis of R⁴?", "Your turn, in four dimensions. For which m do these four vectors form a basis?", 80)
