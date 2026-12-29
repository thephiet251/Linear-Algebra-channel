import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from chung.bai import *

THONG_TIN = dict(
    ma="2.6", ten="Linear systems 4: two receipts, three unknown prices",
    bia=("Two receipts,", "one bill", "no prices needed", r"(12,7,11) = 3u + 2v"),
    mo_ta="Two receipts and three unknown prices. The prices cannot be found, but the total of a third order can. Here is why, and how to test it.",
    luyen="With the same receipts, how much are 4 coffees, 1 tea and 13 cakes?", dap_an="a(2, 1, 3) + b(3, 2, 1) = (4, 1, 13) gives a = 5 and b = −2, and the cakes match: 15 − 2 = 13. The total is 5 · 19 − 2 · 17 = 61 dollars.",
    the="system of linear equations, linear combination, word problem, application")


class Bai2_6(Bai):
    def construct(self):
        self.mo("How much is the third order?", [r"2 \text{ coffees} + 1 \text{ tea} + 3 \text{ cakes} = \$19", r"3 \text{ coffees} + 2 \text{ teas} + 1 \text{ cake} = \$17", r"12 \text{ coffees} + 7 \text{ teas} + 11 \text{ cakes} = \;?"],
                "Two receipts from a cafe. Can you tell the price of the third order? There are three unknown prices, but only two equations.", 60)
        M = MaTran([r.split() for r in "2 1 3 19;3 2 1 17".split(";")], [-3.2, 1.0, 0], cot=1.2, hang=1.1)
        self.bang(x=-5.6, rong=11.5, y=-0.9)
        self.canh("^Let's try to find the prices. ^Use the one under tea as the pivot: row two minus twice row one.", M, [M.tru(0, 1), *self.khu(M, 1, "R_2-2R_1", "-1 0 -5 -21")()], td="Can we find the prices?")
        self.canh("^Two pivots, three unknowns. One price stays free, ^so there are infinitely many possible price lists. We will never know the price of a coffee.",
                  r"\text{coffee} = 21 - 5\,\text{cake},\quad \text{tea} = 7\,\text{cake} - 23", "#The cake price can be anything reasonable.")
        self.het_hinh()
        self.bang(x=-6.3, rong=12, y=2.2)
        self.canh("But the question only asks for one total. ^Maybe the third order is a combination of the first two: ^a times the first receipt, plus b times the second.",
                  None, r"a\,(2,1,3) + b\,(3,2,1) = (12,7,11)", td="Combine the receipts")
        self.canh("^Coffee: {2a|two a} plus {3b|three b} is twelve. ^Tea: a plus {2b|two b} is seven. ^So a is three, and b is two.",
                  r"2a + 3b = 12", r"a + 2b = 7", (r"a = 3,\quad b = 2", XANH))
        self.canh("Don't forget the third product. ^Cakes: three times three, plus two, is eleven. It matches. ^So the total is three times nineteen, plus two times seventeen: ^ninety one dollars.",
                  r"3a + b = 9 + 2 = 11\ \checkmark", r"3\cdot19 + 2\cdot17 = 57 + 34", (r"\text{Total} = \$91", LUC), nghi=0.9)
        self.canh("What if cakes had not matched? ^Then the total would depend on the unknown prices, and there would be no answer. ^Here is the test. Put the new row under the old ones, and reduce. ^It must become a row of zeros.",
                  "~#If cakes do not match, the total cannot be found.", r"\text{Answerable} \iff \text{the new row is a combination of the old ones}", (mt("2 1 3; 3 2 1; 12 7 11") + r"\;\longrightarrow\;" + mt("2 1 3; -1 0 -5; 0 0 0"), LUC), td="When does it work?", nghi=0.8)
        self.nho([r"\text{Fewer equations than unknowns: do not give up}", r"\text{Try new order} = a\cdot\text{first} + b\cdot\text{second}", r"\text{Check every product, not just two}"],
                 "To recap. ^Too few equations? Don't give up yet. ^Try to combine the receipts. ^And check every product, not just two of them.")
        self.luyen([r"4 \text{ coffees} + 1 \text{ tea} + 13 \text{ cakes} = \;?"], "Use the same two receipts. One number may be negative.", "Your turn. Same receipts: how much is this order? One hint: a number in your combination may be negative.", 72)
