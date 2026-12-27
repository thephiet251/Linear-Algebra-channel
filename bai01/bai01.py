"""Bài 1: giải hệ hai phương trình bằng khử Gauss, nhìn từng bước trên hình."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.khung import *

TRAI = -3.6  # trục giữa của nửa trái


class Bai01(BaiGiai):
    def tieu_de(self, s):
        moi = chu(s, 38, dam=True).move_to([-6.3, 3.3, 0], aligned_edge=LEFT)
        cu = getattr(self, "td", None)
        self.td = moi
        if cu is not None:
            self.remove(cu)
        return FadeIn(moi, shift=UP * 0.2)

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

        with self.giang("Hai đường thẳng này cắt nhau ở đâu? Trả lời câu hỏi đó chính là giải một hệ phương trình tuyến tính."):
            cau = VGroup(chu("Hai đường này", 50, dam=True), chu("cắt nhau ở đâu?", 50, dam=True)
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

        with self.giang("Đề bài: x + 2y = 4, và 3x − y = 5. Mỗi phương trình là một đường thẳng.",
                        "Đề bài: ích cộng hai i bằng bốn, và ba ích trừ i bằng năm. Mỗi phương trình là một đường thẳng."):
            self.play(FadeOut(cau), FadeOut(hoi), self.tieu_de("Đề bài: giải hệ phương trình"), run_time=0.7)
            self.play(Write(pt1), run_time=1.3)
            self.play(Write(pt2), run_time=1.3)
            self.wait(0.6)
            self.play(TransformFromCopy(pt1, n1), TransformFromCopy(pt2, n2), run_time=1.2)

        mt = MaTran([[1, 2, 4], [3, -1, 5]], [TRAI, -0.65, 0])
        cot = VGroup(*[MathTex(s, font_size=36, color=NHAT).move_to(mt.cho(1, j) + DOWN * 0.85)
                       for j, s in enumerate(("x", "y"))],
                     chu("vế phải", 20, NHAT).move_to(mt.cho(1, 2) + DOWN * 0.85))
        with self.giang("Ta chỉ giữ lại các con số và xếp vào ma trận mở rộng: hệ số của x, hệ số của y, rồi đến vế phải.",
                        "Ta chỉ giữ lại các con số, và xếp vào ma trận mở rộng: hệ số của ích, hệ số của i, rồi đến vế phải."):
            self.play(self.tieu_de("Viết ma trận mở rộng"), Create(mt.ngoac), run_time=1)
            self.play(LaggedStart(*[TransformFromCopy(pt1 if i == 0 else pt2, mt.o[i][j])
                                    for i in range(2) for j in range(3)], lag_ratio=0.12), run_time=2)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cot], lag_ratio=0.6), run_time=2.2)

        def phep(tex):
            return MathTex(tex, font_size=50, color=MUC).move_to([TRAI, -2.65, 0])

        def tinh(tex):
            return MathTex(tex, font_size=44, color=MUC).move_to([TRAI, -3.35, 0])

        op = phep(r"H_2 \to H_2 - 3H_1")
        with self.giang("Bước 1: khử x ở hàng hai. Hàng hai có số 3, nên lấy hàng hai trừ ba lần hàng một.",
                        "Bước một: khử ích ở hàng hai. Hàng hai có số ba, nên lấy hàng hai trừ ba lần hàng một."):
            self.play(self.tieu_de("Bước 1: khử x ở hàng 2"), FadeOut(cot), run_time=0.8)
            khoanh = Circle(0.4, color=DO, stroke_width=4).move_to(mt.o[1][0])
            self.play(Create(khoanh), run_time=0.8)
            self.wait(1.4)
            self.play(Write(op), run_time=1.3)

        for i, (pd, loi, bt, moi) in enumerate((
            ("3 − 3 = 0.", "Ba trừ ba, bằng không.", r"3 - 3\cdot 1 = 0", 0),
            ("−1 − 6 = −7.", "Âm một trừ sáu, bằng âm bảy.", r"-1 - 3\cdot 2 = -7", -7),
            ("5 − 12 = −7.", "Năm trừ mười hai, bằng âm bảy.", r"5 - 3\cdot 4 = -7", -7),
        )):
            with self.giang(pd, loi, nghi=0.3):
                t = tinh(bt)
                self.play(FadeIn(t), *([FadeOut(khoanh)] if i == 0 else []), run_time=0.4)
                self.wait(0.5)
                self.play(mt.doi(1, i, moi), run_time=0.7)
            self.remove(t)

        with self.giang("Nhìn sang hình: đường đỏ xoay đi, nhưng vẫn qua giao điểm cũ. Giờ nó nằm ngang, vì x đã biến mất.",
                        "Nhìn sang hình: đường đỏ xoay đi, nhưng vẫn qua giao điểm cũ. Giờ nó nằm ngang, vì ích đã biến mất."):
            self.play(FadeOut(n2), run_time=0.5)
            self.xoay(d2, (3, -1, 5), (0, -7, -7), DO, 3.4)
            n2 = self.nhan("-7y=-7", DO, mp.p(4.2, 1.4))
            self.play(FadeIn(n2), Flash(nghiem, color=LUC, flash_radius=0.35), run_time=0.8)

        with self.giang("Bước 2: chia hàng hai cho −7, ta được y = 1. Đường thẳng vẫn như cũ, chỉ phương trình gọn hơn.",
                        "Bước hai: chia hàng hai cho âm bảy, ta được i bằng một. Đường thẳng vẫn như cũ, chỉ phương trình gọn hơn."):
            op2 = phep(r"H_2 \to H_2 : (-7)")
            self.play(self.tieu_de("Bước 2: làm gọn hàng 2"), FadeOut(op), FadeIn(op2), run_time=0.9)
            self.wait(1)
            self.play(mt.doi(1, 1, 1), mt.doi(1, 2, 1), run_time=0.8)
            n2b = self.nhan("y=1", DO, mp.p(4.4, 1.4))
            self.play(FadeOut(n2), FadeIn(n2b), run_time=0.8)

        with self.giang("Bước 3: khử y ở hàng một. Lấy hàng một trừ hai lần hàng hai.",
                        "Bước ba: khử i ở hàng một. Lấy hàng một trừ hai lần hàng hai."):
            op3 = phep(r"H_1 \to H_1 - 2H_2")
            self.play(self.tieu_de("Bước 3: khử y ở hàng 1"), FadeOut(op2), run_time=0.8)
            khoanh = Circle(0.4, color=XANH, stroke_width=4).move_to(mt.o[0][1])
            self.play(Create(khoanh), run_time=0.7)
            self.wait(0.5)
            self.play(Write(op3), run_time=1.2)
        for i, (pd, loi, bt, j, moi) in enumerate((
            ("2 − 2 = 0.", "Hai trừ hai, bằng không.", r"2 - 2\cdot 1 = 0", 1, 0),
            ("4 − 2 = 2.", "Bốn trừ hai, bằng hai.", r"4 - 2\cdot 1 = 2", 2, 2),
        )):
            with self.giang(pd, loi, nghi=0.3):
                t = tinh(bt)
                self.play(FadeIn(t), *([FadeOut(khoanh)] if i == 0 else []), run_time=0.4)
                self.wait(0.4)
                self.play(mt.doi(0, j, moi), run_time=0.7)
            self.remove(t)

        with self.giang("Đường xanh xoay thành thẳng đứng. Đọc luôn kết quả: x = 2, y = 1.",
                        "Đường xanh xoay thành thẳng đứng. Đọc luôn kết quả: ích bằng hai, i bằng một."):
            self.play(FadeOut(n1), FadeOut(op3), run_time=0.4)
            self.xoay(d1, (1, 2, 4), (1, 0, 2), XANH, 2.2)
            n1 = self.nhan("x=2", XANH, mp.p(2.7, 3.9))
            kq = MathTex("x = 2,", r"\quad y = 1", font_size=60, color=LUC).move_to([TRAI, -2.85, 0])
            self.play(FadeIn(n1), Write(kq), run_time=1.2)
            toa_do = self.nhan("(2;\\,1)", LUC, mp.p(1.2, 0.55))
            self.play(FadeIn(toa_do), Flash(nghiem, color=LUC, flash_radius=0.4), run_time=0.8)

        with self.giang("Thử lại vào đề bài: 2 + 2·1 = 4, đúng. 3·2 − 1 = 5, cũng đúng.",
                        "Thử lại vào đề bài: hai cộng hai lần một bằng bốn, đúng. Ba lần hai trừ một bằng năm, cũng đúng."):
            t1 = MathTex(r"2 + 2\cdot 1 = 4\ \checkmark", font_size=52, color=XANH).move_to([TRAI, -0.25, 0])
            t2 = MathTex(r"3\cdot 2 - 1 = 5\ \checkmark", font_size=52, color=DO).move_to([TRAI, -1.15, 0])
            self.play(self.tieu_de("Thử lại"), FadeOut(mt), run_time=0.8)
            self.play(Write(t1), run_time=1.6)
            self.wait(0.9)
            self.play(Write(t2), run_time=1.6)

        with self.giang("Điều cần nhớ: phép biến đổi hàng làm đường thẳng thay đổi, nhưng nghiệm thì giữ nguyên."):
            nho = VGroup(chu("Biến đổi hàng:", 40, dam=True), chu("đường thẳng thay đổi,", 36),
                         chu("nghiệm giữ nguyên.", 36, LUC, dam=True)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([TRAI, 0.4, 0])
            self.play(self.tieu_de("Điều cần nhớ"), FadeOut(VGroup(pt1, pt2, t1, t2, kq, n1, n2b)), run_time=0.7)
            self.play(FadeIn(nho[0], shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(nho[1]), d1.animate.become(mp.duong(1, 2, 4, XANH)),
                      d2.animate.become(mp.duong(3, -1, 5, DO)), run_time=1.8)
            self.play(FadeIn(nho[2], shift=UP * 0.2), Flash(nghiem, color=LUC, flash_radius=0.4), run_time=1)

        with self.giang("Đến lượt bạn: 2x + y = 7, và x − 3y = 0. Viết đáp án ở phần bình luận nhé!",
                        "Đến lượt bạn: hai ích cộng i bằng bảy, và ích trừ ba i bằng không. Viết đáp án ở phần bình luận nhé!", nghi=2.5):
            self.play(FadeOut(VGroup(nho, d1, d2, nghiem, toa_do, mp.hinh, self.td)), run_time=0.7)
            tt = VGroup(chu("Đến lượt bạn", 58, dam=True),
                        MathTex(r"\begin{cases} 2x + y = 7 \\ x - 3y = 0 \end{cases}", font_size=84),
                        chu("Viết đáp án ở phần bình luận", 34, NHAT)).arrange(DOWN, buff=0.6)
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
            chu("Khử Gauss", 92, dam=True),
            chu("nhìn là hiểu", 72, DO, dam=True),
            MathTex(r"\begin{cases} x + 2y = 4 \\ 3x - y = 5 \end{cases}", font_size=88),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([-6.4, 0, 0], aligned_edge=LEFT))
