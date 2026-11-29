# Referee's test of Lemma U's joints on decorations, from the definitions (root/one §1, kconst/one "What is claimed", §6).
# For a divided decoration D of shape (1b) on Z_L (3 | L, both classes 1, 2 mod 3 occupied, n_1, n_2 even), all signings:
#   for every d | L, d not a power of 3:
#     p_d = P(v_d new at d, v_d = r mod 2), "new": v_d exists and differs from v_(d/p) for every prime p | d
#     (O1) P(v_d new at d) > 0  =>  d fully live for B = D with one 0
#     (O2) different fully live d have different patterns
#     (R)  9 not | d: 3 absent from d* or at rank 1;  9 | d: 3 at rank >= 2
#     (W)  p_d <= omega_(1b)(d*)
#   (U)  u_A = sum of p_d over 9 not | d, d != 1, 3  <= U_1;   u_B = sum over 9 | d, d not a power of 3  <= U_2
# usage: test_U.py seed seconds
import sys, time, random
from fractions import Fraction as Fr
from math import gcd
import numpy as np

seed = int(sys.argv[1]); budget = float(sys.argv[2])
rng = random.Random(seed)
U1 = Fr(45960276633851601411513239512548026393600631, 1088903574147003083082798743781658276659200000)
U2 = Fr(811091, 10 ** 7) - U1 + Fr(574, 10 ** 7)


def factor(n):
    f = {}; p = 3
    while n > 1:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 2
    return f


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


_cyc = {}


def cyclo(d):
    # Phi_d as a list of integer coefficients, lowest first
    if d in _cyc:
        return _cyc[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = num[i + len(den) - 1]
                for j, c in enumerate(den):
                    num[i + j] -= q[i] * c
            assert not any(num)
            num = q
    _cyc[d] = num
    return num


_rem = {}


def remainders(d):
    # matrix d x phi(d): row b = coefficients of X^b mod Phi_d
    if d in _rem:
        return _rem[d]
    ph = cyclo(d); n = len(ph) - 1
    rows = []; cur = [1] + [0] * (n - 1) if n > 0 else []
    for b in range(d):
        rows.append(cur[:])
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            for j in range(n):
                cur[j] -= top * ph[j]
    _rem[d] = np.array(rows, dtype=np.float64)
    return _rem[d]


_signs = {}


def signs(r):
    if r not in _signs:
        n = 1 << (r - 1)                      # first sign fixed +1 (the flip maps v to -v and keeps every event)
        a = np.arange(n, dtype=np.int64)
        E = np.ones((n, r), dtype=np.float64)
        for i in range(1, r):
            E[:, i] = 1 - 2 * ((a >> (i - 1)) & 1)
        _signs[r] = E
    return _signs[r]


def values(L, D):
    r = len(D); E = signs(r); out = {}
    for d in divisors(L):
        R = remainders(d)[[b % d for b in D], :]
        Q = E @ R
        Q = np.rint(Q).astype(np.int64)
        ex = ~np.any(Q[:, 1:] != 0, axis=1) if Q.shape[1] > 1 else np.ones(len(E), dtype=bool)
        out[d] = (ex, -Q[:, 0])
    return out


def pattern(L, B, d):
    # returns None if d is not fully live for the multiset B, else dict prime -> rank
    f = factor(d); g = 1
    for p in f:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        cells.setdefault(b % d0, []).append(b)
    pat = {}
    for p in f:
        full = False
        for c, els in cells.items():
            if len({((b - c) // d0) % p for b in els}) == p:
                full = True; break
        if not full:
            return None
        # live levels of p for B
        a = 0
        while L % p ** (a + 1) == 0:
            a += 1
        live = []
        for i in range(1, a + 1):
            cl = {}
            for b in B:
                cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
            if any(len(s) == p for s in cl.values()):
                live.append(i)
        assert f[p] in live, ("level of a fully live d is not live", L, B, d, p)
        pat[p] = live.index(f[p]) + 1
    return pat


def weight_1b(pat):
    G = max(1 + (j - 1) * (p - 1) for p, j in pat.items())
    ps = sorted(pat)
    if len(ps) == 1:
        p = ps[0]
        if p == 5 and pat[5] == 1:
            return Fr(257, 32768)
        return Fr(1, 2 ** (G - 1)) * Fr(1, 4 ** (p - 2))
    if len(ps) == 2 and ps[0] == 3 and pat[3] == 1 and pat[ps[1]] == 1:
        return Fr(5, 4 ** (ps[1] - 1))
    w = Fr(1, 2 ** (G - 1))
    for p in ps:
        w *= Fr(1, 2 ** (p - 2))
    return w


MODS = [45, 45, 135, 135, 225, 315, 63, 189, 15, 75, 105, 21, 405, 675]


def layer_class(L, t, n, kind, q, A):
    m = L // 3
    xs = [x for x in range(L) if x % 3 == t]
    if kind == 'copies':
        return [rng.choice(xs)] * n
    if kind == 'pairs':
        out = []
        for _ in range(n // 2):
            out += [rng.choice(xs)] * 2
        return out
    if kind == 'qclass' and q:
        ys = [x for x in xs if x % q == A]
        if rng.random() < 0.5:
            return [rng.choice(ys)] * n
        out = []
        for _ in range(n // 2):
            out += [rng.choice(ys)] * 2
        return out
    if kind == 'triples' and L % 9 == 0 and n >= 6:
        out = []
        x = rng.choice(xs)
        out += [x, (x + m) % L, (x + 2 * m) % L]
        if rng.random() < 0.5:
            x = rng.choice(xs)
        out += [x, (x + m) % L, (x + 2 * m) % L]
        while len(out) < n:
            out += [rng.choice(xs)] * 2
        return out
    return [rng.choice(xs) for _ in range(n)]


def inner(L, kind, q, A, room):
    m = L // 3
    if kind == 'none':
        return []
    if kind == 'rand':
        return [3 * rng.randrange(m) for _ in range(rng.randint(1, max(1, min(room, 6))))]
    if kind == 'pairs':
        out = []
        for _ in range(rng.randint(1, max(1, min(room, 6) // 2))):
            out += [3 * rng.randrange(m)] * 2
        return out
    if kind == 'subgroups':
        out = []
        for p in factor(m):
            if rng.random() < 0.8:
                mult = 2 if rng.random() < 0.3 else 1
                sh = 0
                out += [3 * ((sh + (m // p) * k) % m) for k in range(1, p)] * mult
        return out
    if kind == 'overlay' and q:
        out = []
        for Bc in range(1, q):
            if Bc == A:
                continue
            ys = [y for y in range(0, L, 3) if y % q == Bc]
            out += [rng.choice(ys)] * 2
        return out
    return [3 * rng.randrange(m) for _ in range(rng.randint(0, 4))]


def gen():
    while True:
        L = rng.choice(MODS)
        qs = [p for p in factor(L) if p != 3]
        q = rng.choice(qs) if qs else 0
        A = rng.randrange(1, q) if q else 0
        n1 = rng.choice([2, 2, 4, 6, 6, 8]); n2 = rng.choice([2, 2, 4, 6, 6, 8])
        k1 = rng.choice(['copies', 'pairs', 'qclass', 'triples', 'random'])
        k2 = rng.choice(['copies', 'pairs', 'qclass', 'triples', 'random'])
        ki = rng.choice(['none', 'rand', 'pairs', 'subgroups', 'subgroups', 'overlay', 'overlay'])
        if n1 + n2 > 14:
            continue
        D1 = layer_class(L, 1, n1, k1, q, A); D2 = layer_class(L, 2, n2, k2, q, A)
        D0 = inner(L, ki, q, A, 14 - n1 - n2)
        D = D0 + D1 + D2
        if len(D) > 14:
            continue
        return L, D, (n1, n2), (k1, k2, ki)


t0 = time.time()
cnt = {'decorations': 0, 'with a layer of six or more': 0, 'u_A > 0': 0, 'u_B > 0': 0, 'u_A > 0, layer of six or more': 0,
       'u_B > 0, layer of six or more': 0, 'pairs (D, d), d not a power of 3': 0, 'pairs with p_d > 0': 0,
       'pairs with p_d > 0 and 9 | d': 0, 'pairs with P(new at d) > 0': 0, 'fully live d (not powers of 3)': 0}
fails = []
maxA = (Fr(0), None); maxB = (Fr(0), None)
bypat = {}
bymod = {}; bykind = {}
while time.time() - t0 < budget:
    L, D, (n1, n2), kinds = gen()
    r = len(D); B = D + [0]
    assert L % 3 == 0 and n1 % 2 == 0 and n2 % 2 == 0 and n1 >= 2 and n2 >= 2
    assert sum(1 for b in D if b % 3 == 1) == n1 and sum(1 for b in D if b % 3 == 2) == n2
    V = values(L, D); nS = 1 << (r - 1)
    cnt['decorations'] += 1
    big = max(n1, n2) >= 6
    cnt['with a layer of six or more'] += big
    bymod[L] = bymod.get(L, 0) + 1
    for k in kinds:
        pass
    bykind[kinds] = bykind.get(kinds, 0) + 1
    uA = Fr(0); uB = Fr(0); seen = {}
    for d in divisors(L):
        f = factor(d)
        if d == 1 or list(f) == [3]:
            continue
        ex, v = V[d]
        new = ex.copy()
        for p in f:
            exq, vq = V[d // p]
            new &= ~(exq & (vq == v))
        par = ((v - r) % 2 == 0)
        n_new = int(new.sum()); n_same = int((new & par).sum())
        pd = Fr(n_same, nS)
        cnt['pairs (D, d), d not a power of 3'] += 1
        pat = pattern(L, B, d)
        if n_new > 0:
            cnt['pairs with P(new at d) > 0'] += 1
            if pat is None:
                fails.append(('(O1) new value at a d that is not fully live', L, D, d)); continue
        if pat is not None:
            cnt['fully live d (not powers of 3)'] += 1
            key = tuple(sorted(pat.items()))
            if key in seen:
                fails.append(('(O2) two fully live d with one pattern', L, D, d, seen[key]))
            seen[key] = d
            if d % 9 != 0 and pat.get(3, 1) != 1:
                fails.append(('(R) 9 not | d but 3 at rank >= 2', L, D, d, key))
            if d % 9 == 0 and pat.get(3, 0) < 2:
                fails.append(('(R) 9 | d but 3 not at rank >= 2', L, D, d, key))
            w = weight_1b(pat)
            if pd > w:
                fails.append(('(W) p_d above the weight', L, D, d, key, str(pd), str(w)))
            if pd > 0:
                cnt['pairs with p_d > 0'] += 1
                cnt['pairs with p_d > 0 and 9 | d'] += (d % 9 == 0)
                e = bypat.get(key)
                if e is None or pd / w > e[0]:
                    bypat[key] = (pd / w, str(pd), str(w), L, list(D), d, (e[6] if e else 0) + 1)
                else:
                    bypat[key] = e[:6] + (e[6] + 1,)
        if d % 9 != 0:
            uA += pd
        else:
            uB += pd
    if uA > 0:
        cnt['u_A > 0'] += 1; cnt['u_A > 0, layer of six or more'] += big
    if uB > 0:
        cnt['u_B > 0'] += 1; cnt['u_B > 0, layer of six or more'] += big
    if uA > U1:
        fails.append(('(U) u_A > U_1', L, D, str(uA)))
    if uB > U2:
        fails.append(('(U) u_B > U_2', L, D, str(uB)))
    if uA > maxA[0]:
        maxA = (uA, (L, list(D)))
    if uB > maxB[0]:
        maxB = (uB, (L, list(D)))

print('seed', seed, 'seconds', int(time.time() - t0))
for k, c in cnt.items():
    print('  %-45s %d' % (k, c))
print('FAILURES:', len(fails))
for f in fails[:20]:
    print('  ', f)
print('largest u_A met: %s = %.6f (U_1 = %.6f) at' % (maxA[0], float(maxA[0]), float(U1)), maxA[1])
print('largest u_B met: %s = %.6f (U_2 = %.6f) at' % (maxB[0], float(maxB[0]), float(U2)), maxB[1])
print('by modulus:', ', '.join('%d: %d' % (L, c) for L, c in sorted(bymod.items())))
print('patterns with p_d > 0 (pattern: cases, largest p_d/weight, p_d, weight, an example):')
for key, e in sorted(bypat.items(), key=lambda t: -float(t[1][0])):
    print('  ', key, 'cases', e[6], 'ratio %.4f' % float(e[0]), 'p_d', e[1], 'weight', e[2], 'on Z_%d' % e[3], e[4], 'd =', e[5])
