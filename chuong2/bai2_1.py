import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.1", ten="Row echelon form: spot it at a glance",
    bia=("Row echelon", "form", "follow the staircase", mt("2 1 0 3; 0 0 4 1; 0 0 0 5")),
    mo_ta="Which of these three matrices is in row echelon form? Find the pivots, follow the staircase, and fix the two that fail. Then a quick tour of the special square matrices.",
    luyen="Is [0 1 2; 0 0 3; 1 0 0] in row echelon form? If not, fix it.", dap_an="No: the pivot of row three is to the left of the others. Move row three to the top: [1 0 0; 0 1 2; 0 0 3].",
    the="matrices, row echelon form, pivot, triangular matrix, trace")


class Bai2_1(Bai):
    def construct(self):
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
        self.het_hinh()
        ds = [("Upper triangular", "1 4 2; 0 3 5; 0 0 6"), ("Diagonal", "2 0 0; 0 7 0; 0 0 1"), ("Identity", "1 0 0; 0 1 0; 0 0 1"), ("Symmetric", "1 4 2; 4 3 5; 2 5 6")]
        o = VGroup(*[VGroup(MathTex(mt(s), font_size=50, color=(XANH, DO, LUC, CAM)[k]), chu(t, 28)).arrange(DOWN, buff=0.3) for k, (t, s) in enumerate(ds)]
                   ).arrange(RIGHT, buff=0.55).move_to([0, 0.8, 0])
        self.canh("Square matrices have a few names worth knowing. ^Upper triangular: zeros below the diagonal. ^Diagonal: zeros everywhere else. ^The identity: ones on the diagonal. ^And symmetric: equal to its own transpose.",
                  *o, td="Special square matrices")
        self.canh("^The trace is the sum of the diagonal entries. Here, one plus three plus six is ten.",
                  FadeIn(MathTex(r"\mathrm{tr}(A) = 1 + 3 + 6 = 10", font_size=56, color=CAM).move_to([0, -2.3, 0])), nghi=0.8)
        self.nho([r"\text{Pivot: the first nonzero entry of a row}", r"\text{Echelon form: every pivot is right of the one above}", r"\text{Zero rows go to the bottom}"],
                 "To recap. ^The pivot is the first nonzero entry of a row. ^Every pivot sits to the right of the one above. ^And zero rows go to the bottom.")
        self.luyen([mt("0 1 2; 0 0 3; 1 0 0")], "Is it in row echelon form? If not, fix it.", "Your turn. Is this in row echelon form? If not, how would you fix it?", 84)
