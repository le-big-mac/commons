"""T22: a complete scan of one neighbourhood of a multiset of eleven pairs on Z_n: ONE pair {a, a} is replaced by two
single elements a + x, a + y, where x and y run through 0 and all 'one digit' moves (n/q)*t, q a prime power dividing n,
0 < t < p (so each single keeps all its residues but one digit of one prime).  All pairs of the multiset in turn, all
unordered {x, y}: 11 * C(M+1, 2) multisets, M + 1 the number of moves with 0.  Counts by hash (the method of T20's
mix20.py: a hash value for every row in {-1,0,1}^10 x {+-1}^2 and every divisor; a count by hash is at least the
true count); every count ABOVE the base count, and the largest counts met with (x, y) != (0, 0), are recounted from
the definition by fast22.count (all 2^22 signings, every divisor).
usage: nbhd22.py n b1,...,b11 [LIFT]      (LIFT: the scan is made on Z_(n*LIFT), elements multiplied by LIFT)"""
import sys, time, itertools
import numpy as np
import lib22, fast22
n0 = int(sys.argv[1]); P0 = [int(x) for x in sys.argv[2].split(',')]; LIFT = int(sys.argv[3]) if len(sys.argv) > 3 else 1
n = n0 * LIFT; P0 = [(x * LIFT) % n for x in P0]; assert len(P0) == 11
K, S = 10, 2; nrng = np.random.default_rng(2212)
ROWS = np.array([t for t in itertools.product(*([(-1, 0, 1)] * K + [(-1, 1)] * S)) if any(t) and next(x for x in t if x) == 1], dtype=np.int8)
WT = (2 ** (ROWS[:, :K] == 0).sum(axis=1)).astype(np.int64); assert 2 * int(WT.sum()) == 1 << 22
COEF = np.array([2] * K + [1] * S, dtype=np.int64)
divs = lib22.divisors(n); w = np.zeros((n, len(divs)), dtype=np.int64); bb = np.arange(n)
for k, d in enumerate(divs):
    if d == 1: w[:, k] = 1; continue
    pf = lib22.ppfac(d)
    T = nrng.integers(1, 1 << 40, size=[q - q // p for p, q in pf], dtype=np.int64)
    for i, (p, q) in enumerate(pf):
        T = np.moveaxis(np.tensordot(lib22.Rq(p, q), T, axes=([1], [i])), 0, i)
    w[:, k] = T[tuple(bb % q for p, q in pf)]
def cnt(h): return 2 * int(WT[(h == 0).any(axis=1)].sum())
moves = [0]; TAG = {0: 0}
FOCUS = [p for p, q in lib22.ppfac(LIFT)] if (LIFT > 1 and n >= 400000) else []      # on the large lifted moduli only the pairs of moves with at least one move at a prime of LIFT (the others are the scan of the modulus n0)
for p, q in lib22.ppfac(n):
    qq = p
    while qq <= q:
        moves += [(n // qq) * t for t in range(1, p)]; TAG.update({(n // qq) * t: p for t in range(1, p)}); qq *= p
t0 = time.time(); R64 = ROWS.astype(np.int64); col = [R64[:, K], R64[:, K + 1]]
base = None; best = []; above = []; ties = 0; ties2 = 0; best2 = 0; nb = 0; hist = {}
for pi in range(11):
    a = P0[pi]; P = [P0[i] for i in range(11) if i != pi] + [a, a]
    h = (R64 * COEF[None, :]) @ w[np.array(P) % n]; c0 = cnt(h)
    if base is None: base = c0; print('Z_%d, eleven pairs %s: base count by hash %d; %d moves with 0, %d divisors%s' % (n, sorted(P0), base, len(moves), len(divs), '; only the pairs of moves with a move at %s' % FOCUS if FOCUS else ''), flush=True)
    assert c0 == base
    for ix, x in enumerate(moves):
        h1 = h + col[0][:, None] * (w[(a + x) % n] - w[a])[None, :] if x else h
        for y in moves[ix:]:
            if x == 0 and y == 0: continue
            if FOCUS and TAG[x] not in FOCUS and TAG[y] not in FOCUS: continue
            h2 = h1 + col[1][:, None] * (w[(a + y) % n] - w[a])[None, :] if y else h1
            c = cnt(h2); nb += 1; hist[c] = hist.get(c, 0) + 1
            B = sorted([v for v in P[:K] for _ in (0, 1)] + [(a + x) % n, (a + y) % n])
            if c > base: above.append((c, B, pi, x, y))
            elif c == base: ties += 1; ties2 += x != y; best2 = max(best2, c if x != y else 0)
            if x != y: best2 = max(best2, c)
            best.append((c, pi, x, y, B)); best.sort(key=lambda t: -t[0]); del best[6:]
print('%d multisets scanned in %.0f seconds; counts by hash above the base: %d; equal to the base: %d, of them with two DIFFERENT moves (not a move of the pair): %d; the largest count with two different moves: %d' % (nb, time.time() - t0, len(above), ties, ties2, best2))
print('the largest counts met (by hash), with the number of multisets: %s' % sorted(hist.items(), reverse=True)[:8])
del w, h, h1, h2, R64, ROWS      # free the hash tables before the exact recounts
ex0 = fast22.count(sorted(x for x in P0 for _ in (0, 1)), n); print('the base recounted from the definition: %d %s' % (ex0, 'EQUAL' if ex0 == base else 'DIFFERENT'))
for c, pi, x, y, B in best[:3] + [(c, pi, x, y, B) for c, B, pi, x, y in above[:4]]:
    ex = fast22.count(B, n)
    print('   pair %d (a = %d), moves %d and %d: by hash %d, recounted %d %s; classes modulo 3 %s: %s' % (pi, P0[pi], x, y, c, ex, 'EQUAL' if ex == c else 'DIFFERENT', lib22.classes(B, 3), B), flush=True)
