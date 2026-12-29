import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.5", ten="Linear systems 3: none, one, or infinitely many solutions",
    bia=("How many", "solutions?", "none, one, infinitely many", r"0 = 4 \;?\qquad 0 = 0 \;?"),
    mo_ta="See why a system has no solution, one solution, or infinitely many, on the lines and in the matrix. Then the key skill: choose the free variables and write the general solution, step by step. At the end, a system with a parameter m.",
    luyen="Discuss the system x + y − z = 1, 2x + 3y + mz = 3, x + my + 3z = 2. When there are infinitely many solutions, write the general solution.", dap_an="Elimination gives (m + 3)(m − 2)z = m − 2 in the last row. If m ≠ 2 and m ≠ −3, there is one solution. If m = −3, it says 0 = −5: no solution. If m = 2, z = t is free, and the general solution is (5t, 1 − 4t, t).",
    the="system of linear equations, number of solutions, free variable, general solution, parameter, homogeneous system")

HE = r"\left\{\begin{aligned} %s \\ %s \end{aligned}\right."


class Bai2_5(Bai):
    def construct(self):
        self.mo("How many solutions?", [HE % ("x + y &= 3", "x - y &= 1") + r"\qquad" + HE % ("x + y &= 3", "2x + 2y &= 10") + r"\qquad" + HE % ("x + y &= 3", "2x + 2y &= 6")],
                "Three systems that look almost the same. But one has a single solution, one has none, and one has infinitely many. Let's see why.", 62)

        # ----- Ba trường hợp trên hình và trong ma trận -----
        mp = Phang(goc=(2.7, -1.8), u=0.82, x=(-0.8, 4.6), y=(-0.8, 5.1), so=True)
        xanh = mp.duong(1, 1, 3, XANH)
        do = mp.duong(1, -1, 1, DO)

        def keo(dau, cuoi):
            dau, cuoi = np.array(dau, float), np.array(cuoi, float)
            return UpdateFromAlphaFunc(do, lambda m, t: m.become(mp.duong(*(dau + t * (cuoi - dau)), DO)))
        self.bang(-6.4, 7.0, 2.4, 48, 0.42)
        giao = Dot(mp.p(2, 1), radius=0.13, color=LUC).set_z_index(5)
        self.canh("^Start with the first one. Each equation is a line, ^and the lines cross at one point. ^In the matrix, row two minus row one gives a pivot in each column. ^So y is one, and then x is two. Nothing is left to choose. One solution.",
                  [FadeIn(mp.hinh), HE % ("x + y &= 3", "x - y &= 1"), Create(xanh), Create(do)], [FadeIn(giao), Flash(giao, color=LUC, flash_radius=0.4)],
                  mt("1 1 3; 1 -1 1", 2) + r"\to" + mt("1 1 3; 0 -2 -2", 2), (r"y = 1,\;\; x = 2", LUC), td="One solution: the lines cross", nghi=0.8)

        # Vô nghiệm: điểm chạy trên đường xanh, x + y luôn bằng 3
        t = ValueTracker(0.4)
        diem = always_redraw(lambda: Dot(mp.p(3 - t.get_value(), t.get_value()), radius=0.13, color=XANH).set_z_index(5))
        self.canh("^Now change the second equation. The red line turns, until it is parallel to the blue one. ^Two x plus two y equals ten is the same as x plus y equals five. ^So the same sum, x plus y, has to be three, and five, at the same time. That is impossible.",
                  lambda: [FadeOut(giao), *self.xoa(), keo((1, -1, 1), (1, 1, 5))], [HE % ("x + y &= 3", "2x + 2y &= 10")], [(r"x + y = 3 \;\text{ and }\; x + y = 5", DO)], td="No solution: parallel lines", lau=1.8, nghi=0.6)
        nhan3 = always_redraw(lambda: MathTex(r"x + y = 3", font_size=36, color=XANH).set_background_stroke(color=GIAY, width=8).move_to(mp.p(3 - t.get_value(), t.get_value()) + np.array([-0.95, -0.32, 0])))
        self.canh("^Take any point on the blue line, and move it. ^Its sum is always three. It never reaches the red line, where the sum is five.",
                  [FadeIn(diem), FadeIn(nhan3)], t.animate.set_value(2.0), lau=3.5, nghi=0.5)
        self.canh("^The matrix tells the same story. Row two minus twice row one leaves zero, zero, four. ^Read it as an equation: zero x plus zero y equals four. ^Whatever x and y are, the left side is zero. It can never be four. So there is no solution.",
                  [mt("1 1 3; 2 2 10", 2) + r"\to" + mt("1 1 3; 0 0 4", 2)], (r"0x + 0y = 4", DO), (r"0 = 4:\; \text{impossible, no solution}", DO), nghi=0.9)

        # Vô số nghiệm: đường đỏ trượt đến trùng đường xanh
        self.canh("^Now change ten to six. The red line slides, until it lies exactly on the blue one. ^Two x plus two y equals six is just x plus y equals three, written twice. The second equation tells us nothing new.",
                  lambda: [*self.xoa(), FadeOut(diem), FadeOut(nhan3), xanh.animate.set_stroke(width=16), keo((1, 1, 5), (1, 1, 3))], [HE % ("x + y &= 3", "2x + 2y &= 6")], td="Infinitely many: the same line", lau=2.2, nghi=0.6)
        self.canh("^In the matrix, the whole row becomes zero. ^Zero equals zero. That is always true, so it removes nothing. ^Only one equation is left, for two unknowns. Every point on the line is a solution.",
                  mt("1 1 3; 2 2 6", 2) + r"\to" + mt("1 1 3; 0 0 0", 2), (r"0 = 0:\; \text{always true, no information}", LUC), (r"x + y = 3 \text{ is all we know}", XANH), nghi=0.8)

        # ----- Biến tự do trên đường thẳng -----
        s = ValueTracker(0)
        chay = always_redraw(lambda: Dot(mp.p(3 - s.get_value(), s.get_value()), radius=0.15, color=LUC).set_z_index(6))
        toa = always_redraw(lambda: MathTex(r"t = %.1f:\; (%.1f,\, %.1f)" % (s.get_value(), 3 - s.get_value(), s.get_value()), font_size=36, color=LUC).set_background_stroke(color=GIAY, width=8).move_to([5.0, 2.35, 0]))
        self.canh("How do we write infinitely many solutions? ^y has no pivot. No equation decides it, so we are free to choose it. y is a free variable. ^Call it t. ^Then x is forced: three minus t.",
                  [(r"~\text{Pivot: } x \qquad \text{no pivot: } y", MUC)], (r"y = t \quad \text{(free)}", CAM), (r"x = 3 - t", XANH), td="The free variable", nghi=0.5)
        self.canh("^When t is zero, we get the point three, zero. ^When t is one, two, one. ^Let t run through all numbers, and the point runs through the whole line. ^So this one formula contains every solution. It is called the general solution.",
                  [FadeIn(chay), FadeIn(toa)], s.animate.set_value(1), s.animate.set_value(3.4), (r"(x,\, y) = (3 - t,\; t)", LUC), lau=3, nghi=0.9)

        # ----- Quy trình chọn biến tự do -----
        self.het_hinh()
        M = MaTran([r.split() for r in "1 2 0 3 4;0 0 1 -1 2".split(";")], [-3.6, 0.9, 0], cot=1.1, hang=1.1, co=56)
        ten = [MathTex(f"x_{j + 1}", font_size=40, color=NHAT).move_to([M.cho(0, j)[0], 2.2, 0]) for j in range(4)]
        cotxanh = [RoundedRectangle(corner_radius=0.15, width=0.92, height=2.15, stroke_width=0, fill_color="#F6DDB8", fill_opacity=1).move_to([M.cho(0, j)[0], 0.9, 0]).set_z_index(-2) for j in (1, 3)]
        duoi = lambda j, ch, m: chu(ch, 26, m, dam=True).move_to([M.cho(0, j)[0], -0.55, 0])
        self.canh("Now the general method, on a bigger system. ^Four unknowns, and the matrix is already in reduced form. ^First, mark the pivots. They are in columns one and three. ^So {x₁|x one} and {x₃|x three} are pivot variables. Each one has its own row, and that row will give its value.",
                  [M, *ten], [FadeIn(M.tru(0, 0)), FadeIn(M.tru(1, 2))], [duoi(0, "pivot", MUC), duoi(2, "pivot", MUC)], td="Step 1: find the free variables")
        self.canh("^Columns two and four have no pivot. No row is left to decide {x₂|x two} or {x₄|x four}. ^So they are free. You may give them any value you like.",
                  [FadeIn(c) for c in cotxanh], [duoi(1, "free", CAM), duoi(3, "free", CAM)], nghi=0.7)
        self.bang(-6.3, 12.4, -1.25, 46, 0.26)
        self.canh("Count them: four unknowns, minus two pivots, gives two free variables. ^This count is always the same.",
                  (r"\text{free variables} = \text{unknowns} - \text{pivots} = 4 - 2 = 2", LUC), nghi=0.8)
        self.bang(0.35, 6.4, 2.2, 48, 0.36)
        self.canh("Step two. ^Give each free variable its own letter. {x₂|x two} is s, and {x₄|x four} is t. ^Now read the rows from the bottom. Row two says: {x₃|x three} minus t equals two. ^So {x₃|x three} is two plus t. ^Row one says: {x₁|x one}, plus two s, plus three t, equals four. ^So {x₁|x one} is four, minus two s, minus three t.",
                  lambda: [*self.xoa(), (r"x_2 = s,\qquad x_4 = t", CAM)], r"x_3 - t = 2", (r"x_3 = 2 + t", DO), r"x_1 + 2s + 3t = 4", (r"x_1 = 4 - 2s - 3t", XANH), td="Step 2: solve for the pivot variables", nghi=0.9)
        self.het_hinh()
        self.bang(-6.3, 12.4, 2.3, 54, 0.4)
        self.canh("Step three. ^Write all the unknowns together, in order. This is the general solution. ^You can also split it: the plain numbers, then everything with s, then everything with t. ^With s and t equal to zero, you get one solution: four, zero, two, zero. Every other choice gives another one.",
                  (r"\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix} = \begin{bmatrix}4 - 2s - 3t\\s\\2 + t\\t\end{bmatrix} = \begin{bmatrix}4\\0\\2\\0\end{bmatrix} + s\begin{bmatrix}-2\\1\\0\\0\end{bmatrix} + t\begin{bmatrix}-3\\0\\1\\1\end{bmatrix}", LUC), None, r"s = t = 0:\;\; (4,\,0,\,2,\,0)", td="Step 3: write the general solution", nghi=0.7)
        self.canh("Always check. ^Put the solution back into row one. ^The s and the t must cancel, and only four is left. If a letter stays, there is a mistake.",
                  r"x_1 + 2x_2 + 3x_4 = (4 - 2s - 3t) + 2s + 3t", (r"= 4\ \checkmark", LUC), nghi=0.8)
        self.het_hinh()
        self.canh("Why not choose any two variables as free? ^Suppose you take {x₃|x three} and {x₄|x four}. ^Row two ties them together. Once {x₄|x four} is chosen, {x₃|x three} is already decided. They cannot both be free. ^Variables without a pivot are never tied like this. So choosing them always works.",
                  r"x_3 = s,\;\; x_4 = t \;?", [r"~\text{Row 2: } x_3 - x_4 = 2 \;\Rightarrow\; x_3 = 2 + x_4", sai(r"x_3 = s,\;\; x_4 = t", "NOT BOTH FREE")], (r"\text{Free variables} = \text{columns without a pivot}", LUC), td="Which variables can be free?", nghi=0.9)

        # ----- Tham số -----
        self.canh("So after elimination, ask two questions. ^Does some row say zero equals a nonzero number? Then there is no solution. ^If not, does every unknown have a pivot? Then there is exactly one. ^If some unknown has no pivot, it is free, and there are infinitely many.",
                  (r"~0 = \text{nonzero}:\; \text{no solution}", DO), (r"\text{Every unknown has a pivot: one solution}", XANH), (r"\text{Some unknown is free: infinitely many}", LUC), td="Two questions", nghi=0.8)
        self.het_hinh()
        M = MaTran([r.split() for r in "1 1 1 2;1 2 3 5;2 3 m^2 m+5".split(";")], [-3.3, 0.6, 0], cot=1.6, hang=1.05, co=54)
        self.canh("^Now use them on a system with a parameter m. ^Row two minus row one, ^and row three minus twice row one.",
                  M, self.khu(M, 1, "R_2-R_1", "0 1 2 3"), self.khu(M, 2, "R_3-2R_1", "0 1 m^2-2 m+1"), td="A system with a parameter")
        self.canh("^Then row three minus row two. Everything depends on the last row.", self.khu(M, 2, "R_3-R_2", "0 0 m^2-4 m-2"))
        self.bang(x=1.7, rong=4.9, y=1.75, co=46)
        self.canh("^If {m²|m squared} is not four, every unknown has a pivot: one solution. ^If m is negative two, the last row says zero equals negative four. No solution. ^If m is two, it says zero equals zero, and z has no pivot. Infinitely many.",
                  lambda: [FadeOut(M.nhan), r"m \neq \pm2:\;\text{ one solution}"], (r"m = -2:\; 0 = -4,\text{ none}", DO), (r"m = 2:\; 0 = 0,\text{ infinitely many}", LUC), nghi=0.6)

        # m = 2: nghiệm tổng quát là một đường thẳng trong không gian
        self.het_hinh()
        kg = KhongGian(goc=(3.0, -0.9), u=0.8, truc=2.6)
        for k, c in ((1, "x"), (3, "y"), (5, "z")):
            kg.hinh[k].become(MathTex(c, font_size=32, color=NHAT).move_to(kg.hinh[k]))
        diem3 = lambda v: kg.p(v - 1, 3 - 2 * v, v)
        duong3 = Line(diem3(-0.2), diem3(2.6), color=XANH, stroke_width=7)
        self.bang(-6.3, 7.0, 2.3, 50, 0.38)
        self.canh("^For m equal to two, write the general solution. Two rows are left. ^Step one: z has no pivot, so z is free. Step two: call it t. ^Row two gives y: three minus {2t|two t}. ^Row one gives x: two minus y minus z, which is t minus one. ^Step three: write them together.",
                  mt("1 1 1 2; 0 1 2 3", 3), (r"z = t \quad \text{(free)}", CAM), (r"y = 3 - 2t", DO), (r"x = 2 - (3 - 2t) - t = t - 1", XANH), (r"(x,\,y,\,z) = (t - 1,\; 3 - 2t,\; t)", LUC), td="General solution for m = 2", nghi=0.6)
        u = ValueTracker(0)
        d3 = always_redraw(lambda: Dot(diem3(u.get_value()), radius=0.15, color=LUC).set_z_index(6))
        n3 = always_redraw(lambda: MathTex(r"t = %.1f" % u.get_value(), font_size=36, color=LUC).set_background_stroke(color=GIAY, width=8).next_to(diem3(u.get_value()), UP, 0.25))
        self.canh("^One free variable, so again the solutions form a line, this time in space. ^t equal to zero gives one point, ^and as t changes, the point moves along the line.",
                  [FadeIn(kg.hinh), Create(duong3)], [FadeIn(d3), FadeIn(n3)], u.animate.set_value(2.3), lau=2.6, nghi=0.8)
        self.het_hinh()
        self.bang_rong()
        self.canh("One special case: every right side is zero. ^Then all zeros is always a solution, so none is impossible. ^There are other solutions exactly when some variable is free. ^Here, that happens when m is two or negative two.",
                  r"\text{Right side } 0:\;\; x = y = z = 0 \text{ always works}", (r"\text{Other solutions} \iff \text{a free variable}", CAM), (r"m = \pm2", LUC), td="Homogeneous systems", nghi=0.8)
        self.nho([r"0 = \text{nonzero}:\; \text{no solution}", r"\text{No pivot in the column: free variable}", r"\text{Name the free variables } s, t \text{, solve for the others}", r"\text{free variables} = \text{unknowns} - \text{pivots}"],
                 "To recap. ^A row that says zero equals something else means no solution. ^A column without a pivot means a free variable. ^Name the free variables, solve for the pivot variables, and write everything together. ^And count: unknowns minus pivots. Later, with inverses and determinants, we will come back to linear systems.")
        self.luyen([r"\left\{\begin{aligned} x + y - z &= 1 \\ 2x + 3y + mz &= 3 \\ x + my + 3z &= 2\end{aligned}\right."], "How many solutions? Write the general solution.", "Your turn. Now m appears twice. How many solutions are there, depending on m? And when there are infinitely many, write the general solution.", 90)
