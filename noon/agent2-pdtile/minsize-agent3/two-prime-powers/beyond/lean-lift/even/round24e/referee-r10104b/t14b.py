# Lemma S10104+ on multisets A of fourteen elements with a marked sub-multiset Z of four (A = X u Z), moduli prime to 3:
# N'(A) and N_5(A) from the definitions (N_5 = bad at 5^(i_1), i_1 the first live level of 5, outside F_0),
# every marking of Z. ASSERTED for every (A, Z): |N'| <= 34; |N_5| <= 32; every signing of N_5 has sum +-10;
# if N_5 is not empty: every signing of N' outside N_5 has fourteen equal signs, at most 12 signings of N_5 have
# weight 252, Wt <= 7464; if N_5 is empty: |N'| <= 30 and Wt <= 7560.
import sys, random, time, itertools
import numpy as np
from math import comb
from rfb import *
W10 = {t: comb(10, (10 + t) // 2) for t in (-4, -2, 0, 2, 4)}
WARR = np.array([W10[t] for t in (-4, -2, 0, 2, 4)])
SUBS = np.array(list(itertools.combinations(range(14), 4)))

stats = {}
def record(kind, key, val, A, n, z):
    k = (kind, key)
    if k not in stats or val > stats[k][0]:
        stats[k] = (val, list(A), n, list(z))

def run(A, n, kind):
    m = 14
    st = sumtab(m)
    F0 = st == 0
    N = np.zeros(1 << m, dtype=bool)
    for e in divisors(n):
        N |= bad_direct(A, e)
    NP = N & ~F0
    ll = live_levels(A, n, 5)
    N5 = (bad_direct(A, 5 ** ll[0]) & ~F0) if ll else np.zeros(1 << m, dtype=bool)
    idx = np.nonzero(NP)[0]
    n_np = len(idx)
    n5 = int(N5.sum())
    assert n_np <= 34, (A, n)
    assert n5 <= 32, (A, n)
    i5 = np.nonzero(N5)[0]
    assert (np.abs(st[i5]) == 10).all(), ('N_5 with a sum other than +-10', A, n)
    if n5 > 0:
        rest = NP & ~N5
        rest[0] = False; rest[(1 << m) - 1] = False
        assert not rest.any(), ('N_5 not empty and N\' has more than N_5 and equal signs', A, n)
    else:
        assert n_np <= 30, (A, n)
    record(kind, 'N\' (N_5 %s)' % ('not empty' if n5 else 'empty'), n_np, A, n, [])
    record(kind, 'N_5', n5, A, n, [])
    if n_np == 0:
        return n_np, n5
    S = signs(m)[idx].astype(np.int32)          # k x 14
    in5 = N5[idx]
    # markings: only different multisets Z
    seen = set()
    Aarr = np.array(A)
    for z in SUBS:
        key = tuple(sorted(Aarr[z].tolist()))
        if key in seen:
            continue
        seen.add(key)
        tau = -S[:, z].sum(axis=1)
        w = WARR[(tau + 4) // 2]
        Wt = int(w.sum())
        k252 = int(((tau == 0) & in5).sum())
        if n5 > 0:
            assert k252 <= 12, (A, n, z)
            assert Wt <= 7464, (A, n, z, Wt)
            record(kind, 'Wt, N_5 not empty', Wt, A, n, z)
            record(kind, 'weight-252 signings in N_5', k252, A, n, z)
            record(kind, 'weight of N_5 alone', int(w[in5].sum()), A, n, z)
        else:
            assert Wt <= 7560, (A, n, z, Wt)
            record(kind, 'Wt, N_5 empty', Wt, A, n, z)
    return n_np, n5

def crt(res, mods):
    n = 1
    for q in mods: n *= q
    x = 0
    for r, q in zip(res, mods):
        Mq = n // q
        x += r * Mq * pow(Mq, -1, q)
    return x % n

def parts_upto(total, k, mx=None):
    if mx is None: mx = total
    if k == 0:
        if total == 0: yield ()
        return
    for a in range(min(total, mx), -1, -1):
        for rest in parts_upto(total - a, k - 1, a):
            yield (a,) + rest

t0 = time.time()
cnt = {}
# (A) every multiset of fourteen elements of Z_5 (class sizes: partitions into at most five parts)
for p in parts_upto(14, 5):
    A = [c for c, k in enumerate(p) for _ in range(k)]
    run(A, 5, 'Z_5, all')
    cnt['Z_5, all'] = cnt.get('Z_5, all', 0) + 1
# (B) Z_25: the structures of T14's list at the second level, and all multisets with two classes modulo 5 occupied, both parts given by lists of sizes
def lay25(groups):
    # groups: list of (class modulo 5, sizes over the five digits)
    A = []
    for g, sizes in groups:
        for dgt, k in enumerate(sizes):
            A += [g + 5 * dgt] * k
    return A
listed = [
 [(0, (4,4,2,2,2))], [(0, (6,2,2,2,2))],
 [(0, (5,1,1,1,1)), (1, (1,1,1,1,1))],
 [(0, (3,1,1,1,1)), (1, (3,1,1,1,1))],
 [(0, (3,3,1,1,1)), (1, (1,1,1,1,1))],
 [(0, (4,2,2,2,2)), (1, (2,0,0,0,0))],
 [(0, (3,1,1,1,1)), (1, (1,1,1,1,1)), (2, (2,0,0,0,0))],
 [(0, (2,2,2,2,2)), (1, (4,0,0,0,0))], [(0, (2,2,2,2,2)), (1, (2,2,0,0,0))], [(0, (2,2,2,2,2)), (1, (2,0,0,0,0)), (2, (2,0,0,0,0))],
 [(0, (2,2,2,2,2)), (1, (3,1,0,0,0))], [(0, (2,2,2,2,2)), (1, (1,1,1,1,0))], [(0, (2,2,2,2,2)), (1, (1,1,0,0,0)), (2, (1,1,0,0,0))],
 [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (4,0,0,0,0))], [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (2,2,0,0,0))],
 [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (2,0,0,0,0)), (3, (2,0,0,0,0))], [(0, (1,1,1,1,1)), (1, (1,1,1,1,1)), (2, (1,1,1,1,0))],
]
for g in listed:
    A = lay25(g)
    assert len(A) == 14
    run(A, 25, 'Z_25, listed structures')
    cnt['Z_25, listed structures'] = cnt.get('Z_25, listed structures', 0) + 1
# all multisets of Z_25 in two classes modulo 5 (a + b = 14), each class by a list of sizes over its digits
for a in range(7, 15):
    b = 14 - a
    for pa in parts_upto(a, 5):
        for pb in parts_upto(b, 5):
            if a == b and pb > pa:
                continue
            A = lay25([(0, pa), (1, pb)])
            run(A, 25, 'Z_25, two classes modulo 5, all lists of sizes')
            cnt['Z_25, two classes modulo 5, all lists of sizes'] = cnt.get('Z_25, two classes modulo 5, all lists of sizes', 0) + 1
print('after (A), (B): %.0f s' % (time.time() - t0), flush=True)
# (C) random structured multisets on moduli with 5 or 25 and 7, 11
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
budget = float(sys.argv[2]) if len(sys.argv) > 2 else 240.0
menu5 = [(4,4,2,2,2), (6,2,2,2,2), (14,), (10,4), (10,2,2), (8,2,2,2), (6,4,4), (12,2), (5,5,4), (3,3,3,3,2), (10,1,1,1,1), (6,3,2,2,1), (4,4,4,2)]
menu7 = [(2,2,2,2,2,2,2), (14,), (8,1,1,1,1,1,1), (5,4,1,1,1,1,1), (6,3,1,1,1,1,1), (4,2,2,2,2,1,1), (7,7), (6,2,2,1,1,1,1), (3,3,2,2,2,1,1), (4,4,2,1,1,1,1), (10,4), (12,2)]
menu11 = [(4,1,1,1,1,1,1,1,1,1,1), (14,), (2,2,2,2,2,2,2), (3,2,1,1,1,1,1,1,1,1,1), (7,7), (10,4)]
def lay(sizes, p, pairs):
    classes = list(range(p)); random.shuffle(classes)
    r = [classes[c] for c, k in enumerate(sizes) for _ in range(k)]
    if not pairs:
        random.shuffle(r)
    return r
tC = time.time()
while time.time() - tC < budget:
    n = random.choice([125, 125, 875, 1375, 175, 6125, 625])
    f = factor(n)
    res = []; mods = []
    for p, k in f.items():
        menu = {5: menu5, 7: menu7, 11: menu11}[p]
        sizes = random.choice(menu)
        r = lay(sizes, p, random.random() < 0.6)
        for lev in range(1, k):
            # second level: digits; spread one class as a full group, or random digits, or none
            mode = random.random()
            dg = [0] * 14
            if mode < 0.4:
                c0 = random.choice(r)
                j = 0
                for i in range(14):
                    if r[i] == c0:
                        dg[i] = j % p; j += 1
            elif mode < 0.7:
                dg = [random.randrange(p) for _ in range(14)]
            r = [a + p ** lev * b for a, b in zip(r, dg)]
        res.append(r); mods.append(p ** k)
    A = [crt([res[t][i] for t in range(len(mods))], mods) for i in range(14)]
    kind = 'random structures on Z_%d' % n
    run(A, n, kind)
    cnt[kind] = cnt.get(kind, 0) + 1
print('multisets by family:')
for k in sorted(cnt):
    print('  %s: %d' % (k, cnt[k]))
print('largest values met (family; what; value; a multiset; modulus; Z by positions):')
for k in sorted(stats):
    v = stats[k]
    print('  %s; %s: %d; A = %s on Z_%d; Z at %s' % (k[0], k[1], v[0], v[1], v[2], v[3]))
tot = {}
for (kind, key), v in stats.items():
    tot[key] = max(tot.get(key, 0), v[0])
print('over all families:', ', '.join('%s: %d' % (k, tot[k]) for k in sorted(tot)))
print('no assertion failed; seconds %.0f' % (time.time() - t0))
