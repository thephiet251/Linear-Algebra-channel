import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.1", ten="Linear independence and linear combinations",
    bia=("Dependent or", "independent?", "one elimination, two answers", r"v = au_1 + bu_2 + cu_3 \;?"),
    mo_ta="Are three vectors independent? Is v a combination of them? One elimination answers both questions, and one normal vector tests any v. Then a parameter, and vectors given without any numbers.",
    luyen="u₁ = (1, 1, 0, 2), u₂ = (0, 1, 1, 1), u₃ = (2, 1, −1, 3). Are they independent? For which m is v = (1, 3, 2, m) a combination of them?", dap_an="No: u₃ = 2u₁ − u₂. The first three entries force v = u₁ + 2u₂, so the last entry must be 2 + 2 = 4: m = 4.",
    the="linear independence, linear combination, span, vector space")


class Bai3_1(Bai):
    def construct(self):
        self.mo("Two questions about three vectors", [r"u_1 = (1,2,1),\;\; u_2 = (2,3,4),\;\; u_3 = (1,1,3)", r"v = (1,0,5)", "#Are they independent?  Is v a combination of them?"],
                "Three vectors in space. Are they independent? And can you build v out of them?", 64)
        K = KhongGian(goc=(3.6, -1.7), u=0.72, truc=3.2)
        u1, u2, u3 = K.vec((1, 2, 1), XANH, "u_1"), K.vec((2, 3, 4), DO, "u_2"), K.vec((1, 1, 3), CAM, "u_3")
        self.canh("Independent means that no vector can be built from the others. ^Take the first two. ^All their combinations fill a plane. ^The question is: does the third one leave the plane, or not?",
                  [K.hinh, u1, u2], K.mat((1, 2, 1), (2, 3, 4), 1.35), u3, td="What it means")
        self.het_hinh()
        M = MaTran([r.split() for r in "1 2 1 1;2 3 1 0;1 4 3 5".split(";")], [-3.6, 0.5, 0], cot=1.15, hang=1.05)
        t = VGroup(*[MathTex(x, font_size=36, color=NHAT).move_to(M.cho(0, j) + UP * 0.9) for j, x in enumerate(("u_1", "u_2", "u_3", "v"))])
        self.canh("Answer both at once. ^Put the vectors in columns, with v on the right. ^Row two minus twice row one. ^Row three minus row one. ^Then row three plus twice row two.",
                  [M, t], self.khu(M, 1, "R_2-2R_1", "0 -1 -1 -2"), self.khu(M, 2, "R_3-R_1", "0 2 2 4"), self.khu(M, 2, "R_3+2R_2", "0 0 0 0"), td="Way 1: one elimination")
        self.bang(x=1.4, rong=5.4, y=1.7)
        self.canh("^Only two pivots for three vectors. So they are dependent. ^In fact, {u₃|u three} is {u₂|u two} minus {u₁|u one}.",
                  lambda: [FadeOut(M.nhan), M.tru(0, 0), M.tru(1, 1), ("#Dependent", DO)], (r"u_3 = u_2 - u_1", CAM))
        self.canh("^And v: there is no contradiction on the right, so yes, it is a combination. ^Reading upwards: two times {u₂|u two}, minus three times {u₁|u one}.",
                  ("#v is a combination", LUC), (r"v = -3u_1 + 2u_2", LUC), nghi=0.8)
        self.het_hinh()
        self.bang()
        K = KhongGian(goc=(3.6, -1.7), u=0.72, truc=3.2)
        mat = K.mat((1, 2, 1), (2, 3, 4), 1.35)
        self.canh("For three vectors in three dimensions, there is a faster test. ^The determinant is zero exactly when they are dependent.",
                  [K.hinh, mat, K.vec((1, 2, 1), XANH, "u_1"), K.vec((2, 3, 4), DO, "u_2"), K.vec((1, 1, 3), CAM, "u_3"), r"\begin{vmatrix}1&2&1\\2&3&1\\1&4&3\end{vmatrix} = 0 \;\Rightarrow\; \text{dependent}"], td="Way 2: use the plane")
        self.canh("^To test many vectors v, find one normal vector of the plane, with the cross product. ^A vector is in the plane exactly when its dot product with n is zero.",
                  [r"n = u_1\times u_2 = (5,-2,-1)"], r"v \in \text{plane} \iff n\cdot v = 0")
        self.canh("^For v: five, minus zero, minus five. Zero, so v is in the plane.", [(r"5\cdot1 - 2\cdot0 - 1\cdot5 = 0\ \checkmark", LUC), K.vec((1, 0, 5), LUC, "v")], nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 56, 0.3)
        self.canh("With a parameter, the determinant does all the work. ^For which m are these three dependent? ^Expand, and it is {2m|two m} minus six. ^So they are dependent only when m is three.",
                  r"u_1 = (1,2,1),\;\; u_2 = (2,m,4),\;\; u_3 = (1,1,3)", r"\begin{vmatrix}1&2&1\\2&m&4\\1&1&3\end{vmatrix} = 2m - 6", (r"\text{dependent} \iff m = 3", LUC), td="With a parameter", nghi=0.8)
        self.canh("Sometimes there are no numbers at all. ^u, v and w are independent. What about these three sums? ^Write their coordinates in u, v, w, as columns. ^The determinant is two, not zero. So the sums are independent too.",
                  r"~u + v,\quad v + w,\quad w + u", r"\begin{vmatrix}1&0&1\\1&1&0\\0&1&1\end{vmatrix} = 2", (r"\neq 0 \;\Rightarrow\; \text{independent}", LUC), td="No numbers at all")
        self.canh("^With differences, it is even quicker. ^Add all three, and everything cancels. So they are dependent.",
                  r"u - v,\quad v - w,\quad w - u", (r"(u-v) + (v-w) + (w-u) = 0:\; \text{dependent}", DO), nghi=0.8)
        self.nho([r"\text{Vectors in columns: one pivot per vector} = \text{independent}", r"\text{No contradiction in } [\,U \mid v\,]:\; v \text{ is a combination}", r"\text{Square case: } \det = 0 \iff \text{dependent}"],
                 "To recap. ^Put the vectors in columns. A pivot in every column means independent. ^No contradiction on the right means v is a combination. ^And in the square case, just check the determinant.")
        self.luyen([r"u_1 = (1,1,0,2),\quad u_2 = (0,1,1,1)", r"u_3 = (2,1,-1,3),\quad v = (1,3,2,m)"], "Are the u’s independent? For which m is v a combination of them?", "Your turn, in four dimensions. Are these three vectors independent? And for which m is v a combination of them?", 72)
