import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="1.4", ten="Complex quadratic equations and n-th roots",
    bia=("Complex", "quadratics", "and n-th roots", r"z^2 - (3+i)z + 4 + 3i = 0"),
    mo_ta="Solve z² − (3 + i)z + 4 + 3i = 0. The hard part is the square root of a complex discriminant, and one extra equation makes it easy. Then we find n-th roots with the exponential form: z³ = 8i and z⁴ = −4.",
    luyen="Solve (a) z² − (3 − 2i)z + 5 − 5i = 0, (b) z⁴ = −8 + 8√3 i.", dap_an="(a) Δ = −15 + 8i = (1 + 4i)², so z = 2 + i or z = 1 − 3i. (b) Modulus 16, argument 2π/3, so z has modulus 2 and arguments π/6 + kπ/2: z = √3 + i, −1 + √3 i, −√3 − i, 1 − √3 i.",
    the="complex numbers, quadratic equation, discriminant, square root of a complex number, nth roots, roots of complex numbers, exponential form")


class Bai1_4(Bai):
    def construct(self):
        self.mo("Solve over the complex numbers", [r"z^2 - (3+i)z + 4 + 3i = 0", r"z^3 = 8i,\qquad z^4 = -4"],
                "First, a quadratic with complex coefficients. The usual formula still works. The only new part is the square root. Then, we find cube roots, and nth roots.", 84)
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
        self.het_hinh()
        self.canh("Now, nth roots. ^Here is a cube root: z cubed is {8i|eight eye}. ^{8i|Eight eye} has a simple argument, so use the exponential form. The modulus is eight, and the argument is pi over two. ^Write z with modulus r and argument theta. Cubing z cubes the modulus, and multiplies the argument by three.",
                  r"~z^3 = 8i", (r"8i = 8\,e^{i\pi/2}", XANH), (r"z = r\,e^{i\theta} \;\Rightarrow\; z^3 = r^3 e^{3i\theta}", CAM), td="Cube roots", nghi=0.6)
        self.canh("^Match the moduli. r cubed is eight, so r is two. ^Match the arguments. They can differ by a full turn, so add two k pi. ^Divide by three. Theta is pi over six, plus k times two pi over three.",
                  (r"r^3 = 8 \;\Rightarrow\; r = 2", LUC), r"3\theta = \tfrac\pi2 + 2k\pi", (r"\theta = \tfrac\pi6 + k\,\tfrac{2\pi}3", LUC), nghi=0.8)
        C = Phang(goc=(3.4, -0.3), u=1.05, x=(-2.6, 2.6), y=(-2.6, 2.6), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        c3 = np.sqrt(3)
        cung0 = C.cung(PI / 6, 5 * PI / 6, 0.6, CAM, r"\tfrac{2\pi}3")
        cung0[1].shift(RIGHT * 0.3)
        self.canh("^All the roots lie on the circle of radius two. ^For k equals zero, the argument is pi over six, and z is root three plus {i|eye}. ^Turn by two pi over three: negative root three plus {i|eye}. ^Turn once more: negative {2i|two eye}. ^The next turn brings us back to the first root. So there are exactly three.",
                  [r"~z = 2\,e^{i\left(\frac\pi6 + k\frac{2\pi}3\right)}", C.hinh, Circle(2 * 1.05, color=NHAT, stroke_width=3).move_to(C.p(0, 0))],
                  [(r"k=0:\;\; \tfrac\pi6, \quad z_0 = \sqrt3 + i", LUC), C.vec(c3, 1, LUC, "z_0")],
                  [(r"k=1:\;\; \tfrac{5\pi}6, \quad z_1 = -\sqrt3 + i", LUC), cung0, C.vec(-c3, 1, LUC, "z_1")],
                  [(r"k=2:\;\; \tfrac{3\pi}2, \quad z_2 = -2i", LUC), C.cung(5 * PI / 6, 3 * PI / 2, 0.6, CAM, r"\tfrac{2\pi}3"), C.vec(0, -2, LUC, "z_2", (0.9, -0.9, 0))],
                  [C.cung(3 * PI / 2, 13 * PI / 6, 0.6, CAM, r"\tfrac{2\pi}3")], td="Three roots, equal steps", nghi=0.8)
        self.canh("^The three roots make an equilateral triangle. So they must add up to zero. ^Root three cancels, and {i|eye} plus {i|eye} minus {2i|two eye} is zero.",
                  Polygon(C.p(c3, 1), C.p(-c3, 1), C.p(0, -2), stroke_color=VANG, stroke_width=4, fill_color=VANG, fill_opacity=0.25).set_z_index(-4),
                  r"z_0 + z_1 + z_2 = 0\ \checkmark", nghi=0.8)
        self.het_hinh()
        self.canh("The same steps work for any n. ^Take the nth root of the modulus. ^Divide the argument by n. That is the first root. ^Then turn by two pi over n, until you have n roots.",
                  [r"~z^n = \rho\,e^{i\varphi}", (r"|z| = \sqrt[n]{\rho}", XANH)], (r"\text{first argument: } \tfrac{\varphi}{n}", CAM), (r"\text{step: } \tfrac{2\pi}{n}, \quad n \text{ roots}", LUC), td="n-th roots", nghi=0.8)
        F = Phang(goc=(3.4, -0.4), u=1.65, x=(-1.65, 1.65), y=(-1.55, 1.55), ten=(r"\mathrm{Re}", r"\mathrm{Im}"))
        self.canh("Try it on z to the fourth equals negative four. ^The modulus is the fourth root of four, which is root two. ^Negative four has argument pi. Divide by four: pi over four. So the first root is one plus {i|eye}. ^The step is two pi over four, which is pi over two. ^And a turn by pi over two is just multiplying by {i|eye}. ^So multiply by {i|eye}, again and again. Negative one plus {i|eye}. ^Negative one minus {i|eye}. ^One minus {i|eye}. No more sines or cosines.",
                  [r"~z^4 = -4 = 4e^{i\pi}", F.hinh, Circle(np.sqrt(2) * 1.65, color=NHAT, stroke_width=3).move_to(F.p(0, 0)), (r"|z| = \sqrt[4]{4} = \sqrt2", XANH)],
                  [(r"\tfrac{\pi}{4} \;\Rightarrow\; z_0 = 1 + i", LUC), F.vec(1, 1, LUC, "z_0")], (r"\text{step } \tfrac{2\pi}4 = \tfrac\pi2", CAM), (r"\text{so multiply by } i", CAM),
                  [(r"z_1 = i z_0 = -1 + i", LUC), F.vec(-1, 1, LUC, "z_1")], [(r"z_2 = i z_1 = -1 - i", LUC), F.vec(-1, -1, LUC, "z_2")], [(r"z_3 = i z_2 = 1 - i", LUC), F.vec(1, -1, LUC, "z_3")], td="Fourth roots of −4", nghi=0.8)
        self.nho([r"z = \frac{-b \pm \sqrt\Delta}{2a}\;\text{ still works}", r"\sqrt\Delta:\;\; a^2-b^2,\;\; a^2+b^2 = |\Delta|,\;\; \text{sign of } ab", r"\text{Check with the sum and the product of the roots}", r"n\text{-th roots: } \sqrt[n]{\rho},\;\; \text{start at } \tfrac{\varphi}{n},\;\; \text{step } \tfrac{2\pi}{n}"],
                 "To recap. ^The quadratic formula still works. ^For the square root, add the modulus equation, and use the sign of a b. ^Then check the sum and the product. ^For nth roots, take the root of the modulus, divide the argument by n, and turn in equal steps.")
        self.luyen([r"z^2 - (3-2i)z + 5 - 5i = 0", r"z^4 = -8 + 8\sqrt3\,i"], "Find all the roots.", "Your turn. Find all the roots of these two equations. There are six in total.", 84)
