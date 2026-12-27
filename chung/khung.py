"""Khung hình chung cho mọi bài: nền vở ô ly, màu mực, giọng đọc, đường thẳng, ma trận."""
from contextlib import contextmanager
from pathlib import Path

import numpy as np
from manim import *

from chung.giong_doc import doc

FONTS = Path(__file__).resolve().parent.parent / "assets/fonts"
# Giữ tham chiếu: nếu bị thu hồi, font sẽ tự gỡ đăng ký và chữ rơi về font khác
_phong = [register_font(str(f)) for f in FONTS.glob("*.ttf")]
for _f in _phong:
    _f.__enter__()

GIAY, KE, MUC, NHAT = "#FBFAF4", "#D9DEEF", "#1F2A55", "#6A7192"
XANH, DO, LUC = "#1F5FD0", "#D0342C", "#13804A"
O = 0.45  # cạnh một ô vở

config.background_color = GIAY
MathTex.set_default(color=MUC)


def chu(s, co=32, mau=MUC, dam=False):
    t = Text(s, font="Be Vietnam Pro", weight=BOLD if dam else MEDIUM, font_size=96, color=mau)
    return t.scale(co / 96)


class BaiGiai(Scene):
    """Scene có nền vở ô ly và lời giảng đồng bộ với hình."""

    def setup(self):
        g = VGroup()
        for i in range(-16, 17):
            g.add(Line([i * O, -4, 0], [i * O, 4, 0]))
        for j in range(-9, 10):
            g.add(Line([-7.2, j * O, 0], [7.2, j * O, 0]))
        self.add(g.set_stroke(KE, 1.2).set_z_index(-10))

    @contextmanager
    def giang(self, phu_de, loi=None, nghi=0.7):
        """Đọc `loi` (mặc định là phụ đề); hình trong khối `with` chạy cùng lúc."""
        wav, giay = doc(loi or phu_de)
        self.add_sound(wav)
        self.add_subcaption(phu_de, duration=giay)
        dau = self.time
        yield giay
        self.wait(max(giay + nghi - (self.time - dau), 0.1))


class MatPhang:
    """Hệ trục Oxy trùng với ô vở; một đơn vị bằng hai ô."""

    def __init__(self, goc=(1.8, -1.8), x=(-1, 5), y=(-1.5, 4.5)):
        self.goc, self.x, self.y, self.u = np.array([*goc, 0.0]), x, y, 2 * O
        self.truc = VGroup(
            Arrow(self.p(x[0], 0), self.p(x[1] + 0.2, 0), buff=0),
            Arrow(self.p(0, y[0]), self.p(0, y[1] + 0.2), buff=0),
        )
        for a in self.truc:
            a.set_stroke(MUC, 2.5).set_fill(MUC)
            a.tip.scale(0.55, about_point=a.tip.base)
        so = VGroup()
        for k in range(1, 5):
            so.add(MathTex(str(k), font_size=26, color=NHAT).next_to(self.p(k, 0), DOWN, 0.12))
            so.add(MathTex(str(k), font_size=26, color=NHAT).next_to(self.p(0, k), LEFT, 0.12))
        ten = VGroup(
            MathTex("x", font_size=34).next_to(self.p(x[1] + 0.2, 0), DOWN, 0.15),
            MathTex("y", font_size=34).next_to(self.p(0, y[1] + 0.2), LEFT, 0.15),
        )
        self.hinh = VGroup(self.truc, so, ten)

    def p(self, a, b):
        return self.goc + self.u * np.array([a, b, 0.0])

    def duong(self, a, b, c, mau):
        """Đoạn của đường thẳng ax + by = c nằm trong khung."""
        n = np.array([a, b], float)
        m = n * c / (n @ n)
        d = np.array([-b, a], float) / np.linalg.norm(n)
        lo, hi = -99.0, 99.0
        for mi, di, (l, h) in zip(m, d, (self.x, self.y)):
            if abs(di) > 1e-9:
                t = sorted(((l - mi) / di, (h - mi) / di))
                lo, hi = max(lo, t[0]), min(hi, t[1])
        return Line(self.p(*(m + lo * d)), self.p(*(m + hi * d)), color=mau, stroke_width=7)


class MaTran(VGroup):
    """Ma trận mở rộng 2x3, mỗi hàng mang màu của đường thẳng tương ứng."""

    COT, HANG = 1.15, 0.95

    def __init__(self, so, tam):
        super().__init__()
        self.tam = np.array(tam, float)
        self.o = [[self._so(so[i][j], i, j) for j in range(3)] for i in range(2)]
        w, h = 1.85, 0.98
        ngoac = VGroup(
            *[
                VMobject().set_points_as_corners(
                    [self.tam + [s * (w - 0.22), h, 0], self.tam + [s * w, h, 0],
                     self.tam + [s * w, -h, 0], self.tam + [s * (w - 0.22), -h, 0]]
                )
                for s in (-1, 1)
            ]
        ).set_stroke(MUC, 4)
        vach = DashedLine(self.tam + [0.58, h - 0.08, 0], self.tam + [0.58, -h + 0.08, 0],
                          color=NHAT, stroke_width=2.5)
        self.ngoac = VGroup(ngoac, vach)
        self.add(self.ngoac, *self.o[0], *self.o[1])

    def cho(self, i, j):
        return self.tam + [(j - 1) * self.COT, (0.5 - i) * self.HANG, 0]

    def _so(self, v, i, j):
        return MathTex(str(v), font_size=60, color=(XANH, DO)[i]).move_to(self.cho(i, j))

    def doi(self, i, j, v):
        """Animation thay số ở ô (i, j)."""
        cu, moi = self.o[i][j], self._so(v, i, j)
        self.remove(cu)
        self.o[i][j] = moi
        self.add(moi)
        return AnimationGroup(FadeOut(cu, shift=UP * 0.3), FadeIn(moi, shift=UP * 0.3))
