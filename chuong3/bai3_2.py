import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="3.2", ten="Spanning sets, bases and rank",
    bia=("Does it span?", "Is it a basis?", "count first", r"r(M) = 3"),
    mo_ta="Four vectors in three dimensions: find the rank, decide whether they span the space, and pull out a basis. Counting answers half of it before any computation. Then the same question with a parameter.",
    luyen="For which m is {(1, 1, m), (1, m, 1), (m, 1, 1)} a basis of R³?", dap_an="The determinant is −(m − 1)²(m + 2), so it is a basis for every m except 1 and −2.",
    the="spanning set, basis, dimension, rank, vector space")


class Bai3_2(Bai):
    def construct(self):
        self.mo("Do they span? Are they a basis?", [r"M = \{(1,1,2),\,(2,3,3),\,(1,2,1),\,(1,0,1)\} \subset \mathbb{R}^3"],
                "Four vectors in three dimensional space. Do they span the space? Are they a basis?", 64)
        self.bang_rong()
        self.canh("Count first. ^A basis of {R³|R three} has exactly three vectors. ^We have four, so it cannot be a basis. ^But four vectors might still span the space. For that, we need the rank.",
                  r"\dim \mathbb{R}^3 = 3", ("#4 vectors: too many to be independent, so not a basis", DO), r"\text{Spans } \mathbb{R}^3 \iff r(M) = 3", td="Count before you compute")
        A = MaTran([r.split() for r in "1 1 2;2 3 3;1 2 1;1 0 1".split(";")], [-3.7, 0.0, 0], cot=1.15, hang=1.0, vach=0)
        self.canh("^Write the vectors as rows. ^Row two minus twice row one, ^row three minus row one, ^and row four minus row one.",
                  [*self.xoa(), A], self.khu(A, 1, "R_2-2R_1", "0 1 -1"), self.khu(A, 2, "R_3-R_1", "0 1 -1"), self.khu(A, 3, "R_4-R_1", "0 -1 -1"), td="Find the rank")
        self.bang(x=0.9, rong=5.8, y=1.5)
        self.canh("^Row three minus row two vanishes. ^Row four plus row two does not. ^Three nonzero rows. The rank is three, so M spans the space.",
                  self.khu(A, 2, "R_3-R_2", "0 0 0"), self.khu(A, 3, "R_4+R_2", "0 0 -2"), (r"r(M) = 3:\; \text{it spans } \mathbb{R}^3", LUC))
        self.canh("^The row that vanished tells us which vector was extra. ^Drop {u₃|u three}, and the other three form a basis.",
                  (r"u_3 \text{ is extra}", DO), (r"\{u_1, u_2, u_4\} \text{ is a basis}", LUC), nghi=0.7)
        self.het_hinh()
        self.bang()
        K = KhongGian(goc=(3.4, -1.3), u=0.95, truc=2.6)
        self.canh("Here is the picture. ^{u₁|u one}, {u₂|u two} and {u₃|u three} all lie in one plane, because {u₃|u three} is {u₂|u two} minus {u₁|u one}. ^{u₄|u four} points out of the plane. That is what gives the third dimension.",
                  [K.hinh, K.mat((1, 1, 2), (2, 3, 3), 1.2), K.vec((1, 1, 2), XANH, "u_1"), K.vec((2, 3, 3), DO, "u_2"), K.vec((1, 2, 1), CAM, "u_3"), (r"u_3 = u_2 - u_1", CAM)],
                  [K.vec((1, 0, 1), TIM, "u_4"), (r"u_4 \notin \text{plane}", TIM)], td="See it")
        self.canh("So you could keep {u₄|u four}, and any two of the other three. ^But never drop {u₄|u four}.", "#Any two of u₁, u₂, u₃, plus u₄", nghi=0.8)
        self.het_hinh()
        A = MaTran([r.split() for r in "1 1 2;2 3 3;3 4 m".split(";")], [-3.6, 0.4, 0], cot=1.35, hang=1.05, vach=0)
        self.canh("Now with a parameter. ^Three vectors in three dimensions: for which m are they a basis? ^Row two minus twice row one. ^Row three minus three times row one. ^Then row three minus row two.",
                  A, self.khu(A, 1, "R_2-2R_1", "0 1 -1"), self.khu(A, 2, "R_3-3R_1", "0 1 m-6"), self.khu(A, 2, "R_3-R_2", "0 0 m-5"), td="With a parameter")
        self.bang(x=1.0, rong=5.6, y=1.5)
        self.canh("^If m is not five, the rank is three. They are a basis. ^If m is five, the rank is two, and they only span a plane.",
                  lambda: [FadeOut(A.nhan), (r"m \neq 5:\;\; r = 3,\; \text{a basis}", LUC)], (r"m = 5:\;\; r = 2,\; \text{a plane}", DO), nghi=0.9)
        self.nho([r"\text{Fewer than } n \text{ vectors never span } \mathbb{R}^n", r"\text{More than } n \text{ vectors are always dependent}", r"\text{Exactly } n:\; \text{basis} \iff \text{rank } n \iff \det \neq 0"],
                 "To recap, for {Rⁿ|R n}. ^Fewer than n vectors never span. ^More than n are always dependent. ^With exactly n, one check is enough: the determinant is not zero.")
        self.luyen([r"\{(1,1,m),\;(1,m,1),\;(m,1,1)\}"], "For which m is it a basis of R³?", "Your turn, in space. For which m do these three vectors form a basis?", 96)
