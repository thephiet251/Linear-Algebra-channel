import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.4", ten="Rotation and reflection matrices in the plane",
    bia=("Rotate, then", "reflect", "one matrix for both", r"SR = \frac15\begin{bmatrix}4&-3\\-3&-4\end{bmatrix}"),
    mo_ta="Build the matrix of a rotation and of a reflection by asking where e₁ and e₂ go, then combine them into one matrix. Plus a one-line formula for any reflection, and rotations with complex numbers.",
    luyen="Reflect across y = x, then across y = 2x. Find the matrix. What single move is it?", dap_an="S₁ = [0 1; 1 0] and S₂ = ⅕[−3 4; 4 3]. S₂S₁ = ⅕[4 −3; 3 4]. That is a rotation, by the angle θ with cos θ = 4/5 and sin θ = 3/5.",
    the="rotation matrix, reflection matrix, linear transformation, composition")


class Bai5_4(Bai):
    def construct(self):
        self.mo("Rotate, then reflect", [r"\text{Rotate by } \tfrac\pi2 \text{, then reflect across } x_1 - 2x_2 = 0", r"\text{Where does } (5,0) \text{ go?}"], "Rotate the plane by pi over two, then reflect it across a line. Can one matrix do both?", 60)
        P = Phang(goc=(2.7, -0.9), u=0.52, x=(-3.2, 6.6), y=(-4.6, 6.2), ten=("x_1", "x_2"))
        e1, e2 = P.vec(2, 0, XANH, "e_1", (0, -1, 0)), P.vec(0, 2, DO, "e_2", (1, 0, 0))
        self.canh("One idea builds every matrix: ^ask where {e₁|e one} and {e₂|e two} go. Those are the columns. ^For a rotation by pi over two, {e₁|e one} goes to {e₂|e two}, ^and {e₂|e two} goes to minus {e₁|e one}.",
                  [P.hinh, e1, e2], lambda: [Transform(e1, P.vec(0, 2, XANH, "f(e_1)", (1.5, 0, 0)))], lambda: [Transform(e2, P.vec(-2, 0, DO, "f(e_2)", (0, -1, 0)))], td="Rotation")
        self.canh("^So here is R. ^For any angle, the columns are cosine, sine, and minus sine, cosine.",
                  (r"R = " + mt("0 -1; 1 0"), LUC), r"R_\theta = " + mt(r"\cos\theta -\sin\theta; \sin\theta \cos\theta"), nghi=0.8)
        tr = P.thang(2, 1, TIM, 5)
        self.canh("Now the reflection. ^The line x one equals two x two has the direction u: two, one. ^You could reflect {e₁|e one} and {e₂|e two} by geometry, but this formula is faster. ^Project onto the line, double it, and subtract the identity.",
                  [FadeOut(e1), FadeOut(e2), *self.xoa(), tr, (r"u = (2,1)", TIM)], None, r"S = 2\,\frac{uu^T}{u\cdot u} - I", td="Reflection")
        self.canh("^Here, u u transpose is four, two, two, one, and u dot u is five. ^And this is S.", r"= \frac25" + mt("4 2; 2 1") + r" - I", (r"S = \frac15" + mt("3 4; 4 -3"), LUC), nghi=0.8)
        v = P.vec(5, 0, CAM, "(5,0)", (0, -1, 0))
        self.canh("Now follow the vector five, zero. ^Here it is. ^Rotate. ^Then reflect. ^It lands on four, negative three.",
                  [*self.xoa(), v], lambda: [Rotate(v[0], PI / 2, about_point=P.p(0, 0)), Transform(v[1], MathTex("(0,5)", font_size=36, color=CAM).move_to(P.p(1.1, 5.2))), r"(5,0) \to (0,5)"],
                  lambda: [DashedLine(P.p(0, 5), P.p(4, -3), color=NHAT, stroke_width=3), P.vec(4, -3, LUC, "(4,-3)", (0.8, -0.9, 0)), r"(0,5) \to (4,-3)"], None, td="Follow one vector", nghi=0.7, lau=1.2)
        self.canh("^For both moves in one matrix, multiply. The first move goes on the right: S times R. ^Its first column times five gives four, negative three again.",
                  r"SR = \frac15" + mt("4 -3; -3 -4"), (r"SR\," + cot(5, 0) + r" = " + cot(4, -3) + r"\ \checkmark", LUC), nghi=0.9)
        self.het_hinh()
        self.bang()
        Q = Phang(goc=(3.3, -1.7), u=1.5, x=(-1.0, 2.1), y=(-0.5, 2.5), ten=("x_1", "x_2"))
        c3 = np.sqrt(3)
        self.canh("Rotations have a shortcut you already know: complex numbers. ^Take this vector, and rotate it by pi over three. ^As a complex number, it has modulus two, and argument pi over six. ^A rotation just adds to the argument. Pi over six plus pi over three is pi over two. ^So it lands on zero, two. No matrix needed.",
                  [r"v = (\sqrt3,\,1),\quad \text{rotate by } \tfrac\pi3", Q.hinh, Q.vec(c3, 1, CAM, "v", (0.6, 0.9, 0))], [(r"\sqrt3 + i = 2e^{i\pi/6}", XANH), Q.cung(0, PI / 6, 0.9, XANH, r"\tfrac\pi6")],
                  [(r"2e^{i\pi/6}\cdot e^{i\pi/3} = 2e^{i\pi/2} = 2i", XANH), Q.cung(PI / 6, PI / 2, 1.1, LUC, r"\tfrac\pi3")], [(r"(\sqrt3,1) \to (0,2)", LUC), Q.vec(0, 2, LUC)], td="Rotate with complex numbers", nghi=0.9)
        self.canh("^The matrix agrees. The first entry is root three minus root three, and the second is three plus one, both over two.",
                  r"\tfrac12" + mt(r"1 -\sqrt3; \sqrt3 1") + r"\begin{bmatrix}\sqrt3\\1\end{bmatrix} = \begin{bmatrix}0\\2\end{bmatrix}\ \checkmark", nghi=0.9)
        self.nho([r"\text{Columns} = \text{images of } e_1, e_2", r"\text{Projection onto } u:\; \frac{uu^T}{u\cdot u},\qquad \text{reflection}:\; 2\,\frac{uu^T}{u\cdot u} - I", r"\text{First move on the right:}\;\; SR", r"\text{Rotation by } \theta:\; \text{multiply by } e^{i\theta}"],
                 "To recap. ^The columns are the images of {e₁|e one} and {e₂|e two}. ^Projection and reflection each have a one line formula. ^The first move goes on the right. ^And a rotation is multiplication by a complex number.")
        self.luyen([r"\text{Reflect across } y = x \text{, then across } y = 2x"], "Find one matrix. What single move is it?", "Your turn, with two reflections in a row. Find one matrix for both. And what single move is it?", 72)
