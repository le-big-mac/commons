"""Role T19, after the referees' reports (the first report's section E): the description of Propositions M1 and M2
for other odd numbers of elements.  Random multisets of m = 13, 15, 17 elements with the single structure at 3, 5, 7
(builder and description of setm19, with m as a parameter); the exact W and the exact Z_q (lib19, every divisor)
against the predicted sets, and |Z_q| = the sum of the sizes of the admissible F_q(P).  usage: test_mm19.py SEED SECONDS"""
import sys, time, random
import numpy as np
import lib19, setm19
def is_live(B, p, e):
    for g in lib19.classes(B, p ** (e - 1)).values():
        if len({B[t] % p ** e for t in g}) == p: return True
    return False
rng = random.Random(int(sys.argv[1])); SECS = float(sys.argv[2]); t0 = time.time(); cnt = {13: 0, 15: 0, 17: 0}; nlive = {}; npair = 0; ndis = 0
while time.time() - t0 < SECS:
    m = rng.choice([13, 15, 17])
    exps = {3: rng.choice([1, 2]), 5: rng.choice([1, 2]), 7: rng.choice([1, 1, 2]), 11: rng.choice([1, 2]), 13: rng.choice([0, 1, 2]), 17: rng.choice([0, 1]) if m == 17 else 0}
    dis = rng.random() < 0.7
    B, n = setm19.build(rng, exps, disjoint=dis, m=m)
    pr = setm19.predict(B, n); assert pr is not None, (B, n)
    A = lib19.signs(m); exact = np.zeros(A.shape[0], bool); Wx = exact.copy(); Zx = {q: exact.copy() for q in (11, 13, 17, 19)}
    for d in lib19.divisors(n):
        ix = lib19.bad_at(B, d, A)
        if ix.size == 0: continue
        exact[ix] = True; fd = lib19.factor(d)
        if max(fd) <= 7: Wx[ix] = True
        elif all(is_live(B, p, e) for p, e in fd.items()): Zx[max(fd)][ix] = True
    assert (Wx == pr['W']).all(), ('M1', m, B, n)
    for q in Zx:
        assert (Zx[q] == pr['Z'][q]).all(), ('M2 (b)', m, q, B, n)
        if q in pr['live']:
            nlive[(m, q)] = nlive.get((m, q), 0) + 1
            sz = pr.get('sizes', {}).get(q, {})
            assert 2 * int(Zx[q].sum()) == sum(s for s, h in sz.values()), ('the sum', m, q, B, n)
            npair += sum(1 for P, (s, h) in sz.items() if len(P) == 2 and s > 0)
    assert (exact == (Wx | Zx[11] | Zx[13] | Zx[17] | Zx[19])).all(), ('M2 (a)', m, B, n)
    cnt[m] += 1; ndis += pr['disjoint']
print('seed %s, %d s: multisets with the single structure at 3, 5, 7: %s elements (pairwise disjoint single elements in %d of them); asserted in every one: the exact W = the predicted W, the exact Z_q = the union of the admissible F_q(P; v, e), Bad = W u the Z_q, |Z_q| = the sum of the sizes; cases of a prime with a live level by (m, q): %s; nonempty admissible F_q(pair): %d' % (sys.argv[1], int(time.time() - t0), sorted(cnt.items()), ndis, sorted(nlive.items()), npair))
