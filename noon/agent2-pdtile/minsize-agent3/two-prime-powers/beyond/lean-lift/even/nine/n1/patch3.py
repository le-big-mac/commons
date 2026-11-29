s = open('mkpart3.py').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, old[:50]; s = s.replace(old, new)
rep("('tenb-cls-64.out', 'the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 15 to 1575')):",
    "('tenb-cls-64.out', 'the 3-split chosen first, then each class a tree of its own for 3, 5, 7; moduli 15 to 1575'),\n                 ('tenb-cls-65.out', 'the same, another seed (with 15 asserted for (5,3,2))'), ('tenb-unif-66.out', 'uniformly random, moduli 9 to 105 (15 asserted)'),\n                 ('tenb-rand-67.out', 'tree-shaped random, moduli 9 to 1575 (15 asserted)')):")
rep("the numbers of Theorem 9 for the 3-split (for (5,3,2) the program asserted the weaker 19, not 15); at most 146/512).",
    "the numbers of Theorem 9 for the 3-split (for (5,3,2) the first six runs asserted the weaker 19, the last three the 15 of\\nthe text); at most 146/512).")
rep("By 3-split, over the six runs", "By 3-split, over the nine runs")
rep("for the others it is not shown to be sharp.\\n' % ', '.join(sharp))",
    "for (6,2,2) it is\\nattained by the example of the brief on Z_45 (40 signings beyond the 252 with sum 0) and in `ten-unif-32.out`, not in\\nthese nine runs; for the others it is not shown to be sharp.\\n' % ', '.join(sharp))")
rep("W('Not tested by a program: the proofs themselves; (S7) to (S9) only as stated; Theorem 9 for the split (5,3,2) only')\nW('against 19/512 as an assertion (the table shows what was met).\\n')",
    "W('Not tested by a program: the proofs themselves; of Lemma S, (S2) and (S4), which are sentences of the\\nthird text (its `test_small.py` tested the second, by its account).\\n')")
open('mkpart3.py', 'w').write(s); print('ok')
a = open('assemble.py').read()
old = "p4 = rep(p4, \"and β(9) ≤ 13/256"
assert a.count(old) == 1
a = a.replace(old, "p1 = rep(p1, \"has signs adding up to ±3; for ten elements on powers of\\n3, P(X) ≤ 19/512); Lemma P;\", \"has signs adding up to ±3); Lemma P;\")\n" + old)
open('assemble.py', 'w').write(a); print('ok2')
