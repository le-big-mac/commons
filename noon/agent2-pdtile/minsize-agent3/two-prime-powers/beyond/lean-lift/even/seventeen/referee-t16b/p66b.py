# Second look.  Statement 66+ clause by clause: the number of pairs (eta, eta') bad at one common divisor, not both of
# sum 0, by whether O, O' are empty and whether the two split levels are equal.  Generator and counting as in p66.py.
# usage: p66b.py SEED SECONDS
import sys, time, random, itertools
sys.path.insert(0, '/home/agent3/lean/lift-check/even/seventeen/referee-t16b')
import rfcore as rc
import numpy as np

seed, secs = int(sys.argv[1]), float(sys.argv[2])
rng = random.Random(seed)
t0 = time.time()
full6 = np.array(list(itertools.product([1, -1], repeat=6)), dtype=np.int64)
zero = full6.sum(axis=1) == 0
both0 = np.outer(zero, zero)
def badsets(A, n):
    out = {}
    a = np.array(A, dtype=np.int64)
    for d in rc.divisors(n):
        if d == 1: out[d] = zero
        else: out[d] = ~(full6 @ rc.remtable(d)[a % d]).any(axis=1)
    return out
def split_of(A, n):
    j = 1
    while n % 3 ** j == 0:
        cl = {}
        for b in A: cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1: return j, tuple(sorted(cl.values(), reverse=True))
        j += 1
    return None, (6,)
SHAPES = [(2, 2, 2), (4, 1, 1), (3, 3), (4, 2), (6,), (5, 1), (3, 2, 1), (2, 2, 2), (4, 1, 1), (3, 3)]
def six(n):
    """six elements of Z_n built down the 3-tree: a class, then a split shape at a random level, then lifts from pools; residues at the other primes from a pool"""
    a3 = 0
    while n % 3 ** (a3 + 1) == 0: a3 += 1
    m = n // 3 ** a3
    jsplit = rng.randint(1, a3)
    base = rng.randrange(3 ** (jsplit - 1)) if jsplit > 1 else 0
    shape = rng.choice(SHAPES)
    digs = rng.sample(range(3), len(shape))
    els = []
    for dgt, size in zip(digs, shape):
        els += [base + dgt * 3 ** (jsplit - 1)] * size
    # deeper levels
    for lev in range(jsplit + 1, a3 + 1):
        mode = rng.random()
        pool = rng.sample(range(3), rng.randint(1, 3))
        if mode < 0.5:
            d = {}
            els = [e + d.setdefault(e, rng.choice(pool)) * 3 ** (lev - 1) for e in els]      # equal elements stay equal
        else:
            els = [e + rng.choice(pool) * 3 ** (lev - 1) for e in els]
    if m > 1:
        pool = rng.sample(range(m), rng.randint(1, min(m, 4)))
        mode = rng.random()
        out = []
        d = {}
        for e in els:
            r = d.setdefault(e, rng.choice(pool)) if mode < 0.6 else rng.choice(pool)
            x = next(y for y in range(e, n, 3 ** a3) if y % m == r)
            out.append(x)
        els = out
    return els
count = 0; best = {}; fails = 0
def lev(j): return j if j is not None else 10 ** 6
while time.time() - t0 < secs:
    n = rng.choice([27, 81, 81, 243, 135, 405, 189, 45, 729])
    K = six(n); K2 = six(n)
    a = badsets(K, n); b = badsets(K2, n)
    M = np.zeros((64, 64), dtype=bool)
    Oa = np.zeros(64, dtype=bool); Ob = np.zeros(64, dtype=bool)
    for d in a:
        Oa |= a[d] & ~zero; Ob |= b[d] & ~zero
        if a[d].any() and b[d].any():
            M |= np.outer(a[d], b[d])
    M &= ~both0
    c = int(M.sum()); count += 1
    j1, s1 = split_of(K, n); j2, s2 = split_of(K2, n)
    if lev(j1) > lev(j2): (j1, s1, Oa), (j2, s2, Ob) = (j2, s2, Ob), (j1, s1, Oa)      # K is the class with the lower level
    ne = int(Oa.any()) + int(Ob.any())
    key = ('both O, O\' non-empty' if ne == 2 else 'exactly one of O, O\' non-empty' if ne == 1 else 'O, O\' empty',
           'equal levels' if lev(j1) == lev(j2) else 'different levels')
    cur = best.get(key, (0, -1, None))
    best[key] = (cur[0] + 1, max(cur[1], c), (s1 if c > cur[1] else cur[2]))
    # the clauses of Statement 66+ as the proof under it gives them
    ok = c <= 56 and (ne == 2 or c <= 40) and (not (ne == 2 and lev(j1) == lev(j2)) or c <= 36) and (c < 56 or (ne == 2 and lev(j1) < lev(j2) and s1 == (2, 2, 2)))
    wide = (lev(j1) != lev(j2)) or c <= 36           # the clause as worded: at most 36 whenever the levels are equal
    if not ok or not wide:
        fails += 1; print('FAILURE', 'proved clauses' if not ok else 'the wide clause', n, K, K2, c, flush=True)
print('pairs of multisets of six elements:', count, 'in', round(time.time() - t0), 's; failures', fails)
print('by (emptiness, levels): number of pairs of multisets, largest number of pairs of signings, 3-split of the lower class at the largest:')
for k in sorted(best): print('  ', k, best[k])
