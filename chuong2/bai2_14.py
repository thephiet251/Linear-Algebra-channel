import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.14", ten="Determinants: area first, then a fast 3×3",
    bia=("Determinant", "of a 3×3", "one smart pivot", r"\begin{vmatrix}3&2&1\\5&4&3\\2&7&2\end{vmatrix}"),
    mo_ta="What a determinant measures, why row operations leave it alone, and how to compute a 3×3 determinant by cofactors and then much faster with one smart pivot. Then a 4×4 determinant, and a determinant with a parameter.",
    luyen="Compute the determinant of [1 2 1 3; 2 5 1 4; 1 3 2 2; 3 6 4 8].", dap_an="R₂ − 2R₁, R₃ − R₁ and R₄ − 3R₁ leave the 3×3 determinant of [1 −1 −2; 1 1 −1; 0 1 −1], which is −3. So det = −3.",
    the="determinant, cofactor expansion, row operations, area")


class Bai2_14(Bai):
    def construct(self):
        self.mo("Compute the determinant", [r"D = \begin{vmatrix}3&2&1\\5&4&3\\2&7&2\end{vmatrix}"], "Before computing this determinant, let's see what a determinant measures.", 90)
        P = Phang(goc=(2.6, -1.6), u=1.0, x=(-0.6, 4), y=(-0.6, 4))
        u, v = P.vec(3, 0, XANH, "u"), P.vec(0, 2, DO, "v")
        S = P.hinh_binh_hanh((3, 0), (0, 2))
        self.canh("^Take two rows as arrows. The determinant is the area between them, with a sign. ^Here, three times two is six.",
                  [P.hinh, S, u, v], [r"\begin{vmatrix}3&0\\0&2\end{vmatrix} = 6"], td="It measures area")
        v2, S2 = P.vec(1.5, 2, DO, "v"), P.hinh_binh_hanh((3, 0), (1.5, 2))
        self.canh("^Now add half of u to v. The shape leans over, but the base and height stay the same. ^So the area is still six. Adding a multiple of one row to another never changes the determinant.",
                  [Transform(v, v2), Transform(S, S2)], (r"\begin{vmatrix}3&0\\1.5&2\end{vmatrix} = 6", LUC), lau=1.6)
        self.canh("^Swapping two rows flips the sign. ^And multiplying one row by k multiplies the area by k.", "#Swap two rows: change the sign", r"\text{Row} \times k:\;\; \det \times k", nghi=0.7)
        self.het_hinh()
        self.bang(x=-6.3, rong=6.6, y=2.3)
        D = MaTran([[3, 2, 1], [5, 4, 3], [2, 7, 2]], [3.9, 0.7, 0], cot=1.15, hang=1.1, vach=0)
        self.canh("Now our determinant. ^The direct way: expand along the first row. ^Each entry times the smaller determinant you get by crossing out its row and column, ^with signs plus, minus, plus.",
                  [D, r"D ="], r"3\begin{vmatrix}4&3\\7&2\end{vmatrix} - 2\begin{vmatrix}5&3\\2&2\end{vmatrix} + 1\begin{vmatrix}5&4\\2&7\end{vmatrix}", [D.tru(0, 0), D.tru(0, 1), D.tru(0, 2)], td="Way 1: expand along a row")
        self.canh("^Three times negative thirteen, minus two times four, plus twenty seven. ^That is negative twenty.", r"= 3(-13) - 2(4) + 1(27)", (r"= -39 - 8 + 27 = -20", LUC))
        E = MaTran([[3, 2, 1], [5, 4, 3], [2, 7, 2]], [3.2, 0.7, 0], cot=1.15, hang=1.1, vach=0)
        self.canh("The faster way: first make zeros, using the easiest pivot, wherever it is. ^There is a one in the corner.",
                  [*[FadeOut(m) for m in self.mobjects if m.z_index > -10 and m is not self.td and m not in self.dong], *self.xoa(), E, E.tru(0, 2)], td="Way 2: make zeros first")
        self.canh("^Row two minus three times row one. ^Row three minus twice row one. ^The determinant has not changed, and column three is almost all zeros.",
                  self.khu(E, 1, "R_2-3R_1", "-4 -2 0"), self.khu(E, 2, "R_3-2R_1", "-4 3 0"), "#Same determinant, more zeros")
        self.canh("^Expand along column three. Only one term survives. ^The corner sign is plus. ^Negative twelve minus eight is negative twenty.",
                  r"D = +1\cdot\begin{vmatrix}-4&-2\\-4&3\end{vmatrix}", FadeIn(MathTex(r"\begin{bmatrix}+&-&+\\-&+&-\\+&-&+\end{bmatrix}", font_size=40, color=NHAT).move_to([3.2, -2.5, 0])),
                  (r"= -12 - 8 = -20", LUC), nghi=0.9)
        self.het_hinh()
        G = MaTran([r.split() for r in "1 2 0 1;2 5 1 1;3 7 2 4;1 1 1 2".split(";")], [-3.6, 0.2, 0], cot=1.1, hang=1.0, vach=0)
        self.canh("For a four by four, making zeros first is the only sensible way. ^Use the one in the corner. ^Row two minus twice row one. ^Row three minus three times row one. ^Row four minus row one.",
                  [G, G.tru(0, 0)], self.khu(G, 1, "R_2-2R_1", "0 1 1 -1"), self.khu(G, 2, "R_3-3R_1", "0 1 2 1"), self.khu(G, 3, "R_4-R_1", "0 -1 1 1"), td="A 4×4 determinant")
        self.bang(x=1.3, rong=5.2, y=1.7)
        self.canh("Again, with the next one. ^Row three minus row two, ^and row four plus row two. ^Only a two by two is left: zero minus four. ^The determinant is negative four.",
                  self.khu(G, 2, "R_3-R_2", "0 0 1 2"), self.khu(G, 3, "R_4+R_2", "0 0 2 0"), lambda: [FadeOut(G.nhan), Create(SurroundingRectangle(VGroup(G.o[2][2], G.o[2][3], G.o[3][2], G.o[3][3]), color=LUC, buff=0.18, stroke_width=4)), r"\det = 1\cdot1\cdot\begin{vmatrix}1&2\\2&0\end{vmatrix}"], (r"= 0 - 4 = -4", LUC), nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("Last type: find m, when the determinant is given. ^Expand along the row that contains m. Then m appears only once. ^m times negative three, ^minus one times negative five, ^plus two times one. ^That must be one, so m is two.",
                  r"\begin{vmatrix}m&1&2\\1&0&3\\2&1&1\end{vmatrix} = 1", (r"m(-3)", XANH), (r"-\,1\,(-5)", DO), lambda: [*[FadeOut(d) for d in self.dong[-2:]], self.dong.pop() and self.dong.pop() and None, r"-3m + 5 + 2 = 1"], (r"m = 2", LUC), td="Find m", nghi=0.9)
        self.nho([r"\text{Row} + k\cdot\text{another row}: \det \text{ unchanged}", r"\text{Make zeros first, with the easiest pivot}", r"\text{Expand along the line with the most zeros}"],
                 "To recap. ^Adding a multiple of another row changes nothing. ^So make zeros first, with the easiest pivot. ^Then expand along the line with the most zeros.")
        self.luyen([r"\begin{vmatrix}1&2&1&3\\2&5&1&4\\1&3&2&2\\3&6&4&8\end{vmatrix}"], "Make zeros first.", "Your turn, with a four by four, and no zeros to help you. Make the zeros first.", 90)
