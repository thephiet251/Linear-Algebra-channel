import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.4", ten="Polar form: a tenth power without expanding",
    bia=("Tenth power", "in polar form", "no expanding", r"\left(\frac{1+i\sqrt3}{1-i}\right)^{10}"),
    mo_ta="Compute ((1 + i√3)/(1 − i))¹⁰. In polar form, multiplying means adding angles, so the tenth power takes two small calculations.",
    luyen="Compute (√3 + i)⁶.", dap_an="Modulus 2⁶ = 64, argument 6 · π/6 = π, so the answer is −64.",
    the="complex numbers, polar form, argument, De Moivre")


class Bai1_4(Bai):
    def construct(self):
        self.mo("Compute the tenth power", [r"z = \left(\frac{1+i\sqrt3}{1-i}\right)^{10}"],
                "Expanding a tenth power by hand would be painful. In polar form it takes two small calculations.", 84)
        P = Phang(goc=(3.7, -0.4), u=1.15, x=(-1.8, 2.3), y=(-1.9, 2.3), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        a, b = P.vec(1, 3 ** .5, XANH, r"1+i\sqrt3"), P.vec(1, -1, DO, "1-i")
        self.canh("^Draw the top and the bottom as arrows. ^The top has length two, and angle pi over three. ^The bottom has length root two, and angle negative pi over four.",
                  [P.hinh, a, b], [(r"1+i\sqrt3:\;\; r = 2,\;\; \theta = \tfrac{\pi}{3}", XANH), P.cung(0, PI / 3, 0.6, XANH, r"\tfrac\pi3")],
                  [(r"1-i:\;\; r = \sqrt2,\;\; \theta = -\tfrac{\pi}{4}", DO), P.cung(0, -PI / 4, 0.75, DO, r"-\tfrac\pi4")], td="Lengths and angles")
        w = 7 * PI / 12
        vw = P.vec(2 ** .5 * np.cos(w), 2 ** .5 * np.sin(w), CAM, "w")
        self.canh("Dividing complex numbers divides the lengths, and subtracts the angles. ^The length of the quotient is root two. ^Its angle is seven pi over twelve.",
                  r"~|w| = \tfrac{2}{\sqrt2} = \sqrt2", [(r"\arg w = \tfrac\pi3 + \tfrac\pi4 = \tfrac{7\pi}{12}", CAM), vw], td="Divide")
        self.canh("A power raises the length, and multiplies the angle. ^Root two to the tenth is thirty two. ^Ten times the angle is thirty five pi over six.",
                  (r"|z| = (\sqrt2)^{10} = 32", LUC), r"\arg z = \tfrac{70\pi}{12} = \tfrac{35\pi}{6}", td="Raise to the tenth power")
        P2 = Phang(goc=(3.4, -0.4), u=0.07, x=(-32, 38), y=(-32, 38), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        v = P2.vec(32, 0, CAM)
        self.canh("^That is several full turns. ^Take away three full turns, which is thirty six pi over six. ^What is left is negative pi over six.",
                  [FadeOut(VGroup(*[m for m in self.mobjects if m.z_index > -10 and m.get_left()[0] > 0.6])), P2.hinh, v],
                  Rotate(v, 35 * PI / 6, about_point=P2.p(0, 0)), (r"\arg z = \tfrac{35\pi}{6} - 6\pi = -\tfrac{\pi}{6}", LUC), lau=2.5, nghi=1.6)
        z = P2.diem(16 * 3 ** .5, -16, LUC, r"16\sqrt3 - 16i", DOWN)
        self.canh("^Now go back to the algebraic form. The cosine is root three over two, the sine is negative one half. ^So z is sixteen root three, minus {16i|sixteen eye}.",
                  r"~z = 32\left(\cos\tfrac{-\pi}{6} + i\sin\tfrac{-\pi}{6}\right)", [(r"z = 16\sqrt3 - 16i", LUC), z], td="Back to algebraic form", nghi=0.9)
        self.nho([r"\text{Multiply: lengths multiply, angles add}", r"\text{Divide: lengths divide, angles subtract}", r"z^n:\;\; r^n \;\text{ and }\; n\theta", r"\text{Drop full turns: } \theta \pm 2k\pi"],
                 "To recap. ^Multiplying adds the angles. ^Dividing subtracts them. ^A power multiplies the angle by n. ^And you can always drop full turns.")
        self.luyen([r"(\sqrt3 + i)^6"], "Compute it in polar form.", "Your turn. Compute this power, using polar form.", 96)
