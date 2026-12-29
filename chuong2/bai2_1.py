import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.1", ten="Row echelon form and reduced row echelon form",
    bia=("REF and", "RREF", "follow the staircase", mt("1 0 2 0; 0 1 -1 0; 0 0 0 1")),
    mo_ta="Which of these three matrices is in row echelon form? Find the pivots, follow the staircase, and fix the two that fail. Then reduced row echelon form: three conditions, three quick tests, and why it is worth the extra work.",
    luyen="For which a, b, c is [1 a 0 2; 0 0 b 5; 0 0 0 c] in row echelon form? For which is it reduced?", dap_an="REF: if b ≠ 0, always. If b = 0, the pivot of row two is the 5, so c must be 0. RREF: b = 1 and c = 0, and a can be anything, because column 2 has no pivot.",
    the="matrices, row echelon form, reduced row echelon form, REF, RREF, pivot")


class Bai2_1(Bai):
    def xoa_het(self):
        """Xoá ma trận và chữ, giữ tiêu đề."""
        self.dong = []
        self.play(*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td], run_time=0.4)

    def construct(self):
        khung_do = lambda x, y: SurroundingRectangle(Dot([x, y, 0], radius=0.3), color=DO, buff=0.1, stroke_width=5)
        self.mo("Which ones are in row echelon form?", [mt("2 1 0 3; 0 0 4 1; 0 0 0 5") + r"\quad " + mt("1 2 3 4; 0 0 5 1; 0 2 0 6") + r"\quad " + mt("1 1 2 0; 0 0 0 0; 0 0 3 1")],
                "Three matrices. Which of them are in row echelon form? You can tell at a glance, once you know what to look for.", 60)

        def ve(s, tam=(-3.4, 0.2, 0)):
            return MaTran([r.split() for r in s.split(";")], tam, cot=1.1, hang=1.05, co=58, vach=0)
        self.bang(x=0.7, rong=5.9, y=1.4)
        A = ve("2 1 0 3; 0 0 4 1; 0 0 0 5")
        self.canh("^In each row, mark the first number that is not zero. That is the pivot. ^Two, ^four, ^and five.",
                  A, A.tru(0, 0), A.tru(1, 2), A.tru(2, 3), td="Matrix 1")
        bac = VMobject().set_points_as_corners([A.cho(0, 0) + [-0.55, -0.52, 0], A.cho(0, 1) + [0.55, -0.52, 0], A.cho(1, 1) + [0.55, -0.52, 0],
                                                A.cho(1, 2) + [0.55, -0.52, 0], A.cho(2, 2) + [0.55, -0.52, 0], A.cho(2, 3) + [0.55, -0.52, 0]]).set_stroke(LUC, 6)
        self.canh("^Each pivot is further to the right than the one above, like a staircase going down. ^So yes, this one is in echelon form.",
                  ["#Each pivot is to the right of", "#the pivot above it.", Create(bac)], (r"\text{Echelon form } \checkmark", LUC))
        B = ve("1 2 3 4; 0 0 5 1; 0 2 0 6")
        tb = [B.tru(0, 0), B.tru(1, 2), B.tru(2, 1)]
        self.canh("^Now the second matrix. ^Its pivots are one, five, and two. ^The last pivot steps back to the left, so the staircase is broken.",
                  [FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td] + [B], tb, ("~#The third pivot steps back.", DO), td="Matrix 2")
        C = ve("1 2 3 4; 0 2 0 6; 0 0 5 1")
        self.canh("^Swap rows two and three, and it is fixed.", [r"R_2 \leftrightarrow R_3", *[FadeOut(x) for x in (B, *tb)], C, C.tru(0, 0), C.tru(1, 1), C.tru(2, 2), (r"\text{Echelon form } \checkmark", LUC)])
        D = ve("1 1 2 0; 0 0 0 0; 0 0 3 1")
        khung = SurroundingRectangle(VGroup(*D.o[1]), color=DO, buff=0.2, stroke_width=4)
        self.canh("^In the third matrix, ^a row of zeros sits above a row that is not zero. ^Zero rows must go to the bottom. Swap again.",
                  [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td], D], [khung, ("~#A zero row sits too high.", DO)], [r"R_2 \leftrightarrow R_3", "#Zero rows go to the bottom."], td="Matrix 3")
        self.canh("So that is row echelon form. People often write R E F for short.", td="Matrix 3", nghi=0.4)
        self.het_hinh()
        R0 = "1 0 2 0;0 1 -1 0;0 0 0 1"
        E = ve(R0)
        self.canh("^Now the stronger version: reduced row echelon form, or R R E F. Here is one. ^First, it is in echelon form. The pivots go down like a staircase. ^Second, every pivot is a one. ^Third, in the column of a pivot, everything else is zero. Above the pivot too, not only below.",
                  E, [E.tru(0, 0), E.tru(1, 1), E.tru(2, 3), "#1. Echelon form"], "#2. Every pivot is 1", ["#3. Zeros above and below", "#every pivot"], td="Reduced row echelon form", nghi=0.8)
        cot3 = RoundedRectangle(corner_radius=0.15, width=0.95, height=3.0, stroke_width=0, fill_color="#BFD3F7", fill_opacity=1).move_to(E.cho(1, 2)).set_z_index(-2)
        self.canh("^What about column three? It has no pivot, so its entries can be anything. Two and negative one are fine.",
                  [cot3, ("#Column 3: no pivot,", XANH), ("#so any numbers", XANH)], nghi=0.8)
        self.het_hinh()
        o_vang = lambda i, j: RoundedRectangle(corner_radius=0.12, width=0.9, height=0.9, stroke_width=0, fill_color=VANG, fill_opacity=1).move_to([-3.4 + (j - 1) * 1.1, 0.2 + (1 - i) * 1.05, 0]).set_z_index(-1)
        self.canh("Let's test three matrices. ^Is this one reduced? ^No. It is in echelon form, but the second pivot is a five, not a one.",
                  ve("1 0 3;0 5 2;0 0 0"), [o_vang(1, 1), sai("~#No", "NOT REDUCED"), ("#This pivot is 5, not 1", DO)], td="Reduced or not?")
        self.xoa_het()
        self.canh("The second one? ^Look above the pivot in column two. There is a four, so it is not reduced.",
                  [ve("1 4 3;0 1 2;0 0 0"), o_vang(1, 1), khung_do(-3.4, 1.25), sai("~#No", "NOT REDUCED"), ("#There is a 4 above the pivot", DO)])
        self.xoa_het()
        self.canh("And the third? ^Pivots are one, in columns one and three. Around them, only zeros. ^Yes, it is reduced. Column two has no pivot, so the four is allowed.",
                  [ve("1 4 0;0 0 1;0 0 0"), o_vang(0, 0), o_vang(1, 2)], (r"\text{RREF } \checkmark", LUC), nghi=0.8)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.35)
        self.canh("Why do we want the reduced form? ^Because you can read the answer. If this is a system of equations, the reduced form says x is two, y is negative one, and z is three. ^One more difference. A matrix has many echelon forms, but only one reduced form. ^So two people can get different R E Fs, but they must get the same R R E F.",
                  [mt("1 0 0 2; 0 1 0 -1; 0 0 1 3", 3) + r"\;\Rightarrow\; x = 2,\;\; y = -1,\;\; z = 3"], (r"\text{REF: many are possible}", CAM), (r"\text{RREF: only one}", LUC), td="Why the reduced form?", nghi=0.8)
        self.nho([r"\text{Pivot: the first nonzero entry of a row}", r"\text{Echelon form: every pivot is right of the one above}", r"\text{Zero rows go to the bottom}", r"\text{Reduced: pivots are } 1 \text{, zeros above and below them}"],
                 "To recap. ^The pivot is the first nonzero entry of a row. ^Every pivot sits to the right of the one above. ^Zero rows go to the bottom. ^And in the reduced form, every pivot is one, with zeros above and below it.")
        self.luyen([mt("1 a 0 2; 0 0 b 5; 0 0 0 c")], "For which a, b, c is it in REF? And in RREF?", "Your turn, now with letters. For which values is this in row echelon form? And for which is it reduced?", 84)
