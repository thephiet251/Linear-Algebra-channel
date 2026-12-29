import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="5.5", ten="Projection and reflection across a plane in 3D",
    bia=("Reflect across", "a plane", "using only its normal", r"P = I - \frac{nn^T}{n\cdot n}"),
    mo_ta="Project onto a plane and reflect across it, using nothing but the normal vector. Then turn both into matrices, with quick checks that catch mistakes, and high powers for free.",
    luyen="Plane x₁ − 2x₂ + 2x₃ = 0, v = (5, 1, 3). Find Pv, Sv, and P²⁰²⁶v + S²⁰²⁷v.", dap_an="v · n = 9 and n · n = 9, so Pv = v − n = (4, 3, 1) and Sv = v − 2n = (3, 5, −1). P²⁰²⁶ = P and S²⁰²⁷ = S, so the sum is (7, 8, 0).",
    the="orthogonal projection matrix, reflection matrix, plane, linear transformation")


class Bai5_5(Bai):
    def construct(self):
        self.mo("Project onto a plane, and reflect across it", [r"(\alpha):\; 2x_1 + x_2 + 2x_3 = 0,\qquad v = (3,1,1)", "#Find the images of v, and both matrices."],
                "A plane in space, and a vector v. Find its projection, its mirror image, and the matrices that do this for every vector.", 72)
        K = KhongGian(goc=(4.0, 0.7), u=1.15, truc=2.0)
        mat = K.mat((1, 0, -1), (1, -4, 1), 0.95)
        v, p, s = K.vec((3, 1, 1), CAM, "v", huong=(-1, 0.3, 0)), K.vec((1, 0, -1), LUC, "p", huong=(-1, -0.2, 0)), K.vec((-1, -1, -3), DO, "s", huong=(0, -1, 0))
        self.canh("Everything comes from the normal vector. ^Just read it from the coefficients: two, one, two. ^Here is v. ^To project, remove its normal component. ^To reflect, remove it twice.",
                  [K.hinh, mat, (r"n = (2,1,2),\quad n\cdot n = 9", XANH)], v, [K.net((3, 1, 1), (1, 0, -1)), p, (r"p = v - \frac{v\cdot n}{n\cdot n}\,n", LUC)], [K.net((1, 0, -1), (-1, -1, -3)), s, (r"s = v - 2\,\frac{v\cdot n}{n\cdot n}\,n", DO)], td="Use the normal vector")
        self.canh("^v dot n is six plus one plus two, nine. Divided by nine, that is one. ^So p is v minus n: one, zero, negative one. ^And s is v minus {2n|two n}: negative one, negative one, negative three.",
                  r"v\cdot n = 6 + 1 + 2 = 9", (r"p = v - n = (1,0,-1)", LUC), (r"s = v - 2n = (-1,-1,-3)", DO), nghi=0.8)
        self.canh("^Quick checks: p is on the plane, since two minus two is zero. ^And s has the same length as v.",
                  r"~2\cdot1 + 0 + 2\cdot(-1) = 0\ \checkmark", r"|v|^2 = 9 + 1 + 1 = 11 = |s|^2\ \checkmark", td="Check")
        self.het_hinh()
        self.bang_rong()
        self.canh("Now the matrices. You could project {e₁|e one}, {e₂|e two} and {e₃|e three} one by one. ^But the same formula works for all of them at once. ^n n transpose is a multiplication table of n.",
                  r"P = I - \frac{nn^T}{n\cdot n}", r"nn^T = " + mt("4 2 4; 2 1 2; 4 2 4"), td="The matrices")
        self.canh("^Subtract it from nine on the diagonal, and that is the projection. ^The reflection is two P minus the identity.",
                  [*self.xoa(), FadeIn(MathTex(r"P = \frac19" + mt("5 -2 -4; -2 8 -2; -4 -2 5"), font_size=54, color=LUC).move_to([-6.3, 1.4, 0], aligned_edge=LEFT))],
                  FadeIn(MathTex(r"S = 2P - I = \frac19" + mt("1 -4 -8; -4 7 -4; -8 -4 1"), font_size=54, color=DO).move_to([-6.3, -1.5, 0], aligned_edge=LEFT)), nghi=0.8)
        self.canh("^The trace catches mistakes. For the projection it is eighteen ninths, two: the dimension of the plane. ^For the reflection it is one.",
                  FadeIn(MathTex(r"\mathrm{tr}\,P = \tfrac{18}{9} = 2", font_size=54, color=LUC).move_to([4.4, 1.4, 0])), FadeIn(MathTex(r"\mathrm{tr}\,S = \tfrac99 = 1", font_size=54, color=DO).move_to([4.4, -1.5, 0])), nghi=1)
        self.het_hinh()
        self.bang_rong()
        self.canh("These two matrices also have very easy powers. ^Project twice: the second time, nothing moves. So P squared is P. ^Reflect twice, and you are back where you started. S squared is the identity. ^So any high power is immediate. ^An even power of S is the identity, and an odd one is S.",
                  (r"P^2 = P", LUC), (r"S^2 = I", DO), (r"P^{100} = P", LUC), (r"S^{100} = I,\qquad S^{101} = S", DO), td="High powers for free", nghi=0.9)
        self.nho([r"\text{Projection}:\; v - \frac{v\cdot n}{n\cdot n}\,n,\qquad P = I - \frac{nn^T}{n\cdot n}", r"\text{Reflection}:\; v - 2\,\frac{v\cdot n}{n\cdot n}\,n,\qquad S = 2P - I", r"\text{Check}:\; \mathrm{tr}\,P = 2,\;\; \mathrm{tr}\,S = 1"],
                 "To recap. ^Remove the normal component once to project. ^Remove it twice to reflect. ^And check the trace.")
        self.luyen([r"x_1 - 2x_2 + 2x_3 = 0,\qquad v = (5,1,3)", r"Pv,\qquad Sv,\qquad P^{2026}v + S^{2027}v"], "P projects onto the plane, S reflects across it.", "Your turn. Find the projection of v, its reflection, and then this sum with two huge powers.", 80)
