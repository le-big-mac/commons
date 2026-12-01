"""R1066: test of the FRAME of Lemma III1066, clause by clause, with the exact quantities of each instance.
For X (ten elements), Y, Z (six each) on one odd modulus: T = the triples of signings bad at one d = 3^v e (v >= 1)
with not all three bad at e, not all three of sum 0;  T_A: sigma(kappa) != 0;  T_B: sigma(kappa) = 0, sigma(lambda) != 0;
T_C: both 0.  With alpha(v) = the number of signings of X bad at some d of level v, mu(eta) = the least level >= j_X of
eta in O*(X), qb_K(v) = 8 if O(K) is not empty and v >= j_K, else 20, n' = |N'(X)|, ASSERTS:
  |T_A| <= 2 alpha(v_Y) (qb_Z(v_Y) + 2 [O(Z) not empty, v_Y = v_Z])  (0 if O(Y) is empty)
  |T_B| <= 2 alpha(v_Z) qb_Y(v_Z)                                    (0 if O(Z) is empty)
  |T_C| <= sum over O*(X) of qb_Y(mu) qb_Z(mu) + n' (8 qb_Z(v_Y) [O(Y) not empty, v_Y < j_X] + 8 qb_Y(v_Z) [O(Z) not empty, v_Z < j_X])
  alpha(v) <= 252 + n' for v < j_X;  |T| <= 17104, and <= 16992 if n' = 0.
usage: t_frame.py SEED SECONDS MODE N    (MODE pairs | mixed | free)"""
import sys, time, random
import numpy as np
from lib66 import *
INF = 99
import os
SHARP = os.environ.get('R1066_SHARP') == '1'      # Remark F': the last term of T_C counted once
CACHE = {}
def cdata(K, n):
    key = (n, tuple(sorted(K)))
    if key not in CACHE:
        if len(CACHE) > 20000: CACHE.clear()
        K2 = list(key[1]); m = len(K2)
        bs = badsets(K2, n); s = sums(m, range(m)); lev = bylevel(bs); j, cls = split(K2, n)
        npr = np.zeros(1 << m, bool); O = np.zeros(1 << m, bool)
        for d, a in bs.items():
            O |= a
            if d % 3: npr |= a
        npr &= (s != 0); O &= (s != 0)
        vs = sorted(v for v, a in lev.items() if (a & O).any())
        CACHE[key] = dict(bs=bs, s=s, lev=lev, j=(INF if j is None else j), npr=int(npr.sum()), O=O, vs=vs)
    return CACHE[key]
def run(X, Y, Z, n):
    cx, cy, cz = cdata(X, n), cdata(Y, n), cdata(Z, n)
    bx, by, bz = cx['bs'], cy['bs'], cz['bs']; sx, sy, sz = cx['s'], cy['s'], cz['s']
    T = np.zeros((len(sx), len(sy), len(sz)), bool)
    for d in divisors(n):
        v = v3(d)
        if v == 0: continue
        e = d // 3 ** v
        if not (bx[d].any() and by[d].any() and bz[d].any()): continue
        A = bx[d][:, None, None] & by[d][None, :, None] & bz[d][None, None, :]
        Be = (bx[d] & bx[e])[:, None, None] & (by[d] & by[e])[None, :, None] & (bz[d] & bz[e])[None, None, :]
        T |= A & ~Be
    k0 = (sy == 0); l0 = (sz == 0)
    T &= ~((sx == 0)[:, None, None] & k0[None, :, None] & l0[None, None, :])
    tA = int(T[:, ~k0, :].sum()); tB = int(T[:, k0, :][:, :, ~l0].sum()); tC = int(T[:, k0, :][:, :, l0].sum())
    hY, hZ = bool(cy['O'].any()), bool(cz['O'].any())
    assert len(cy['vs']) <= 1 and len(cz['vs']) <= 1
    vY = cy['vs'][0] if hY else INF; vZ = cz['vs'][0] if hZ else INF
    jX, jY, jZ = cx['j'], cy['j'], cz['j']; npr = cx['npr']
    alpha = lambda v: int(cx['lev'][v].sum()) if v in cx['lev'] else 0
    qbY = lambda v: 8 if (hY and v >= jY) else 20
    qbZ = lambda v: 8 if (hZ and v >= jZ) else 20
    for v in cx['lev']:
        if v < jX: assert alpha(v) <= 252 + npr
    rA = 2 * alpha(vY) * (qbZ(vY) + (2 if (hZ and vY == vZ) else 0)) if hY else 0
    rB = 2 * alpha(vZ) * qbY(vZ) if hZ else 0
    rC = 0
    mu = np.full(len(sx), INF)
    for v in sorted(cx['lev'], reverse=True):
        if v >= jX and v >= 1: mu[cx['lev'][v] & (sx != 0)] = v
    for m_ in mu[mu < INF]: rC += qbY(int(m_)) * qbZ(int(m_))
    ey = hY and vY < jX; ez = hZ and vZ < jX
    if SHARP and ey and ez: rC += npr * 8 * (qbZ(vY) if vY <= vZ else qbY(vZ))
    else:
        if ey: rC += npr * 8 * qbZ(vY)
        if ez: rC += npr * 8 * qbY(vZ)
    assert tA <= rA and tB <= rB and tC <= rC, (n, X, Y, Z, tA, rA, tB, rB, tC, rC)
    t = tA + tB + tC
    assert t <= (17072 if SHARP else 17104) and (npr > 0 or t <= 16992), (n, X, Y, Z, t)
    return t, (tA, rA, tB, rB, tC, rC), npr
def rnd_class(rng, n, size, mode):
    pool = [rng.randrange(n) for _ in range(rng.randint(2, 5))]
    divs = [x for x in divisors(n) if x > 1]
    def near():
        b = rng.choice(pool); r = rng.random()
        if r < 0.5: return b
        d = rng.choice(divs); return (b + d * rng.randrange(n // d)) % n
    if mode == 'pairs': return sorted(x for x in [near() for _ in range(size // 2)] for _ in (0, 1))
    if mode == 'mixed':
        out = []
        while len(out) < size:
            b = near(); out += [b, b] if (rng.random() < 0.7 and len(out) + 2 <= size) else [b]
        return sorted(out)
    return sorted(rng.randrange(n) for _ in range(size))
seed, secs, mode, n = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
rng = random.Random(seed); t0 = time.time(); cnt = 0; best = (0,); tight = {'A': 0, 'B': 0, 'C': 0}; nz = {'A': 0, 'B': 0, 'C': 0}; nn = 0
while time.time() - t0 < secs:
    X = rnd_class(rng, n, 10, mode); Y = rnd_class(rng, n, 6, mode); Z = rnd_class(rng, n, 6, mode)
    cur, parts, npr = run(X, Y, Z, n); cnt += 1; stale = 0
    while stale < 40 and time.time() - t0 < secs:
        which = rng.randrange(3); K2 = list([X, Y, Z][which])
        if mode == 'pairs':
            b = rng.choice(sorted(set(K2))); k = K2.count(b); d = rng.choice([x for x in divisors(n) if x > 1])
            nb = (rng.choice(K2) + d * rng.randrange(n // d)) % n if rng.random() < 0.7 else rng.randrange(n)
            K2 = sorted([x for x in K2 if x != b] + [nb] * k)
        else:
            i = rng.randrange(len(K2)); d = rng.choice([x for x in divisors(n) if x > 1])
            K2[i] = (rng.choice(K2) + d * rng.randrange(n // d)) % n if rng.random() < 0.8 else rng.randrange(n); K2 = sorted(K2)
        trial = [X, Y, Z]; trial[which] = K2
        t, parts, npr = run(*trial, n); cnt += 1; nn += npr > 0
        for nm, i in (('A', 0), ('B', 2), ('C', 4)):
            if parts[i] > 0: nz[nm] += 1
            if parts[i] > 0 and parts[i] == parts[i + 1]: tight[nm] += 1
        if t > best[0]: best = (t, parts, npr, list(trial[0]), list(trial[1]), list(trial[2]))
        if t >= cur:
            stale = 0 if t > cur else stale + 1; X, Y, Z = trial; cur = t
        else: stale += 1
print('frame, seed %d, %s, Z_%d: %d triples of multisets in %.0f s (%d with N\'(X) not empty); the three inequalities of the frame, alpha(v) <= 252 + n\' below j_X, and |T| <= 17104 (16992 if N\'(X) is empty) held for every one' % (seed, mode, n, cnt, time.time() - t0, nn))
print('   T_A not empty in %d (bound met with equality in %d); T_B: %d (%d); T_C: %d (%d)' % (nz['A'], tight['A'], nz['B'], tight['B'], nz['C'], tight['C']))
print('   largest |T| met: %d, with (|T_A|, bound, |T_B|, bound, |T_C|, bound) = %s, |N\'(X)| = %d, at X %s Y %s Z %s' % best)
