import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.3", ten="Linear systems 1: Gaussian elimination on a 2×2 system",
    bia=("Gaussian", "elimination", "one row = one equation = one line", r"\left[\begin{array}{rr|r}1&2&4\\3&-1&5\end{array}\right]"),
    mo_ta="Solve x + 2y = 4, 3x − y = 5 with Gaussian elimination, and watch the matrix, the equations and the two lines side by side. Every row operation changes all three, but never the solution. At the end: a faster way, once you are comfortable.",
    luyen="Solve x + y + z = 6, x + 2y − z = 2, 2x + y + z = 7.", dap_an="R2 − R1 and R3 − 2R1 give y − 2z = −4 and −y − z = −5. Add them: −3z = −9, so z = 3, y = 2, x = 1.",
    the="gaussian elimination, system of linear equations, augmented matrix, row operations")

X1, X2, Y = -4.75, 0.45, 0.95  # tâm cột ma trận, chỗ dấu bằng của cột hệ, tâm theo chiều dọc
DAU = [[1, 2, 4], [3, -1, 5]]


class Bai2_3(Bai):
    # ----- Ba cột -----
    def pt(self, i, tex, y=None, co=50, mau=None):
        """Phương trình i, dấu bằng luôn thẳng cột, cùng độ cao với hàng i của ma trận."""
        m = MathTex(*tex.split("|"), font_size=co, color=mau or (XANH, DO)[i])
        return m.shift(np.array([X2, Y + (0.5 - i) if y is None else y, 0]) - m[1].get_center())

    def doi_pt(self, i, tex):
        cu, self.he[i] = self.he[i], self.pt(i, tex)
        return [FadeOut(cu), FadeIn(self.he[i])]

    def xoay(self, k, dau, cuoi):
        dau, cuoi = np.array(dau, float), np.array(cuoi, float)
        return UpdateFromAlphaFunc(self.d[k], lambda m, t: m.become(self.mp.duong(*(dau + t * (cuoi - dau)), (XANH, DO)[k])))

    def tinh(self, i, phep, pt_phep, h1, h2, kq, p1, p2, pk):
        """Phép tính viết song song: hàng của ma trận bên trái, phương trình ở giữa."""
        mau = (XANH, DO)[i]
        a, b = i + 1, 2 - i
        dau = VGroup(MathTex(phep, font_size=42, color=mau).move_to([X1, -0.72, 0]), chu(pt_phep, 26, mau).move_to([-0.1, -0.72, 0]))
        d = lambda t, h: t + " & " + " & ".join(h.split())
        s = r"{\def\arraystretch{1.3}\arraycolsep=4pt\begin{array}{r|rrr}" + d(f"R_{a}", h1) + r"\\" + d(phep.split("R_%d" % a, 1)[1].strip(), h2) + r"\\ \hline " + d(r"\text{new }R_%d" % a, kq) + r"\end{array}}"
        bang = MathTex(s, font_size=42)
        bang.scale(min(1, 4.1 / bang.width)).move_to([X1, -2.05, 0])
        ys = [bang.get_top()[1] - 0.2, -2.05 + 0.02, bang.get_bottom()[1] + 0.2]
        cot2 = VGroup(*[self.pt(0, t, y, 42, m) for t, y, m in zip((p1, p2, pk), ys, (MUC, MUC, mau))])
        gach = Line([-1.35, (ys[1] + ys[2]) / 2, 0], [1.25, (ys[1] + ys[2]) / 2, 0], color=MUC, stroke_width=2)
        self.pb = VGroup(dau, bang, cot2, gach)
        return dau, [bang, cot2, gach]

    def bo_tinh(self):
        cu, self.pb = getattr(self, "pb", None), None
        return [FadeOut(cu)] if cu is not None else []

    def construct(self):
        mp = self.mp = Phang(goc=(2.65, -1.75), u=0.8, x=(-0.8, 4.8), y=(-0.9, 4.6), so=True)
        self.d = [mp.duong(1, 2, 4, XANH), mp.duong(3, -1, 5, DO)]
        nghiem = Dot(mp.p(2, 1), radius=0.12, color=LUC).set_z_index(5)
        hoi = Circle(0.32, color=LUC, stroke_width=5).move_to(nghiem)
        cau = VGroup(chu("Where do these", 50, dam=True), chu("two lines cross?", 50, dam=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-6.3, 0.6, 0], aligned_edge=LEFT)
        self.moc.append((0, "The problem"))
        self.canh("^Where do these two lines cross? ^Answering that is exactly what it means to solve a linear system.",
                  [FadeIn(mp.hinh), Create(self.d[0]), Create(self.d[1]), FadeIn(cau)], [FadeIn(nghiem), Create(hoi)])

        # ----- Dựng ba cột -----
        ten = [chu(t, 30, NHAT, dam=True).move_to([x, 2.4 - 0.04 * (t == "System"), 0]) for t, x in (("Matrix", X1), ("System", -0.1), ("Picture", 4.5))]
        ke = VGroup(*[DashedLine([x, 2.6, 0], [x, -3.5, 0], color=KE, stroke_width=3) for x in (-2.0, 1.75)])
        self.he = [self.pt(0, "x + 2y|=|4"), self.pt(1, "3x - y|=|5")]
        self.canh("Here is the system. ^Each equation is one line. ^x plus two y equals four is the blue line. ^Three x minus y equals five is the red one.",
                  [FadeOut(cau), FadeOut(hoi), ten[1], ten[2], FadeIn(ke[1])], [self.he[0], Indicate(self.d[0], color=XANH, scale_factor=1.04)], [self.he[1], Indicate(self.d[1], color=DO, scale_factor=1.04)], td="Each equation is a line")
        M = self.M = MaTran(DAU, [X1, Y, 0], cot=1.05, hang=1.0, co=54)
        ncot = VGroup(MathTex("x", font_size=34, color=NHAT).move_to([M.cho(1, 0)[0], -0.35, 0]), MathTex("y", font_size=34, color=NHAT).move_to([M.cho(1, 1)[0], -0.35, 0]), chu("right side", 20, NHAT).move_to([M.cho(1, 2)[0], -0.35, 0]))
        self.canh(
                  "Now the matrix. ^Keep only the numbers: ^the x coefficients, the y coefficients, and then the right side. This is called the augmented matrix.",
                  [ten[0], FadeIn(ke[0]), FadeIn(M.ngoac)], [*[TransformFromCopy(self.he[i], M.o[i][j]) for i in (0, 1) for j in range(3)], FadeIn(ncot)], td="Keep only the numbers", nghi=0.6)
        dai = lambda i: RoundedRectangle(corner_radius=0.15, width=8.2, height=0.9, stroke_width=0, fill_color=("#BFD3F7", "#F6C9C5")[i], fill_opacity=0.8).move_to([-2.45, Y + 0.5 - i, 0]).set_z_index(-3)
        b0, b1 = dai(0), dai(1)
        self.canh("So we have three views of the same thing. ^Row one is equation one, and the blue line. ^Row two is equation two, and the red line. ^Whatever we do to a row, happens in all three.",
                  [FadeIn(b0), Indicate(self.d[0], color=XANH, scale_factor=1.04)], [FadeOut(b0), FadeIn(b1), Indicate(self.d[1], color=DO, scale_factor=1.04)], [FadeOut(b1), FadeOut(ncot)], td="One row = one equation = one line")

        # ----- Bước 1 -----
        dau, than = self.tinh(1, "R_2 - 3R_1", "Eq. 2 − 3 × Eq. 1", "3 -1 5", "-3 -6 -12", "0 -7 -7", "3x - y|=|5", "-3x - 6y|=|-12", "-7y|=|-7")
        tru = M.tru(0, 0)
        self.canh("Step one: clear x from row two. ^The pivot is one, and below it is a three. ^So take row two, minus three times row one. In the system, that is equation two, minus three times equation one.",
                  FadeIn(tru), dau, td="Step 1: clear x from row 2")
        self.canh("^The arithmetic is the same on both sides. Three minus three is zero. Negative one minus six is negative seven. Five minus twelve is negative seven.", than, nghi=0.5)
        self.canh("^So row two becomes zero, negative seven, negative seven. ^In the system, x is gone from equation two. ^And in the picture, the red line turns until it is flat. It still passes through the same point.",
                  [M.doi(1, 0, 0), M.doi(1, 1, -7), M.doi(1, 2, -7)], lambda: self.doi_pt(1, "-7y|=|-7"), [self.xoay(1, (3, -1, 5), (0, -7, -7)), Flash(nghiem, color=LUC, flash_radius=0.35)], lau=2.2, nghi=0.7)

        # ----- Bước 2 -----
        nhe = lambda phep, s, i: VGroup(MathTex(phep, font_size=42, color=(XANH, DO)[i]).move_to([X1, -0.72, 0]), chu(s, 26, (XANH, DO)[i]).move_to([-0.1, -0.72, 0]))
        p2 = nhe(r"R_2 \div (-7)", "Eq. 2 ÷ (−7)", 1)
        self.canh(
                  "^Step two: divide row two by negative seven. ^Row two becomes zero, one, one. ^Equation two becomes y equals one. ^The line does not move. It is the same line, with a simpler equation.",
                  lambda: [*self.bo_tinh(), p2], [M.doi(1, 1, 1), M.doi(1, 2, 1)], lambda: self.doi_pt(1, "y|=|1"), Indicate(self.d[1], color=DO, scale_factor=1.04), td="Step 2: simplify row 2", nghi=0.6)

        # ----- Bước 3 -----
        dau, than = self.tinh(0, "R_1 - 2R_2", "Eq. 1 − 2 × Eq. 2", "1 2 4", "0 -2 -2", "1 0 2", "x + 2y|=|4", "-2y|=|-2", "x|=|2")
        tru2 = M.tru(1, 1)
        self.canh("Step three: clear y from row one. ^The pivot is the one in row two. ^So take row one, minus twice row two. ^One stays one. Two minus two is zero. Four minus two is two.",
                  [FadeOut(p2), FadeOut(tru), FadeIn(tru2)], dau, than, td="Step 3: clear y from row 1")
        self.canh("^Row one becomes one, zero, two. ^Equation one becomes x equals two. ^And the blue line turns until it stands upright.",
                  [M.doi(0, 1, 0), M.doi(0, 2, 2)], lambda: self.doi_pt(0, "x|=|2"), [self.xoay(0, (1, 2, 4), (1, 0, 2)), Flash(nghiem, color=LUC, flash_radius=0.35)], lau=2, nghi=0.7)
        td_ = MathTex("(2,\\,1)", font_size=38, color=LUC).set_background_stroke(color=GIAY, width=8).move_to(mp.p(2.75, 0.5))
        kq = [chu("RREF", 34, LUC, dam=True).move_to([X1, -0.8, 0]), MathTex(r"x = 2,\;\; y = 1", font_size=48, color=LUC).move_to([-0.1, -0.8, 0])]
        self.canh("Now all three say the same thing. ^The matrix is in reduced form. ^The system reads: x is two, y is one. ^And the lines cross at the point two, one.",
                  lambda: [*self.bo_tinh(), FadeOut(tru2), kq[0]], kq[1], [td_, Flash(nghiem, color=LUC, flash_radius=0.4)], td="Read the answer", nghi=0.8)
        thu = VGroup(MathTex(r"2 + 2\cdot 1 = 4\ \checkmark", font_size=44, color=XANH), MathTex(r"3\cdot 2 - 1 = 5\ \checkmark", font_size=44, color=DO)).arrange(DOWN, buff=0.3).move_to([-0.1, -2.1, 0])
        self.canh("Check it in the original equations. ^Two plus two times one is four. ^Three times two, minus one, is five. Both are correct.", thu[0], thu[1], td="Check", nghi=0.6)

        # ----- Nhanh hơn -----
        self.canh("^Once you are comfortable, you can go faster. You do not have to start with x. ^Pick the number that makes the arithmetic easy. ^Here, y has a negative one in row two, so clear y first.",
                  lambda: [FadeOut(thu), FadeOut(kq[0]), FadeOut(kq[1]), FadeOut(td_), M.doi(0, 1, 2), M.doi(0, 2, 4), M.doi(1, 0, 3), M.doi(1, 1, -1), M.doi(1, 2, 5), *self.doi_pt(0, "x + 2y|=|4"), *self.doi_pt(1, "3x - y|=|5"), self.xoay(0, (1, 0, 2), (1, 2, 4)), self.xoay(1, (0, 1, 1), (3, -1, 5))],
                  None, lambda: FadeIn(M.tru(1, 1)), td="Faster, once you are comfortable", lau=1.5)
        dau, than = self.tinh(0, "R_1 + 2R_2", "Eq. 1 + 2 × Eq. 2", "1 2 4", "6 -2 10", "7 0 14", "x + 2y|=|4", "6x - 2y|=|10", "7x|=|14")
        self.canh("^Row one plus twice row two. ^One plus six is seven, two minus two is zero, four plus ten is fourteen. ^Seven x is fourteen, so x is two. The blue line stands up in a single move.",
                  dau, than, lambda: [M.doi(0, 0, 7), M.doi(0, 1, 0), M.doi(0, 2, 14), *self.doi_pt(0, "7x|=|14"), self.xoay(0, (1, 2, 4), (7, 0, 14))], lau=2)
        the = MathTex(r"6 - y = 5 \;\Rightarrow\; y = 1", font_size=38, color=LUC).move_to([-0.1, -0.9, 0])
        self.canh("^Put x equals two into equation two. Six minus y is five, so y is one. ^Same answer, with one elimination instead of two.",
                  lambda: [*self.bo_tinh(), the], [td_.copy(), Flash(nghiem, color=LUC, flash_radius=0.4)], nghi=0.8)
        self.nho([r"\text{One row} = \text{one equation} = \text{one line}", r"\text{Row operations change the lines, not the solution}", r"\text{So the order is up to you: pick easy numbers}"],
                 "To recap. ^One row is one equation, and one line. ^Row operations change the lines, but never the solution. ^So the order is up to you. And from the next lesson on, we will work with the matrix alone.")
        self.luyen([r"\left\{\begin{aligned} x + y + z &= 6 \\ x + 2y - z &= 2 \\ 2x + y + z &= 7\end{aligned}\right."], "Same idea, one more row.", "Your turn, with one more unknown. The idea is the same: clear x from the rows below, and then clear y.", 90)
