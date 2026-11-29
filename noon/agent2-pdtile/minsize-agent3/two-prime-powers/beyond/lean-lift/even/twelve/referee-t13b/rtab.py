"""Referee (part b): the constants, from the texts' definitions, exact fractions.  No code of the author's is imported."""
from fractions import Fraction as F
from math import comb
from itertools import product, combinations

def c(r): return F(comb(r, r // 2), 2 ** r) if r % 2 == 0 else F(0)
def P(r, v):
    if abs(v) > r or (r + v) % 2: return F(0)
    return F(comb(r, (r + v) // 2), 2 ** r)

def parts(total, k, mx=None):
    """partitions of total into exactly k positive parts, largest first"""
    if mx is None: mx = total
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(mx, total - k + 1), 0, -1):
        for rest in parts(total - a, k - 1, a): yield (a,) + rest

# ---- E3 by the recursion of the third text, section 2
E3 = {1: F(0), 2: F(0)}
def term(s):
    s = tuple(s)
    if len(s) == 1: return F(0)
    if len(s) == 2:
        a, b = s
        if a in (3, 5) and b in (3, 5): return E3[a] * E3[b] / 2
        return c(a) * E3[b] + c(b) * E3[a] + E3[a] * E3[b]
    g = sum(P(s[0], v) * P(s[1], v) * P(s[2], v) for v in range(-40, 41) if v != 0)
    pr = F(1); pc = F(1)
    for r in s: pr *= c(r) + E3[r]; pc *= c(r)
    return g + pr - pc
for m in range(3, 17):
    E3[m] = max(term(s) for k in (2, 3) for s in parts(m, k))
printed = [F(1, 4), 0, F(3, 16), F(1, 32), F(5, 32), F(1, 32), F(35, 256), F(5, 128), F(63, 512), F(9, 256), F(231, 2048),
           F(309, 8192), F(429, 4096), F(297, 8192)]
print('E3(3..16) recomputed:', [str(E3[m]) for m in range(3, 17)])
print('equal to the third text\'s printed values:', [E3[m] for m in range(3, 17)] == printed)

print('\nterms of Proposition 3 for thirteen elements by 3-split, signings of 8192:')
rows = sorted(((term(s) * 8192, s) for k in (1, 2, 3) for s in parts(13, k)), reverse=True)
for t, s in rows: print('  ', s, t)
print('number of 3-splits:', len(rows), ' largest other than (11,1,1):', max(t for t, s in rows if s != (11, 1, 1)))

# ---- Theorem 6 and Remark 6.1 of the third text, recomputed from Proposition 5's lambda
def lam(sizes, R, BB, m):
    q = len(sizes)
    om = F(1) if R == 0 else F(0) if R == 1 else F(1, 2)
    k = sum(1 for r in sizes if r == 1)
    if k >= 1:
        f = F(1, 2 ** (k - 1))
        for r in sizes:
            if r >= 2: f *= BB[r + 1]
        return f * om
    # no single element: least over the ways to choose floor(q/2) disjoint pairs of subclasses
    best = None
    idx = list(range(q))
    def pairings(rem, need):
        if need == 0: yield []; return
        for i, j in combinations(rem, 2):
            rest = [t for t in rem if t not in (i, j)]
            for pr in pairings(rest, need - 1): yield [(i, j)] + pr
    for pr in pairings(idx, q // 2):
        v = F(1)
        for i, j in pr: v *= BB[sizes[i] + sizes[j]]
        if best is None or v < best: best = v
    if q == 5:
        if tuple(sizes) == (2, 2, 2, 2, 2): best = F(2, 1024) if R == 0 else F(34, 1024)
        if tuple(sizes) == (4, 2, 2, 2, 2) and R == 0: best = F(2, 1024) + (BB[6] - c(6)) / 8
        if tuple(sizes) == (3, 3, 2, 2, 2): best = min(best, BB[5] ** 2 / 2)
    return best * om
def psi(q, m, BB):
    return max(lam(s, R, BB, m) for R in range(0, m - q + 1) for s in parts(m - R, q))
BB6 = {1: F(0), 2: F(1, 2)}; R61 = {}
for m in range(3, 13):
    s1 = sum(((m - 1) // (q - 1)) * psi(q, m, BB6) for q in (5, 7, 11) if q <= m)
    s2 = sum(psi(q, m, BB6) for q in (5, 7, 11) if q <= m)
    BB6[m] = c(m) + E3[m] + s1; R61[m] = c(m) + E3[m] + s2
print('\nTheorem 6 of the third text, BB(3..12) recomputed:', [str(BB6[m]) for m in range(3, 13)])
print('Remark 6.1 (each prime once), m = 9..12 recomputed:', [str(R61[m]) for m in range(9, 13)])

# ---- the numbers BB used by Lemma F
BB = {1: F(0), 2: F(1, 2), 3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128),
      9: F(25, 128), 10: F(83, 256), 11: F(235, 1024), 12: F(615, 2048)}
print('BB(r) <= 1/2 for all r < 13:', all(BB[r] <= F(1, 2) for r in range(1, 13)))
print('\nProposition 5 AS IT STANDS for thirteen elements (signings of 8192), by prime:')
for q in (5, 7, 11, 13):
    out = []
    for R in range(0, 13 - q + 1):
        for s in parts(13 - R, q): out.append((lam(s, R, BB, 13) * 8192, s, R))
    out.sort(reverse=True)
    print(' q = %d: %d structures (%d without a single element)' % (q, len(out), sum(1 for t, s, R in out if 1 not in s)))
    print('   with a single element, the largest:', [(str(t), s, R) for t, s, R in out if 1 in s][:8])
    print('   without a single element (Proposition 5 as printed):', [(str(t), s, R) for t, s, R in out if 1 not in s])
    if q == 5:
        allq5 = out

# ---- Lemma F's own events for the structures of 5 without a single element, counted over all 8192 signings
# (f1): two subclasses of two have equal sums.  (f2): a subclass T of three and one P of two: sigma(T) - sigma(P) in {3,-3,5,-5}.
# (f2s) [the referee's sharper form]: sigma(T) - sigma(P) in {3,-3}.  Outside elements: share 1/2 (R >= 2), 0 (R = 1).
def count_event(sizes, allowed, seven=None):
    pos = []; t = 0
    for r in sizes: pos.append(range(t, t + r)); t += r
    n = t; cnt = 0
    for e in product((1, -1), repeat=n):
        sg = [sum(e[i] for i in rg) for rg in pos]
        ok = True
        for i in range(len(sizes)):
            for j in range(len(sizes)):
                if sizes[i] == 2 and sizes[j] == 2 and sg[i] != sg[j]: ok = False
                if sizes[i] == 3 and sizes[j] == 2 and (sg[i] - sg[j]) not in allowed: ok = False
                if seven is not None and sizes[i] == 5 and sizes[j] == 2 and (sg[i] - sg[j]) not in seven: ok = False
        if ok: cnt += 1
    return F(cnt, 2 ** n)
print('\nLemma F, structures of 5 without a single element: the share of the event built from (f1), (f2), times 8192, times omega(R):')
for s, R in (((4, 3, 2, 2, 2), 0), ((3, 3, 3, 2, 2), 0), ((3, 2, 2, 2, 2), 2), ((2, 2, 2, 2, 2), 3)):
    om = F(1) if R == 0 else F(1, 2)
    print('  ', s, R, ' with (f2) as in the text:', count_event(s, (3, -3, 5, -5)) * om * 8192,
          '  with sigma(T) - sigma(P) = +-3 only:', count_event(s, (3, -3)) * om * 8192)
print('   (5,2,2,2,2), 0: beta(7)/8 =', BB[7] / 8 * 8192, '; with E3(7)/8 =', E3[7] / 8 * 8192,
      '; by sums alone (pairs equal, sigma(T0) - sigma(pair) = +-3):', count_event((5, 2, 2, 2, 2), (), (3, -3)) * 8192)
print('   second level of 5 under ((5,2,2,2,2);0): (1/16)*(1/2)^4 * 8192 =', F(1, 16) * F(1, 16) * 8192)
print('\nsum of Theorem 1, first half: 756 + 384 + 78 + 6 + 2 =', 756 + 384 + 78 + 6 + 2)
