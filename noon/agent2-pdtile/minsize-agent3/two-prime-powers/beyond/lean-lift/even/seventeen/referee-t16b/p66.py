# The 56 pairs of T14's Remark 66 (b'), as the row (6,6,4) uses it: for ANY two multisets K, K' of six elements on
# one odd modulus, the pairs (eta, eta'), eta a bad signing of K, eta' a bad signing of K', both bad at one common
# divisor d (EVERY divisor of the modulus is taken, not only those with 3^(j_0+1) | d), not both of sum 0, number at
# most 56.  Exact (integer remainders modulo Phi_d, all 64 x 64 pairs of signings).  usage: p66.py SEED SECONDS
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
count = 0; fails = 0; big = (-1, None); hist = {}; byn = {}
bycase = {}
while time.time() - t0 < secs:
    n = rng.choice([27, 81, 81, 243, 135, 405, 189, 45, 729])
    K = six(n); K2 = six(n)
    a = badsets(K, n); b = badsets(K2, n)
    M = np.zeros((64, 64), dtype=bool)
    for d in a:
        if a[d].any() and b[d].any():
            M |= np.outer(a[d], b[d])
    M &= ~both0
    c = int(M.sum())
    count += 1; byn[n] = byn.get(n, 0) + 1
    hist[c] = hist.get(c, 0) + 1
    j1, s1 = split_of(K, n); j2, s2 = split_of(K2, n)
    if c > 56:
        fails += 1; print('FAILURE', n, K, K2, c, flush=True)
    if c > big[0]: big = (c, n, K, K2, (j1, s1), (j2, s2))
    if c >= 40:
        key = (c, s1 if (j1 or 0) <= (j2 or 0) else s2, s2 if (j1 or 0) <= (j2 or 0) else s1, 'equal levels' if j1 == j2 else 'different levels')
        bycase[key] = bycase.get(key, 0) + 1
print('pairs of multisets of six elements:', count, 'in', round(time.time() - t0), 's; with more than 56 pairs of signings:', fails)
print('by modulus:', dict(sorted(byn.items())))
print('number of pairs of multisets by the number of pairs of signings:', dict(sorted(hist.items())))
print('largest:', big)
print('counts of 40 or more, by (count, 3-split of the class with the lower split level, of the other, levels):')
for k in sorted(bycase, key=str): print('  ', k, bycase[k])
