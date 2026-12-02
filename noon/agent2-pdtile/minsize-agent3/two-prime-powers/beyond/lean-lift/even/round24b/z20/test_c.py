"""Z20, test of the numbers for Z_III(C) (the signings with a witness (j, e), j above the split level), on multisets
with a 3-tree fixed modulo 243 and residues modulo 5 and 7 (or 25) drawn at random in several styles:
  (10,6,4): |Z_III(C)| <= 6*828 = 4968      (Lemma C: R1064's Lemma A read for Z)
  (12,4,4): |Z_III(C)| <= 36*146 = 5256     (Lemma 2 (b) with R1244's Statement O12+)
  (16,2,2): |Z_III(C)| <= 4*2226 = 8904     (Lemma 2 (b) with R16a's Lemma W20 and Remark W20' (ii))
  (8,6,6):  |Z_III(C)| <= 4544              (R866's Lemma III866, a bound for III minus F_0)
Exact (zcnt).  The program ASSERTS the bound for every multiset and prints the largest |Z_III|, |Z|, |N'(C)| and the
number of multisets in which Z(C) meets N'(C).   usage: test_c.py ROW SEED SECONDS"""
import sys, time, random
import numpy as np
import zcnt
row = sys.argv[1]; seed = int(sys.argv[2]); secs = float(sys.argv[3]); rng = random.Random(seed)
TREES = {  # residues modulo 243, as lists of classes
 '1064': ([0, 0, 9, 9, 18, 18, 3, 3, 6, 6] + [1, 1, 28, 28, 55, 55] + [2, 2, 2, 2], 4968),
 '1244': ([0, 0, 27, 27, 54, 54, 9, 9, 9, 9, 18, 18] + [1, 1, 1, 1] + [2, 2, 2, 2], 5256),
 '1622': ([0, 0, 27, 27, 54, 54, 9, 9, 90, 90, 171, 171, 18, 18, 18, 18] + [1, 1] + [2, 2], 8904),
 '866':  ([0, 0, 0, 0, 9, 9, 18, 18] + [1, 1, 28, 28, 55, 55] + [2, 2, 83, 83, 164, 164], 4544)}
r243, BOUND = TREES[row]
S = zcnt.Signings(20)
def draw(q, style):
    if style == 'zero': return [0] * 20
    if style == 'random': return [rng.randrange(q) for _ in range(20)]
    if style == 'pairs':                      # the two elements of a pair of the tree together
        v = [rng.randrange(q) for _ in range(10)]; return [v[t // 2] for t in range(20)]
    if style == 'even':                       # every class modulo q of even size, pairs of the tree together, all classes used
        v = [t % q for t in range(10)]; rng.shuffle(v); return [v[t // 2] for t in range(20)]
    if style == 'mixed':
        v = [t % q for t in range(10)]; rng.shuffle(v); out = [v[t // 2] for t in range(20)]
        for _ in range(rng.choice((1, 2, 3))): out[rng.randrange(20)] = rng.randrange(q)
        return out
def zparts(C, n):
    res = zcnt.analyse(C, n, S, want_sets=True); bad = res['sets']['bad']
    ZII = np.zeros(S.N, dtype=bool); ZIII = np.zeros(S.N, dtype=bool)
    for d in bad:
        j = zcnt.v3(d)
        if j == 0: continue
        ok = bad[d].copy()
        for g in zcnt.divisors(d // 3 ** j): ok &= ~bad[g]
        if j == 1: ZII |= ok
        else: ZIII |= ok
    return res, int(ZII.sum()), int(ZIII.sum()), int((res['sets']['Z'] & res['sets']['Np']).sum())
t0 = time.time(); num = 0; mx = dict(ZIII=0, Z=0, Np=0); meet = 0; first = None
while time.time() - t0 < secs:
    mods = rng.choice(([5, 7], [5, 7], [25], [5], [7], [5, 11]))
    rs = [draw(q, rng.choice(('pairs', 'even', 'mixed', 'random', 'zero') if num else ('zero',))) for q in mods]
    n = 243
    for q in mods: n *= q
    C = [zcnt.crt([a] + [r[t] for r in rs], [243] + mods) for t, a in enumerate(r243)]
    res, zii, ziii, both = zparts(C, n); num += 1
    if first is None: first = (res['Z'], zii, ziii)
    assert ziii <= BOUND, (C, n, ziii)
    mx['ZIII'] = max(mx['ZIII'], ziii); mx['Z'] = max(mx['Z'], res['Z']); mx['Np'] = max(mx['Np'], res['Np']); meet += both > 0
print('row %s, seed %d: %d multisets in %d s; the tree alone: |Z| = %d, |Z_II| = %d, |Z_III| = %d; every |Z_III(C)| <= %d (asserted); largest |Z_III| %d, largest |Z| %d, largest |N\'(C)| %d; multisets in which Z(C) meets N\'(C): %d'
      % (row, seed, num, time.time() - t0, first[0], first[1], first[2], BOUND, mx['ZIII'], mx['Z'], mx['Np'], meet))
