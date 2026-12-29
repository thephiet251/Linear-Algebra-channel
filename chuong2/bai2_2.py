import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.2", ten="Row operations: from any matrix to REF and RREF",
    bia=("Row operations", "step by step", "REF, then RREF", r"A \;\to\; \text{REF} \;\to\; \text{RREF}"),
    mo_ta="The three row operations, and how to use them to bring any matrix to row echelon form and then to reduced row echelon form. Every multiplier and every entry is explained, with the mistakes to avoid.",
    luyen="Bring [2 4 1 1 1; 1 2 1 0 2; 3 6 1 2 4] to REF, then to RREF.", dap_an="Swap the first two rows, then clear: REF [1 2 1 0 2; 0 0 −1 1 −3; 0 0 0 0 4]. RREF: [1 2 0 1 0; 0 0 1 −1 0; 0 0 0 0 1]. Your REF may look different, but the RREF must be the same.",
    the="row operations, elementary row operations, gaussian elimination, gauss jordan, row echelon form, reduced row echelon form, pivot")


def cong(ten1, h1, ten2, h2, ten, kq, hien=True):
    """Phép cộng hai hàng, viết thành cột như đặt tính. hien=False thì chừa trống dòng kết quả."""
    d = lambda t, h: t + " & " + " & ".join(h.split())
    return r"{\arraycolsep=3.5pt\begin{array}{r|rrrr}" + d(ten1, h1) + r"\\" + d(ten2, h2) + r"\\ \hline " + (d(ten, kq) if hien else r"\phantom{%s} & \phantom{%s}" % (ten, kq.split()[0])) + r"\end{array}}"


class Bai2_2(Bai):
    def thay(self, tex):
        """Thay dòng cuối của bảng bằng dòng mới, đúng chỗ cũ."""
        cu = self.dong[-1]
        moi = MathTex(tex, font_size=self._b[3])
        if moi.width > self._b[1]:
            moi.scale(self._b[1] / moi.width)
        moi.move_to(cu.get_corner(UL), aligned_edge=UL)
        self.dong[-1] = moi
        return [FadeOut(cu), FadeIn(moi)]

    def cong2(self, *a):
        """Hai bước: đặt tính, rồi hiện kết quả."""
        return cong(*a, False), lambda: self.thay(cong(*a))

    def construct(self):
        self.mo("Bring A to REF, then to RREF", [r"A = " + mt("2 5 -1 8; 1 2 0 3; 3 8 -2 15")],
                "How do you turn any matrix into row echelon form, and then into reduced row echelon form? In this lesson we do it slowly, and explain every single number.", 90)

        # ----- Ba phép biến đổi -----
        def ve(s, tam=(-3.7, 0.3, 0), **k):
            return MaTran([r.split() for r in s.split(";")], tam, **{**dict(cot=1.15, hang=1.1, vach=0), **k})

        def xoa():
            self.dong = []
            return [FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td]
        self.bang(x=0.6, rong=6.1, y=1.6)
        M = ve("0 2 4;1 3 5")
        self.canh("You are allowed to use only three moves. ^Move one: swap two rows. ^Here, row one and row two change places.",
                  [M, "#Move 1: swap two rows"], [*[M.o[0][j].animate.move_to(M.cho(1, j)) for j in range(3)], *[M.o[1][j].animate.move_to(M.cho(0, j)) for j in range(3)], (r"R_1 \leftrightarrow R_2", LUC)], td="The three row operations", nghi=0.8, lau=1.4)
        N = ve("1 3 5;0 2 4")
        self.canh("^Move two: multiply a row by a number that is not zero. ^Here, multiply row two by one half. Every entry of the row is multiplied: zero, one, two.",
                  lambda: [*xoa(), N, "#Move 2: multiply a row by k ≠ 0"], [self.khu(N, 1, r"\tfrac12R_2", "0 1 2"), (r"R_2 \to \tfrac12R_2", LUC)], nghi=0.8)
        self.canh("^Move three is the one you will use most. Add a multiple of one row to another row. ^Here, row one minus three times row two. ^One minus zero, three minus three, five minus six. ^Row one changes. Row two is only used, and it stays the same.",
                  lambda: [FadeOut(N.nhan), "~#Move 3: add a multiple of", "#another row"], (r"R_1 \to R_1 - 3R_2", LUC), self.khu(N, 0, "R_1-3R_2", "1 0 -1"), ("#Only row 1 changes", CAM), nghi=0.8)
        self.canh("Why only these three? ^Because each one can be undone. Swap again, divide by the same number, or add back what you subtracted. ^So nothing is lost. For a system of equations, the solutions stay exactly the same.",
                  lambda: [FadeOut(N.nhan), "~#Every move can be undone,"], (r"\text{so no solution is lost}", LUC), td="Why these moves are safe", nghi=0.8)

        # ----- Số nhân -----
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 58, 0.38)
        self.canh("^One question comes back at every step: which multiple do I subtract? Look at the pivot, and at the number you want to remove. ^The multiplier is that number, divided by the pivot. ^If the pivot is one, and the number is three, subtract three times the pivot row. ^If the number is negative two, subtracting negative two means adding two. ^And if the pivot is one, you never see a fraction. That is why we like ones.",
                  r"\text{Which multiple of the pivot row do I subtract?}", (r"\text{multiplier} = \frac{\text{number to remove}}{\text{pivot}}", XANH), r"\text{pivot } 1,\;\text{ number } 3:\quad R_i - 3R_j", r"\text{pivot } 1,\;\text{ number } -2:\quad R_i + 2R_j", (r"\text{A pivot of } 1 \text{ means no fractions}", LUC), td="Which multiple?", nghi=0.9)

        # ----- Đi xuống: REF -----
        self.het_hinh()
        self.bang(x=1.2, rong=5.5, y=1.5, co=48)
        A = ve("2 5 -1 8;1 2 0 3;3 8 -2 15", (-3.8, 0.3, 0), cot=1.1, hang=1.05)
        tru = lambda i, j: A.tru(i, j)
        p1, p2, p3 = tru(0, 0), tru(1, 1), tru(2, 3)
        self.canh("^Now our matrix. Part one: go down, from left to right, until we reach echelon form. Start with column one. We need a pivot at the top. ^Two would work, but then the multipliers are one half and three halves. ^Row two starts with a one. So swap rows one and two. ^Now the pivot is one.",
                  A, None, [*[A.o[0][j].animate.move_to(A.cho(1, j)) for j in range(4)], *[A.o[1][j].animate.move_to(A.cho(0, j)) for j in range(4)], r"R_1 \leftrightarrow R_2"], FadeIn(p1), td="Part 1, column 1: choose the pivot", nghi=0.7, lau=1.4)
        for j in range(4):  # đổi chỗ thật trong bảng ô, màu theo vị trí mới
            A.o[0][j], A.o[1][j] = A.o[1][j], A.o[0][j]
        self.play(*[A.o[i][j].animate.set_color((XANH, DO)[i]) for i in (0, 1) for j in range(4)], run_time=0.4)
        self.canh("Clear the two underneath. ^The multiplier is two over one, so row two minus two times row one. ^Write negative two times row one below row two: negative two, negative four, zero, negative six. ^Then add, column by column: zero, one, negative one, two. ^This is the new row two.",
                  (r"~2 : 1 = 2 \;\Rightarrow\; R_2 - 2R_1", XANH), *self.cong2("R_2", "2 5 -1 8", "-2R_1", "-2 -4 0 -6", r"\text{new }R_2", "0 1 -1 2"), self.khu(A, 1, "R_2-2R_1", "0 1 -1 2"), td="Column 1: clear row 2", nghi=0.9)
        self.canh("Clear the three underneath, in the same way. ^Three over one is three, so row three minus three times row one. ^Negative three times row one is negative three, negative six, zero, negative nine. ^Add: zero, two, negative two, six. ^Column one is done.",
                  (r"~3 : 1 = 3 \;\Rightarrow\; R_3 - 3R_1", XANH), *self.cong2("R_3", "3 8 -2 15", "-3R_1", "-3 -6 0 -9", r"\text{new }R_3", "0 2 -2 6"), self.khu(A, 2, "R_3-3R_1", "0 2 -2 6"), td="Column 1: clear row 3", nghi=0.9)
        khung = SurroundingRectangle(VGroup(*[A.o[i][j] for i in (1, 2) for j in range(4)]), color=TIM, buff=0.2, stroke_width=4)
        self.canh("^Row one has done its job. From now on, leave it alone, and look only at the rows below. ^Next column. The pivot is the one in row two. ^Below it is a two. ^So row three minus two times row two. ^Zero, two minus two, negative two plus two, six minus four. That is zero, zero, zero, two.",
                  lambda: [FadeOut(A.nhan), Create(khung), "~#Now only rows 2 and 3"], FadeIn(p2), (r"2 : 1 = 2 \;\Rightarrow\; R_3 - 2R_2", XANH), cong("R_3", "0 2 -2 6", "-2R_2", "0 -2 2 -4", r"\text{new }R_3", "0 0 0 2"), self.khu(A, 2, "R_3-2R_2", "0 0 0 2"), td="Column 2: a smaller matrix", nghi=0.9)
        self.canh("Column three. ^In the last row there is a zero. So there is no pivot here. That is allowed: just move on to the next column. ^In column four, the last pivot is two.",
                  lambda: [FadeOut(A.nhan), FadeOut(khung), "~#No pivot in column 3: skip it"], FadeIn(p3), td="Column 3: skip")
        bac = VMobject().set_points_as_corners([A.cho(0, 0) + [-0.5, -0.52, 0], A.cho(0, 0) + [0.55, -0.52, 0], A.cho(1, 0) + [0.55, -0.52, 0], A.cho(1, 2) + [0.55, -0.52, 0], A.cho(2, 2) + [0.55, -0.52, 0], A.cho(2, 3) + [0.5, -0.52, 0]]).set_stroke(LUC, 6)
        self.canh("^Follow the staircase. Each pivot is to the right of the one above. ^This is row echelon form. If the question asks only for echelon form, you can stop here.",
                  Create(bac), ("#Row echelon form (REF)", LUC), td="REF reached", nghi=0.9)

        # ----- Đi lên: RREF -----
        self.canh("Part two: from echelon form to reduced form. Now go the other way, from the last pivot back to the first. ^First, make the last pivot a one. Divide row three by two.",
                  lambda: [FadeOut(bac), (r"~R_3 \to \tfrac12R_3", XANH), *self.khu(A, 2, r"\tfrac12R_3", "0 0 0 1")()], td="Part 2: make the last pivot 1", nghi=0.8)
        self.canh("Now clear what is above it. ^In row two there is a two, so row two minus two times row three. ^Row three is zeros except for the last entry. So only the last column changes. That is why we start from the right. ^In row one there is a three. Row one minus three times row three. Again, only one number changes.",
                  [(r"~R_2 - 2R_3", XANH), self.khu(A, 1, "R_2-2R_3", "0 1 -1 0")], "#Only column 4 changes", [(r"R_1 - 3R_3", XANH), self.khu(A, 0, "R_1-3R_3", "1 2 0 0")], td="Clear above the last pivot", nghi=0.9)
        self.canh("Next pivot, in row two. It is already a one. ^Above it there is a two, so row one minus two times row two. ^One minus zero is one, two minus two is zero, zero plus two is two, and zero. ^That is the new row one.",
                  (r"~2 : 1 = 2 \;\Rightarrow\; R_1 - 2R_2", XANH), cong("R_1", "1 2 0 0", "-2R_2", "0 -2 2 0", r"\text{new }R_1", "1 0 2 0"), self.khu(A, 0, "R_1-2R_2", "1 0 2 0"), td="Clear above the second pivot", nghi=0.9)
        self.canh("^Check the three conditions. A staircase, every pivot is one, and zeros above and below every pivot. ^Column three has no pivot, so two and negative one may stay. ^This is the reduced row echelon form of A.",
                  lambda: [FadeOut(A.nhan), "~#Staircase, pivots 1, zeros around"], "#Column 3 has no pivot", ("#Reduced row echelon form (RREF)", LUC), td="RREF reached", nghi=1)

        # ----- Tạo số 1 -----
        self.het_hinh()
        self.bang(x=1.0, rong=5.7, y=1.5)
        B = ve("3 4 5;2 1 0", (-3.7, 0.4, 0), cot=1.25)
        self.canh("^What if no row starts with a one? ^You could divide by three, but that gives fractions. ^Instead, make a one. Three minus two is one. So take row one minus row two. ^Now the multiplier is just two.",
                  B, "#No 1 in column 1", [(r"R_1 - R_2", XANH), self.khu(B, 0, "R_1-R_2", "1 3 5")], [(r"R_2 - 2R_1", XANH), self.khu(B, 1, "R_2-2R_1", "0 -5 -10")], td="No 1? Make one", nghi=0.8)
        self.canh("^Divide row two by negative five: zero, one, two. ^And row one minus three times row two. ^Reduced, and not a single fraction on the way.",
                  [(r"-\tfrac15R_2", XANH), self.khu(B, 1, r"-\tfrac15R_2", "0 1 2")], [(r"R_1 - 3R_2", XANH), self.khu(B, 0, "R_1-3R_2", "1 0 -1")], lambda: [FadeOut(B.nhan), (r"\text{RREF } \checkmark", LUC)], nghi=0.9)

        # ----- Lỗi hay gặp -----
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.5, 42, 0.14)
        self.canh("Four mistakes to avoid. ^One: clearing column two with row one. That brings back a number in column one. Use the row of the current pivot. ^Two: changing two rows at the same time, each using the other. Do one, write the matrix, then do the next. ^Three: multiplying a row by zero. That erases an equation. ^Four: forgetting the last entries of the row. The operation acts on the whole row.",
                  [sai(r"\text{1. Clear column 2 with } R_1"), (r"\quad\text{Use the row of the current pivot}", LUC)], [sai(r"\text{2. Change two rows at the same time}"), (r"\quad\text{One changed row at a time}", LUC)], [sai(r"\text{3. Multiply a row by } 0"), (r"\quad\text{Only by a nonzero number}", LUC)], [sai(r"\text{4. Change just one entry}"), (r"\quad\text{Change the whole row}", LUC)], td="Mistakes to avoid", nghi=1)
        self.nho([r"\text{Down, left to right: pivot, then clear below it}", r"\text{multiplier} = \text{number to remove} : \text{pivot}", r"\text{Column with no pivot: skip it}", r"\text{Up, right to left: pivot } 1 \text{, then clear above it}"],
                 "To recap. ^To reach echelon form, go down, from left to right. Choose a pivot, and clear everything below it. ^The multiplier is the number to remove, divided by the pivot. ^If a column has no pivot, skip it. ^To reach the reduced form, go back up, from right to left. Make each pivot a one, and clear everything above it.")
        self.luyen([mt("2 4 1 1 1; 1 2 1 0 2; 3 6 1 2 4")], "Find an REF, then the RREF.", "Your turn, with five columns, and some of them have no pivot. Bring this matrix to echelon form, and then to the reduced form. Pause the video, and write every step.", 84)
