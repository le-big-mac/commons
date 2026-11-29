"""Referee: the lists and the numbers of the ten-element part, by program, from the texts' definitions.
(1) c(r), E3(1..10) by the recursion of the third text's section 2 (with its exception for r_0, r_1 in {3,5}).
(2) Proposition 5's lambda(G, R) for every structure of 5 and 7 with m = 7 and m = 9 (BB(r) = beta(r), r <= 8).
(3) Every way r = 8, 9, 10 elements can lie at ONE level of q = 5 with at least one full group (a multiset of groups,
    each group a list of at most 5 occupied subclasses), and for each the signings with five equal sums of signs in
    EVERY group (the criterion (F1) with x = 1), counted by brute force over all 2^r signings: what Lemma N and (S8)
    say about "largest prime 5".
(4) The structures of 7 for r = 8, 10 (full group sizes; R) against the cases named in the proofs.
(5) The fourteen rows of Theorem 5 recomputed from the proof's products."""
import itertools, math
from fractions import Fraction as Fr
def P(r, v):
    if (r + v) % 2 or abs(v) > r: return Fr(0)
    return Fr(math.comb(r, (r + v) // 2), 2 ** r)
c = lambda r: P(r, 0)
def parts(n, k, mx=None):
    """partitions of n into exactly k parts >= 1, largest first"""
    if mx is None: mx = n
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(mx, n - k + 1), 0, -1):
        for rest in parts(n - a, k - 1, a): yield (a,) + rest
E3 = {1: Fr(0), 2: Fr(0)}; arg = {}
for m in range(3, 12):
    best = Fr(-1)
    for (r0, r1) in parts(m, 2):
        v = E3[r0] * E3[r1] / 2 if (r0 in (3, 5) and r1 in (3, 5)) else c(r0) * E3[r1] + c(r1) * E3[r0] + E3[r0] * E3[r1]
        if v > best: best, arg[m] = v, (r0, r1)
    for (r0, r1, r2) in parts(m, 3):
        g = sum(P(r0, v) * P(r1, v) * P(r2, v) for v in range(-m, m + 1) if v)
        v = g + (c(r0) + E3[r0]) * (c(r1) + E3[r1]) * (c(r2) + E3[r2]) - c(r0) * c(r1) * c(r2)
        if v > best: best, arg[m] = v, (r0, r1, r2)
    E3[m] = best
print('(1) E3(1..11):', ', '.join(str(E3[m]) for m in range(1, 12)))
print('    text: 0, 0, 1/4, 0, 3/16, 1/32, 5/32, 1/32, 35/256, 5/128 (E3(11) = 63/512 in the third text)')
print('    c(6), c(8), c(10):', c(6), c(8), c(10), ' P(S_6=2):', P(6, 2), ' P(S_5=1):', P(5, 1), ' P(S_3=1):', P(3, 1))
beta = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128)}
def lam(sizes, R):
    k = sum(1 for s in sizes if s == 1); om = {0: Fr(1), 1: Fr(0)}.get(R, Fr(1, 2))
    assert k >= 1
    ph = Fr(1, 2 ** (k - 1))
    for s in sizes:
        if s >= 2: ph *= beta[s + 1]
    return ph * om
print('(2) Proposition 5 by structure (all have a single element for m <= 9):')
for m, unit in ((7, 64), (9, 256)):
    for q in (5, 7):
        rows = []
        for tot in range(q, m + 1):
            for sz in parts(tot, q): rows.append((lam(sz, m - tot) * unit, sz, m - tot))
        rows.sort(reverse=True)
        print('    m=%d q=%d: %d structures; in units of 1/%d:' % (m, q, len(rows), unit), '; '.join('%s;%d: %s' % (sz, R, v) for v, sz, R in rows))
# (3) one level of 5
def group_shapes(n, q):
    """ways to put n >= 1 elements into one group: partitions into 1..q occupied subclasses"""
    for k in range(1, q + 1):
        yield from parts(n, k)
def level_configs(r, q):
    """multisets of groups (each a partition into <= q parts) with total r, at least one full (q parts)"""
    shapes = {n: list(group_shapes(n, q)) for n in range(1, r + 1)}
    allshapes = sorted(s for n in shapes for s in shapes[n])
    out = []
    def rec(start, left, cur):
        if left == 0:
            if any(len(s) == q for s in cur): out.append(tuple(cur))
            return
        for t in range(start, len(allshapes)):
            s = allshapes[t]
            if sum(s) <= left: rec(t, left - sum(s), cur + [s])
    rec(0, r, [])
    return out
def flat_signings(cfg, q, r):
    """signings with q equal sums in every group (empty subclasses have sum 0); returns list of sign tuples"""
    blocks = []; k = 0
    for g in cfg:
        gb = []
        for s in g: gb.append(list(range(k, k + s))); k += s
        blocks.append((gb, len(g) == q))
    res = []
    for sgn in itertools.product((1, -1), repeat=r):
        ok = True
        for gb, full in blocks:
            sums = [sum(sgn[x] for x in b) for b in gb]
            if not full: sums.append(0)
            if len(set(sums)) > 1: ok = False; break
        if ok: res.append(sgn)
    return res
print('(3) one level of 5 with a full group, x = 1 (bad at 5^i):')
for r in (8, 9, 10):
    cfgs = level_configs(r, 5); non = []; tot = 0
    for cfg in cfgs:
        fl = flat_signings(cfg, 5, r); out = [s for s in fl if sum(s) != 0]
        if fl: tot += 1
        if out: non.append((cfg, len(fl), len(out), all(abs(sum(s)) == r for s in out)))
    print('    r=%d: %d configurations of one level; %d of them have a flat signing at all; those with a flat signing of sum != 0:' % (r, len(cfgs), tot))
    for cfg, a, b, alleq in non: print('       ', cfg, 'flat:', a, 'with sum != 0:', b, 'all of these have all signs equal:', alleq)
print('(4) structures of 7 (sizes of the full group; R):')
for r in (8, 10):
    print('    r=%d:' % r, '; '.join('%s;%d' % (sz, r - tot) for tot in range(7, r + 1) for sz in parts(tot, 7)))
# (5) the rows of Theorem 5, in 512ths
U = 512
rows = {
 (10,): (0, 0), (9, 1): (0, 0),
 (8, 2): (0, Fr(1, 2) * (beta[8] - c(8))),
 (7, 3): (0, E3[7] * Fr(1, 4) / 2 + (Fr(3, 64) + Fr(1, 64)) * Fr(1, 4)),
 (6, 4): (0, c(4) * (beta[6] - c(6))),
 (5, 5): (0, E3[5] ** 2 / 2 + Fr(1, 16) ** 2 / 2 + E3[5] * Fr(1, 16)),
 (8, 1, 1): (Fr(1, 2) * Fr(13, 256), 0), (7, 2, 1): (0, 0),
 (6, 3, 1): (P(3, 1) * Fr(1, 16), 0),
 (5, 4, 1): (Fr(1, 16) * P(5, 1), 0),
 (6, 2, 2): (2 * P(6, 2) * P(2, 2) ** 2, Fr(1, 4) * (beta[6] - c(6))),
 (5, 3, 2): (Fr(1, 16) * Fr(1, 8), Fr(1, 2) * Fr(1, 4) * E3[5] / 2 + Fr(1, 2) * Fr(1, 4) * Fr(1, 16)),
 (4, 4, 2): (2 * P(4, 2) ** 2 * P(2, 2), 0),
 (4, 3, 3): (Fr(1, 16) * Fr(3, 8), c(4) * Fr(1, 16) * Fr(1, 2)),
}
text = {(10,): 1, (9, 1): 1, (8, 2): 9, (7, 3): 19, (6, 4): 7, (5, 5): 17, (8, 1, 1): 14, (7, 2, 1): 1, (6, 3, 1): 13,
        (5, 4, 1): 11, (6, 2, 2): 20, (5, 3, 2): 15, (4, 4, 2): 17, (4, 3, 3): 19}
allp = [p for k in (1, 2, 3) for p in parts(10, k)]
print('(5) partitions of 10 into at most three parts:', len(allp), sorted(allp) == sorted(rows))
for p in allp:
    a, b = rows[p]; tot = 1 + a * U + b * U
    print('    %-10s II: %-5s III: %-5s with N\' 1: %-4s text: %-3s %s' % (p, a * U, b * U, tot, text[p], 'EQUAL' if tot == text[p] else 'DIFFERENT'))
print('    largest:', max(1 + (a + b) * U for a, b in rows.values()), ' c(10) =', c(10), ' bound:', c(10) + Fr(20, 512), '= 73/256:', c(10) + Fr(20, 512) == Fr(73, 256))
