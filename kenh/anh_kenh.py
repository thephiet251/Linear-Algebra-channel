"""Ảnh đại diện và ảnh bìa kênh YouTube.

manim -s -r 800,800 kenh/anh_kenh.py AnhDaiDien
manim -s -r 2560,1440 kenh/anh_kenh.py AnhBiaKenh
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *


def bac_thang(o=1.0, net=14):
    """Ma trận bậc thang ba màu trong cặp ngoặc vuông."""
    g = VGroup()
    for i, m in enumerate((XANH, DO, CAM)):
        for j in range(3):
            day = j >= i
            g.add(RoundedRectangle(corner_radius=0.16 * o, width=0.84 * o, height=0.84 * o, stroke_width=0 if day else net * 0.3,
                                   stroke_color=NHAT, stroke_opacity=0.45, fill_color=m, fill_opacity=1 if day else 0
                                   ).move_to([(j - 1) * o, (1 - i) * o, 0]))
    w, h = 1.82 * o, 1.72 * o
    for s in (-1, 1):
        g.add(VMobject().set_points_as_corners([[s * (w - 0.4 * o), h, 0], [s * w, h, 0], [s * w, -h, 0], [s * (w - 0.4 * o), -h, 0]]
                                               ).set_stroke(MUC, net))
    return g


class AnhDaiDien(Scene):
    def construct(self):
        self.camera.background_color = GIAY
        # YouTube cắt thành hình tròn nên chừa mép
        self.add(bac_thang(2.34, 40))


class AnhBiaKenh(Scene):
    def construct(self):
        self.camera.background_color = GIAY
        for i in range(-20, 21):
            self.add(Line([i * O, -4.2, 0], [i * O, 4.2, 0]).set_stroke(KE, 1.5))
        for j in range(-10, 11):
            self.add(Line([-7.4, j * O, 0], [7.4, j * O, 0]).set_stroke(KE, 1.5))
        # vùng luôn hiện trên mọi thiết bị: 1546x423 giữa ảnh, tức 8.6 x 2.35 đơn vị
        t = VGroup(chu("Linear Algebra,", 50, dam=True), chu("Step by Step", 50, DO, dam=True),
                   chu("Every step, solved and animated", 23, NHAT)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        g = VGroup(bac_thang(0.56, 8), t).arrange(RIGHT, buff=0.55)
        if g.width > 8.2:
            g.scale(8.2 / g.width)
        self.add(g.move_to(ORIGIN))
