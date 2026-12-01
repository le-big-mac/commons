"""R886, ADDED AFTER THE REPORTS: test of Remark R (the first referee's R1 and R2) on triples in the situation of R1: C and C' of eight
elements with 3-split (4,2,2) at split levels a < a', K of six elements with O(K) not empty at a level b > a', K of each of its three
3-splits (2,2,2), (3,3), (4,1,1).  Everything is counted from the definition (lib20.bad_at at every divisor; the triples by going
through all 256*256*64 triples of signings at every divisor).  ASSERTED for every triple:
 (a) for X = C, C' and d = 3^a' (X = C) and d = d*: the number z_X(d) of signings of X of sum 0 that are bad at d is 24, 16 or 0, as the
     residues modulo d say (24: the four congruent and each pair congruent; 16: the pairs congruent and the four two pairs of congruent
     elements; 0 otherwise);
 (d*) the signings of O(K) are bad at d*, and d* divides every divisor at which one of them is bad; d* = 3^b for (2,2,2) and (3,3),
     3^b * 5 for (4,1,1) (the moduli have 5 at most once... or 25 with the structure at level 1);
 (b) if K lies in one class modulo 3^a': the number of triples EQUALS 11200 + 160 z_C(3^a') + 2 z_C(d*) z_C'(d*); otherwise it is at most 12352;
 (c) the number is 16192 exactly if z_C(d*) = z_C'(d*) = 24 (K in one class modulo 3^a'), and otherwise at most 15808.
usage: r12.py SEED SECONDS"""
import sys, time, random
import numpy as np
from collections import Counter
import lib20
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
def v3(d):
    k = 0
    while d % 3 == 0: d //= 3; k += 1
    return k
def crt(x, q, y, m):
    if m == 1: return x % q
    n = q * m; return (x * m * pow(m, -1, q) + y * q * pow(q, -1, m)) % n
def profile(K, n):
    r = len(K); As = lib20.signs(r); bad = {}
    for d in lib20.divisors(n):
        b = lib20.bad_at(K, d, As); bad[d] = np.concatenate([b, b])
    S = np.concatenate([As, -As]).sum(axis=1)
    return bad, S
def eight(L, A, m):
    """a class of eight with 3-split (4,2,2) at level L: returns (elements as (residue modulo 3^A, residue modulo m)), four, pair, pair"""
    g = 3 ** (L - 1); c = rng.randrange(g); res = [0, 1, 2]; rng.shuffle(res)
    style = rng.choice(['tight', 'tight', 'twopairs', 'broken', 'random'])
    hi = 3 ** (A - L)
    def off(): return 3 ** L * rng.randrange(hi)
    pool = [rng.randrange(m) for _ in range(2)]
    o1, o2 = off(), off(); r1, r2 = pool
    four = [(c + res[0] * g + o1, r1)] * 4
    if style == 'twopairs':
        if rng.random() < 0.5 and hi > 1: four = [(c + res[0] * g + o1, r1)] * 2 + [(c + res[0] * g + o2, r1)] * 2
        else: four = [(c + res[0] * g + o1, r1)] * 2 + [(c + res[0] * g + o1, r2)] * 2
    if style == 'random': four = [(c + res[0] * g + rng.choice([o1, o2]), rng.choice(pool)) for _ in range(4)]
    pairs = []
    for k in (1, 2):
        o = off(); rr = rng.choice(pool); p = [(c + res[k] * g + o, rr)] * 2
        if style == 'broken' and (k == 1 or rng.random() < 0.3):
            p = [(c + res[k] * g + o, rr), (c + res[k] * g + (off() if rng.random() < 0.5 else o), rng.choice(pool))]
        if style == 'random' and rng.random() < 0.4: p = [(c + res[k] * g + rng.choice([o1, o2]), rng.choice(pool)) for _ in range(2)]
        pairs.append(p)
    return four, pairs[0], pairs[1]
def six(kind, b, A, m):
    g = 3 ** (b - 1); hi = 3 ** (A - b)
    def off(): return 3 ** b * rng.randrange(hi)
    pool = [rng.randrange(m) for _ in range(2)]
    if kind == '222':
        c = rng.randrange(g); return [(c + k * g + (off() if rng.random() < 0.3 else 0), rng.choice(pool)) for k in (0, 0, 1, 1, 2, 2)], None
    if kind == '33':
        jk = rng.randrange(1, b); h = 3 ** (jk - 1); u = rng.randrange(h); w = u + h * rng.choice([1, 2])
        u += 3 ** jk * rng.randrange(3 ** (b - 1 - jk)); w += 3 ** jk * rng.randrange(3 ** (b - 1 - jk))
        return [(x + k * g + (off() if rng.random() < 0.3 else 0), rng.choice(pool)) for x in (u, w) for k in (0, 1, 2)], jk
    assert m % 5 == 0 and m % 25 != 0
    c = rng.randrange(g); f = rng.randrange(1, 5); r0 = rng.randrange(5); rest = m // 5
    def r5(t): return crt((r0 + f * t) % 5, 5, rng.randrange(rest) if rest > 1 else 0, rest) if rest > 1 else (r0 + f * t) % 5
    q = [(c + off() * (rng.random() < 0.3), r5(t)) for t in (1, 2, 3, 4)]
    return q + [(c + g, r5(0)), (c + 2 * g, r5(0))], None
def zpred(four, p1, p2, d):
    if any(p[0] % d != p[1] % d for p in (p1, p2)): return 0
    cnt = sorted(Counter(x % d for x in four).values())
    return 24 if cnt == [4] else (16 if cnt == [2, 2] else 0)
MODS = [(4, 1), (4, 5), (5, 1), (4, 35), (3, 5), (3, 1), (4, 7)]
st = Counter(); nt = 0
while time.time() - t0 < secs:
    A, m = rng.choice(MODS); q = 3 ** A; n = q * m
    lev = sorted(rng.sample(range(1, A + 1), 3)); a, a2, b = lev
    kind = rng.choice(['222', '33', '411'] if m % 5 == 0 else ['222', '33'])
    if kind == '33' and b < 2: continue
    C = eight(a, A, m); C2 = eight(a2, A, m); Kp, jk = six(kind, b, A, m)
    el = lambda part: [crt(x % q, q, y, m) for (x, y) in part]
    Cf, Cp1, Cp2 = [el(p) for p in C]; Df, Dp1, Dp2 = [el(p) for p in C2]; K = el(Kp)
    Cl, Dl = Cf + Cp1 + Cp2, Df + Dp1 + Dp2
    bC, SC = profile(Cl, n); bD, SD = profile(Dl, n); bK, SK = profile(K, n)
    divs = lib20.divisors(n)
    for (bX, SX, lv) in ((bC, SC, a), (bD, SD, a2)):      # O(X) is the 8 signings, all at the level of X
        ds = [d for d in divs if (bX[d] & (SX != 0)).any()]; assert ds and all(v3(d) == lv for d in ds)
        allO = np.zeros(len(SX), dtype=bool)
        for d in ds: allO |= bX[d] & (SX != 0)
        assert int(allO.sum()) == 8 and int((bX[3 ** lv] & (SX != 0)).sum()) == 8
    dK = [d for d in divs if (bK[d] & (SK != 0)).any()]
    assert dK, ('O(K) empty', K, n, kind)
    dstar = min(dK); assert all(d % dstar == 0 for d in dK) and v3(dstar) == b, ('d*', K, n, dK)
    allO = np.zeros(len(SK), dtype=bool)
    for d in dK: allO |= bK[d] & (SK != 0)
    assert int(allO.sum()) == 2 and int((bK[dstar] & (SK != 0)).sum()) == 2
    assert dstar == (3 ** b * 5 if kind == '411' else 3 ** b), ('the form of d*', K, n, kind, dstar)
    z = lambda bX, SX, d: int((bX[d] & (SX == 0)).sum())
    zCa, zCs, zDs = z(bC, SC, 3 ** a2), z(bC, SC, dstar), z(bD, SD, dstar)
    assert zCa == zpred(Cf, Cp1, Cp2, 3 ** a2) and zCs == zpred(Cf, Cp1, Cp2, dstar) and zDs == zpred(Df, Dp1, Dp2, dstar), ('(a)', Cl, Dl, n)
    U = np.zeros((256, 256, 64), dtype=bool)
    for d in divs: U |= bC[d][:, None, None] & bD[d][None, :, None] & bK[d][None, None, :]
    U &= ~((SC == 0)[:, None, None] & (SD == 0)[None, :, None] & (SK == 0)[None, None, :])
    t = int(U.sum()); nt += 1
    one = len(set(x % 3 ** a2 for x in K)) == 1
    if one:
        assert t == 11200 + 160 * zCa + 2 * zCs * zDs, ('(b) the formula', Cl, Dl, K, n, t, zCa, zCs, zDs)
        assert (t == 16192) == (zCs == 24 and zDs == 24) and (t == 16192 or t <= 15808), ('(c)', t)
        st['K %s in one class modulo 3^a\': formula with (z_C(3^a\'), z_C(d*), z_C\'(d*)) = (%d, %d, %d): %d triples each' % (kind, zCa, zCs, zDs, t)] += 1
        st['K %s in one class modulo 3^a\' (formula asserted with equality)' % kind] += 1
    else:
        assert kind == '33' and jk <= a2 and t <= 12352, ('(b) K not in one class', K, n, t)
        st['K (3,3) not in one class modulo 3^a\' (at most 12352 asserted); largest met %s' % 'see below'] += 1; st['zz largest count with K not in one class'] = max(st['zz largest count with K not in one class'], t)
    assert t == 16192 or t <= 16096
    if t == 16192: st['triples with exactly 16192, K %s' % kind] += 1
print('seed %d, %.0f s: %d triples in the situation of R1 counted, every clause asserted' % (seed, time.time() - t0, nt))
for k in sorted(st): print('   %s: %d' % (k, st[k]))
