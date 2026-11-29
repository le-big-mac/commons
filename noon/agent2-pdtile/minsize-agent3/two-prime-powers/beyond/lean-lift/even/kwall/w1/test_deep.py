"""A test aimed at the deep-level rule of Theorem 6: multisets on Z_M (25 | M, 3 | M) in which levels 1 and 2 of 5 are
both live and the event of level 2 can hold: one class modulo 5 holds a full group of level 2 (placed in the tree of 3
so that its slices can be equal), each of the four other classes holds two or more elements at one residue modulo 25.
Every check of test_w1.analyse runs (the deep-level bound among them).   usage: test_deep.py M n SEED COUNT"""
import sys, random
from fractions import Fraction as Fr
import test_w1 as t
import w1_bounds as w
w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
for n in range(10, 21, 2):
    tot = w.xi(n)
    for q in w.primes_upto(n):
        pv, _ = w.psi(q, n); lev = (n - 1) // (q - 1)
        tot += pv + ((lev - 1) * Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else 0)
    w.XBAR[n] = tot
M = int(sys.argv[1]); n = int(sys.argv[2]); rng = random.Random(int(sys.argv[3])); cnt = int(sys.argv[4])
pk3 = 3 ** t.v_p(M, 3)
def gen_deep():
    b0 = rng.randrange(pk3); st = 3 ** rng.randrange(t.v_p(M, 3)); pool3 = [b0, (b0 + st) % pk3, (b0 + 2 * st) % pk3]
    c1 = rng.randrange(5)
    sizes = [1] * 5; others = [2] * 4
    for _ in range(n - 13):
        if rng.random() < 0.6: sizes[rng.choice([0, 0, 1])] += 1
        else: others[rng.randrange(4)] += 1
    r3 = []; r25 = []
    for k in range(5):
        sz = sizes[k]
        if sz == 1: loc = [b0]
        elif sz == 2: loc = rng.choice([[pool3[1], pool3[2]], [pool3[1], pool3[2]], [b0, b0]])
        else: loc = rng.choice([[b0] * sz, [b0] * (sz - 2) + [pool3[1], pool3[2]]])
        r3 += loc; r25 += [(c1 + 5 * k) % 25] * sz
    j = 0
    for c in range(5):
        if c == c1: continue
        res = (c + 5 * rng.randrange(5)) % 25; v3 = rng.choice(pool3)
        for _ in range(others[j]):
            r3.append(v3 if rng.random() < 0.9 else rng.choice(pool3)); r25.append(res)
        j += 1
    comps = [(pk3, r3), (25, r25)]
    for p in t.prime_factors(M):
        if p not in (3, 5):
            pk = p ** t.v_p(M, p); v = rng.randrange(pk); comps.append((pk, [v] * n))
    return t.crt(M, comps, n)
two = 0; pos = 0; big = (Fr(0), None); mx = Fr(0)
bd = Fr(1, 16) * w.top(5, n - 8)
for _ in range(cnt):
    B = gen_deep(); I = t.analyse(B, M)
    assert I.xbar <= w.XBAR[n], ('X', B, I.xbar)
    if I.xbar > mx: mx = I.xbar
    lv = {}
    for (q, i, shape, R, pLs, pL) in I.levels:
        if q == 5: lv[i] = pL
    if len(lv) >= 2:
        two += 1
        if lv[max(lv)] > 0:
            pos += 1
            if lv[max(lv)] > big[0]: big = (lv[max(lv)], sorted(B))
print('deep test: Z_%d, n = %d, seed %s: %d multisets, no failure; two live levels of 5 in %d; the deeper level has P(L) > 0 in %d; its largest P(L) = %s (bound 2^-4 * Top_5(%d) = %s) at %s; largest xbar = %s (bound %s)'
      % (M, n, sys.argv[3], cnt, two, pos, big[0], n - 8, bd, big[1], mx, w.XBAR[n]))
