"""W18, Proposition 4: the 3-tree of R14a's multiset with 8974 (first split (14,2,2), then (10,2,2), (6,2,2), (2,2,2): nine pairs of
equal elements modulo 81), and EVERY way to give the nine pairs residues modulo 5 (one from each orbit of the permutations of the five
residues: the 18002 partitions of the nine pairs into at most five blocks), on Z_405.  Exact counts (w18lib.analyse).
ASSERTED: |Z(C)| <= 8430; s_C <= min(n(A), n(A')) ; |Z_III| <= 4 |Z(C_14)|.   usage: exh1422.py PART PARTS [filter]
With "filter" only the placements are counted in which C_10 u Q or C_10 u Q' (twelve elements each) meets all five residues modulo 5;
for the others m_Q = 0 on Z_405 (a union of twelve elements has a signing of N' there only with five even sizes >= 2), and the bound
8430 is Proposition 4 (a) alone.  The multisets left out are not counted; nothing is assumed about those that are counted."""
import sys, time
from collections import Counter
import w18lib
part, parts = int(sys.argv[1]), int(sys.argv[2])
R = [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]
r81 = sorted(set(c % 81 for c in R)); assert len(r81) == 9
FILTER = len(sys.argv) > 3 and sys.argv[3] == 'filter'
# the pairs of the tree: C_14 = the class modulo 3 with seven pairs; in it C_10 = the class modulo 9 with five pairs, Q and Q' the two others
c3 = Counter(a % 3 for a in r81); big3 = max(c3, key=c3.get); assert c3[big3] == 7
c9 = Counter(a % 9 for a in r81 if a % 3 == big3); big9 = max(c9, key=c9.get); assert c9[big9] == 5 and len(c9) == 3
C10_idx = [i for i, a in enumerate(r81) if a % 3 == big3 and a % 9 == big9]
Q_idx = [[i for i, a in enumerate(r81) if a % 3 == big3 and a % 9 == q] for q in c9 if q != big9]; assert all(len(q) == 1 for q in Q_idx)
U_idx = C10_idx + Q_idx[0]; U2_idx = C10_idx + Q_idx[1]; skipped = 0
def rgs(k, mx):
    if k == 9: yield (); return
    for a in range(min(mx + 1, 4) + 1):
        for rest in rgs(k + 1, max(mx, a)): yield (a,) + rest
def crt(a, b): return next(v for v in range(a, 405, 81) if v % 5 == b)
t0 = time.time(); cnt = 0; bestZ = Counter(); bestS = Counter(); ex = {}; tot = 0
for idx, g in enumerate(rgs(0, -1)):
    tot += 1
    if idx % parts != part: continue
    if FILTER and len(set(g[i] for i in U_idx)) < 5 and len(set(g[i] for i in U2_idx)) < 5:
        skipped += 1; continue       # neither C_10 u Q nor C_10 u Q' meets all five residues: no signing of N' for them on Z_405 (m_Q = 0)
    C = []
    for a, b in zip(r81, g): C += [crt(a, b)] * 2
    r = w18lib.analyse(C, 405); cnt += 1
    if cnt % 500 == 0: print(cnt, "counted, seconds %.0f" % (time.time() - t0), file=sys.stderr, flush=True)
    assert r['split'] == (14, 2, 2) and r['Z'] <= 8430, (C, r['Z'])
    s5 = w18lib.classes(C, 5)
    if r['Z'] > bestZ[s5]: bestZ[s5] = r['Z']; ex[s5] = (sorted(C), r['s'], r['ZIII'])
    bestS[s5] = max(bestS[s5], r['s'])
    if r['s'] > 0 and r['ZIII'] > 4 * 572:           # the case of Proposition 4 (b): look closer
        cl = r['masks']['cls'] if 'masks' in r else w18lib.split3(C, 405)[1]
        X, P, P2 = cl
        nA = w18lib.nprime([C[i] for i in X + P], 405)[0]; nA2 = w18lib.nprime([C[i] for i in X + P2], 405)[0]
        r14 = w18lib.analyse([C[i] for i in X], 405)
        assert r['s'] <= min(nA, nA2) and r['ZIII'] <= 4 * r14['Z']
        bestS[('case (b): largest s_C with |Z_III| > 2288', s5)] = max(bestS[('case (b): largest s_C with |Z_III| > 2288', s5)], r['s'])
print('filter (only the placements in which C_10 u Q or C_10 u Q\' meets all five residues):', FILTER, '; left out by it:', skipped)
print('part', part, 'of', parts, ': partitions', tot, ', multisets counted', cnt, ', no assertion failed; seconds %.0f' % (time.time() - t0))
print('by the sizes modulo 5: largest |Z| met, largest s_C met, a multiset with the first (with its s_C and |Z_III|)')
for s5 in sorted(ex, key=lambda s: -bestZ[s]): print('  ', s5, bestZ[s5], bestS[s5], ex[s5])
for k in bestS:
    if isinstance(k[0], str): print('  ', k, bestS[k])
