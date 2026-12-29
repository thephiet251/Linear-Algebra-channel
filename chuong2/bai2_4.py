"""Bài 2: hệ ba ẩn, khử Gauss theo thứ tự chỉ số rồi làm lại bằng cách tự chọn trụ."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.khung import *

TRAI, PHAI = -3.45, 3.6  # tâm của hai nửa khung hình
DAU = [[3, 2, 1, 3], [2, 3, 2, 3], [4, 4, 1, 2]]
F = r"\tfrac{%s}{%s}"


def ps(a, b):
    return ("-" if a < 0 else "") + F % (abs(a), b)


class Bai02(BaiGiai):
    def dem_ps(self, n):
        """Bộ đếm phân số ở góc dưới bên phải."""
        moi = VGroup(chu(tr("Số phân số đã viết:", "Fractions written:"), 28, NHAT),
                     chu(str(n), 54, DO if n else LUC, dam=True)).arrange(RIGHT, buff=0.3).move_to([PHAI, -3.45, 0])
        cu = getattr(self, "dem", None)
        self.dem = moi
        if cu is None:
            return FadeIn(moi)
        return AnimationGroup(FadeOut(cu[1], shift=UP * 0.2), FadeIn(moi[1], shift=UP * 0.2),
                              ReplacementTransform(cu[0], moi[0]))

    def bien_doi(self, mt, i, op, dong, moi, cho=0.0, dem=None):
        """Hiện phép biến đổi hàng i, rồi tính và thay lần lượt bốn số của hàng đó."""
        op = MathTex(hang(op), font_size=50, color=mt.mau[i]).move_to([PHAI, 1.2, 0])
        if self.bt is not None:
            self.play(FadeOut(self.bt), run_time=0.3)
        self.play(Write(op), run_time=1)
        if cho:
            self.wait(cho)
        dg = VGroup(*[MathTex(d, font_size=44) for d in dong]).arrange(DOWN, buff=0.22)
        for d in dg:
            d.align_to(dg, LEFT)
        dg.next_to(op, DOWN, 0.4)
        for j, d in enumerate(dg):
            self.play(FadeIn(d, shift=RIGHT * 0.2), mt.doi(i, j, moi[j]), run_time=0.75)
            self.wait(0.2)
        if dem is not None:
            self.play(self.dem_ps(dem), run_time=0.5)
        self.bt = VGroup(op, dg)

    def giai_nguoc(self, dong, cho):
        """Ba dòng thế ngược, cách nhau `cho` giây."""
        self.play(FadeOut(self.bt), run_time=0.3)
        g = VGroup(*[VGroup(MathTex(a, font_size=42, color=m), MathTex(r"\Rightarrow " + b, font_size=46, color=LUC)
                            ).arrange(RIGHT, buff=0.25) for a, b, m in dong]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        g.scale(min(1, 6.1 / g.width)).move_to([3.35, -0.7, 0])
        for d, c in zip(g, cho):
            self.play(Write(d), run_time=1.1)
            if c:
                self.wait(c)
        self.bt = g

    def construct(self):
        self.bt = None
        he = VGroup(*[MathTex(t, font_size=72, color=m) for t, m in (
            (r"3x_1 + 2x_2 + x_3 = 3", XANH), (r"2x_1 + 3x_2 + 2x_3 = 3", DO), (r"4x_1 + 4x_2 + x_3 = 2", CAM))
                      ]).arrange(DOWN, buff=0.4, aligned_edge=RIGHT)
        hoi = chu(tr("Một hệ, hai cách giải", "One system, solved twice"), 50, dam=True)
        VGroup(hoi, he).arrange(DOWN, buff=0.7)
        with self.giang("Let's solve one system twice. First in the textbook order. Then the faster way, for when you are comfortable.",
                        "Ta sẽ giải một hệ theo hai cách. Trước hết theo đúng thứ tự trong sách. Sau đó là cách nhanh hơn, khi bạn đã quen."):
            self.play(FadeIn(hoi, shift=UP * 0.2), LaggedStart(*[Write(e) for e in he], lag_ratio=0.35), run_time=2.6)

        mt = MaTran(DAU, [TRAI, 0.35, 0], cot=1.25, hang=1.15, co=56)
        ten = VGroup(*[MathTex(f"x_{j + 1}", font_size=38, color=NHAT).move_to(mt.cho(0, j) + UP * 0.95) for j in range(3)])
        with self.giang("As before, keep only the numbers. One column for each variable, then the right-hand side.",
                        "Như bài trước, chỉ giữ lại các con số. Mỗi ẩn một cột, rồi đến vế phải."):
            self.play(FadeOut(hoi), self.tieu_de(tr("Viết ma trận mở rộng", "Augmented matrix")),
                      he.animate.scale(0.62).move_to([PHAI, 2.65, 0]), Create(mt.ngoac), run_time=1.2)
            self.play(LaggedStart(*[TransformFromCopy(he[i], mt.o[i][j]) for i in range(3) for j in range(4)],
                                  lag_ratio=0.08), run_time=1.8)
            self.play(FadeIn(ten, shift=DOWN * 0.15), FadeOut(he), run_time=0.7)  # từ đây chỉ làm trên ma trận

        # ---------- Cách 1 ----------
        with self.giang("Way one: go by index. Clear x₁ using row one, then clear x₂ using row two.",
                        "Cách 1: đi theo chỉ số tăng dần. Khử x₁ bằng hàng một, rồi khử x₂ bằng hàng hai.",
                        "Way one: go by index. Clear x one, using row one. Then clear x two, using row two."):
            self.play(self.tieu_de(tr("Cách 1: theo chỉ số tăng dần", "Way 1: by increasing index")), run_time=0.7)
            self.wait(1)
            t1 = mt.tru(0, 0)
            self.play(FadeIn(t1, scale=0.6), Indicate(ten[0], color=MUC), run_time=0.9)
            self.wait(0.9)
            t2 = mt.tru(1, 1)
            self.play(FadeIn(t2, scale=0.6), Indicate(ten[1], color=MUC), run_time=0.9)
            self.play(FadeOut(t2), self.dem_ps(0), run_time=0.6)
        with self.giang("The pivot is 3, and row two starts with 2. So subtract two thirds of row one. We get 0, 5/3, 4/3, and 1.",
                        "Trụ là 3, còn hàng hai bắt đầu bằng 2. Vậy trừ đi hai phần ba hàng một. Ta được 0, 5/3, 4/3 và 1.",
                        "The pivot is three, and row two starts with two. So subtract two thirds of row one. We get zero, five thirds, four thirds, and one."):
            self.wait(2.2)
            self.bien_doi(mt, 1, r"H_2 \to H_2 - \tfrac{2}{3}H_1",
                          [r"2 - \tfrac23\cdot 3 = 0", r"3 - \tfrac23\cdot 2 = \tfrac53", r"2 - \tfrac23\cdot 1 = \tfrac43", r"3 - \tfrac23\cdot 3 = 1"],
                          [0, ps(5, 3), ps(4, 3), 1], 1.0, dem=3)
        with self.giang("Row three starts with 4, so subtract four thirds of row one. We get 0, 4/3, −1/3, and −2.",
                        "Hàng ba bắt đầu bằng 4, nên trừ đi bốn phần ba hàng một. Ta được 0, 4/3, −1/3 và −2.",
                        "Row three starts with four, so subtract four thirds of row one. We get zero, four thirds, negative one third, and negative two."):
            self.wait(1.2)
            self.bien_doi(mt, 2, r"H_3 \to H_3 - \tfrac{4}{3}H_1",
                          [r"4 - \tfrac43\cdot 3 = 0", r"4 - \tfrac43\cdot 2 = \tfrac43", r"1 - \tfrac43\cdot 1 = -\tfrac13", r"2 - \tfrac43\cdot 3 = -2"],
                          [0, ps(4, 3), ps(-1, 3), -2], 0.8, dem=6)
        with self.giang("Next, x₂. The pivot is 5/3, so the multiplier is 4/5. Row three becomes 0, 0, −7/5, −14/5.",
                        "Tiếp theo là x₂. Trụ là 5/3, nên hệ số nhân là 4/5. Hàng ba thành 0, 0, −7/5, −14/5.",
                        "Next, x two. The pivot is five thirds, so the multiplier is four fifths. Row three becomes zero, zero, negative seven fifths, and negative fourteen fifths."):
            t2 = mt.tru(1, 1)
            self.play(FadeOut(t1), FadeIn(t2, scale=0.6), run_time=0.8)
            self.wait(1.6)
            self.bien_doi(mt, 2, r"H_3 \to H_3 - \tfrac{4}{5}H_2",
                          [r"0 - \tfrac45\cdot 0 = 0", r"\tfrac43 - \tfrac45\cdot\tfrac53 = 0", r"-\tfrac13 - \tfrac45\cdot\tfrac43 = -\tfrac75", r"-2 - \tfrac45\cdot 1 = -\tfrac{14}{5}"],
                          [0, 0, ps(-7, 5), ps(-14, 5)], 1.0, dem=9)
        with self.giang("Now read from the bottom up. x₃ = 2. Then x₂ = −1. And x₁ = 1.",
                        "Giờ đọc từ dưới lên. x₃ = 2. Rồi x₂ = −1. Và x₁ = 1.",
                        "Now read from the bottom up. x three equals two. Then, x two equals negative one. And x one equals one.", nghi=1.2):
            self.play(FadeOut(t2), run_time=0.4)
            self.giai_nguoc([(r"-\tfrac75x_3 = -\tfrac{14}5", "x_3 = 2", CAM), (r"\tfrac53x_2 + \tfrac43\cdot 2 = 1", "x_2 = -1", DO),
                             (r"3x_1 + 2(-1) + 2 = 3", "x_1 = 1", XANH)], (0.8, 0.6, 0))
        with self.giang("This always works. But we had to carry nine fractions, and every one is a chance to slip.",
                        "Cách này lúc nào cũng làm được. Nhưng ta phải mang theo chín phân số, và chỗ nào cũng dễ tính nhầm."):
            self.wait(1.6)
            self.play(Indicate(self.dem, color=DO, scale_factor=1.2), run_time=1.2)

        # ---------- Cách 2 ----------
        moi = MaTran(DAU, [TRAI, 0.35, 0], cot=1.25, hang=1.15, co=56)
        with self.giang("Way two. Start again, and look for the easiest number, not the first one. Here is a 1, in row one, under x₃.",
                        "Cách 2. Làm lại từ đầu, và tìm số dễ nhất chứ không phải số đầu tiên. Đây là số 1, ở hàng một, cột x₃.",
                        "Way two. Start again, and look for the easiest number, not the first one. Here is a one, in row one, under x three."):
            self.play(self.tieu_de(tr("Cách 2: tự chọn trụ dễ nhất", "Way 2: pick the easiest pivot")),
                      FadeOut(self.bt), FadeOut(mt), FadeIn(moi), self.dem_ps(0), run_time=1)
            self.bt, mt = None, moi
            self.wait(3)
            t1 = mt.tru(0, 2)
            self.play(FadeIn(t1, scale=0.6), Indicate(ten[2], color=MUC), run_time=0.9)
        with self.giang("Is that allowed? Yes. We still just add multiples of one row to another, so the solution stays the same.",
                        "Làm vậy có được không? Được. Ta vẫn chỉ cộng bội của hàng này vào hàng khác, nên nghiệm không đổi."):
            self.bt = VGroup(chu(tr("Vẫn là phép biến đổi hàng", "Still a row operation,"), 34),
                             chu(tr("nên nghiệm giữ nguyên.", "so the solution is the same."), 34, LUC, dam=True)
                             ).arrange(DOWN, buff=0.25).move_to([PHAI, -0.6, 0])
            self.wait(1.2)
            self.play(FadeIn(self.bt[0], shift=UP * 0.2), run_time=0.7)
            self.wait(1.2)
            self.play(FadeIn(self.bt[1], shift=UP * 0.2), run_time=0.7)
        with self.giang("Clear x₃ from row two: subtract twice row one. We get −4, −1, 0, −3.",
                        "Khử x₃ ở hàng hai: trừ hai lần hàng một. Ta được −4, −1, 0, −3.",
                        "Clear x three from row two: subtract twice row one. We get negative four, negative one, zero, negative three."):
            self.wait(0.8)
            self.bien_doi(mt, 1, r"H_2 \to H_2 - 2H_1",
                          [r"2 - 2\cdot 3 = -4", r"3 - 2\cdot 2 = -1", r"2 - 2\cdot 1 = 0", r"3 - 2\cdot 3 = -3"], [-4, -1, 0, -3], 0.7)
        with self.giang("And from row three: subtract row one. We get 1, 2, 0, −1.",
                        "Rồi ở hàng ba: trừ hàng một. Ta được 1, 2, 0, −1.",
                        "And from row three: just subtract row one. We get one, two, zero, negative one."):
            self.bien_doi(mt, 2, r"H_3 \to H_3 - H_1",
                          [r"4 - 3 = 1", r"4 - 2 = 2", r"1 - 1 = 0", r"2 - 3 = -1"], [1, 2, 0, -1], 0.3)
        with self.giang("Row one has done its job, so leave it alone. In the other two rows there is another 1, under x₁. That is the next pivot.",
                        "Hàng một xong việc rồi, để yên nó. Trong hai hàng còn lại có một số 1 nữa, ở cột x₁. Đó là trụ tiếp theo.",
                        "Row one has done its job, so leave it alone. In the other two rows there is another one, under x one. That is the next pivot."):
            self.play(FadeOut(self.bt), run_time=0.4)
            self.bt = None
            self.play(FadeOut(t1), *[x.animate.set_opacity(0.3) for x in mt.o[0]], run_time=0.9)
            self.wait(2.4)
            t2 = mt.tru(2, 0)
            self.play(FadeIn(t2, scale=0.6), Indicate(ten[0], color=MUC), run_time=0.9)
        with self.giang("Row two plus four times row three: 0, 7, 0, −7.",
                        "Hàng hai cộng bốn lần hàng ba: 0, 7, 0, −7.",
                        "Row two, plus four times row three. That is zero, seven, zero, negative seven."):
            self.bien_doi(mt, 1, r"H_2 \to H_2 + 4H_3",
                          [r"-4 + 4\cdot 1 = 0", r"-1 + 4\cdot 2 = 7", r"0 + 4\cdot 0 = 0", r"-3 + 4(-1) = -7"], [0, 7, 0, -7], 0.4)
        with self.giang("So x₂ = −1. Row three gives x₁ = 1. Row one gives x₃ = 2. Same answer, and not a single fraction.",
                        "Vậy x₂ = −1. Hàng ba cho x₁ = 1. Hàng một cho x₃ = 2. Cùng đáp số, mà không có phân số nào.",
                        "So x two equals negative one. Row three gives x one equals one. Row one gives x three equals two. Same answer, and not a single fraction.", nghi=1.2):
            self.play(FadeOut(t2), *[x.animate.set_opacity(1) for x in mt.o[0]], run_time=0.4)
            self.giai_nguoc([(r"7x_2 = -7", "x_2 = -1", DO), (r"x_1 + 2(-1) = -1", "x_1 = 1", CAM),
                             (r"3\cdot 1 + 2(-1) + x_3 = 3", "x_3 = 2", XANH)], (0.9, 0.9, 0.6))
            self.play(Indicate(self.dem, color=LUC, scale_factor=1.2), run_time=1)

        # ---------- Cách chọn trụ ----------
        quy = VGroup(*[VGroup(chu(str(k + 1), 52, m, dam=True), chu(s, 38)).arrange(RIGHT, buff=0.4) for k, (s, m) in enumerate((
            (tr("Tìm số 1 hoặc −1 trước.", "Look for a 1 or a −1 first."), XANH),
            (tr("Ưu tiên cột đã có sẵn số 0.", "Prefer a column that already has zeros."), DO),
            (tr("Mỗi hàng, mỗi cột chỉ làm trụ một lần.", "Use each row and each column only once."), CAM)))
                       ]).arrange(DOWN, buff=0.65, aligned_edge=LEFT).move_to([-6.1, 0.35, 0], aligned_edge=LEFT)
        with self.giang("How do you choose? First, look for a 1 or a −1.",
                        "Chọn trụ thế nào? Thứ nhất, tìm số 1 hoặc −1.",
                        "How do you choose? First, look for a one, or a negative one.", nghi=0.4):
            self.play(self.tieu_de(tr("Chọn trụ thế nào?", "How to choose a pivot")),
                      FadeOut(VGroup(mt, ten, self.bt, self.dem)), run_time=0.8)
            self.play(FadeIn(quy[0], shift=RIGHT * 0.3), run_time=0.7)
        with self.giang("Second, prefer a column that already has zeros. That is less work.",
                        "Thứ hai, ưu tiên cột đã có sẵn số 0, vì đỡ phải khử.", nghi=0.4):
            self.play(FadeIn(quy[1], shift=RIGHT * 0.3), run_time=0.7)
        with self.giang("Third, use each row and each column as a pivot only once. Otherwise you undo your own work.",
                        "Thứ ba, mỗi hàng và mỗi cột chỉ làm trụ một lần. Nếu không, bạn sẽ phá mất phần vừa khử."):
            self.play(FadeIn(quy[2], shift=RIGHT * 0.3), run_time=0.7)
        with self.giang("One warning. If a question asks for row echelon form, stay with the standard order.",
                        "Một lưu ý: nếu đề yêu cầu đưa về dạng bậc thang, hãy làm theo thứ tự chuẩn."):
            luu = chu(tr("Đề yêu cầu dạng bậc thang? Dùng Cách 1.", "Asked for row echelon form? Use Way 1."), 32, NHAT
                      ).move_to([-6.1, -2.7, 0], aligned_edge=LEFT)
            self.wait(0.8)
            self.play(FadeIn(luu), run_time=0.8)

        with self.giang("Your turn. Solve this system, and tell me: which pivot would you pick first?",
                        "Đến lượt bạn. Hãy giải hệ này, và cho mình biết: bạn sẽ chọn trụ nào trước?", nghi=3):
            self.play(FadeOut(VGroup(quy, luu, self.td)), run_time=0.6)
            tt = VGroup(chu(tr("Đến lượt bạn", "Your turn"), 58, dam=True),
                        MathTex(r"\begin{cases} 2x_1 + 5x_2 + 3x_3 = 9 \\ 3x_1 + x_2 + 2x_3 = 3 \\ 5x_1 + 2x_2 + 4x_3 = 5 \end{cases}", font_size=76),
                        chu(tr("Bạn sẽ chọn trụ nào trước?", "Which pivot would you pick first?"), 34, NHAT)).arrange(DOWN, buff=0.55)
            self.play(FadeIn(tt[0], shift=UP * 0.2), run_time=0.6)
            self.play(Write(tt[1]), run_time=2)
            self.play(FadeIn(tt[2]), run_time=0.6)


class Bia02(BaiGiai):
    """Ảnh bìa YouTube (1280x720)."""

    def construct(self):
        self.add(VGroup(*([chu("Khử Gauss", 92, dam=True)] if CHU == "vi" else
                          [chu("Gaussian", 80, dam=True), chu("elimination", 80, dam=True)]),
                        chu(tr("không phân số", "no fractions"), 66, DO, dam=True),
                        chu(tr("chọn trụ khéo", "pick a smart pivot"), 46, NHAT)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([-6.4, 0, 0], aligned_edge=LEFT))
        mt = MaTran([r[:3] for r in DAU], [3.9, 0, 0], cot=1.5, hang=1.6, co=110)
        mt.ngoac.remove(mt.ngoac[1])
        self.add(mt, mt.tru(0, 2))
