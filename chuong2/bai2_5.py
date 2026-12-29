import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.5", ten="Linear systems 3: none, one, or infinitely many solutions",
    bia=("Systems with", "a parameter", "none, one, infinitely many", r"0 = m - 2 \;?"),
    mo_ta="Discuss the number of solutions of a 3×3 system according to m. Write the solutions when there are infinitely many, and see what changes when every right side is zero. Only elimination is needed.",
    luyen="Discuss the system x + 2y = 3, 2x + my = 6.", dap_an="Row two minus twice row one gives (m − 4)y = 0. One solution when m ≠ 4. When m = 4 the row vanishes, so there are infinitely many.",
    the="system of linear equations, parameter, number of solutions, free variable, homogeneous system")


class Bai2_5(Bai):
    def construct(self):
        self.mo("How many solutions, depending on m?", [r"\left\{\begin{aligned} x + y + z &= 2\\ x + 2y + 3z &= 5\\ 2x + 3y + m^2z &= m + 5\end{aligned}\right."],
                "How many solutions does this system have? It depends on m. Let's find every case.", 76)
        hp = lambda x, ds, t: VGroup(Square(2.7, color=NHAT, stroke_width=2), *[Line(*[np.array([*q, 0]) for q in d], color=c, stroke_width=6) for d, c in ds], chu(t, 28).move_to([0, -1.75, 0])).shift([x, 0.3, 0])
        h = [hp(-4.4, (([(-1.2, -0.9), (1.2, 0.9)], XANH), ([(-1.2, 0.8), (1.2, -0.8)], DO)), "One solution"), hp(0, (([(-1.2, -0.9), (1.2, 0.3)], XANH), ([(-1.2, -0.1), (1.2, 1.1)], DO)), "No solution"),
             hp(4.4, (([(-1.2, -0.6), (1.2, 0.6)], XANH), ([(-1.2, -0.63), (1.2, 0.57)], DO)), "Infinitely many")]
        self.canh("Only three things can happen. In two dimensions, you can see them. ^Lines that cross: one solution. ^Parallel lines: none. ^The same line twice: infinitely many.", *h, td="Three possibilities")
        M = MaTran([r.split() for r in "1 1 1 2;1 2 3 5;2 3 m^2 m+5".split(";")], [-3.3, 0.6, 0], cot=1.6, hang=1.05, co=54)
        self.canh("^Now eliminate. ^Row two minus row one, ^and row three minus twice row one.", [*self.ra_hinh(*h), M], self.khu(M, 1, "R_2-R_1", "0 1 2 3"), self.khu(M, 2, "R_3-2R_1", "0 1 m^2-2 m+1"), td="Eliminate")
        self.canh("^Then row three minus row two. Everything depends on the last row.", self.khu(M, 2, "R_3-R_2", "0 0 m^2-4 m-2"))
        self.bang(x=1.7, rong=4.9, y=1.75, co=46)
        self.canh("^If {m²|m squared} is not four, there is a pivot in every column, so exactly one solution. ^If m is two, the last row says zero equals zero: infinitely many. ^If m is negative two, it says zero equals negative four. Impossible.",
                  lambda: [FadeOut(M.nhan), r"m \neq \pm2:\;\text{ one solution}"], (r"m = 2:\; 0 = 0,\text{ infinitely many}", LUC), (r"m = -2:\; 0 = -4,\text{ none}", DO))
        self.het_hinh()
        self.bang(x=-6.3, rong=12.4, y=2.2)
        self.canh("When there are infinitely many, write them down. ^For m equal to two, these two rows are left. ^z has no pivot, so it is free. Call it t. ^Row two gives y: three minus {2t|two t}. ^Row one gives x: two minus y minus z, which is t minus one.",
                  r"m = 2:\quad x + y + z = 2,\qquad y + 2z = 3", (r"z = t", CAM), r"y = 3 - 2t", (r"x = 2 - (3 - 2t) - t = t - 1", XANH), td="Write the solutions")
        self.canh("^So here is every solution, one for each t.", (r"(x,y,z) = (t-1,\; 3-2t,\; t)", LUC), nghi=0.9)
        self.canh("And if every right side is zero? ^Then all zeros is always a solution. ^There are others exactly when some unknown has no pivot. ^Here, when m is two or negative two.",
                  r"~\text{Right side } 0:\;\; x = y = z = 0 \text{ always works}", (r"\text{Nonzero solutions} \iff \text{an unknown without a pivot}", CAM), (r"m = \pm2", LUC), td="Homogeneous systems", nghi=0.8)
        self.nho([r"0 = \text{nonzero}:\; \text{no solution}", r"\text{A pivot for every unknown: one solution}", r"\text{An unknown without a pivot: infinitely many}"],
                 "To recap, reduce first, then look. ^If a row says zero equals something else, there is no solution. ^If not, and every unknown has a pivot, there is one. ^And if some unknown has no pivot, there are infinitely many. Later, with inverses and determinants, we will come back to linear systems.")
        self.luyen([r"\left\{\begin{aligned} x + 2y &= 3\\ 2x + my &= 6\end{aligned}\right."], "Discuss the number of solutions.", "Your turn. Discuss the number of solutions, depending on m.", 90)
