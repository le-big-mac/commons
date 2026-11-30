# Second look, Remark E864'' (b): pairs (eta, eta') of bad signings of a class of eight C and a class of six K,
# both bad at one common divisor, not both of sum 0 (T16's Remark P86').  From the definition, with rc.py.
# ASSERTED: at most 208 pairs; more than 204 only if C has 3-split (4,2,2), K splits at a deeper level, and both
# have a bad signing outside their F_0.
# usage: p86.py MODULUS SEED SECONDS
import sys, time, random
import numpy as np
import rc

n = int(sys.argv[1]); seed = int(sys.argv[2]); secs = float(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
a3 = rc.vp(n, 3)
rest = n // 3 ** a3
divs = rc.divisors(n)
SC = rc.signs(8); SK = rc.signs(6)
s0C = SC.sum(axis=1) == 0; s0K = SK.sum(axis=1) == 0
both0 = np.outer(s0C, s0K)

def split(A):
    for j in range(1, a3 + 1):
        cl = {}
        for b in A:
            cl[b % 3 ** j] = cl.get(b % 3 ** j, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)), j
    return (len(A),), 99

def tree(k, level, base):
    """k elements with 3-adic digits from 'level' on, random splits biased to few classes"""
    if level > a3 or k == 0:
        return [base] * k
    r = rnd.random()
    if k == 1 or r < 0.35:
        d = rnd.randrange(3)
        return tree(k, level + 1, base + d * 3 ** (level - 1))
    if r < 0.7:
        a = rnd.choice([x for x in (k // 2, k - 2, 2, 1, k - 1, 3) if 0 < x < k])
        parts = [a, k - a]
    else:
        if k >= 3:
            a = rnd.choice([x for x in (k // 2, 2, 1, k - 2) if 0 < x < k - 1])
            b = rnd.choice([x for x in ((k - a) // 2, 1, 2) if 0 < x < k - a])
            parts = [a, b, k - a - b]
        else:
            parts = [1, 1]
    ds = rnd.sample(range(3), len(parts))
    out = []
    for d, sz in zip(ds, parts):
        out += tree(sz, level + 1, base + d * 3 ** (level - 1))
    return out

def other(k):
    if rest == 1:
        return [0] * k
    r = rnd.random()
    if r < 0.55:
        return [0] * k
    pool = rnd.sample(range(rest), 2) if r < 0.9 else list(range(rest))
    return [rnd.choice(pool) for _ in range(k)]

def crt(a, b):
    for x in range(a, n, 3 ** a3):
        if x % rest == b:
            return x

stat = {}; over = 0; seen = 0; fails = []
while time.time() - t0 < secs and len(fails) < 10:
    r = rnd.random()
    if r < 0.3:
        # the shape of the 208: (4,2,2) and three pairs deeper, pushed down at random
        C3 = [0, 0, 0, 0, 1, 1, 2, 2]; K3 = [0, 0, 3, 3, 6, 6]
        if a3 >= 3 and rnd.random() < 0.5:
            C3 = [3 * x for x in C3]; K3 = [3 * x for x in K3]
        if rnd.random() < 0.4:
            j = rnd.randrange(8); C3[j] = rnd.randrange(3 ** a3)
        if rnd.random() < 0.4:
            j = rnd.randrange(6); K3[j] = rnd.randrange(3 ** a3)
        C3 = [x % 3 ** a3 for x in C3]; K3 = [x % 3 ** a3 for x in K3]
    else:
        C3 = tree(8, 1, 0); K3 = tree(6, 1, 0)
    oc = other(8); ok = other(6)
    C = [crt(a, b) for a, b in zip(C3, oc)]; K = [crt(a, b) for a, b in zip(K3, ok)]
    bC = rc.bad_masks(C, divs); bK = rc.bad_masks(K, divs)
    M = np.zeros((SC.shape[0], SK.shape[0]), dtype=bool)
    anyC = np.zeros(SC.shape[0], dtype=bool); anyK = np.zeros(SK.shape[0], dtype=bool)
    for d in divs:
        M |= np.outer(bC[d], bK[d])
        anyC |= bC[d]; anyK |= bK[d]
    pairs = 4 * int((M & ~both0).sum())
    O8 = bool(np.any(anyC & ~s0C)); O6 = bool(np.any(anyK & ~s0K))
    sC, j8 = split(C); sK, j6 = split(K)
    seen += 1
    if not (O8 and O6):
        case = 'one of O_8, O_6 empty'
    elif j6 == j8:
        case = 'both not empty, j_6 = j_8'
    elif j6 > j8:
        case = 'both not empty, j_6 > j_8, 3-split of the eight %s' % (sC,)
    else:
        case = 'both not empty, j_6 < j_8'
    stat[case] = max(stat.get(case, 0), pairs)
    if pairs > 204:
        over += 1
        if not (sC == (4, 2, 2) and j6 > j8 and O8 and O6):
            fails.append((pairs, C, K))
    if pairs > 208:
        fails.append(('more than 208', pairs, C, K))
print('p86.py: Z_%d, seed %d, %d pairs of classes, %.0f seconds' % (n, seed, seen, time.time() - t0))
for k in sorted(stat):
    print('   largest number of pairs, %s: %d' % (k, stat[k]))
print('   more than 204 pairs: %d pairs of classes' % over)
print('   FAILURES: %d' % len(fails))
for f in fails[:10]:
    print('   FAIL', f)
