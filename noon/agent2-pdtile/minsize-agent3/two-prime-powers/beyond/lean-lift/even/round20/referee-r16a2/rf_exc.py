# Lemma I20 (a), (b) where Exc(A) is NOT empty: random members of the family of A_X (R16a) on Z_15015:
# (6,1^12) modulo 13, (12,1^6) modulo 7, (8,1^10) modulo 11 as in A_X; the residues modulo 5 redrawn; P any two
# elements; P' by a random crosswise pattern.  rf.analyse20 ASSERTS: at most two-to-one, double fibres only over
# Exc(A), |S| <= |N'(A)| + |Exc(A)|, |Exc| <= 34, |S| <= 544 (518 outside H18).  Reported: S against the minimum.
# usage: rf_exc.py seed seconds
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/round20/referee-r16a2')
import numpy as np
import rf

seed = int(sys.argv[1]); secs = float(sys.argv[2])
rng = np.random.default_rng(seed)

def crt(res):
    n = 1
    for m in res: n *= m
    x = 0
    for m, r in res.items():
        M = n // m
        x += r * M * pow(M, -1, m)
    return x % n

BASE5 = [{'V': [0] * 12, 'M': [0, 0, 1, 2, 3, 4]}, {'V': [1, 2] + [0] * 10, 'M': [1, 1, 2, 2, 3, 4]}]
t0 = time.time(); cnt = 0; fails = 0; above = 0; top = (-99, None); tight = 0; withexc = 0; dbl = 0; maxexc = 0
while time.time() - t0 < secs:
    m5 = BASE5[int(rng.integers(2))]
    V5 = list(m5['V']); M5 = list(m5['M'])
    for _ in range(int(rng.integers(0, 3))):
        if rng.random() < 0.5: V5[int(rng.integers(12))] = int(rng.integers(5))
        else: M5[int(rng.integers(6))] = int(rng.integers(5))
    A = []
    for s in range(12): A.append({13: s + 1, 7: 0, 11: 0 if s < 2 else s - 1, 5: V5[s]})
    for t in range(6): A.append({13: 0, 7: t + 1, 11: 0, 5: M5[t]})
    i1, i2 = (int(x) for x in rng.choice(18, size=2, replace=False))
    R1 = [r for r in (5, 7, 11, 13) if rng.random() < 0.5]
    p1, p2 = A[i1], A[i2]
    q = {r: (p1[r] if r in R1 else p2[r]) for r in (5, 7, 11, 13)}
    q2 = {r: (p2[r] if r in R1 else p1[r]) for r in (5, 7, 11, 13)}
    C = [a for i, a in enumerate(A) if i not in (i1, i2)]
    B = [crt({**a, 3: 0}) for a in C] + [crt({**p1, 3: 1}), crt({**p2, 3: 1}), crt({**q, 3: 2}), crt({**q2, 3: 2})]
    try:
        r = rf.analyse20(B, 15015, rng)
    except AssertionError as ex:
        fails += 1; print('ASSERTION FAILED', ex, B, flush=True); continue
    cnt += 1
    if r['excA'] or r['excA2']: withexc += 1
    maxexc = max(maxexc, r['excA'], r['excA2'])
    dbl = max(dbl, r['dblA'], r['dblA2'])
    gap = r['S'] - min(r['nA'], r['nA2'])
    if gap > 0: above += 1
    if gap > top[0]: top = (gap, (B, r['S'], r['nA'], r['nA2'], r['excA'], r['excA2']))
    if r['S'] == r['nA'] + r['excA'] and r['excA'] > 0: tight += 1
    if r['S'] == r['nA2'] + r['excA2'] and r['excA2'] > 0: tight += 1
print('seed %d: %d multisets of the family on Z_15015 in %d seconds; assertion failures: %d' % (seed, cnt, time.time() - t0, fails))
print('with Exc(A) or Exc(A\') not empty: %d; largest |Exc| met: %d; largest number of double fibres met: %d' % (withexc, maxexc, dbl))
print('multisets with |S| > min(|N\'(A)|, |N\'(A\')|): %d; largest |S| - min: %s' % (above, top))
print('multisets with |S| = |N\'(A)| + |Exc(A)| and Exc(A) not empty (either side): %d' % tight)
