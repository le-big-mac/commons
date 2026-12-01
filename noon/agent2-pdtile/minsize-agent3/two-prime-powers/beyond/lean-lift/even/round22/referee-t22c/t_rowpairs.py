# For multisets of twenty-two elements with first split (a, c, 2): the pairs of the two large classes by the lemma's
# definition (any common divisor) and with a common divisor d, v_3(d) > j_0, and III \ F_0 by classes (statement (Q)).
# usage: t_rowpairs.py FILE
import sys, refcnt as R, refgen as G
for line in open(sys.argv[1]):
    if ':' not in line or line.startswith('#'): continue
    a, c = line.split(':'); n = int(a); B = sorted(int(x) for x in c.split(','))
    M = G.getmod(n); j, sp = R.split3(B, M.k3); cl = R.classes3(B, j)
    if len(cl) != 3 or len(cl[2]) != 2: continue
    S = [G.stat(n, x) for x in cl]; bgt = M.bits(lambda v: v > j)
    allp = R.pair_count(S[0], S[1])
    deep = sum(x * y for (m1, z1), x in S[0].grp.items() for (m2, z2), y in S[1].grp.items() if (m1 & m2 & bgt) and not (z1 and z2))
    iii = sum(x * y * w for (m1, z1), x in S[0].grp.items() for (m2, z2), y in S[1].grp.items() for (m3, z3), w in S[2].grp.items() if (m1 & m2 & m3 & bgt) and not (z1 and z2 and z3))
    cap, name = G.CASE[(len(cl[0]), len(cl[1]))][0](S[0], S[1])
    print("Z_%d first split %s: classes %s (level %s, %s, |O| %d) and %s (level %s, %s, |O| %d): pairs by the lemma's definition %d (its case '%s': %d); pairs with a common d, v_3(d) > j_0: %d; III \\ F_0 by classes: %d" % (n, sp, cl[0], S[0].j, S[0].sp, S[0].nO, cl[1], S[1].j, S[1].sp, S[1].nO, allp, name, cap, deep, iii))
