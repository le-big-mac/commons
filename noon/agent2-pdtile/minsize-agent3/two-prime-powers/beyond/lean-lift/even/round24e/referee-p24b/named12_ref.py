# Referee: named and built classes of twelve (and of ten): |Z_>=| and the other numbers from the definition.
from reflib import Cls, O12, O10, M10, M12

def line(name, A, n):
    c = Cls(A, n)
    tab = M12 if c.r == 12 else M10
    otab = O12 if c.r == 12 else O10
    z = c.n_(c.Zge)
    assert z <= tab[c.split] and c.n_(c.O) <= otab[c.split]
    print(f"{name}: Z_{n}, level {c.j}, 3-split {c.split}: |Z_>=| = {z} (the lemma's number {tab[c.split]}); |O| = {c.n_(c.O)} "
          f"(the table's {otab[c.split]}); |N'| = {c.n_(c.Np)}; |II minus F_0| = {c.n_(c.II & ~c.F0)}; |III minus F_0| = {c.n_(c.III & ~c.F0)}; "
          f"|III| = {c.n_(c.III)} (m = {c.m}); bad signings {c.n_(c.bad)}")

line("T12's twelve", [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38], 45)
line("N1's ten", [2, 9, 15, 18, 20, 21, 22, 31, 33, 39], 45)
line("the author's class for (6,6)", [0, 0, 1, 1, 3, 3, 4, 4, 6, 6, 7, 7], 9)
line("the author's class for (9,3)", [3, 7, 10, 24, 31, 45, 52, 52, 52, 61, 61, 61], 63)
line("the author's class for (7,5)", [35, 35, 35, 42, 74, 99, 113, 138, 147, 192, 192, 219], 225)
line("the author's class for (7,3,2)", [9, 44, 114, 149, 184, 184, 219, 219, 219, 219, 219, 254], 315)
line("the author's class for (6,3,3)", [12, 28, 28, 28, 28, 32, 44, 51, 65, 72, 73, 73], 81)
line("the author's class for (5,5,2)", [2, 2, 2, 5, 10, 45, 80, 102, 102, 120, 123, 127], 135)
line("the author's class for (5,4,3)", [5, 15, 130, 130, 130, 130, 170, 245, 275, 275, 315, 390], 405)
# built by the referee: (6,3,3) with the class of six = three pairs at level 3 and the two threes = 3-cycles at level 3
line("referee: (6,3,3), six = pairs (2,2,2) at level 3, threes = cycles at level 3", [0, 0, 9, 9, 18, 18, 1, 10, 19, 2, 11, 20], 27)
line("referee: (6,3,3), six equal, threes = cycles at level 3", [0, 0, 0, 0, 0, 0, 1, 10, 19, 2, 11, 20], 27)
# (9,3): nine = (3,3,3) at level 2 with cycles at level 3; three = cycle at level 2 / 3
line("referee: (9,3), nine = (3,3,3) at level 2, three = a cycle at level 2", [0, 0, 0, 3, 3, 3, 6, 6, 6, 1, 4, 7], 27)
line("referee: (9,3), nine = (3,3,3) at level 2 of cycles at level 3, three = a cycle at level 3", [0, 9, 18, 3, 12, 21, 6, 15, 24, 1, 10, 19], 27)
line("referee: (9,3), nine = six equal and a cycle at level 3, three = a cycle at level 3", [0, 0, 0, 0, 0, 0, 3, 12, 21, 1, 10, 19], 27)
# single-element splits with II outside F_0 not empty
line("referee: (10,1,1), structure (7,1,1,1,1) at 5 in the eleven", [0, 0, 0, 0, 0, 0, 9, 18, 27, 36, 15 + 1, 30 + 2], 45)
line("referee: (10,1,1), ten in one class mod 3, five-structure", [0, 0, 0, 0, 0, 0, 0, 9, 18, 27, 36 + 1, 36 + 2], 45)
line("referee: (8,3,1)", [0, 0, 0, 0, 0, 9, 18, 27, 1, 1, 1, 36 + 2], 45)
line("referee: (6,5,1)", [0, 0, 0, 9, 18, 27, 1, 1, 1, 1, 1, 36 + 2], 45)
line("T12's Remark A' (its second referee's multiset for the row (10,1,1))", [165, 195, 255, 345, 483, 490, 672, 810, 819, 875, 960, 966], 1155)
print("no assertion failed")
