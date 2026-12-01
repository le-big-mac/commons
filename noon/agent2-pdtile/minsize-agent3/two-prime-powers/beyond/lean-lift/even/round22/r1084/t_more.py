"""R1084, after the reports: counts of the second referee's multisets by programs of mine, and the weights of
Lemma S1084+ and of Statement Y from their definitions.  For a multiset B at level 1 (classes X, Y, Z = 0, 1, 2 modulo 3):
Wt(A) = sum over eta' in N'(X u Z) of C(8, (8 + tau)/2) and W_Y = sum over theta in N'(Y u Z) of C(10, (10 + tau)/2),
tau = minus the sum of the signs on Z; N' by the sparse criterion r1084s.py at every divisor prime to 3.
The sets E, S', N' and their overlaps by the counter exactn.py (as t_row.py)."""
import sys
from math import comb
import numpy as np
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
import r1084lib as L, r1084s as S, t_row


def weight(U, Zpos, n, m):
    sg = L.signs(len(U)); sm = sg.sum(axis=1); bad = np.zeros(len(sm), dtype=bool)
    for d in L.divisors(n):
        if d % 3 and d > 1: bad |= S.bad_at(U, d, sg)
    Np = bad & (sm != 0); tau = -sg[:, Zpos].sum(axis=1)
    return int(Np.sum()), sum(comb(m, (m + int(t)) // 2) for t in tau[Np] if abs(int(t)) <= m)


def overl(n, B):
    N = 1 << 22; tot, first, bad, sets = exactn.count(B, n, want_sets=True)
    F0 = np.zeros(N, dtype=bool); F0[sets[1]] = True; Np = np.zeros(N, dtype=bool); II = np.zeros(N, dtype=bool)
    for d, idx in sets.items():
        if d % 3: Np[idx] = True
        elif L.v3(d) == 1: II[idx] = True
    Np &= ~F0
    iX = [i for i, b in enumerate(B) if b % 3 == 0]; iY = [i for i, b in enumerate(B) if b % 3 == 1]; iZ = [i for i, b in enumerate(B) if b % 3 == 2]
    a, b, c = (t_row.sigma_bits(22, I) for I in (iX, iY, iZ)); eq = (a == b) & (b == c); E = eq & ~F0; Sp = II & ~F0 & ~eq
    return tot, int((Sp | Np).sum()), int((E & Np).sum()), int((Sp & Np).sum()), int(((Sp | Np) & ~E).sum())


for tag, n, B in (('the second referee\'s multiset of its change 2', 105, [0, 0, 3, 3, 5, 5, 20, 20, 22, 22, 36, 36, 39, 39, 58, 58, 72, 72, 91, 91, 94, 94]),
                  ('the second referee\'s multiset of its change 1', 105, [0, 21, 21, 21, 40, 42, 42, 42, 49, 49, 49, 50, 55, 63, 63, 63, 65, 70, 70, 70, 80, 95]),
                  ('built for S_X (t_s.py named)', 15, [3, 3, 5, 5, 5, 5, 6, 6, 6, 6, 9, 9, 10, 10, 10, 10, 10, 10, 10, 10, 12, 12]),
                  ('built for S_Y (t_s.py named)', 15, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 4, 4, 5, 5, 5, 5, 7, 7, 13, 13]),
                  ('the multiset (c) of Remark L modulo 105', 105, sorted([p % 105 for p in [2214, 2440, 2675, 3651, 3890, 5103, 5106, 6580, 6805, 7587, 8020]] * 2))):
    X = [b for b in B if b % 3 == 0]; Y = [b for b in B if b % 3 == 1]; Z = [b for b in B if b % 3 == 2]
    nA, wA = weight(X + Z, list(range(10, 14)), n, 8); nY, wY = weight(Y + Z, list(range(8, 12)), n, 10)
    r = t_row.analyse(n, B); tot, un, en, sn, une = overl(n, B)
    assert wA <= 1848 and wY <= 1680 and r['SX'] <= wA and r['SY'] <= wY and tot == r['total']
    print('%s: Z_%d %s' % (tag, n, B))
    print('   %d bad signings; |S_X| %d, |S_Y| %d, |S_ZD| %d, |N\'(B)| %d; |N\'(X u Z)| %d with weight Wt %d; |N\'(Y u Z)| %d with weight W_Y %d; |S\' u N\'| %d, |E n N\'| %d, |S\' n N\'| %d; 705432 + 100800 + |(S\' u N\') minus E| = %d' % (tot, r['SX'], r['SY'], r['SZD'], r['Np'], nA, wA, nY, wY, un, en, sn, 705432 + 100800 + une), flush=True)
print('asserted for each: Wt <= 1848, W_Y <= 1680, |S_X| <= Wt, |S_Y| <= W_Y')
