# nsbcount.py -- second look at Remark A10 (2): d = 35, even m, NSB(5, 1) or NSB(7, 1), n_35 > 0  =>  m >= 20.
# (A) Every signing of every multiset, from the definition (X^b modulo Phi_d): multisets of Z_35 with
#     10 to 18 elements (even) in which the five classes modulo 5, or the seven modulo 7, all hold even
#     numbers: is some signing bad at 35 and at no proper divisor?  And the cross with pairs at 20 elements.
# (B) By the additive form only (no parity argument): all whole f (5 numbers), g (7 numbers) with
#     sum |f_i + g_x| <= 20, f and g not constant: the least number of elements under each condition.
# Usage: nsbcount.py SECONDS
import sys, time, random
import numpy as np

t0 = time.time()
BUDGET = float(sys.argv[1])
rng = random.Random(2026)


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert not any(num)
    return q


PHI = {}


def cyclo(d):
    if d not in PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0:
                num = polydiv_exact(num, cyclo(e))
        PHI[d] = num
    return PHI[d]


def xpow_table(d):
    phi = cyclo(d)
    deg = len(phi) - 1
    rows = []
    v = [1] + [0] * (deg - 1)
    for b in range(d):
        rows.append(v[:])
        w = [0] + v
        top = w[deg]
        if top:
            for j in range(deg + 1):
                w[j] -= top * phi[j]
        v = w[:deg]
    return np.array(rows, dtype=np.float32)


TAB = {d: xpow_table(d) for d in (1, 5, 7, 35)}
SG = {}


def signs(m):
    if m not in SG:
        idx = np.arange(2 ** m, dtype=np.int64)[:, None]
        SG.clear()
        SG[m] = (1 - 2 * ((idx >> np.arange(m)[None, :]) & 1)).astype(np.float32)
    return SG[m]


def n35(B):
    """(number of signings bad at 35 and at no proper divisor, number bad at 35)"""
    S = signs(len(B))
    bad = {}
    for d in (1, 5, 7, 35):
        bad[d] = ~(S @ TAB[d][[b % d for b in B], :]).any(axis=1)
    return int((bad[35] & ~bad[1] & ~bad[5] & ~bad[7]).sum()), int(bad[35].sum())


def nsb(B, p):
    cnt = [0] * p
    for b in B:
        cnt[b % p] += 1
    return len(set(c % 2 for c in cnt)) == 1


def crt(i, x):
    return next(y for y in range(35) if y % 5 == i and y % 7 == x)


# ---------------------------------------------------------------- (A)
cross = [7 * t % 35 for t in range(1, 5)] + [5 * t % 35 for t in range(1, 7)]
E20 = cross + cross
a, b = n35(E20)
print('the cross of Z_35 without 0, every element twice (20 elements): NSB(5,1) %s, NSB(7,1) %s, n_35 = %d (bad at 35: %d)'
      % (nsb(E20, 5), nsb(E20, 7), a, b))
assert nsb(E20, 5) and nsb(E20, 7) and a > 0

stat = dict(tested=0, nsb5=0, nsb7=0, both=0, with_signing=0, bad35_some=0)
by_m = {}
seen = set()


def test(B):
    key = tuple(sorted(B))
    if key in seen:
        return
    seen.add(key)
    m = len(B)
    assert m % 2 == 0 and m <= 18
    f5, f7 = nsb(B, 5), nsb(B, 7)
    assert f5 or f7
    a, b = n35(B)
    stat['tested'] += 1
    stat['nsb5'] += f5
    stat['nsb7'] += f7
    stat['both'] += (f5 and f7)
    stat['bad35_some'] += (b > 0)
    by_m[m] = by_m.get(m, 0) + 1
    if a > 0:
        stat['with_signing'] += 1
        print('COUNTEREXAMPLE', key, a)


# neighbours of the 20-element example: a pair taken out; two elements taken out; one element moved
for i in range(10):
    Bm = E20[:]
    Bm.remove(cross[i]); Bm.remove(cross[i])
    test(Bm)
for i in range(10):
    for j in range(i + 1, 10):
        Bm = E20[:]
        Bm.remove(cross[i]); Bm.remove(cross[j])
        if nsb(Bm, 5) or nsb(Bm, 7):
            test(Bm)


def repair(B, p):
    """move elements between classes modulo p (keeping the other residue) until every class is even"""
    q = 35 // p
    B = B[:]
    for _ in range(40):
        cnt = [0] * p
        for b in B:
            cnt[b % p] += 1
        odd = [i for i in range(p) if cnt[i] % 2]
        if not odd:
            return B
        if len(odd) < 2:
            return None
        i, j = rng.sample(odd, 2)
        k = rng.choice([t for t in range(len(B)) if B[t] % p == i])
        other = B[k] % q
        B[k] = next(y for y in range(35) if y % p == j and y % q == other)
    return None


kinds = 0
while time.time() - t0 < BUDGET:
    m = rng.choice([10, 12, 14, 16, 18, 18, 18, 16])
    kind = rng.randrange(6)
    if kind == 0:      # from the cross, with repetitions
        B = [rng.choice(cross) for _ in range(m)]
    elif kind == 1:    # singles on the cross and pairs
        B = rng.sample(cross, rng.randrange(4, 11))
        while len(B) < m:
            x = rng.choice(cross + [rng.randrange(35)])
            B += [x, x]
        B = B[:m]
    elif kind == 2:    # a whole row and a whole column, thinned or doubled
        i, x = rng.randrange(5), rng.randrange(7)
        B = [crt(i, y) for y in range(7)] + [crt(j, x) for j in range(5)]
        rng.shuffle(B)
        B = B[:m] if len(B) >= m else B + [rng.choice(B) for _ in range(m - len(B))]
    elif kind == 3:    # an additive pattern s = f_i + g_x with small f, g, and |s| elements at each place
        f = [rng.choice([-2, -1, 0, 0, 0, 1, 2]) for _ in range(5)]
        g = [rng.choice([-1, 0, 0, 0, 1]) for _ in range(7)]
        B = []
        for i in range(5):
            for x in range(7):
                B += [crt(i, x)] * abs(f[i] + g[x])
        if len(B) > m or len(B) < 6:
            continue
        while len(B) < m:
            y = rng.randrange(35)
            B += [y, y]
        B = B[:m]
    elif kind == 4:    # few residues
        pool = [rng.randrange(35) for _ in range(rng.choice([4, 6, 8, 10, 12]))]
        B = [rng.choice(pool) for _ in range(m)]
    else:
        B = [rng.randrange(35) for _ in range(m)]
    if len(B) != m:
        continue
    for p in (5, 7):
        Br = B if nsb(B, p) else repair(B, p)
        if Br is not None and len(Br) == m and nsb(Br, p):
            test(Br)
print('(A) multisets of Z_35 with 10 to 18 elements (even) and NSB(5,1) or NSB(7,1), all different:', stat, ' by size:', dict(sorted(by_m.items())))
print('    with a signing bad at 35 and at no proper divisor:', stat['with_signing'])

# ---------------------------------------------------------------- (B)
# f = (0, f_1..f_4) after a shift; row 0 costs sum |g_x| <= M, so g runs over the sorted 7-tuples with
# sum |g_x| <= M; every other row costs c(v) = sum_x |v + g_x|.
M = 20
best = {}
count_g = 0


def gens(k, lo, left):
    """nondecreasing k-tuples of whole numbers >= lo with sum of absolute values <= left"""
    if k == 0:
        yield ()
        return
    v = lo
    while True:
        if abs(v) > left:
            if v > 0:
                break
            v += 1
            continue
        for rest in gens(k - 1, v, left - abs(v)):
            yield (v,) + rest
        v += 1


def record(name, m, f, g):
    if name not in best or m < best[name][0]:
        best[name] = [m, 1, (f, g)]
    elif m == best[name][0]:
        best[name][1] += 1


for g in gens(7, -M, M):
    count_g += 1
    c0 = sum(abs(x) for x in g)
    gconst = (g[0] == g[-1])
    if gconst:
        continue
    sg = sum(g)
    cost = {}
    for v in range(-M, M + 1):
        c = sum(abs(v + x) for x in g)
        if c <= M - c0:
            cost[v] = c
    vals = sorted(cost)
    # multisets of four values
    n = len(vals)
    for i1 in range(n):
        for i2 in range(i1, n):
            for i3 in range(i2, n):
                for i4 in range(i3, n):
                    f = (0, vals[i1], vals[i2], vals[i3], vals[i4])
                    m = c0 + cost[f[1]] + cost[f[2]] + cost[f[3]] + cost[f[4]]
                    if m > M or m % 2:
                        continue
                    if f[1] == 0 and f[4] == 0:
                        continue          # f constant
                    sf = sum(f)
                    total = 7 * sf + 5 * sg
                    rows_even = all((x + sg) % 2 == 0 for x in f)
                    cols_even = all((sf + x) % 2 == 0 for x in g)
                    record('no condition on parities', m, f, g)
                    if total != 0:
                        record('sum not 0', m, f, g)
                    if rows_even:
                        record('NSB(5,1)', m, f, g)
                        if total != 0:
                            record('NSB(5,1), sum not 0', m, f, g)
                    if cols_even:
                        record('NSB(7,1)', m, f, g)
                        if total != 0:
                            record('NSB(7,1), sum not 0', m, f, g)
print('(B) additive patterns s = f_i + g_x on 5 x 7 with f, g not constant and sum |s| <= %d (even), %d tuples g run through:' % (M, count_g))
for name in sorted(best):
    print('    %-26s least number of elements %d  (%d patterns up to order; one: f = %s, g = %s)' % (name, best[name][0], best[name][1], best[name][2][0], best[name][2][1]))
for name in ('NSB(5,1)', 'NSB(7,1)', 'NSB(5,1), sum not 0', 'NSB(7,1), sum not 0'):
    if name not in best:
        print('    %-26s none with at most %d elements' % (name, M))
print('done %.1f s' % (time.time() - t0))
