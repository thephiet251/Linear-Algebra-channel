import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.3", ten="High powers of complex numbers without expanding",
    bia=("High powers", "of complex numbers", "no expanding", r"\left(\frac{1+i\sqrt3}{1-i}\right)^{10}"),
    mo_ta="Compute ((1 + i√3)/(1 − i))¹⁰, (1 + i)²⁰²⁷ and (1 + i√3)¹⁰ + (1 − i√3)¹⁰ without expanding. Then use the same idea to find cos 3θ.",
    luyen="Compute ((√3 − i) / (−1 + i))¹⁴.", dap_an="Modulus: (2/√2)¹⁴ = 2⁷ = 128. Argument: −π/6 − 3π/4 = −11π/12, and 14 times that is −77π/6, the same as −5π/6. So the answer is −64√3 − 64i.",
    the="complex numbers, powers of complex numbers, trigonometric form, argument, De Moivre, conjugate, triple angle formula")


class Bai1_3(Bai):
    def construct(self):
        self.mo("Compute without expanding", [r"\left(\frac{1+i\sqrt3}{1-i}\right)^{10}", r"(1+i)^{2027}", r"(1+i\sqrt3)^{10} + (1-i\sqrt3)^{10}"],
                "Three high powers. Expanding them by hand would be painful. But each one takes only a few short lines.", 72)
        O = Phang(goc=(3.5, -0.4), u=1.9, x=(-1.35, 1.35), y=(-1.35, 1.35), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        tron = lambda: Circle(1.9, color=NHAT, stroke_width=3).move_to(O.p(0, 0))
        huong = lambda t, mau, **k: O.vec(np.cos(t), np.sin(t), mau, **k)
        tu = huong(0, XANH)
        self.canh("Start with the quotient. ^If we divide first, the argument is seven pi over twelve, which is not a nice one. So take the powers first, and divide at the end. ^The numerator has modulus two, and argument pi over three. ^Its tenth power has modulus two to the tenth, ^and argument ten pi over three. The picture shows the direction only. ^Subtract two full turns, four pi, and we get negative two pi over three.",
                  r"\left(\frac{1+i\sqrt3}{1-i}\right)^{10} = \frac{(1+i\sqrt3)^{10}}{(1-i)^{10}}", (r"1+i\sqrt3:\;\; r = 2,\;\; \theta = \tfrac\pi3", XANH),
                  [(r"(1+i\sqrt3)^{10}:\;\; r = 2^{10}", XANH), O.hinh, tron(), tu], Rotate(tu, 10 * PI / 3, about_point=O.p(0, 0)),
                  (r"\theta = \tfrac{10\pi}3 - 4\pi = -\tfrac{2\pi}3", XANH), td="Powers first, then divide", lau=3, nghi=0.7)
        self.canh("Now the denominator. ^Square it: one minus {i|eye}, squared, is negative {2i|two eye}. ^The tenth power is five of these squares. {i|eye} to the fifth is {i|eye}, so we get negative {32i|thirty two eye}. ^Its modulus is thirty two, and its argument is negative pi over two.",
                  (r"~(1-i)^2 = 1 - 2i - 1 = -2i", DO), (r"(1-i)^{10} = (-2i)^5 = -32i", DO), [(r"r = 32,\;\; \theta = -\tfrac\pi2", DO), huong(-PI / 2, DO)], td="The denominator: square first", nghi=0.7)
        self.canh("Divide the moduli: two to the tenth, over thirty two, is thirty two. ^Subtract the arguments: negative two pi over three, plus pi over two, is negative pi over six. ^Both are easy, so go back to the algebraic form. Thirty two times root three over two, and thirty two times negative one half. ^The answer is sixteen root three, minus {16i|sixteen eye}.",
                  [r"~|z| = \tfrac{2^{10}}{32} = 32", (r"\arg z = -\tfrac{2\pi}3 + \tfrac\pi2 = -\tfrac\pi6", CAM), O.cung(-PI / 2, -2 * PI / 3, 0.9, CAM), huong(-PI / 6, CAM)],
                  r"z = 32\left(\tfrac{\sqrt3}2 - \tfrac12 i\right)", (r"z = 16\sqrt3 - 16i", LUC), td="Divide", nghi=0.9)
        self.het_hinh()
        P = Phang(goc=(3.5, -1.6), u=1.5, x=(-1.5, 1.5), y=(-0.5, 2.4), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        self.canh("Next, a huge exponent. ^The same trick works. One plus {i|eye} has argument pi over four, so its square has argument pi over two. It is {2i|two eye}. ^Two thousand twenty seven is two times one thousand thirteen, plus one. So we have one thousand thirteen squares, and one factor left.",
                  [r"~(1+i)^{2027}", P.hinh, P.vec(1, 1, XANH, "1+i"), (r"(1+i)^2 = 2i", XANH), P.vec(0, 2, XANH, "2i", (1.1, -0.3, 0))], r"= (2i)^{1013}\,(1+i)", td="A huge exponent", nghi=0.7)
        self.canh("^Powers of {i|eye} repeat every four steps. One thousand thirteen is a multiple of four, plus one. So {i|eye} to that power is just {i|eye}. ^And {i|eye} times one plus {i|eye} is negative one plus {i|eye}. ^The answer is two to the one thousand thirteen, times negative one plus {i|eye}. No sine, no cosine.",
                  (r"1013 = 4\cdot253 + 1 \;\Rightarrow\; i^{1013} = i", CAM), [r"i(1+i) = -1+i", P.vec(-1, 1, LUC, "-1+i")], (r"(1+i)^{2027} = 2^{1013}(-1+i)", LUC), nghi=0.9)
        self.het_hinh()
        x, y = np.cos(2 * PI / 3), np.sin(2 * PI / 3)
        self.canh("Now the sum of two conjugates. ^The conjugate of a power is the power of the conjugate. So the two terms are conjugates too. ^Add them. The imaginary parts cancel, and we get twice the real part. ^We already know the first power: modulus two to the tenth, argument negative two pi over three. ^Its cosine is negative one half. So the sum is negative one thousand twenty four.",
                  [r"~(1-i\sqrt3)^{10} = \overline{(1+i\sqrt3)^{10}}", O.hinh, tron(), O.vec(x, -y, XANH), O.vec(x, y, DO)],
                  [(r"\text{sum} = 2\,\mathrm{Re}\,(1+i\sqrt3)^{10}", CAM), O.hinh_binh_hanh((x, -y), (x, y)), O.vec(2 * x, 0, LUC)],
                  r"= 2\cdot 2^{10}\cos\left(-\tfrac{2\pi}3\right)", (r"= 2^{11}\cdot\left(-\tfrac12\right) = -1024", LUC), td="A sum of conjugates", nghi=0.9)
        self.het_hinh()
        self.bang_rong()
        self.canh("One last use: a formula for cosine of three theta. ^Take modulus one. The cube multiplies the argument by three. ^Now expand the cube. Write c for cosine, and s for sine. ^The real parts must be equal. ^Replace s squared by one minus c squared, ^and we get four c cubed, minus three c.",
                  r"~(\cos\theta + i\sin\theta)^3 = \cos3\theta + i\sin3\theta", r"(c+is)^3 = c^3 + 3ic^2s - 3cs^2 - is^3", (r"\cos3\theta = c^3 - 3cs^2", CAM), r"\cos3\theta = c^3 - 3c(1-c^2)",
                  (r"\cos3\theta = 4\cos^3\theta - 3\cos\theta", LUC), td="A formula for cos 3θ", nghi=0.8)
        self.canh("^Quick check with theta equal to pi over three. ^Four eighths minus three halves is negative one, which is cosine of pi.",
                  (r"~\cos3\theta = 4\cos^3\theta - 3\cos\theta", LUC), r"\theta = \tfrac\pi3:\;\; \tfrac48 - \tfrac32 = -1 = \cos\pi\ \checkmark", nghi=0.8)
        self.bang()
        self.nho([r"\text{Powers first, then divide: } \arg(z^n) = n\arg z", r"(1+i)^2 = 2i,\qquad (1-i)^2 = -2i", r"z^n + \bar z^{\,n} = 2\,\mathrm{Re}(z^n)", r"\cos n\theta = \mathrm{Re}\,(\cos\theta + i\sin\theta)^n"],
                 "To recap. ^Take the powers first, then divide. ^For one plus {i|eye} and one minus {i|eye}, square first. ^For a sum of conjugates, take twice the real part. ^And the real part of a power gives formulas for the cosine.")
        self.luyen([r"\left(\frac{\sqrt3-i}{-1+i}\right)^{14}"], "Be careful with the two arguments.", "Your turn. Compute this power without expanding. Be careful with the two arguments.", 96)
