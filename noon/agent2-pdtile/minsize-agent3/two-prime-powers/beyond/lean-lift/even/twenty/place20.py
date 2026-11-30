"""agent3, 30 November 2026.  Twenty elements: every way of placing the ten pairs of the search's twenty on Z_405
(eighteen/lift20.py: pairs at 7, 76, 203, 250, 258, 289, 292, 325, 334, 346; 219030 bad signings of 1048576) into the
classes modulo 7, carried to Z_2835.  On 29 November three random placements with class sizes (4,4,4,2,2,2,2) were
counted (219158, 219190, 219158).  Here: ALL placements of a given kind, counted by a counter for multisets of pairs:
a signing of two equal elements gives the pair the weight -2, 0 (in two ways) or +2, so the signed sum runs over
t in {-1,0,1}^10 with multiplicity 2^(number of zeros).  Whether the sum vanishes at the primitive d-th roots of unity
is TESTED modulo two primes P = 1 (mod 2835) (an element of order d modulo P in the place of the root: necessary for
vanishing, and passed by accident with a chance of about 1/P for each t and d); the best placements are then counted
exactly, from the definition, by recount20.py.  The bad set at the divisors of 405 is the same for every placement.
usage: place20.py KIND   (KIND: 4442222 = the 3150 placements with class sizes (4,4,4,2,2,2,2); all = every partition
of the ten pairs into at most seven classes)"""
import sys, time, itertools
import numpy as np
BASE = [7, 76, 203, 250, 258, 289, 292, 325, 334, 346]; L0, L = 405, 2835; K = len(BASE)
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
PR = []
k = (1 << 30) // L
while len(PR) < 2:
    k += 1
    if is_prime(k * L + 1): PR.append(k * L + 1)
def order_elt(P, d):
    for a in range(2, 200):
        g = pow(a, (P - 1) // d, P)
        if all(pow(g, d // q, P) != 1 for q in (3, 5, 7) if d % q == 0): return g
    raise SystemExit('no element of order %d' % d)
DIV = [d for d in range(1, L + 1) if L % d == 0]
T = np.array(list(itertools.product((-1, 0, 1), repeat=K)), dtype=np.int64)       # 59049 rows
WT = (2 ** (T == 0).sum(axis=1)).astype(np.int64)                                # multiplicity of each row among the 2^20 signings
assert int(WT.sum()) == 1 << 20
G = {(P, d): order_elt(P, d) for P in PR for d in DIV}
def bad_at(B, d):
    out = np.ones(len(T), dtype=bool)
    for P in PR:
        v = np.array([pow(G[(P, d)], b % d, P) for b in B], dtype=np.int64)
        out &= ((T @ v) % P == 0)
    return out
def crt(b, c): return next(x for x in range(b, L, L0) if x % 7 == c)
# the fixed part: the divisors of 405 (the elements modulo 405 are the base's)
FIX = np.zeros(len(T), dtype=bool)
for d in DIV:
    if d % 7: FIX |= bad_at(BASE, d)
base_count = int(WT[FIX].sum()); print('the base on Z_405 by this counter: %d bad signings of %d (eighteen/lift20.out has 219030)' % (base_count, 1 << 20), flush=True)
assert base_count == 219030
D7 = [d for d in DIV if d % 7 == 0]
def count(lab):
    B = [crt(b, c) for b, c in zip(BASE, lab)]; bad = FIX.copy(); by = {}
    for d in D7:
        bd = bad_at(B, d); new = bd & ~bad; by[d] = int(WT[new].sum()); bad |= bd
    return int(WT[bad].sum()), B, {d: c for d, c in by.items() if c}
def partitions(n, maxblocks):
    """restricted growth strings: every partition of n items into at most maxblocks classes, once"""
    def rec(i, lab, used):
        if i == n: yield tuple(lab); return
        for c in range(min(used + 1, maxblocks)):
            lab.append(c); yield from rec(i + 1, lab, max(used, c + 1)); lab.pop()
    yield from rec(0, [], 0)
kind = sys.argv[1]; t0 = time.time(); res = {}; best = (-1, None); n = 0
for lab in partitions(K, 7):
    sizes = tuple(sorted((2 * lab.count(c) for c in set(lab)), reverse=True))
    if kind == '4442222' and sizes != (4, 4, 4, 2, 2, 2, 2): continue
    tot, B, by = count(lab); n += 1
    res.setdefault(sizes, {}).setdefault(tot, 0); res[sizes][tot] += 1
    if tot > best[0]:
        best = (tot, lab); print('   new best %d: classes modulo 7 of the ten pairs %s, sizes %s; on Z_2835: %s; new at divisors with 7 (by least such divisor): %s; %d s' % (tot, list(lab), sizes, sorted(b for b in B for _ in (0, 1)), by, time.time() - t0), flush=True)
print('placements counted: %d; %d s' % (n, time.time() - t0))
for sizes in sorted(res, key=lambda s: -max(res[s])):
    print('sizes %s: %d placements; counts and how many placements have each: %s' % (sizes, sum(res[sizes].values()), sorted(res[sizes].items(), reverse=True)[:8]))
print('the best: %d, classes %s' % best)
