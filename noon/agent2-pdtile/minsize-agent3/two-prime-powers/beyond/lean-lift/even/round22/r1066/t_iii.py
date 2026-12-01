"""R1066: test of Lemma III1066.  For multisets X (ten elements), Y, Z (six each) on one odd modulus n, counts exactly
T = the triples (eta, kappa, lambda) of signings for which there is a divisor d = 3^v e (v >= 1, 3 not | e) at which all
three are bad while not all three are bad at e, and which are not all three of sum 0.
ASSERTS: T <= 17104; T <= 16992 if N'(X) is empty.  Also reports T_F (the triples of T with total sum not 0).
usage: t_iii.py named | rand SEED SECONDS MODE N   (MODE: pairs | mixed | free; N the modulus)
                | climb SEED SECONDS MODE N"""
import sys, time, random
import numpy as np
from lib66 import *

CACHE = {}
def cdata(K, n):
    key = (n, tuple(sorted(K)))
    if key not in CACHE:
        if len(CACHE) > 20000: CACHE.clear()
        K2 = list(key[1]); m = len(K2)
        bs = badsets(K2, n); s = sums(m, range(m))
        npr = np.zeros(1 << m, bool)
        for d, a in bs.items():
            if d % 3: npr |= a
        npr &= (s != 0)
        CACHE[key] = (bs, s, int(npr.sum()))
    return CACHE[key]

def triples(X, Y, Z, n):
    bx, sx, nx = cdata(X, n); by, sy, ny = cdata(Y, n); bz, sz, nz = cdata(Z, n)
    T = np.zeros((len(sx), len(sy), len(sz)), bool)
    for d in divisors(n):
        v = v3(d)
        if v == 0: continue
        e = d // 3 ** v
        if not (bx[d].any() and by[d].any() and bz[d].any()): continue
        A = bx[d][:, None, None] & by[d][None, :, None] & bz[d][None, None, :]
        Be = (bx[d] & bx[e])[:, None, None] & (by[d] & by[e])[None, :, None] & (bz[d] & bz[e])[None, None, :]
        T |= A & ~Be
    all0 = (sx == 0)[:, None, None] & (sy == 0)[None, :, None] & (sz == 0)[None, None, :]
    T &= ~all0
    tot = sx[:, None, None].astype(np.int16) + sy[None, :, None] + sz[None, None, :]
    return int(T.sum()), int((T & (tot != 0)).sum()), nx

def check(X, Y, Z, n, tag=''):
    t, tf, nx = triples(X, Y, Z, n)
    assert t <= 17104, (t, n, X, Y, Z)
    if nx == 0: assert t <= 16992, (t, n, X, Y, Z)
    return t, tf, nx

def rnd_class(rng, n, size, mode):
    pool = [rng.randrange(n) for _ in range(rng.randint(2, 5))]
    def near():
        b = rng.choice(pool); r = rng.random()
        if r < 0.5: return b
        d = rng.choice([x for x in divisors(n) if x > 1]); return (b + d * rng.randrange(n // d)) % n
    if mode == 'pairs':
        return sorted(x for x in [near() for _ in range(size // 2)] for _ in (0, 1))
    if mode == 'mixed':
        out = []
        while len(out) < size:
            b = near()
            out += [b, b] if (rng.random() < 0.7 and len(out) + 2 <= size) else [b]
        return sorted(out)
    return sorted(rng.randrange(n) for _ in range(size))

def split3(K, n):
    j, cls = split(K, n)
    return tuple(len(c) for c in cls)

if sys.argv[1] == 'named':
    cases = []
    # the shape of 16992 on Z_81: X = (6,2,2) at level 1 with the class of six (2,2,2) at level 3; Y = (2,2,2) at level 2; Z = (2,2,2) at level 4
    X = [0, 0, 9, 9, 18, 18, 1, 1, 2, 2]; Y = [0, 0, 3, 3, 6, 6]; Z = [0, 0, 27, 27, 54, 54]
    cases.append(('16992 shape A (j_X < v_Y < v_6 < v_Z)', 81, X, Y, Z))
    X = [0, 0, 3, 3, 6, 6, 1, 1, 2, 2]; Y = [0, 0, 9, 9, 18, 18]; Z = [0, 0, 27, 27, 54, 54]
    cases.append(('16992 shape B (j_X < v_6 < v_Y < v_Z)', 81, X, Y, Z))
    X = [0, 0, 27, 27, 54, 54, 1, 1, 2, 2]; Y = [0, 0, 3, 3, 6, 6]; Z = [0, 0, 9, 9, 18, 18]
    cases.append(('16992 shape C (j_X < v_Y < v_Z < v_6)', 81, X, Y, Z))
    X = [0, 0, 0, 0, 1, 1, 1, 1, 2, 2]; Y = [0, 0, 3, 3, 6, 6]; Z = [0, 0, 9, 9, 18, 18]
    cases.append(('(4,4,2): 16832 expected', 81, X, Y, Z))
    X = [0, 0, 9, 9, 18, 18, 3, 3, 6, 6]; Y = [0, 0, 1, 1, 2, 2]; Z = [0, 0, 27, 27, 54, 54]
    cases.append(('v_Y < j_X: 16672 expected', 81, X, Y, Z))
    X = [0, 0, 27, 27, 54, 54, 9, 9, 18, 18]; Y = [0, 0, 1, 1, 2, 2]; Z = [0, 0, 3, 3, 6, 6]
    cases.append(('v_Y < v_Z < j_X: 16544 expected', 81, X, Y, Z))
    # with N'(X) not empty: X two pentagons modulo 5 (on Z_405 = 81*5; b = r mod 81, t mod 5 by CRT)
    def crt(r, t): return next(b for b in range(r, 405, 81) if b % 5 == t)
    X = [crt(r, t) for r, t in zip([0, 0, 27, 27, 54, 54, 9, 9, 18, 18], [0, 0, 1, 1, 2, 2, 3, 3, 4, 4])]
    for ty in ([0, 0, 0, 0, 0, 0], [0, 0, 1, 1, 2, 2], [0, 1, 1, 2, 2, 0], [0, 1, 2, 3, 4, 0], [0, 1, 0, 1, 0, 1]):
        for tz in ([0, 0, 0, 0, 0, 0], [0, 0, 1, 1, 2, 2], [0, 1, 1, 2, 2, 0], [0, 1, 0, 1, 0, 1]):
            Y = [crt(r, t) for r, t in zip([0, 0, 1, 1, 2, 2], ty)]; Z = [crt(r, t) for r, t in zip([0, 0, 3, 3, 6, 6], tz)]
            cases.append(('N\'(X) not empty, v_Y < v_Z < j_X, residues mod 5 of Y %s, of Z %s' % (ty, tz), 405, X, Y, Z))
    for name, n, X, Y, Z in cases:
        t, tf, nx = check(X, Y, Z, n)
        print('%s: Z_%d X %s Y %s Z %s: T = %d, T_F = %d, |N\'(X)| = %d' % (name, n, X, Y, Z, t, tf, nx))
    print('named: %d cases, every assertion held' % len(cases))
    raise SystemExit

kind, seed, secs, mode, n = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], int(sys.argv[5])
rng = random.Random(seed); t0 = time.time(); cnt = 0; best = {}; bestall = (0,)
def note(X, Y, Z):
    global cnt, bestall
    t, tf, nx = check(X, Y, Z, n); cnt += 1
    k = (split3(X, n), nx > 0)
    if t > best.get(k, (-1,))[0]: best[k] = (t, tf, list(X), list(Y), list(Z))
    if t > bestall[0]: bestall = (t, tf, nx, list(X), list(Y), list(Z))
    return t
while time.time() - t0 < secs:
    X = rnd_class(rng, n, 10, mode); Y = rnd_class(rng, n, 6, mode); Z = rnd_class(rng, n, 6, mode)
    cur = note(X, Y, Z)
    if kind == 'climb':
        stale = 0
        while stale < 60 and time.time() - t0 < secs:
            which = rng.randrange(3); K = [X, Y, Z][which]; K2 = list(K)
            if mode == 'pairs':
                vals = sorted(set(K2)); b = rng.choice(vals); k = K2.count(b)
                d = rng.choice([x for x in divisors(n) if x > 1])
                nb = (rng.choice(K2) + d * rng.randrange(n // d)) % n if rng.random() < 0.7 else rng.randrange(n)
                K2 = sorted([x for x in K2 if x != b] + [nb] * k)
            else:
                i = rng.randrange(len(K2)); d = rng.choice([x for x in divisors(n) if x > 1])
                K2[i] = (rng.choice(K2) + d * rng.randrange(n // d)) % n if rng.random() < 0.8 else rng.randrange(n)
                K2 = sorted(K2)
            trial = [X, Y, Z]; trial[which] = K2
            t = note(*trial)
            if t >= cur:
                stale = 0 if t > cur else stale + 1
                X, Y, Z = trial; cur = t
            else: stale += 1
print('%s seed %d mode %s Z_%d: %d triples of multisets counted in %.0f s, every assertion held (T <= 17104; T <= 16992 when N\'(X) is empty)' % (kind, seed, mode, n, cnt, time.time() - t0))
print('largest T met: %d (T_F %d, |N\'(X)| %d) at X %s Y %s Z %s' % bestall)
for k in sorted(best): print('   3-split of X %s, N\'(X) %s: largest T %d (T_F %d) at X %s Y %s Z %s' % ((k[0], 'not empty' if k[1] else 'empty') + tuple(best[k])))
