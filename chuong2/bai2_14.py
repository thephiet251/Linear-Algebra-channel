import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.14", ten="Determinants: area first, then a fast 3×3",
    bia=("Determinant", "of a 3×3", "one smart pivot", r"\begin{vmatrix}3&2&1\\5&4&3\\2&7&2\end{vmatrix}"),
    mo_ta="Compute a determinant by taking out one submatrix at a time: cross out a row and a column, and look at what is left. Then a faster way: make zeros first, using only the row operation that keeps the determinant the same. Plus a 4×4 determinant, and a determinant with a parameter.",
    luyen="Compute the determinant of [1 2 1 3; 2 5 1 4; 1 3 2 2; 3 6 4 8].", dap_an="R₂ − 2R₁, R₃ − R₁ and R₄ − 3R₁ leave the 3×3 determinant of [1 −1 −2; 1 1 −1; 0 1 −1], which is −3. So det = −3.",
    the="determinant, cofactor expansion, row operations, area")


def dt(so, tam, **k):
    """Định thức: như MaTran nhưng hai bên là vạch thẳng."""
    m = MaTran(so, tam, vach=0, **k)
    for v in m.ngoac[0]:
        x = v.get_left()[0] if v.get_center()[0] < tam[0] else v.get_right()[0]
        v.set_points_as_corners([[x, v.get_top()[1], 0], [x, v.get_bottom()[1], 0]])
    return m


def gach(m, i, j):
    """Hai đường gạch bỏ hàng i và cột j."""
    return VGroup(Line(m.cho(i, 0) + LEFT * 0.55, m.cho(i, m.n - 1) + RIGHT * 0.55), Line(m.cho(0, j) + UP * 0.5, m.cho(m.m - 1, j) + DOWN * 0.5)).set_stroke(DO, 7, 0.55).set_z_index(3)


def trich(m, i, j, tam, **k):
    """Ma trận con sau khi bỏ hàng i, cột j; các số bay từ m sang. Trả về (ma trận con, các animation)."""
    h, c = [a for a in range(m.m) if a != i], [b for b in range(m.n) if b != j]
    con = dt([[m.o[a][b].get_tex_string() for b in c] for a in h], tam, mau=[m.mau[a] for a in h], **k)
    return con, [FadeIn(con.ngoac), *[TransformFromCopy(m.o[a][b], con.o[x][y], path_arc=-0.4) for x, a in enumerate(h) for y, b in enumerate(c)]]


class Bai2_14(Bai):
    def construct(self):
        self.mo("Compute the determinant", [r"D = \begin{vmatrix}3&2&1\\5&4&3\\2&7&2\end{vmatrix}"], "How do you compute a determinant like this one? We will take it apart, one submatrix at a time.", 90)
        # ----- 2×2 -----
        self.bang(x=-6.3, rong=6.0, y=1.6, co=60)
        N = dt([["a", "b"], ["c", "d"]], [3.3, 0.4, 0], cot=1.7, hang=1.5, co=80, mau=(MUC, MUC))
        ct = MathTex(r"\det =", r"\;ad", r"\;-\;bc", font_size=76).move_to([-3.2, 0.4, 0])
        ct[1].set_color(LUC)
        ct[2].set_color(DO)
        cheo = lambda a, b, m: Line(N.cho(*a), N.cho(*b)).set_length(3.1).set_stroke(m, 26, 0.3).set_z_index(-1)
        self.canh("Before computing this determinant, start small. ^For a two by two, there is a short formula. ^Multiply down the main diagonal: {a|eigh} times d. ^Then subtract the other diagonal: b times c.",
                  N, [Create(cheo((0, 0), (1, 1), LUC)), FadeIn(ct[0]), FadeIn(ct[1])], [Create(cheo((0, 1), (1, 0), DO)), FadeIn(ct[2])], td="The 2×2 formula", nghi=0.7)
        self.het_hinh()
        self.bang()

        # ----- Diện tích và ba phép biến đổi -----
        P = Phang(goc=(2.6, -1.6), u=1.0, x=(-0.6, 4), y=(-0.6, 4))
        u, v = P.vec(3, 0, XANH, "u"), P.vec(0, 2, DO, "v")
        S = P.hinh_binh_hanh((3, 0), (0, 2))
        self.canh("^What does it measure? Take the two rows as arrows. The determinant is the area between them, with a sign. ^Here, three times two is six.",
                  [P.hinh, S, u, v], [r"\begin{vmatrix}3&0\\0&2\end{vmatrix} = 6"], td="It measures area")
        v2, S2 = P.vec(1.5, 2, DO, "v"), P.hinh_binh_hanh((3, 0), (1.5, 2))
        self.canh("^Now add half of row one to row two. The shape leans over, but the base and the height stay the same. ^So the area is still six.",
                  [Transform(v, v2), Transform(S, S2)], (r"\begin{vmatrix}3&0\\1.5&2\end{vmatrix} = 6", LUC), lau=1.6)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.2, 54, 0.45)
        self.canh("Remember the three row moves? Each one does something different to a determinant. ^Move one, swap two rows: the sign changes. ^Move two, multiply a row by k: the determinant is multiplied by k. ^Move three, add a multiple of another row: nothing changes. That is the picture you just saw. ^So here we use only move three. Then there is nothing to correct at the end.",
                  (r"\text{Move 1:}\;\; R_i \leftrightarrow R_j \qquad\;\;\; \det \to -\det", DO), (r"\text{Move 2:}\;\; R_i \to kR_i \qquad\;\; \det \to k\det", DO), (r"\text{Move 3:}\;\; R_i \to R_i + kR_j \quad \det \text{ stays the same}", LUC), ("#For determinants, use only move 3", LUC), td="Which row moves are safe?", nghi=0.9)
        self.het_hinh()

        # ----- Cách 1: tách từng ma trận con -----
        def khai_trien(M):
            """Các bước cho từng số ở hàng 1: chọn số, gạch hàng và cột, tách ma trận con, tính."""
            cu = []

            def so_hang(j, y, he_so, tinh, mau):
                g, t = gach(M, 0, j), M.tru(0, j)

                def chon():
                    ra = [FadeOut(m) for m in cu]
                    cu[:] = [t, g]
                    return [*ra, FadeIn(t), FadeIn(MathTex(he_so, font_size=50, color=mau).move_to([-0.85, y, 0], aligned_edge=RIGHT))]
                return (chon, lambda: Create(g), lambda: trich(M, 0, j, np.array([0.15, y, 0]), cot=0.72, hang=0.62, co=44)[1],
                        lambda: FadeIn(MathTex(tinh, font_size=42, color=mau).move_to([1.2, y, 0], aligned_edge=LEFT)))
            return so_hang, cu
        D = dt([[3, 2, 1], [5, 4, 3], [2, 7, 2]], [-4.45, 0.55, 0], cot=1.15, hang=1.15, mau=(MUC, MUC, MUC))
        chi_so = VGroup(*[MathTex(str(k + 1), font_size=34, color=NHAT).move_to(q) for k in range(3) for q in (D.cho(0, k) + UP * 0.92, D.cho(k, 0) + LEFT * 0.95)])
        ten_ij = VGroup(MathTex("j", font_size=36, color=TIM).move_to(D.cho(0, 2) + UP * 0.92 + RIGHT * 0.6), MathTex("i", font_size=36, color=TIM).move_to(D.cho(2, 0) + LEFT * 0.95 + DOWN * 0.6))
        luat = VGroup(MathTex(r"i + j \text{ even: } +", font_size=52, color=LUC), MathTex(r"i + j \text{ odd: } -", font_size=52, color=DO)).arrange(RIGHT, buff=1.0).move_to([2.9, 1.95, 0])
        o_ = [None]

        def xet(j, y, tex, mau):
            def chay():
                t = D.tru(0, j)
                ra = [FadeIn(t), FadeIn(MathTex(tex, font_size=48, color=mau).move_to([0.0, y, 0], aligned_edge=LEFT))] + ([FadeOut(o_[0])] if o_[0] else [])
                o_[0] = t
                return ra
            return chay
        self.canh("^Now our three by three. The direct way: expand along the first row. ^Each entry needs a sign. Add its row number i and its column number j. ^If the sum is even, the sign is plus. ^If it is odd, the sign is minus.",
                  D, [FadeIn(chi_so), FadeIn(ten_ij)], FadeIn(luat[0]), FadeIn(luat[1]), td="Way 1: expand along a row", nghi=0.5)
        self.canh("^The three: one plus one is two, even. Plus. ^The two: one plus two is three, odd. Minus. ^The one: one plus three is four, even. Plus.",
                  xet(0, 0.8, r"3:\quad 1 + 1 = 2 \;\text{ even} \;\to\; +", LUC), xet(1, 0.0, r"2:\quad 1 + 2 = 3 \;\text{ odd} \;\to\; -", DO), xet(2, -0.8, r"1:\quad 1 + 3 = 4 \;\text{ even} \;\to\; +", LUC), nghi=0.8)
        self.play(FadeOut(o_[0]), FadeOut(ten_ij), *[FadeOut(m) for m in self.mobjects if m.get_center()[0] > 0.5 and m.z_index > -10], run_time=0.5)
        so_hang, cu = khai_trien(D)
        self.canh("^Take the three. Its sign is plus. ^Cross out its row and its column. ^Four numbers are left. Take them out: they form a smaller determinant. ^Four times two, minus three times seven, is negative thirteen. Times three, that is negative thirty nine.",
                  *so_hang(0, 1.95, "+3", r"= 3\,(4\cdot2 - 3\cdot7) = -39", XANH), td="Way 1: the first submatrix", lau=1.5, nghi=0.6)
        self.canh("^Next, the two, with a minus. ^Cross out its row and its column. ^Take out what is left: five and three, two and two. ^Ten minus six is four. So the term is negative eight.",
                  *so_hang(1, 0.55, "-2", r"= -2\,(5\cdot2 - 3\cdot2) = -8", DO), td="Way 1: the second submatrix", lau=1.5, nghi=0.6)
        self.canh("^Last, the one. Its sign is plus. ^Cross out its row and its column. ^Five and four, two and seven. ^Thirty five minus eight is twenty seven.",
                  *so_hang(2, -0.85, "+1", r"= 1\,(5\cdot7 - 4\cdot2) = 27", CAM), td="Way 1: the third submatrix", lau=1.5, nghi=0.6)
        self.canh("^Add the three terms. The determinant is negative twenty.", lambda: [*[FadeOut(m) for m in cu], FadeIn(MathTex(r"D = -39 - 8 + 27 = -20", font_size=54, color=LUC).move_to([1.2, -2.5, 0]))], nghi=0.9)
        self.het_hinh()

        # ----- Cách 2: tạo số 0 bằng phép loại 3 -----
        E = dt([[3, 2, 1], [5, 4, 3], [2, 7, 2]], [-4.2, 0.55, 0], cot=1.15, hang=1.15)
        self.canh("That was three small determinants. The faster way: make zeros first, so that only one is left. ^Look for the easiest pivot. There is a one in the corner. ^We clear the rest of its column, with move three only.",
                  E, E.tru(0, 2), td="Way 2: make zeros first")
        self.canh("^Row two minus three times row one. Five minus nine, four minus six, three minus three. ^Row three minus twice row one. Two minus six, seven minus four, two minus two. ^Only move three, so this is still the same determinant.",
                  self.khu(E, 1, "R_2-3R_1", "-4 -2 0"), self.khu(E, 2, "R_3-2R_1", "-4 3 0"), lambda: [FadeOut(E.nhan), FadeIn(chu("same determinant", 32, LUC, dam=True).move_to([-4.2, -1.75, 0]))], nghi=0.6)
        ge = gach(E, 0, 2)
        self.canh("^Now expand along column three. The two zeros give nothing, so only the one is left. ^It is in row one, column three. One plus three is four, even, so the sign is plus. Cross out its row and its column, ^and take out the two by two. ^Negative four times three is negative twelve. Negative two times negative four is eight. ^Negative twelve minus eight is negative twenty. Same answer, with one small determinant instead of three.",
                  [Indicate(E.o[1][2], color=DO, scale_factor=1.6), Indicate(E.o[2][2], color=DO, scale_factor=1.6)], [Create(ge), FadeIn(MathTex(r"D = +1\cdot", font_size=56).move_to([-0.3, 1.1, 0])), FadeIn(MathTex(r"1 + 3 = 4 \;\text{ even} \;\to\; +", font_size=42, color=LUC).move_to([0.9, 2.3, 0]))],
                  lambda: trich(E, 0, 2, np.array([2.2, 1.1, 0]), cot=1.1, hang=0.95, co=56)[1], FadeIn(MathTex(r"= (-4)\cdot3 - (-2)(-4)", font_size=50).move_to([-1.2, -0.6, 0], aligned_edge=LEFT)),
                  FadeIn(MathTex(r"= -12 - 8 = -20", font_size=54, color=LUC).move_to([-1.2, -1.6, 0], aligned_edge=LEFT)), td="Way 2: one submatrix left", lau=1.5, nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.1, 58, 0.5)
        self.canh("Be careful with a hidden move two. ^Suppose you clear the five with the three in the first column. To avoid fractions, you may write three times row two, minus five times row one. ^But three times row two is move two. The determinant is now three times too big: negative sixty. ^So the row that you change must keep the coefficient one.",
                  r"R_2 \to 3R_2 - 5R_1", (r"\det:\;\; -20 \;\to\; 3\cdot(-20) = -60", DO), (r"\text{Safe: } R_2 \to \mathbf{1}\cdot R_2 + k\,R_1", LUC), td="The trap: a hidden move 2", nghi=0.9)
        self.het_hinh()

        # ----- 4×4: tách 3×3 rồi 2×2 -----
        G = dt([r_.split() for r_ in "1 2 0 1;2 5 1 1;3 7 2 4;1 1 1 2".split(";")], [-4.5, 0.4, 0], cot=0.92, hang=0.95, co=52)
        self.canh("^For a four by four, expanding right away gives four determinants of size three. ^So make zeros first. Use the one in the corner, and move three. ^Row two minus twice row one. ^Row three minus three times row one. ^Row four minus row one.",
                  G, G.tru(0, 0), self.khu(G, 1, "R_2-2R_1", "0 1 1 -1"), self.khu(G, 2, "R_3-3R_1", "0 1 2 1"), self.khu(G, 3, "R_4-R_1", "0 -1 1 1"), td="A 4×4 determinant")
        o = [None]

        def ra3():
            o[0], a = trich(G, 0, 0, np.array([1.05, 0.4, 0]), cot=0.92, hang=0.95, co=52)
            return [FadeIn(MathTex(r"= +1\cdot", font_size=48).move_to([-1.45, 0.4, 0])), *a]
        self.canh("^Row one, column one: the sum is even, so plus. Cross out the row and the column. ^A three by three comes out, multiplied by one.", lambda: [FadeOut(G.nhan), Create(gach(G, 0, 0)), FadeIn(MathTex(r"1 + 1 = 2 \;\text{ even} \;\to\; +", font_size=42, color=LUC).move_to([0.6, 2.35, 0]))], ra3, td="4×4: take out the 3×3", lau=1.5, nghi=0.6)
        self.canh("Do it again, with the one in its corner. ^Row two minus row one. ^Row three plus row one.", lambda: [FadeIn(o[0].tru(0, 0)), *self.khu(o[0], 1, "R_2-R_1", "0 1 2")()], lambda: self.khu(o[0], 2, "R_3+R_1", "0 2 0")(), nghi=0.5)
        self.canh("^Cross out again. ^Now a two by two comes out. ^One times zero, minus two times two. The determinant is negative four.",
                  lambda: [FadeOut(o[0].nhan), Create(gach(o[0], 0, 0))], lambda: [FadeIn(MathTex(r"= +1\cdot", font_size=48).move_to([3.4, 0.4, 0])), *trich(o[0], 0, 0, np.array([5.2, 0.4, 0]), cot=0.92, hang=0.95, co=52)[1]],
                  FadeIn(MathTex(r"= 1\cdot0 - 2\cdot2 = -4", font_size=54, color=LUC).move_to([3.6, -2.0, 0])), td="4×4: take out the 2×2", lau=1.5, nghi=0.9)
        self.het_hinh()

        # ----- Tìm m -----
        H = dt([["m", 1, 2], [1, 0, 3], [2, 1, 1]], [-4.45, 0.55, 0], cot=1.15, hang=1.15, mau=(MUC, MUC, MUC))
        so_hang, cu = khai_trien(H)

        def gop(*b):
            chon, gach_, tach, tinh = b
            return [lambda: [*chon(), gach_(), *tach()], tinh]
        self.canh("^Last type: find m, when the determinant is given. Here it is one. Expand along the row that contains m. Then m appears only once. ^First m. Its sign is plus. ^Zero minus three, so m times negative three.",
                  [H, FadeIn(MathTex(r"D = 1", font_size=50).move_to([-4.45, -1.75, 0]))], *gop(*so_hang(0, 1.95, "+m", r"= m\,(0\cdot1 - 3\cdot1) = -3m", XANH)), td="Find m", lau=1.6)
        self.canh("^Then the one, with a minus. ^One minus six is negative five, so the term is plus five. ^And the two. Its sign is plus. ^One minus zero is one, times two.",
                  *gop(*so_hang(1, 0.55, "-1", r"= -1\,(1\cdot1 - 3\cdot2) = 5", DO)), *gop(*so_hang(2, -0.85, "+2", r"= 2\,(1\cdot1 - 0\cdot2) = 2", CAM)), lau=1.6)
        self.canh("^The determinant is one, so seven minus {3m|three m} is one, ^and m is two.", lambda: [*[FadeOut(m) for m in cu], FadeIn(MathTex(r"-3m + 5 + 2 = 1", font_size=54).move_to([-1.9, -2.5, 0]))], FadeIn(MathTex(r"\Rightarrow\; m = 2", font_size=54, color=LUC).move_to([2.6, -2.5, 0])), nghi=0.9)
        self.nho([r"\text{Expand: sign} \cdot \text{entry} \cdot \det(\text{submatrix})", r"\text{Sign: } + \text{ if } i + j \text{ is even}, \; - \text{ if odd}", r"\text{Only move 3: } R_i + kR_j \text{ keeps the determinant}", r"\text{Make zeros first, then one submatrix is left}"],
                 "To recap. ^Each term is a sign, times an entry, times the determinant of a submatrix. ^The sign is plus when i plus j is even, and minus when it is odd. ^Use only move three. It keeps the determinant. ^And make zeros first, so that only one submatrix is left.")
        self.luyen([r"\begin{vmatrix}1&2&1&3\\2&5&1&4\\1&3&2&2\\3&6&4&8\end{vmatrix}"], "Make zeros first, with move 3 only.", "Your turn, with a four by four, and no zeros to help you. Make the zeros first, and use only move three.", 90)
