"""Bài 1: giải hệ hai phương trình bằng khử Gauss, nhìn từng bước trên hình."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.khung import *

TRAI = -3.6  # trục giữa của nửa trái


class Bai01(BaiGiai):
    def xoay(self, duong, dau, cuoi, mau, giay):
        """Biến đường thẳng `dau` thành `cuoi` đúng như phép biến đổi hàng đang làm."""
        dau, cuoi = np.array(dau, float), np.array(cuoi, float)
        self.play(UpdateFromAlphaFunc(
            duong, lambda m, t: m.become(self.mp.duong(*(dau + t * (cuoi - dau)), mau))),
            run_time=giay, rate_func=smooth)

    def nhan(self, tex, mau, cho):
        return MathTex(tex, font_size=38, color=mau).move_to(cho).set_background_stroke(
            color=GIAY, width=8)

    def construct(self):
        mp = self.mp = MatPhang()
        d1, d2 = mp.duong(1, 2, 4, XANH), mp.duong(3, -1, 5, DO)
        nghiem = Dot(mp.p(2, 1), radius=0.13, color=LUC).set_z_index(5)
        hoi = Circle(0.33, color=LUC, stroke_width=5).move_to(mp.p(2, 1))

        with self.giang("Where do these two lines cross? Answering that is exactly what it means to solve a linear system.",
                        "Hai đường thẳng này cắt nhau ở đâu? Trả lời câu hỏi đó chính là giải một hệ phương trình tuyến tính."):
            cau = VGroup(chu(tr("Hai đường này", "Where do these"), 50, dam=True),
                         chu(tr("cắt nhau ở đâu?", "two lines cross?"), 50, dam=True)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([TRAI, 0.6, 0])
            self.add(mp.hinh)
            self.play(Create(d1), Create(d2), FadeIn(cau, shift=UP * 0.2), run_time=1.3)
            self.play(Create(hoi), FadeIn(nghiem, scale=0.3), run_time=0.7)
            self.play(Indicate(hoi, color=LUC, scale_factor=1.3))

        he = MathTex(r"x + 2y &= 4 \\ 3x - y &= 5", font_size=62)
        he[0].move_to([TRAI, 1.7, 0])
        # Tô màu từng phương trình theo vị trí dọc của ký hiệu
        pt1 = VGroup(*[m for m in he[0] if m.get_y() > 1.7]).set_color(XANH)
        pt2 = VGroup(*[m for m in he[0] if m.get_y() <= 1.7]).set_color(DO)
        n1 = self.nhan("x+2y=4", XANH, mp.p(1.0, 2.4))
        n2 = self.nhan("3x-y=5", DO, mp.p(4.15, 3.6))

        with self.giang("Here is the problem: x + 2y = 4, and 3x − y = 5. Each equation is one line.",
                        "Đề bài: x + 2y = 4, và 3x − y = 5. Mỗi phương trình là một đường thẳng.",
                        "Here is the problem: x plus two y equals four, and three x minus y equals five. Each equation is one line."):
            self.play(FadeOut(cau), FadeOut(hoi), self.tieu_de(tr("Đề bài: giải hệ phương trình", "Solve the system")), run_time=0.7)
            self.wait(0.6)
            self.play(Write(pt1), run_time=1.3)
            self.play(Write(pt2), run_time=1.3)
            self.wait(0.6)
            self.play(TransformFromCopy(pt1, n1), TransformFromCopy(pt2, n2), run_time=1.2)

        DAU = [[1, 2, 4], [3, -1, 5]]
        mt = MaTran(DAU, [TRAI, -0.65, 0])
        cot = VGroup(*[MathTex(s, font_size=36, color=NHAT).move_to(mt.cho(1, j) + DOWN * 0.85)
                       for j, s in enumerate(("x", "y"))],
                     chu(tr("vế phải", "right side"), 20, NHAT).move_to(mt.cho(1, 2) + DOWN * 0.85))
        with self.giang("Keep only the numbers, in an augmented matrix: the x coefficients, the y coefficients, then the right-hand side.",
                        "Chỉ giữ lại các con số, xếp vào ma trận mở rộng: hệ số của x, hệ số của y, rồi đến vế phải."):
            self.play(self.tieu_de(tr("Viết ma trận mở rộng", "Augmented matrix")), Create(mt.ngoac), run_time=1)
            self.play(LaggedStart(*[TransformFromCopy(pt1 if i == 0 else pt2, mt.o[i][j])
                                    for i in range(2) for j in range(3)], lag_ratio=0.12), run_time=2)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cot], lag_ratio=0.6), run_time=2.2)

        def phep(tex):
            return MathTex(hang(tex), font_size=50, color=MUC).move_to([TRAI, -2.65, 0])

        def tinh(tex):
            return MathTex(tex, font_size=44, color=MUC).move_to([TRAI, -3.35, 0])

        def tung_o(i, cac_o, khoanh):
            """Đổi lần lượt từng số ở hàng i, mỗi số kèm phép tính và lời đọc."""
            for k, (en, vi, loi, bt, j, moi) in enumerate(cac_o):
                with self.giang(en, vi, loi, nghi=0.25):
                    t = tinh(bt)
                    self.play(FadeIn(t), *([FadeOut(khoanh)] if k == 0 else []), run_time=0.4)
                    self.wait(0.4)
                    self.play(mt.doi(i, j, moi), run_time=0.7)
                self.remove(t)

        op = phep(r"H_2 \to H_2 - 3H_1")
        with self.giang("Step 1: clear x from row two. It has a 3 there, so take row two minus three times row one.",
                        "Bước 1: khử x ở hàng hai. Ở đó có số 3, nên lấy hàng hai trừ ba lần hàng một.",
                        "Step one: clear x from row two. It has a three there, so take row two minus three times row one."):
            self.play(self.tieu_de(tr("Bước 1: khử x ở hàng 2", "Step 1: clear x from row 2")), FadeOut(cot), run_time=0.8)
            khoanh = Circle(0.4, color=DO, stroke_width=4).move_to(mt.o[1][0])
            self.play(Create(khoanh), run_time=0.8)
            self.wait(1.6)
            self.play(Write(op), run_time=1.3)
        tung_o(1, (
            ("3 − 3 = 0.", "3 − 3 = 0.", "Three minus three is zero.", r"3 - 3\cdot 1 = 0", 0, 0),
            ("−1 − 6 = −7.", "−1 − 6 = −7.", "Negative one minus six is negative seven.", r"-1 - 3\cdot 2 = -7", 1, -7),
            ("5 − 12 = −7.", "5 − 12 = −7.", "Five minus twelve is negative seven.", r"5 - 3\cdot 4 = -7", 2, -7),
        ), khoanh)

        with self.giang("Now watch the picture. The red line turns, but it still passes through the same crossing point. It ends up flat, because x is gone.",
                        "Nhìn sang hình: đường đỏ xoay đi, nhưng vẫn qua giao điểm cũ. Cuối cùng nó nằm ngang, vì x đã biến mất."):
            self.play(FadeOut(n2), run_time=0.5)
            self.wait(0.6)
            self.xoay(d2, (3, -1, 5), (0, -7, -7), DO, 3.4)
            n2 = self.nhan("-7y=-7", DO, mp.p(4.2, 1.4))
            self.play(FadeIn(n2), Flash(nghiem, color=LUC, flash_radius=0.35), run_time=0.8)

        with self.giang("Step 2: divide row two by −7, and we get y = 1. The line does not move. Its equation just gets simpler.",
                        "Bước 2: chia hàng hai cho −7, ta được y = 1. Đường thẳng vẫn như cũ, chỉ phương trình gọn hơn.",
                        "Step two: divide row two by negative seven, and we get y equals one. The line does not move. Its equation just gets simpler."):
            op2 = phep(r"H_2 \to H_2 : (-7)" if CHU == "vi" else r"R_2 \to R_2 \div (-7)")
            self.play(self.tieu_de(tr("Bước 2: làm gọn hàng 2", "Step 2: simplify row 2")), FadeOut(op), FadeIn(op2), run_time=0.9)
            self.wait(1.2)
            self.play(mt.doi(1, 1, 1), mt.doi(1, 2, 1), run_time=0.8)
            n2b = self.nhan("y=1", DO, mp.p(4.4, 1.4))
            self.play(FadeOut(n2), FadeIn(n2b), run_time=0.8)

        with self.giang("Step 3: clear y from row one. Take row one minus twice row two.",
                        "Bước 3: khử y ở hàng một. Lấy hàng một trừ hai lần hàng hai.",
                        "Step three: clear y from row one. Take row one, minus two times row two."):
            op3 = phep(r"H_1 \to H_1 - 2H_2")
            self.play(self.tieu_de(tr("Bước 3: khử y ở hàng 1", "Step 3: clear y from row 1")), FadeOut(op2), run_time=0.8)
            khoanh = Circle(0.4, color=XANH, stroke_width=4).move_to(mt.o[0][1])
            self.play(Create(khoanh), run_time=0.7)
            self.wait(0.7)
            self.play(Write(op3), run_time=1.2)
        tung_o(0, (
            ("2 − 2 = 0.", "2 − 2 = 0.", "Two minus two is zero.", r"2 - 2\cdot 1 = 0", 1, 0),
            ("4 − 2 = 2.", "4 − 2 = 2.", "Four minus two is two.", r"4 - 2\cdot 1 = 2", 2, 2),
        ), khoanh)

        with self.giang("The blue line turns until it stands upright. Now just read the answer: x = 2, y = 1.",
                        "Đường xanh xoay thành thẳng đứng. Giờ chỉ việc đọc kết quả: x = 2, y = 1.",
                        "The blue line turns until it stands upright. Now just read the answer: x equals two, y equals one."):
            self.play(FadeOut(n1), FadeOut(op3), run_time=0.4)
            self.xoay(d1, (1, 2, 4), (1, 0, 2), XANH, 2.4)
            n1 = self.nhan("x=2", XANH, mp.p(2.7, 3.9))
            kq = MathTex("x = 2,", r"\quad y = 1", font_size=60, color=LUC).move_to([TRAI, -2.85, 0])
            self.play(FadeIn(n1), Write(kq), run_time=1.2)
            toa_do = self.nhan(tr(r"(2;\,1)", "(2, 1)"), LUC, mp.p(1.2, 0.55))
            self.play(FadeIn(toa_do), Flash(nghiem, color=LUC, flash_radius=0.4), run_time=0.8)

        with self.giang("Check it in the original equations. 2 + 2·1 = 4. Correct. 3·2 − 1 = 5. Also correct.",
                        "Thử lại vào đề bài: 2 + 2·1 = 4, đúng. 3·2 − 1 = 5, cũng đúng.",
                        "Check it in the original equations. Two plus two times one is four. Correct. Three times two, minus one, is five. Also correct."):
            t1 = MathTex(r"2 + 2\cdot 1 = 4\ \checkmark", font_size=52, color=XANH).move_to([TRAI, -0.25, 0])
            t2 = MathTex(r"3\cdot 2 - 1 = 5\ \checkmark", font_size=52, color=DO).move_to([TRAI, -1.15, 0])
            self.play(self.tieu_de(tr("Thử lại", "Check")), FadeOut(mt), run_time=0.8)
            self.wait(1.2)
            self.play(Write(t1), run_time=1.6)
            self.wait(1.2)
            self.play(Write(t2), run_time=1.6)

        # Cách nhanh: khử y trước vì hệ số của y ở hàng 2 là -1
        mt = MaTran(DAU, [TRAI, -0.65, 0])
        with self.giang("Once you are comfortable, you can go faster. You do not have to start with x. Pick the number that makes the arithmetic easy.",
                        "Khi đã quen, bạn có thể làm nhanh hơn. Không bắt buộc bắt đầu từ x. Hãy chọn số nào làm phép tính dễ nhất."):
            n1m, n2m = self.nhan("x+2y=4", XANH, mp.p(1.0, 2.4)), self.nhan("3x-y=5", DO, mp.p(4.15, 3.6))
            self.play(self.tieu_de(tr("Khi đã quen: làm nhanh hơn", "Faster, once you are comfortable")),
                      FadeOut(VGroup(t1, t2, kq, n1, n2b, toa_do)), FadeIn(mt), run_time=0.9)
            self.play(d1.animate.become(mp.duong(1, 2, 4, XANH)), d2.animate.become(mp.duong(3, -1, 5, DO)), run_time=1.5)
            self.play(FadeIn(n1m), FadeIn(n2m), run_time=0.5)
        with self.giang("Here, y has a −1 in row two. So clear y first: row one plus twice row two.",
                        "Ở đây, hệ số của y ở hàng hai là −1. Vậy khử y trước: hàng một cộng hai lần hàng hai.",
                        "Here, y has a negative one in row two. So clear y first: row one plus twice row two."):
            tru = mt.tru(1, 1)
            self.play(FadeIn(tru, scale=0.6), run_time=0.7)
            self.wait(1.9)
            op4 = phep(r"H_1 \to H_1 + 2H_2")
            self.play(Write(op4), run_time=1.3)
        with self.giang("That gives 7x = 14, so x = 2. The blue line stands up in a single move.",
                        "Ta được 7x = 14, nên x = 2. Đường xanh đứng thẳng chỉ sau một phép biến đổi.",
                        "That gives seven x equals fourteen, so x equals two. The blue line stands up in a single move."):
            self.play(mt.doi(0, 0, 7), mt.doi(0, 1, 0), mt.doi(0, 2, 14), FadeOut(n1m), run_time=0.9)
            self.wait(0.5)
            self.xoay(d1, (1, 2, 4), (7, 0, 14), XANH, 2.4)
            n1 = self.nhan("x=2", XANH, mp.p(1.4, 3.9))
            self.play(FadeOut(n2m), FadeIn(n1), run_time=0.6)
        with self.giang("Put x = 2 into row two: 6 − y = 5, so y = 1. Same answer, with one elimination instead of two.",
                        "Thay x = 2 vào hàng hai: 6 − y = 5, nên y = 1. Cùng đáp số, chỉ khử một lần thay vì hai.",
                        "Put x equals two into row two. Six minus y is five, so y equals one. Same answer, with one elimination instead of two."):
            the = MathTex(r"6 - y = 5", r"\;\Rightarrow\; y = 1", font_size=52, color=LUC).move_to([TRAI, -2.75, 0])
            self.play(FadeOut(op4), run_time=0.5)
            self.wait(1)
            self.play(Write(the[0]), run_time=1)
            self.play(Write(the[1]), Flash(nghiem, color=LUC, flash_radius=0.4), run_time=1)

        with self.giang("Remember: row operations change the lines, but never the solution. That is why the order is up to you.",
                        "Điều cần nhớ: phép biến đổi hàng làm đường thẳng thay đổi, nhưng nghiệm thì giữ nguyên. Vì vậy thứ tự khử là do bạn chọn."):
            nho = VGroup(chu(tr("Biến đổi hàng:", "Row operations:"), 40, dam=True),
                         chu(tr("đường thẳng thay đổi,", "the lines change,"), 36),
                         chu(tr("nghiệm giữ nguyên.", "the solution does not."), 36, LUC, dam=True)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([TRAI, 0.4, 0])
            self.play(self.tieu_de(tr("Điều cần nhớ", "Remember")), FadeOut(VGroup(pt1, pt2, mt, tru, the, n1)), run_time=0.7)
            self.play(FadeIn(nho[0], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(nho[1]), d1.animate.become(mp.duong(1, 2, 4, XANH)), run_time=1.4)
            self.play(FadeIn(nho[2], shift=UP * 0.2), Flash(nghiem, color=LUC, flash_radius=0.4), run_time=1)

        with self.giang("Your turn: 2x + y = 7, and x − 3y = 0. Which variable would you clear first?",
                        "Đến lượt bạn: 2x + y = 7, và x − 3y = 0. Bạn sẽ khử ẩn nào trước?",
                        "Your turn: two x plus y equals seven, and x minus three y equals zero. Which variable would you clear first?", nghi=2.5):
            self.play(FadeOut(VGroup(nho, d1, d2, nghiem, mp.hinh, self.td)), run_time=0.7)
            tt = VGroup(chu(tr("Đến lượt bạn", "Your turn"), 58, dam=True),
                        MathTex(r"\begin{cases} 2x + y = 7 \\ x - 3y = 0 \end{cases}", font_size=84),
                        chu(tr("Bạn sẽ khử ẩn nào trước?", "Which variable would you clear first?"), 34, NHAT)).arrange(DOWN, buff=0.6)
            self.play(FadeIn(tt[0], shift=UP * 0.2), run_time=0.6)
            self.play(Write(tt[1]), run_time=2)
            self.play(FadeIn(tt[2]), run_time=0.6)


class Bia01(BaiGiai):
    """Ảnh bìa YouTube (1280x720)."""

    def construct(self):
        mp = MatPhang()
        cu = mp.duong(3, -1, 5, DO).set_stroke(opacity=0.25)
        giua = mp.duong(1.5, -4, -1, DO).set_stroke(opacity=0.45)
        self.add(mp.truc, cu, giua, mp.duong(0, 1, 1, DO).set_stroke(width=14),
                 mp.duong(1, 2, 4, XANH).set_stroke(width=14),
                 Dot(mp.p(2, 1), radius=0.24, color=LUC))
        self.add(VGroup(
            *([chu("Khử Gauss", 92, dam=True)] if CHU == "vi" else
              [chu("Gaussian", 80, dam=True), chu("elimination", 80, dam=True)]),
            chu(tr("nhìn là hiểu", "you can see"), tr(72, 60), DO, dam=True),
            MathTex(r"\begin{cases} x + 2y = 4 \\ 3x - y = 5 \end{cases}", font_size=tr(88, 68)),
        ).arrange(DOWN, aligned_edge=LEFT, buff=tr(0.5, 0.45)).move_to([-6.4, 0, 0], aligned_edge=LEFT))
