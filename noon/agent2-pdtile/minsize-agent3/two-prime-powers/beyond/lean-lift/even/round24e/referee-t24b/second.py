# Referee, second look: the arithmetic of the clauses added after the reports (Remark B, Statement 13, the end of Theorem A24,
# Statement 10), from the text's definitions; and three counts (the column III of (22,2); two multisets with 2050 for L213 (i)).
import sys, time
from math import comb
b = [None, 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100]
Zr = lambda r: comb(r, r // 2) if r % 2 == 0 else 0
M = lambda r: comb(r, r // 2)
O = lambda r: b[r] - Zr(r)
NP = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
GOAL, NP24 = 501954, 30928
f = lambda T, o, T2, o2: T * T2 - (T - o) * (T2 - o2) // 2
if sys.argv[1] == 'arith':
    lim = (GOAL - NP24) // 2
    print('Remark B: (21,3) closed while the number for the other 3-splits is at most', lim, '; rows of O21: (19,2) =', 62838 + 2 * b[19], '(18,3) =', 62838 + b[18] * b[3],
          '; so b(19) at most', (lim - 62838) // 2, 'and b(18) at most', (lim - 62838) // b[3])
    for o18 in (8984, 9278):
        r186 = (Zr(18) + o18) * (Zr(6) + O(6)) - Zr(18) * Zr(6) + NP24
        r1833 = 188514 + Zr(18) * (2 * 2 - (2 - 0) * (2 - 0) // 2) + o18 * 2 * 2 + NP24
        r1842 = 350064 + 13068 + 12 * o18 + NP24
        print('  O(18) =', o18, ': (18,6)', r186, '(18,3,3)', r1833, '(18,4,2)', r1842, 'closed' if r1842 <= GOAL else 'open')
    print('  O(20) = 35538: (20,4)', 6 * 35538 + NP24, '; b(22) = 851172: (22,2)', 2 * (851172 - Zr(22)) + NP24, '; the table: (20,4)', 6 * O(20) + NP24, '(22,2)', 2 * O(22) + NP24)
    print('Statement 13: (17,7) with 15280:', f(17394, 15280, 28, 8) + NP24, 'and', max(f(17394, 4584, 28, 8), f(15280, 15280, 28, 8)) + NP24,
          '; (15,9) with 4158:', f(4654, 4158, 96, 30) + NP24, 'and', max(f(4654, 1236, 96, 30), f(4158, 4158, 96, 30)) + NP24)
    a, c = f(65526, 17212, 8, 2), f(57346, 57346, 8, 2)
    print('  (19,5):', a, c, 'row', max(a, c) + NP24, 'to spare', GOAL - max(a, c) - NP24, '; (21,3):', f(248462, 65016, 2, 0), f(215998, 215998, 2, 0))
    print('  the table: (17,7)', f(17394, 15344, 28, 8) + NP24, '(15,9)', f(4654, 4384, 96, 30) + NP24, '; OS\':', max(f(17394, 4584, 28, 8), f(15344, 15344, 28, 8)) + NP24,
          max(f(4654, 1236, 96, 30), f(4384, 4384, 96, 30)) + NP24)
    print('end of Theorem A24: (17,7) with b(7) = 29:', f(17394, 15344, 29, 8) + NP24, '; largest os(17) closed:',
          max(o for o in range(15344, 17395) if f(17394, o, 28, 8) + NP24 <= GOAL), '; largest os(7):', max(o for o in range(8, 29) if f(17394, 15344, 28, o) + NP24 <= GOAL),
          '; largest b(17):', max(t for t in range(17394, 19000) if f(t, 15344, 28, 8) + NP24 <= GOAL), '; trivial os(17):', f(17394, 17394, 28, 8) + NP24)
    x, y, z = 10, 8, 6
    t = {'X': NP[x + y] * NP[x + z] // 2, 'Y': NP[x + y] * NP[y + z] // 2, 'Z': NP[x + z] * NP[y + z] // 2}
    u = {'X': min(t['X'], NP[x + y] * M(z), NP[x + z] * M(y)), 'Y': min(t['Y'], NP[x + y] * M(z), NP[y + z] * M(x)), 'Z': min(t['Z'], NP[x + z] * M(y), NP[y + z] * M(x))}
    r4 = min(sum(t.values()), sum(u.values()) + min(t.values()))
    r4p = min(t[c] + sum(u[d] for d in 'XYZ' if d != c) for c in 'XYZ')
    print('Statement 10: (10,8,6): (R4)', r4, "(R4')", r4p, '; 2 O(22) =', 2 * O(22))
elif sys.argv[1] == 'count22':
    from rcount import Full
    REC22 = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
    B = sorted(9 * x for x in REC22 for _ in (0, 1)) + [1, 1]
    t0 = time.time()
    F = Full(B, 841995)
    print('nine times the record of twenty-two with 1, 1 on Z_841995: classes', [len(c) for c in F.classes], 'split level', F.j0, '; all bad', 2 * int(F.BAD.sum()),
          '; F0', 2 * int(F.F0.sum()), '; III outside F_0', 2 * int((F.III & ~F.F0).sum()), '; II outside N', 2 * int((F.II & ~F.N).sum()), "; N'", 2 * int(F.Np.sum()),
          '; LOW outside N', 2 * int((F.LOW & ~F.N).sum()), '; %.0f s' % (time.time() - t0))
else:
    import t21
    r = t21.check213i([0] * 4 + [6] * 4 + [12] * 4 + [3] * 4 + [9] * 3 + [4, 14], 15)
    print("the author's multiset of a-after.out (6) on Z_15:", r, '; failures', len(t21.fails))
    orig = t21.check213i
    def wrapped(B, n):
        r = orig(B, n)
        if r is not None:
            r['B'] = sorted(B)
        return r
    t21.check213i = wrapped
    res = t21.run('213i', 1, float(sys.argv[2]))
    best = max(res, key=lambda r: r['outN'])
    print('my run 213i with seed 1 again:', len(res), 'multisets; the first with the largest number outside N:', best, '; failures', len(t21.fails))
