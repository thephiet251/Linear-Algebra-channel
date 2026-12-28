import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.3", ten="Quadratic equations with complex coefficients",
    bia=("Complex", "quadratics", "square root of −8 − 6i", r"z^2 - (3+i)z + 4 + 3i = 0"),
    mo_ta="Solve z² − (3 + i)z + 4 + 3i = 0. The hard part is the square root of a complex discriminant, and one extra equation makes it easy.",
    luyen="Solve z² − 3z + 3 + i = 0.", dap_an="Δ = −3 − 4i = (1 − 2i)², so z = 2 − i or z = 1 + i.",
    the="complex numbers, quadratic equation, discriminant, square root of a complex number")


class Bai1_3(Bai):
    def construct(self):
        self.mo("Solve over the complex numbers", [r"z^2 - (3+i)z + 4 + 3i = 0"],
                "A quadratic, but with complex coefficients. The usual formula still works. The only new part is the square root.", 84)
        self.bang_rong()
        self.canh("^Compute the discriminant. ^The square of {3 + i|three plus eye} is {8 + 6i|eight plus six eye}. ^Subtract sixteen plus {12i|twelve eye}, and we get {−8 − 6i|negative eight minus six eye}.",
                  r"\Delta = (3+i)^2 - 4(4+3i)", r"\Delta = 8 + 6i - 16 - 12i", (r"\Delta = -8 - 6i", XANH), td="The discriminant")
        self.bang(-6.3, 12.4, 2.3, 60, 0.3)
        self.canh("^We need a number {a + bi|a plus b eye} whose square is delta. ^Match the real parts, ^and match the imaginary parts.",
                  r"~(a+bi)^2 = -8-6i", r"a^2 - b^2 = -8", r"2ab = -6", td="Way 1: substitute")
        self.canh("^From the second, b is negative three over a. ^Substituting gives an equation in a to the fourth. ^It works, but it is slow.",
                  r"b = -\tfrac3a", r"a^4 + 8a^2 - 9 = 0", (r"a^2 = 1,\quad a = \pm1", LUC))
        self.canh("Here is a faster way. ^The modulus of the square is the square of the modulus. ^So {a² + b²|a squared plus b squared} is the modulus of delta, which is ten.",
                  r"~|a+bi|^2 = |\Delta|", (r"a^2 + b^2 = \sqrt{64+36} = 10", XANH), td="Way 2: use the modulus")
        self.canh("^Put it next to the first equation. ^Add them: {a²|a squared} is one. Subtract: {b²|b squared} is nine. ^The product is negative, so the signs differ.",
                  r"a^2 - b^2 = -8", r"a^2 = 1,\quad b^2 = 9", (r"ab<0:\quad \sqrt\Delta = \pm(1-3i)", LUC))
        self.bang()
        P = Phang(goc=(3.7, -0.4), u=0.95, x=(-1, 3), y=(-1.8, 2.7), so=True, ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        giua = P.diem(1.5, 0.5, NHAT, r"\tfrac{3+i}{2}", LEFT)
        z1, z2 = P.diem(2, -1, LUC, "2-i", RIGHT), P.diem(1, 2, LUC, "1+2i", UR)
        self.canh("Now the usual formula. ^Start from the midpoint, {3 + i|three plus eye} over two. ^Step half of {1 − 3i|one minus three eye} each way. ^The roots are {2 − i|two minus eye}, and {1 + 2i|one plus two eye}.",
                  [r"~z = \frac{3+i \pm (1-3i)}{2}", P.hinh, giua], [P.vec(0.5, -1.5, DO, tu=(1.5, 0.5)), P.vec(-0.5, 1.5, DO, tu=(1.5, 0.5))],
                  [(r"z_1 = 2-i", LUC), (r"z_2 = 1+2i", LUC), z1, z2], td="The roots")
        self.canh("Check without substituting. ^The roots must add up to {3 + i|three plus eye}, ^and multiply to {4 + 3i|four plus three eye}. They do.",
                  r"z_1 + z_2 = 3+i\ \checkmark", r"z_1 z_2 = 4+3i\ \checkmark", nghi=0.8)
        self.nho([r"z = \frac{-b \pm \sqrt\Delta}{2a}\;\text{ still works}", r"\sqrt\Delta:\;\; a^2-b^2,\;\; a^2+b^2 = |\Delta|,\;\; \text{sign of } ab", r"\text{Check with the sum and the product of the roots}"],
                 "To recap. ^The quadratic formula still works. ^For the square root, add the modulus equation, and use the sign of a b. ^Then check the sum and the product.")
        self.luyen([r"z^2 - 3z + 3 + i = 0"], "Find both roots.", "Your turn. Find both roots of this equation.", 84)
