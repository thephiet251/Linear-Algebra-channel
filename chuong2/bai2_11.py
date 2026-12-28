import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.11", ten="Systems with a parameter: none, one, or infinitely many?",
    bia=("Systems with", "a parameter", "none, one, infinitely many", r"0 = m - 2 \;?"),
    mo_ta="Discuss the number of solutions of a 3×3 system according to m. First by elimination, then faster with a determinant.",
    luyen="Discuss the system x + 2y = 3, 2x + my = 6.", dap_an="det = m − 4. One solution when m ≠ 4. When m = 4 the equations are the same, so there are infinitely many.",
    the="system of linear equations, parameter, number of solutions, Rouché–Capelli theorem")


class Bai2_11(Bai):
    def construct(self):
        self.mo("How many solutions, depending on m?", [r"\left\{\begin{aligned} x + y + z &= 2\\ x + 2y + 3z &= 5\\ 2x + 3y + m^2z &= m + 5\end{aligned}\right."],
                "How many solutions does this system have? It depends on m. Let's find every case.", 76)
        hp = lambda x, ds, t: VGroup(Square(2.7, color=NHAT, stroke_width=2), *[Line(*[np.array([*q, 0]) for q in d], color=c, stroke_width=6) for d, c in ds], chu(t, 28).move_to([0, -1.75, 0])).shift([x, 0.3, 0])
        h = [hp(-4.4, (([(-1.2, -0.9), (1.2, 0.9)], XANH), ([(-1.2, 0.8), (1.2, -0.8)], DO)), "One solution"), hp(0, (([(-1.2, -0.9), (1.2, 0.3)], XANH), ([(-1.2, -0.1), (1.2, 1.1)], DO)), "No solution"),
             hp(4.4, (([(-1.2, -0.6), (1.2, 0.6)], XANH), ([(-1.2, -0.63), (1.2, 0.57)], DO)), "Infinitely many")]
        self.canh("Only three things can happen. In two dimensions, you can see them. ^Lines that cross: one solution. ^Parallel lines: none. ^The same line twice: infinitely many.", *h, td="Three possibilities")
        M = MaTran([r.split() for r in "1 1 1 2;1 2 3 5;2 3 m^2 m+5".split(";")], [-3.3, 0.6, 0], cot=1.6, hang=1.05, co=54)
        self.canh("^Now eliminate. ^Row two minus row one, ^and row three minus twice row one.", [*self.ra_hinh(*h), M], self.khu(M, 1, "R_2-R_1", "0 1 2 3"), self.khu(M, 2, "R_3-2R_1", "0 1 m^2-2 m+1"), td="Way 1: eliminate")
        self.canh("^Then row three minus row two. Everything depends on the last row.", self.khu(M, 2, "R_3-R_2", "0 0 m^2-4 m-2"))
        self.bang(x=1.7, rong=4.9, y=1.75, co=46)
        self.canh("^If {m²|m squared} is not four, there is a pivot in every column, so exactly one solution. ^If m is two, the last row says zero equals zero: infinitely many. ^If m is negative two, it says zero equals negative four. Impossible.",
                  [FadeOut(x) for x in []] + [r"m \neq \pm2:\;\text{ one solution}"], (r"m = 2:\; 0 = 0,\text{ infinitely many}", LUC), (r"m = -2:\; 0 = -4,\text{ none}", DO))
        self.het_hinh()
        self.bang(x=-6.3, rong=12.4, y=2.2)
        self.canh("The faster way starts with the determinant of the coefficients. ^If it is not zero, there is exactly one solution, whatever is on the right. ^Here it is {m²|m squared} minus four.",
                  r"\det \neq 0 \;\Rightarrow\; \text{exactly one solution}", r"\begin{vmatrix}1&1&1\\1&2&3\\2&3&m^2\end{vmatrix} = m^2 - 4", td="Way 2: determinant first")
        self.canh("^So only two values need checking. ^Notice that row one plus row two gives the left side of row three, when {m²|m squared} is four. ^On the right, two plus five is seven, and that must equal m plus five. ^True for two, false for negative two.",
                  r"\text{Check only } m = 2 \text{ and } m = -2", r"R_1 + R_2:\;\; 2x + 3y + 4z = 7", r"\text{so we need } m + 5 = 7", (r"m = 2 \text{: infinitely many},\quad m = -2 \text{: none}", LUC), nghi=1.4)
        self.nho([r"r(A) < r(A|b):\; \text{no solution}", r"r(A) = r(A|b) = n:\; \text{one solution}", r"r(A) = r(A|b) < n:\; \text{infinitely many}"],
                 "To recap, in terms of rank. ^If the extra column raises the rank, there is no solution. ^If the ranks agree and equal the number of unknowns, there is one. ^If they agree but are smaller, there are infinitely many.")
        self.luyen([r"\left\{\begin{aligned} x + 2y &= 3\\ 2x + my &= 6\end{aligned}\right."], "Discuss the number of solutions.", "Your turn. Discuss the number of solutions, depending on m.", 90)
