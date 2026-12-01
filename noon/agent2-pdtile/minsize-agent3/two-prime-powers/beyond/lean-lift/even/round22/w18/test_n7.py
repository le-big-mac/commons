"""W18, Proposition 7 (e), (f): first split (6,6,6) on Z_(3M), 35 | M, with unions of two classes built to have signings of N' that are
bad at 35 and not at 5 (the shapes of the proof of Lemma M: a subclass of six of 7 beside six single elements that are congruent
modulo 5; a subclass of four beside six single elements and a pair; seven single elements beside five; (4,3,1^5)), then changed at
0, 1 or 2 elements.  Exact counts.  ASSERTED for every multiset: |S'| <= 36, 32, 26, 36 if 0, 1, 2, 3 of the three unions have a
signing of N' with a sum other than +-10; |S'| <= (n_1 n_2 + n_1 n_3 + n_2 n_3)/2.   usage: test_n7.py M SECONDS SEED"""
import sys, time
import numpy as np
from collections import Counter
import w18lib
m, secs, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed); n = 3 * m
def crt(r3, r5, r7, rest):
    v = r3
    while not (v % 5 == r5 % 5 and v % 7 == r7 % 7 and v % (m // 35) == rest % (m // 35)): v += 3
    return v
def klass(kind, r0, c0):
    """six pairs (residue modulo 5, residue modulo 7)"""
    perm7 = [c for c in range(7) if c != c0]
    oth5 = [r for r in range(5) if r != r0]
    if kind == 'T6':      # six elements in the class c0 of 7; modulo 5: two at r0, one at each other residue (with a single element: (3,1,1,1,1))
        return [(r0, c0), (r0, c0)] + [(r, c0) for r in oth5]
    if kind == 'S6':      # six single elements of 7, congruent modulo 5
        return [(r0, c) for c in perm7]
    if kind == 'T4+2':    # four in the class c0 of 7 (with a single element: (1,1,1,1,1) modulo 5), and two single elements of 7 at r0
        return [(r, c0) for r in oth5] + [(r0, perm7[0]), (r0, perm7[1])]
    if kind == 'S4+pair': # four single elements of 7 at r0 and a pair outside the group cannot be laid on Z_35 (one level of 7): use four single elements and two more of T
        return [(r0, perm7[2]), (r0, perm7[3]), (r0, perm7[4]), (r0, perm7[5]), (r0, c0), (oth5[0], c0)]
    if kind == 'S5+1':
        return [(r0, perm7[i]) for i in range(5)] + [(oth5[int(rng.integers(4))], c0)]
    if kind == 'T3+3':    # three in c0 and three single elements
        return [(r0, c0), (oth5[0], c0), (oth5[1], c0)] + [(r0, perm7[i]) for i in range(3)]
    pool5 = [int(x) for x in rng.integers(0, 5, size=int(rng.integers(1, 4)))]; pool7 = [int(x) for x in rng.integers(0, 7, size=int(rng.integers(1, 5)))]
    return [(pool5[int(rng.integers(len(pool5)))], pool7[int(rng.integers(len(pool7)))]) for _ in range(6)]
KINDS = ['T6', 'S6', 'S6', 'T4+2', 'S4+pair', 'S5+1', 'T3+3', 'R']
t0 = time.time(); cnt = Counter(); best = {}
while time.time() - t0 < secs:
    r0 = int(rng.integers(5)); c0 = int(rng.integers(7))
    kinds = [KINDS[int(rng.integers(len(KINDS)))] for _ in range(3)]
    els = []
    for r3, kd in enumerate(kinds):
        for (r5, r7) in klass(kd, r0, c0): els.append([r3, r5, r7, int(rng.integers(max(1, m // 35))) if m > 35 and rng.random() < 0.3 else 0])
    for _ in range(int(rng.integers(0, 3))):          # change 0, 1 or 2 elements
        i = int(rng.integers(18))
        if rng.random() < 0.5: els[i][1] = int(rng.integers(5))
        else: els[i][2] = int(rng.integers(7))
    C = [crt(*e) for e in els]
    r = w18lib.analyse(C, n)
    if r['split'] != (6, 6, 6): continue
    IX = [[i for i in range(18) if els[i][0] == c] for c in range(3)]
    un = [w18lib.nprime([C[i] for i in IX[a] + IX[b]], n) for a, b in ((1, 2), (0, 2), (0, 1))]
    k7 = sum(1 for u in un if not u[2]); ns = [u[0] for u in un]
    S = r["S'"]; cnt['multisets'] += 1; cnt['with %d unions that have a signing of N\' with a sum other than +-10' % k7] += 1
    assert S <= (36, 32, 26, 36)[k7], ('Proposition 7', C, n, S, k7, ns)
    assert 2 * S <= ns[0] * ns[1] + ns[0] * ns[2] + ns[1] * ns[2] and r['s'] <= S and r['Z'] <= 7184 + 1248 + S
    if S > 0: cnt['with %d such unions and |S\'| > 0' % k7] += 1
    if S > best.get(k7, (-1,))[0]: best[k7] = (S, ns, sorted(C), kinds)
print('modulus', n, 'seed', seed, 'seconds %.0f' % (time.time() - t0), '; no assertion failed')
for k in sorted(cnt): print('  ', k, ':', cnt[k])
for k in sorted(best): print("   largest |S'| met with", k, 'such unions:', best[k][0], '; n_1, n_2, n_3 =', best[k][1], best[k][2], best[k][3])
