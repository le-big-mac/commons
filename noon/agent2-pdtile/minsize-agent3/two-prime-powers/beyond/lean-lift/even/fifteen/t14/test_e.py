"""T14, after the referees' reports: Remark N14' (the first referee's point E).  Built multisets of fourteen elements on
Z_1225 = 25 * 49, Z_1925 = 25 * 7 * 11 and Z_385 = 5 * 7 * 11: a structure of 7 of the cases (A), (B), (C) at the first live
level of 7 (level 2 on Z_1225; on the two other moduli level 1, where only the forms without outside elements exist); the
residues modulo the power of 5 from the listed structures, from random digits, or so that ten elements share a class of 5
(the shape that N_11 needs); the residues modulo 11 random, or one class of four beside ten single elements.
X := the signings of N' that are not bad at 5^(i_1) and do not have fourteen equal signs (so X lies in N_7x u N_11).
Asserted: |X| <= 22; without 11 in the modulus |X| <= the number of Remark N14' for the structure of 7
(12, 8, 12, 12, 8, 12, 20, 12, 18, 20, 18; 0 for (A), (B)); N' <= 22 if N_5 is empty; N' <= 34.
By the hash of the remainders (srch.py's method); every failure and the best multiset of every structure are recounted exactly.
usage: test_e.py SEED SECONDS"""
import sys, time, random
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fourteen')
import eng
from t14lib import badmasks, live_levels
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); nrng = np.random.default_rng(seed)
m = 14
idx = np.arange(1 << (m - 1), dtype=np.int64)
A = np.ones((len(idx), m), dtype=np.int64); A[:, 1:] = 1 - 2 * ((idx[:, None] >> np.arange(m - 1)[None, :]) & 1)
S = A.sum(axis=1); CONST = np.abs(S) == 14
W = {}
def weights(n):
    if n not in W:
        divs = eng.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64)
        for k, d in enumerate(divs):
            R = eng.redmat(d); vv = nrng.integers(1, 1 << 36, size=R.shape[1], dtype=np.int64); w[:, k] = (R @ vv)[np.arange(n) % d]
        W[n] = (divs, w)
    return W[n]
S5 = [[(2,2,2,2,2)], [(4,2,2,2,2)], [(6,2,2,2,2)], [(4,4,2,2,2)], [(1,)*5, (1,)*5], [(3,1,1,1,1), (1,)*5], [(3,1,1,1,1), (3,1,1,1,1)], [(5,1,1,1,1), (1,)*5],
      [(3,3,1,1,1), (1,)*5], [(10,1,1,1,1)], [(6,5,1,1,1)], [(8,2,2,1,1)], [(6,4,2,1,1)], [(7,4,1,1,1)], [(9,2,1,1,1)], [(6,3,3,1,1)], [(5,5,2,1,1)]]
S7 = [('(1^7)+7', [(1,)*7], [(7,)], 12), ('(1^7)+5+2', [(1,)*7], [(5,), (2,)], 8), ('(3,1^6)+5', [(3,) + (1,)*6], [(5,)], 12), ('(4,1^6)+4', [(4,) + (1,)*6], [(4,)], 12),
      ('(4,1^6)+2+2', [(4,) + (1,)*6], [(2,), (2,)], 8), ('(6,1^6)+2', [(6,) + (1,)*6], [(2,)], 12), ('(8,1^6)', [(8,) + (1,)*6], [], 20), ('(4,3,1^5)+2', [(4,3) + (1,)*5], [(2,)], 12),
      ('(6,3,1^5)', [(6,3) + (1,)*5], [], 18), ('(5,4,1^5)', [(5,4) + (1,)*5], [], 20), ('(4,3,3,1^4)', [(4,3,3) + (1,)*4], [], 18), ('(1^7)(1^7)', [(1,)*7, (1,)*7], [], 0), ('(2^7)', [(2,)*7], [], 0)]
def cells(p, groups, outside):
    out = []
    for g, sizes in enumerate(groups):
        cls = list(range(p)); rng.shuffle(cls)
        for t, size in enumerate(sizes): out += [(g, cls[t], size == 1, (g, t))] * size
    k = sum(len(g) and sum(g) for g in groups)
    for t, sub in enumerate(outside): out += [(len(groups), t, False, ('o', t))] * sub[0]
    while len(out) < m: out.append((len(groups) + 1, rng.randrange(p), False, ('x', len(out))))     # left-over elements: another group
    return out[:m]
def exact_counts(B, n):
    Ah, bm = badmasks(B, n); s = Ah.sum(axis=1); N = np.zeros(len(s), dtype=bool)
    for d, mk in bm.items():
        if d > 1: N |= mk
    N &= s != 0; l5 = live_levels(B, n, 5); n5 = (bm[5 ** min(l5)] & (s != 0)) if l5 else np.zeros(len(s), dtype=bool)
    X = N & ~n5 & (np.abs(s) != 14)
    return 2 * int(N.sum()), 2 * int(n5.sum()), 2 * int(X.sum())
t0 = time.time(); done = 0; fails = 0; best = {}; bestall = (0, None, None); kinds = {}
while time.time() - t0 < secs:
    n = rng.choice([1225, 1225, 1925, 385]); divs, w = weights(n); has49 = n % 49 == 0; has25 = n % 25 == 0; has11 = n % 11 == 0
    forms = S7 if has49 else [f for f in S7 if not f[2] and len(f[1]) == 1]
    n7, g7, o7, bound = rng.choice(forms); L7 = cells(7, g7, o7)
    mode = rng.choice(['listed', 'digits', 'ten'] if has11 else ['listed', 'listed', 'listed', 'digits'])
    if mode == 'listed':
        g5 = rng.choice(S5); L5 = cells(5, g5, [])
        if not has25: L5 = [(0, c, sgl, key) for (g, c, sgl, key) in L5]
    elif mode == 'digits':
        k = rng.randint(1, 5); pool = rng.sample(range(5), k); L5 = [(rng.choice([0, 0, 1]) if has25 else 0, rng.choice(pool), False, None) for _ in range(m)]
    else:
        L5 = [(0, 0, False, None)] * 10 + [(0, c, False, None) for c in (1, 2, 3, 4)]
    r = rng.random()
    if r < 0.5 and mode != 'ten':
        c0 = rng.choice(L5)[:2]; L5.sort(key=lambda c: (c[:2] != c0, rng.random())); L7.sort(key=lambda c: (not c[2], rng.random()))
    elif mode == 'ten':
        # the four elements of the other classes of 5 with one single element of the group of 7 or inside one subclass, at random
        rng.shuffle(L7)
        if rng.random() < 0.7:
            big = max(set(c[3] for c in L7), key=lambda key: sum(1 for c in L7 if c[3] == key)); L7.sort(key=lambda c: (c[3] == big, rng.random()))
    else: rng.shuffle(L5)
    if has11:
        if mode == 'ten' and rng.random() < 0.8: r11 = list(range(1, 11)) + [0, 0, 0, 0]        # ten single elements, one class of four (the four of the other classes of 5)
        else:
            pool = rng.sample(range(11), rng.randint(1, 3)); r11 = [rng.choice(pool) for _ in range(m)]
    B = []
    for t, ((a, b, _, _), (c, d, _, _)) in enumerate(zip(L5, L7)):
        r5 = (a + 5 * b) if has25 else b; q5 = 25 if has25 else 5
        r7 = (c + 7 * d) if has49 else d; q7 = 49 if has49 else 7
        x = next(x for x in range(r5, q5 * q7, q5) if x % q7 == r7)
        if has11: x = next(y for y in range(x, n, q5 * q7) if y % 11 == r11[t])
        B.append(x)
    h = A @ w[np.array(B)]; z = h == 0; s0 = S != 0
    N = z[:, 1:].any(axis=1) & s0; l5 = live_levels(B, n, 5)
    n5 = (z[:, divs.index(5 ** min(l5))] & s0) if l5 else np.zeros(len(S), dtype=bool)
    X = N & ~n5 & ~CONST; Np = 2 * int(N.sum()); N5 = 2 * int(n5.sum()); x = 2 * int(X.sum()); done += 1
    l7 = live_levels(B, n, 7); laid = bool(l7) and min(l7) == (2 if has49 else 1)
    bad = []
    if x > 22: bad.append('|X| = %d > 22' % x)
    if laid and not has11 and x > bound: bad.append('|X| = %d > %d for %s' % (x, bound, n7))
    if N5 == 0 and Np > 22: bad.append("N_5 empty and N' = %d > 22" % Np)
    if Np > 34: bad.append("N' = %d > 34" % Np)
    if bad:
        fails += 1; print('FAILURE', n, n7, mode, sorted(B), bad, 'exact (N prime, N_5, X):', exact_counts(B, n), flush=True)
    if laid and not has11 and x > best.get(n7, (-1,))[0]: best[n7] = (x, n, B[:])
    if N5 == 0 and Np > bestall[0]: bestall = (Np, n, B[:])
    kinds[(n, mode)] = kinds.get((n, mode), 0) + 1
print('seed %d: multisets %d (by modulus and kind of the residues of 5: %s), failures %d, seconds %.0f' % (seed, done, '; '.join('Z_%d %s: %d' % (k[0], k[1], c) for k, c in sorted(kinds.items())), fails, time.time() - t0))
print('   largest |X| met without 11, by structure of 7, with the number of Remark N14\' and the exact recount of the multiset that gave it:')
for n7, g7, o7, bound in S7:
    if n7 in best:
        x, n, B = best[n7]; e = exact_counts(B, n)
        print('      %s: met %d, allowed %d; exact recount %d (%s) on Z_%d %s' % (n7, x, bound, e[2], 'EQUAL' if e[2] == x else 'DIFFERENT', n, sorted(B)))
if bestall[1]:
    e = exact_counts(bestall[2], bestall[1])
    print("   largest N' met with N_5 empty: %d on Z_%d %s; exact recount: N' %d, N_5 %d" % (bestall[0], bestall[1], sorted(bestall[2]), e[0], e[1]))
