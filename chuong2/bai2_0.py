import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.0", ten="Matrix basics: size, sum, transpose and trace",
    bia=("Matrix", "basics", "size, sum, transpose, trace", r"A^T,\quad \mathrm{tr}(A)"),
    mo_ta="Everything you need before working with matrices: read the size and the entries, add and multiply by a number, transpose, find the trace, and recognize the special square matrices.",
    luyen="A = [1 2 0; 3 1 4; 0 5 2] and B = [2 1 3; 0 1 1; 4 2 1]. Find 3A − 2Bᵀ and its trace.", dap_an="3A − 2Bᵀ = [−1 6 −8; 7 1 8; −6 13 4]. The trace is 3 · 4 − 2 · 4 = 4, and you can find it before the matrix.",
    the="matrix, matrix addition, scalar multiplication, transpose, trace, symmetric matrix, identity matrix")


class Bai2_0(Bai):
    def construct(self):
        self.mo("Matrix basics", [r"A = " + mt("1 3 -2; 4 0 5") + r",\qquad B = " + mt("2 1 0; -1 3 2"), r"2A - B,\qquad A^T,\qquad \mathrm{tr}"],
                "Before anything else with matrices, you need a few basic operations. They are all easy, and you will use them in every lesson.", 72)
        ve = lambda s, tam, **k: MaTran([r.split() for r in s.split(";")], tam, **{**dict(cot=1.15, hang=1.1, vach=0), **k})
        A = ve("1 3 -2;4 0 5", (-3.6, 0.6, 0))
        self.bang(x=0.9, rong=5.8, y=1.7)
        hang = RoundedRectangle(corner_radius=0.15, width=3.4, height=0.95, stroke_width=0, fill_color="#F6C9C5", fill_opacity=1).move_to(A.cho(1, 1)).set_z_index(-2)
        self.canh("^A matrix is a table of numbers. ^Count the rows first, then the columns. {A|eigh} has two rows and three columns, so its size is two by three. ^Each number is called an entry.",
                  A, r"A \text{ is } 2\times3", r"\text{rows} \times \text{columns}", td="Size and entries")
        self.canh("Every entry has an address. ^Row first, then column. ^In row two, ^column three, we find five. ^So {a₂₃|eigh two three} is five.",
                  None, FadeIn(hang), A.tru(1, 2), (r"a_{23} = 5", LUC), nghi=0.7)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 48, 0.28)
        self.canh("Next, multiply by a number. ^Multiply every entry. ^Two A is two, six, negative four, and eight, zero, ten.",
                  r"A = " + mt("1 3 -2; 4 0 5") + r",\quad B = " + mt("2 1 0; -1 3 2"), (r"2A = " + mt("2 6 -4; 8 0 10"), XANH), td="Multiply by a number, add, subtract")
        self.canh("To add or subtract, the two sizes must be the same. ^Then work entry by entry. ^Two minus two is zero, six minus one is five, negative four minus zero is negative four. ^Careful with the signs in the second row: eight minus negative one is nine. Then zero minus three, and ten minus two.",
                  r"2A - B = " + mt("2 6 -4; 8 0 10") + "-" + mt("2 1 0; -1 3 2"), None, (r"= " + mt("0 5 -4; 9 -3 8"), LUC), nghi=1)
        self.het_hinh()
        A = ve("1 3 -2;4 0 5", (-4.0, 0.4, 0))
        T = ve("1 4;3 0;-2 5", (3.4, 0.4, 0))
        for i in range(3):
            for j in range(2):
                T.o[i][j].set_color((XANH, DO)[j])
        nA = MathTex("A", font_size=52).move_to(A.cho(0, 1) + UP * 1.0)
        nT = MathTex("A^T", font_size=52).move_to((T.cho(0, 0) + T.cho(0, 1)) / 2 + UP * 1.0)
        mui = Arrow([-1.6, 0.4, 0], [1.4, 0.4, 0], buff=0, color=NHAT, stroke_width=6)
        bay = lambda i: [TransformFromCopy(A.o[i][j], T.o[j][i], path_arc=-PI / 4) for j in range(3)]
        self.canh("Now the transpose. ^Rows become columns. ^Take the first row, and write it down as the first column. ^The second row becomes the second column. ^{A|eigh} was two by three, so its transpose is three by two.",
                  [A, nA, FadeIn(mui), FadeIn(T.ngoac), nT], lambda: bay(0), lambda: bay(1),
                  FadeIn(MathTex(r"2\times3 \;\longrightarrow\; 3\times2", font_size=52, color=LUC).move_to([-0.3, -2.4, 0])), td="Transpose", nghi=0.8, lau=1.5)
        self.het_hinh()
        self.bang(x=0.7, rong=6.0, y=1.7)
        S = ve("1 4 2;0 3 5;7 1 6", (-3.6, 0.1, 0), mau=(MUC, MUC, MUC))
        cheo = Line(S.cho(0, 0) + [-0.45, 0.43, 0], S.cho(2, 2) + [0.45, -0.43, 0], color=VANG, stroke_width=34, stroke_opacity=0.75).set_z_index(-2)
        self.canh("^For a square matrix, one line matters most: the main diagonal, ^from the top left to the bottom right. ^The trace is the sum of the numbers on it. ^One plus three plus six is ten.",
                  S, Create(cheo), r"\mathrm{tr}(S) = \text{sum of the diagonal}", (r"\mathrm{tr}(S) = 1 + 3 + 6 = 10", LUC), td="Trace")
        self.canh("^When you transpose a square matrix, everything flips across the diagonal. ^The diagonal does not move, so the trace stays the same.",
                  lambda: [a for i in range(3) for j in range(3) if i != j for a in [S.o[i][j].animate.move_to(S.cho(j, i))]], (r"\mathrm{tr}(S^T) = \mathrm{tr}(S)", CAM), nghi=0.8, lau=1.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("The trace saves a lot of work. ^Suppose S has trace ten, and R has trace four. What is the trace of {2S|two S} minus three R transpose? ^You don't need the matrices. The trace goes through sums and numbers. ^Two times ten, minus three times four, ^is eight.",
                  r"\mathrm{tr}(S) = 10,\quad \mathrm{tr}(R) = 4,\quad \mathrm{tr}(2S - 3R^T) = \;?", r"= 2\,\mathrm{tr}(S) - 3\,\mathrm{tr}(R)", r"= 2\cdot10 - 3\cdot4", (r"= 8", LUC), td="A trace without the matrix", nghi=0.8)
        self.het_hinh()
        ds = [("Diagonal", "2 0 0; 0 7 0; 0 0 1"), ("Identity I", "1 0 0; 0 1 0; 0 0 1"), ("Upper triangular", "1 4 2; 0 3 5; 0 0 6"), ("Lower triangular", "1 0 0; 4 3 0; 2 5 6")]
        o = VGroup(*[VGroup(MathTex(mt(s), font_size=50, color=(DO, LUC, XANH, CAM)[k]), chu(t, 28)).arrange(DOWN, buff=0.3) for k, (t, s) in enumerate(ds)]
                   ).arrange(RIGHT, buff=0.55).move_to([0, 0.3, 0])
        self.canh("A few square matrices have names. ^Diagonal: zeros everywhere off the diagonal. ^The identity: ones on the diagonal, zeros elsewhere. It plays the role of the number one. ^Upper triangular: zeros below the diagonal. ^Lower triangular: zeros above it.",
                  *o, td="Special square matrices")
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 52, 0.28)
        self.canh("^And symmetric: equal to its own transpose. The diagonal is a mirror. ^So you can find an unknown. For which a is this matrix symmetric? ^The two mirror entries must be equal. a plus one is four, ^so a is three.",
                  [r"\text{Symmetric: } M^T = M", mt("1 4 2; 4 3 5; 2 5 6")], r"M = " + mt("1 a+1; 4 2"), r"a + 1 = 4", (r"a = 3", LUC), td="Symmetric matrices", nghi=0.8)
        self.nho([r"\text{Size: rows} \times \text{columns}, \quad a_{ij}: \text{ row } i, \text{ column } j", r"\text{Add and subtract entry by entry, same size only}", r"\text{Transpose: rows become columns}", r"\text{Trace: the sum of the diagonal}"],
                 "To recap. ^Rows first, then columns. ^Add and subtract entry by entry. ^The transpose turns rows into columns. ^And the trace is the sum of the diagonal. Multiplying two matrices is different, and it gets its own lesson.")
        self.luyen([r"A = " + mt("1 2 0; 3 1 4; 0 5 2") + r",\quad B = " + mt("2 1 3; 0 1 1; 4 2 1"), r"3A - 2B^T,\qquad \mathrm{tr}(3A - 2B^T)"], "Find the trace first, without the matrix.", "Your turn, with three by three matrices. Find this matrix, and its trace. Can you get the trace first?", 76)
