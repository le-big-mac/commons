# Referee: a test of the JOINT between W3's events (classes T_1, T_2 on Z_L, divisors d with 9 | d) and W1's
# (thirds B_t = (T_t - t)/3 on Z_(L/3), divisors with 3 | d), and of the combination's numbers x*, h*, y*, g.
# Exact: signed sums reduced modulo the cyclotomic polynomial in integers; all signings.
import sys, random
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kwall/referee-combination')
import mytable as M
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
_phi = {}
def cyclo(d):
    if d in _phi: return _phi[d]
    num = [0] * (d + 1); num[0] = -1; num[d] = 1          # X^d - 1, low degree first
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = [0] * (len(num) - len(den) + 1); r = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(den) - 1] // den[-1]
                for j, cj in enumerate(den): r[i + j] -= q[i] * cj
            assert not any(r); num = q
    _phi[d] = num; return num
_red = {}
def red(d):
    if d in _red: return _red[d]
    ph = cyclo(d); k = len(ph) - 1; rows = []
    cur = [0] * k
    if k == 0: raise ValueError
    cur[0] = 1
    for _ in range(d):
        rows.append(cur[:])
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(k): cur[j] -= top * ph[j]
    _red[d] = np.array(rows, dtype=np.int64); return _red[d]
_signs = {}
def signs(n):
    if n not in _signs:
        _signs[n] = np.array([[1 if (s >> i) & 1 else -1 for i in range(n)] for s in range(2 ** n)], dtype=np.int64)
    return _signs[n]
def flat(B, mod, d):
    S = signs(len(B))
    if d == 1: return S.sum(axis=1) == 0
    E = np.zeros((len(B), d), dtype=np.int64)
    for i, b in enumerate(B): E[i, b % d] = 1
    return ~np.any((S @ E) @ red(d), axis=1)
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
def gen(n, Mm, rng):
    kind = rng.choice(['rand', 'few', 'tri', 'tri9', 'pent', 'deep', 'pairs'])
    B = []
    if kind == 'rand': B = [rng.randrange(Mm) for _ in range(n)]
    elif kind == 'few':
        pool = [rng.randrange(Mm) for _ in range(rng.choice([2, 3, 4]))]; B = [rng.choice(pool) for _ in range(n)]
    elif kind == 'pairs':
        while len(B) < n: x = rng.randrange(Mm); B += [x, x]
    elif kind in ('tri', 'tri9'):
        st = Mm // 3 if kind == 'tri' or Mm % 9 else Mm // 9
        while len(B) + 3 <= n and rng.random() < 0.85: x = rng.randrange(Mm); B += [x, (x + st) % Mm, (x + 2 * st) % Mm]
        while len(B) + 2 <= n: x = rng.randrange(Mm); B += [x, x]
    elif kind == 'pent' and Mm % 5 == 0 and n >= 6:
        y = rng.randrange(Mm); B = [(y + j * Mm // 5) % Mm for j in range(1, 5)] + [(y + Mm // 3) % Mm, (y + 2 * Mm // 3) % Mm]
        while len(B) + 2 <= n: x = rng.randrange(Mm); B += [x, x]
    else:
        x0 = rng.randrange(3); cl = [x for x in range(Mm) if x % 3 == x0]
        st = Mm // 9 if Mm % 9 == 0 else Mm // 3
        while len(B) + 3 <= n and rng.random() < 0.8: x = rng.choice(cl); B += [x, (x + st) % Mm, (x + 2 * st) % Mm]
        while len(B) < n: B.append(rng.choice(cl))
    while len(B) < n: B.append(rng.randrange(Mm))
    return B[:n]
def study(B, t, L):
    """one class: T = t + 3B on Z_L and its third B on Z_(L/3); returns per-divisor flat sets (W3's indexing) and W1's numbers"""
    Mm = L // 3; n = len(B); T = [(t + 3 * b) % L for b in B]
    S = signs(n); sig = S.sum(axis=1)
    f3 = {d: flat(T, L, d) for d in divisors(L) if d % 9 == 0}             # W3: T flat at d, 9 | d
    f1 = {d: flat(B, Mm, d) for d in divisors(Mm) if d > 1}                # W1: B flat at d
    mism = sum(int(np.any(f3[3 * d] != f1[d])) for d in f1 if d % 3 == 0)  # Lemma L, set by set
    assert set(f3) == {3 * d for d in f1 if d % 3 == 0}
    F = np.zeros(2 ** n, dtype=bool)
    for d in f3: F |= f3[d]
    x = Fr(int(np.sum(F & (sig != 0))), 2 ** n)
    a = v3(Mm); delta = 0
    while delta < a and len({b % 3 ** (delta + 1) for b in B}) == 1: delta += 1
    H = np.zeros(2 ** n, dtype=bool); Nn = np.zeros(2 ** n, dtype=bool)
    for d in f1:
        if v3(d) > delta: H |= f1[d]
        if d % 3: Nn |= f1[d]
    h = Fr(int(np.sum(H & (sig == 0))), 2 ** n); y = Fr(int(np.sum(Nn & (sig != 0))), 2 ** n)
    return dict(f3=f3, sig=sig, x=x, h=h, y=y, mism=mism, n=n, delta=delta)
def pair(A1, A2):
    Fm = None
    for d in A1['f3']:
        o = np.outer(A1['f3'][d], A2['f3'][d]); Fm = o if Fm is None else (Fm | o)
    if Fm is None: return Fr(0), Fr(0)
    Z0 = np.outer(A1['sig'] == 0, A2['sig'] == 0); tot = Fm.size
    return Fr(int(np.sum(Fm & ~Z0)), tot), Fr(int(np.sum(Fm & Z0)), tot)
def bounds(n1, n2):
    a = M.size(n1, 'W1', True, 'B'); b = M.size(n2, 'W1', True, 'B')
    return a, b, min(M.gprod(a, b), M.gD(a, b)), M.gD_named(a, b), M.gD_named(b, a)
if __name__ == '__main__':
    seed = int(sys.argv[1]); npairs = int(sys.argv[2]); rng = random.Random(seed)
    # the pair of W1's text: thirds on Z_45, so classes on Z_135
    A1 = study([39, 10, 37, 38, 42, 35], 1, 135); A2 = study([27, 24, 33, 15, 12, 6], 2, 135)
    pg, pz = pair(A1, A2); a, b, g, g12, g21 = bounds(6, 6)
    print('W1\'s example as classes on Z_135: P(G) = %s (W1: 40/4096 = %s); depths %d, %d; combination\'s g(6,6) = %s' % (pg, Fr(40, 4096), A1['delta'], A2['delta'], g))
    cnt = dict(pairs=0, Gpos=0, fail=0, mism=0, xpos=0, ypos=0, hpos=0, eq=0); worst = {}; largest = {}
    Ls = [27, 81, 45, 135, 225, 315, 405]; sizes = [(6, 6), (6, 10), (10, 10), (2, 6), (4, 6), (6, 8), (8, 10), (2, 10), (4, 10), (8, 8)]
    for it in range(npairs):
        L = rng.choice(Ls); n1, n2 = rng.choice(sizes)
        if rng.random() < 0.5: n1, n2 = n2, n1
        A1 = study(gen(n1, L // 3, rng), 1, L); A2 = study(gen(n2, L // 3, rng), 2, L)
        pg, pz = pair(A1, A2); a, b, g, g12, g21 = bounds(n1, n2)
        cnt['pairs'] += 1; cnt['mism'] += A1['mism'] + A2['mism']; cnt['Gpos'] += pg > 0; cnt['eq'] += (pg == g and pg > 0)
        for A, q in ((A1, a), (A2, b)):
            cnt['xpos'] += A['x'] > 0; cnt['ypos'] += A['y'] > 0; cnt['hpos'] += A['h'] > 0
            if A['x'] > q.x or A['h'] > q.h or A['y'] > q.y: cnt['fail'] += 1; print('FAIL single', A['n'], A['x'], A['h'], A['y'])
        if pg > g or pz > a.c * b.c: cnt['fail'] += 1; print('FAIL pair', L, n1, n2, pg, g)
        key = (min(n1, n2), max(n1, n2))
        if pg / g > worst.get(key, (0,))[0] if g else False: worst[key] = (pg / g, pg, g)
    print('seed %d: %s' % (seed, cnt))
    print('largest P(G) / g by sizes:', {k: '%s of %s (%.3f)' % (v[1], v[2], float(v[0])) for k, v in sorted(worst.items())})
