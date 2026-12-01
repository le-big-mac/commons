"""R1066: test of Lemma S1066 and of Theorem R1066 on multisets of twenty-two elements with 3-split (10,6,6).
Exact (every signing, every divisor; the counter exactn.py through pieces66.py).
usage: t_s.py FAMILY SEED SECONDS N      FAMILY: both | heavy | rand | s12 | one
ASSERTED for every multiset: (a) |S_X| <= 20 min(n_XY, n_XZ), |S_Y u D| <= 4 n_XY, |S_Z u D| <= 4 n_XZ; n_XY, n_XZ <= 136, n_YZ <= 8;
(b) if X u Y and X u Z are not both large: the one that is not large has n <= 96, and |S'| <= 2848;
(c) if both are large: |S_X| <= FF + 320 and |S'| + |N'(B)| <= 10450;
(d) |S'| + |N'(B)| <= 11054, |III outside F_0 and N'(B)| <= 17104, |E| = 103230, and at most 131388 bad signings outside F_0."""
import sys, time, random, itertools
from math import comb
import numpy as np
from lib66 import *
from pieces66 import pieces
LISTS = [(4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)]
def p(k, s): return comb(k, (k + s) // 2) if abs(s) <= k and (k + s) % 2 == 0 else 0
def FF(kx, ky, kz):
    tot = 0
    for u in (1, -1):
        for u2 in (1, -1):
            pr = 1
            for c in range(5): pr *= sum(p(kx[c], s) * p(ky[c], s - 2 * u) * p(kz[c], s - 2 * u2) for s in range(-kx[c], kx[c] + 1))
            tot += pr
    return tot
def nprime(A, n):
    m = len(A); S = exactn.Signings(m); a = np.zeros(1 << m, bool)
    for d in divisors(n):
        if d % 3 and d > 1: a[S.bad_at(A, d)] = True
    a[S.bad_at(A, 1)] = False
    return int(a.sum())
def group5(A, n):
    """(i, sizes by class modulo 5^i in a fixed order of the residues) if A is one full group at level i of 5, else None"""
    i = 1
    while n % 5 ** i == 0:
        cl = {}
        for b in A: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1:
            return (i, cl) if len(cl) == 5 else None
        i += 1
    return None
def large(A, n):
    g = group5(A, n)
    return g is not None and tuple(sorted(g[1].values(), reverse=True)) in LISTS
def crt(res):
    n = 1; b = 0
    for q, r in res.items():
        while b % q != r % q: b += n
        n *= q
    return b
fam, seed, secs, n = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed); t0 = time.time()
k3 = 0
while n % 3 ** (k3 + 1) == 0: k3 += 1
k5 = 0
while n % 5 ** (k5 + 1) == 0: k5 += 1
rest = n // 3 ** k3 // 5 ** k5
ORD = sorted(set(q for L in LISTS for q in itertools.permutations(L)))
vecs10 = [k for k in itertools.product(range(9), repeat=5) if sum(k) == 10]
BOTH = []
for kx in vecs10:
    opts = [tuple(a - b for a, b in zip(o, kx)) for o in ORD if all(a >= b for a, b in zip(o, kx))]
    BOTH += [(kx, ky, kz) for ky in opts for kz in opts]
def res3(c, size):
    """size residues modulo 3^k3 in the class c modulo 3, with a random tree above (pairs of equal residues likely)"""
    out = []
    pool = [c + 3 * rng.randrange(3 ** (k3 - 1)) for _ in range(rng.randint(1, 3))]
    while len(out) < size:
        b = rng.choice(pool)
        if rng.random() < 0.6:
            lev = rng.randint(1, k3 - 1) if k3 > 1 else 0
            b = (b + 3 ** lev * rng.randrange(3)) % 3 ** k3 if lev else b
        k = 2 if rng.random() < 0.85 else 1
        out += [b] * min(k, size - len(out))
    return out
def res5(vec):
    """residues modulo 5^k5 for a class with the vector vec over the classes modulo 5"""
    out = []
    for c in range(5):
        pool = [c + 5 * rng.randrange(5 ** (k5 - 1)) for _ in range(rng.randint(1, 3))] if k5 > 1 else [c]
        out += [rng.choice(pool) for _ in range(vec[c])]
    return out
def rvec(total, cap=None):
    v = [0] * 5
    for _ in range(total): v[rng.randrange(5)] += 1
    return tuple(v)
cnt = 0; mx = {}; nboth = 0
def upd(k, v):
    if v > mx.get(k, -1): mx[k] = v
while time.time() - t0 < secs:
    if fam in ('both', 'one'): kx, ky, kz = rng.choice(BOTH)
    elif fam == 's12':
        kx, ky, kz = rng.choice([t for t in BOTH if sorted(a + b + c for a, b, c in zip(*t)) in ([2, 2, 2, 4, 12], [2, 2, 2, 2, 14])])
    elif fam == 'heavy':
        while True:
            s = list(rng.choice(sorted(set(itertools.permutations((6, 4, 4, 4, 4))))))
            el = [c for c in range(5) for _ in range(s[c])]; rng.shuffle(el)
            if rng.random() < 0.7:      # pairs kept together
                prs = [c for c in range(5) for _ in range(s[c] // 2)]; rng.shuffle(prs); el = [c for c in prs for _ in (0, 1)]
            kx = tuple(el[:10].count(c) for c in range(5)); ky = tuple(el[10:16].count(c) for c in range(5)); kz = tuple(el[16:].count(c) for c in range(5))
            break
    else: kx, ky, kz = rvec(10), rvec(6), rvec(6)
    if fam == 'one':      # one element of Z moved to another class modulo 5: X u Z is then not large (family added during the tests)
        kz = list(kz); a = rng.choice([c for c in range(5) if kz[c] > 0]); b = rng.choice([c for c in range(5) if c != a]); kz[a] -= 1; kz[b] += 1; kz = tuple(kz)
    B = []; parts = []
    for c, size, vec in ((0, 10, kx), (1, 6, ky), (2, 6, kz)):
        r3 = sorted(res3(c, size)); r5 = res5(vec)
        if rng.random() < 0.8:      # equal residues modulo 3^k3 get one class modulo 5 where the vector allows: sort both
            r5 = sorted(r5)
        else: rng.shuffle(r5)
        pool7 = [rng.randrange(rest) for _ in range(rng.randint(1, 4))]
        K = []
        last = None
        for a, b in zip(r3, r5):
            t = last[2] if (last and last[0] == a and last[1] == b and rng.random() < 0.9) else rng.choice(pool7)
            last = (a, b, t)
            K.append(crt({3 ** k3: a, 5 ** k5: b, rest: t}) if rest > 1 else crt({3 ** k3: a, 5 ** k5: b}))
        parts.append(K); B += K
    X, Y, Z = parts
    r = pieces(n, B, verbose=False)
    if r['split'] != (10, 6, 6): continue
    cnt += 1
    nxy, nxz, nyz = nprime(X + Y, n), nprime(X + Z, n), nprime(Y + Z, n)
    assert nxy <= 136 and nxz <= 136 and nyz <= 8
    assert r['SX'] <= 20 * min(nxy, nxz) and r['SY'] + r['D'] <= 4 * nxy and r['SZ'] + r['D'] <= 4 * nxz, (n, B)
    lxy, lxz = large(X + Y, n), large(X + Z, n)
    if not (lxy and lxz):
        assert r['Sp'] <= 2848, (n, B)
        if not lxy: assert nxy <= 96, (n, B)
        if not lxz: assert nxz <= 96, (n, B)
        for l_, n_ in ((lxy, nxy), (lxz, nxz)):      # added after the reports: the largest n of a union that is not large; Lemma S1066+ (a)
            if not l_: upd('n of a union that is not large', n_)
        g_ = group5(B, n)
        if g_ is not None and sorted(g_[1].values()) == [4, 4, 4, 4, 6]:
            for l_, n_ in ((lxy, nxy), (lxz, nxz)):
                if not l_: assert n_ <= 80, (n, B)
            assert r['Sp'] <= 2464, (n, B); upd('S\' (not both large, B one full group (6,4,4,4,4))', r['Sp'])
        upd('S\' (not both large)', r['Sp']); upd('S\' + N\' (not both large)', r['Sp'] + r['Np'])
    else:
        nboth += 1
        i, cl = group5(B, n); keys = sorted(cl)
        vx = tuple(sum(1 for b in X if b % 5 ** i == k) for k in keys); vy = tuple(sum(1 for b in Y if b % 5 ** i == k) for k in keys); vz = tuple(sum(1 for b in Z if b % 5 ** i == k) for k in keys)
        f = FF(vx, vy, vz)
        assert r['SX'] <= f + 320 and r['Sp'] + r['Np'] <= 10450, (n, B)
        upd('S\' (both large)', r['Sp']); upd('S\' + N\' (both large)', r['Sp'] + r['Np']); upd('S_X - FF (both large)', r['SX'] - f)
    assert r['Sp'] + r['Np'] <= 11054 and r['IIIo'] <= 17104 and r['E'] == 103230 and r['union'] <= 131388, (n, B)
    assert r['Sp'] + r['Np'] <= 10846 and r['IIIo'] <= 16992 and r['union'] <= 131068, (n, B)      # added after the reports: Lemma S1066+ (a), Lemma III1066+, Theorem R1066+ (iv)
    upd('III outside F_0 and N\'', r['IIIo']); upd('N\'', r['Np']); upd('outside F_0', r['union']); upd('n_XY or n_XZ', max(nxy, nxz)); upd('n_YZ', nyz); upd('S_Y u D or S_Z u D', max(r['SY'], r['SZ']) + r['D'])
    if r['union'] == mx['outside F_0']: bestB = (n, sorted(B))
print('family %s, seed %d, Z_%d: %d multisets with 3-split (10,6,6) counted in %.0f s (%d of them with both unions large); every assertion held' % (fam, seed, n, cnt, time.time() - t0, nboth))
print('   largest values met: ' + '; '.join('%s: %d' % kv for kv in sorted(mx.items())))
print('   the multiset with the most bad signings outside F_0: Z_%d %s' % bestB)
