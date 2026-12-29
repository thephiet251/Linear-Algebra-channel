import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.10", ten="Rank of a matrix, with and without a parameter",
    bia=("Rank of a", "matrix", "count what is left", mt("1 2 0 1; 2 5 1 1; 3 8 2 1")),
    mo_ta="Find the rank by row reduction, then find every m that makes the rank equal to 2, and discuss a matrix with m in several places.",
    luyen="Find the rank of [m 1 1 1; 1 m 1 1; 1 1 m 1; 1 1 1 m] for every m.", dap_an="The rank is 1 when m = 1, 3 when m = −3, and 4 for every other m. The determinant is (m − 1)³(m + 3).",
    the="rank of a matrix, row reduction, echelon form, parameter")


class Bai2_10(Bai):
    def construct(self):
        self.mo("What is the rank?", [mt("1 2 0 1; 2 5 1 1; 3 8 2 1")], "This matrix has three rows. But how many of them really carry new information? That number is the rank.", 84)
        A = MaTran([r.split() for r in "1 2 0 1;2 5 1 1;3 8 2 1".split(";")], [-3.6, 0.3, 0], cot=1.1, hang=1.05, vach=0)
        self.bang(x=1.4, rong=5.2, y=1.3)
        self.canh("^Reduce to echelon form. ^Row two minus twice row one. ^Row three minus three times row one.",
                  A, self.khu(A, 1, "R_2-2R_1", "0 1 1 -1"), self.khu(A, 2, "R_3-3R_1", "0 2 2 -2"), td="Row reduce")
        self.canh("^Then row three minus twice row two. It vanishes. ^Two nonzero rows are left, so the rank is two.",
                  self.khu(A, 2, "R_3-2R_2", "0 0 0 0"), lambda: [FadeOut(A.nhan), "#Two nonzero rows", (r"r(A) = 2", LUC)])

        C = MaTran([r.split() for r in "1 -1 2;2 m 4;3 -3 m".split(";")], [-3.7, 0.3, 0], cot=1.6, hang=1.05, vach=0)
        self.canh("Now with a parameter. ^For which m is the rank equal to two?", [FadeOut(A), C, r"~r(A) = 2 \;\text{ when } m = \;?"], td="With a parameter")
        self.canh("^Same steps. Row two minus twice row one. ^Row three minus three times row one.",
                  self.khu(C, 1, "R_2-2R_1", "0 m+2 0"), self.khu(C, 2, "R_3-3R_1", "0 0 m-6"))
        self.canh("^For the rank to drop from three to two, one of these rows must vanish. ^So m is negative two, or m is six. ^They cannot both vanish, so the rank never drops to one.",
                  lambda: [FadeOut(C.nhan), C.tru(1, 1).scale(1.25), C.tru(2, 2).scale(1.25)], (r"m = -2 \;\text{ or }\; m = 6", LUC), "#Otherwise the rank is 3.", nghi=0.9)
        self.het_hinh()
        D = MaTran([r.split() for r in "1 1 m;1 m 1;m 1 1".split(";")], [-3.3, 0.3, 0], cot=1.9, hang=1.05, co=52, vach=0)
        self.canh("What if m appears in every row? ^Put a row that starts with one on top. Then the steps are the same. ^Row two minus row one. ^Row three minus m times row one. ^And row three plus row two.",
                  D, self.khu(D, 1, "R_2-R_1", "0 m-1 1-m"), self.khu(D, 2, "R_3-mR_1", "0 1-m 1-m^2"), self.khu(D, 2, "R_3+R_2", "0 0 2-m-m^2"), td="m in every row")
        self.bang(x=1.2, rong=5.4, y=1.7)
        self.canh("^Factor the corner: one minus m, times m plus two. ^If m is one, rows two and three both vanish. The rank is one. ^If m is negative two, only row three vanishes. The rank is two. ^For every other m, the rank is three.",
                  lambda: [FadeOut(D.nhan), r"2-m-m^2 = (1-m)(m+2)"], (r"m = 1:\;\; r = 1", DO), (r"m = -2:\;\; r = 2", CAM), (r"\text{otherwise: } r = 3", LUC), nghi=0.9)
        self.nho([r"\text{Rank} = \text{number of nonzero rows in echelon form}", r"\text{Row operations never change the rank}", r"\text{A row built from the others adds nothing}"],
                 "To recap. ^The rank is the number of nonzero rows in echelon form. ^Row operations never change it. ^And a row built from the others adds nothing.")
        self.luyen([mt("m 1 1 1; 1 m 1 1; 1 1 m 1; 1 1 1 m")], "Find the rank for every value of m.", "Your turn, one size bigger. Find the rank of this matrix, for every value of m.", 96)
