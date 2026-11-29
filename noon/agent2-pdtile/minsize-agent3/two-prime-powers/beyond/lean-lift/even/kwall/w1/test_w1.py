"""Exact tests of W1's lemmas: all signings of each multiset, exact integer arithmetic (reduction modulo the
cyclotomic polynomial Phi_d over the integers), exact fractions for every comparison.

usage: test_w1.py MODE SEED [COUNT]
 MODE: ex6-9, ex6-15, ex6-27, ex8-9, ex8-15, ex10-9   every multiset containing 0
       rnd-M-n   COUNT random / structured multisets of n elements on Z_M
       pairs-M-n1-n2   COUNT pairs for Lemma D on Z_M
Checks, for each multiset B (n even) on Z_M, 3 | M:
 (A)  for d = 3^i m, i <= depth: flat at d iff flat at m;   z = c_n if depth >= 1
 (B)  y = 0 for n <= 8;  y <= 14671/10^6 always (max recorded)
 (C)  h <= min_u bb(n - r_u) c(r_u) for the class sizes modulo 3^(depth+1)
 (X)  x <= xbar <= x*(n);  xbar <= P(X3) + sum over live (q, i) of P(L_(q,i), sigma != 0)   (Lemma P)
 (L)  for every live level (q, i) and every full group G there: P(L_(q,i), sigma != 0) <= lambda_q(shape; R; sigma)
      and P(L_(q,i)) <= lambda_q(shape; R) ; for a level below another live level: P(L) <= 2^-(q-1) Top_q(n - 2(q-1))
 (D)  for pairs: P(G) <= h_s x_d + x_s (z_d + x_d) + [depth_s >= 1] (c_s - h_s) y_d  with the TRUE values, s the shallower
"""
import sys, random, itertools
from fractions import Fraction as Fr
import numpy as np
import w1_bounds as w

def divisors(M): return [d for d in range(1, M + 1) if M % d == 0]
def v_p(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def prime_factors(n):
    out = []; p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    return out

_phi = {}
def cyclo(d):
    """Phi_d as a list of ints, low degree first"""
    if d in _phi: return _phi[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = [0] * (len(num) - len(den) + 1); r = num[:]
            for k in range(len(q) - 1, -1, -1):
                q[k] = r[k + len(den) - 1]          # den is monic
                if q[k]:
                    for j, a in enumerate(den): r[k + j] -= q[k] * a
            assert not any(r)
            num = q
    _phi[d] = num
    return num
_red = {}
def redmat(d):
    """row y = X^y reduced modulo Phi_d (integers)"""
    if d in _red: return _red[d]
    ph = cyclo(d); deg = len(ph) - 1
    rows = []; cur = [0] * deg
    if deg == 0: raise ValueError
    cur[0] = 1
    for y in range(d):
        rows.append(cur[:])
        top = cur[-1]; cur = [0] + cur[:-1]
        if top:
            for j in range(deg): cur[j] -= top * ph[j]
    _red[d] = np.array(rows, dtype=np.int64)
    return _red[d]
_signs = {}
def signs(n):
    if n not in _signs:
        a = np.array(list(itertools.product((1, -1), repeat=n)), dtype=np.int64)
        _signs[n] = a
    return _signs[n]

class Info: pass
def analyse(B, M):
    n = len(B); S = signs(n); N = S.shape[0]; bs = np.array(B)
    sig = S.sum(1); z0 = sig == 0
    flat = {1: z0}
    for d in divisors(M):
        if d > 1:
            V = redmat(d)[bs % d]
            flat[d] = ~(S @ V).any(1)
    a = v_p(M, 3)
    depth = 0
    while depth < a and len(set(b % 3 ** (depth + 1) for b in B)) == 1: depth += 1
    I = Info(); I.n = n; I.B = B; I.depth = depth; I.flat = flat; I.z0 = z0; I.N = N
    D3 = [d for d in flat if d % 3 == 0]; Dn = [d for d in flat if d % 3 and d > 1]
    F = np.zeros(N, bool); Nn = np.zeros(N, bool); Hh = np.zeros(N, bool); anybad = z0.copy()
    for d in D3: F |= flat[d]
    for d in Dn: Nn |= flat[d]
    for d in D3:
        if v_p(d, 3) > depth: Hh |= flat[d]
    for d in flat: anybad |= flat[d]
    fr = lambda arr: Fr(int(arr.sum()), N)
    I.x = fr(F & ~z0); I.z = fr(F & z0); I.y = fr(Nn & ~z0); I.h = fr(Hh & z0); I.chi = fr(Hh & ~z0)
    I.xbar = fr(anybad & ~z0); I.F = F; I.D3 = sorted(D3)
    # (A)
    for d in D3:
        i = v_p(d, 3)
        if i <= depth:
            assert (flat[d] == flat[d // 3 ** i]).all(), ('A', B, M, d)
    if depth >= 1: assert I.z == w.c(n), ('A z', B, M)
    # (C)
    if depth < a:
        mod = 3 ** (depth + 1)
        cls = {}
        for b in B: cls[b % mod] = cls.get(b % mod, 0) + 1
        r = sorted(cls.values(), reverse=True) + [0, 0]
        r = r[:3]
        bound = min(w.bb(n - ru) * w.c(ru) for ru in r if n - ru >= 1)
        assert I.h <= bound, ('C', B, M, I.h, bound)
        assert I.h <= (w.c(n - 2) / 2 if n >= 4 else 0), ('C2', B, M, I.h)
        I.hb = bound
    else:
        assert I.h == 0 and I.chi == 0
    # (X), (L)
    X3 = np.zeros(N, bool)
    for d in D3:
        if d == 3 ** v_p(d, 3): X3 |= flat[d]
    total = fr(X3 & ~z0)
    I.x3 = total
    I.levels = []
    for q in prime_factors(M):
        if q < 5: continue
        seen_live = False
        for i in range(1, v_p(M, q) + 1):
            groups = {}
            for b in B: groups.setdefault(b % q ** (i - 1), {}).setdefault(b % q ** i, []).append(b)
            full = [g for g in groups.values() if len(g) == q]
            if not full: continue
            L = np.zeros(N, bool)
            for d in flat:
                if d > 1 and max(prime_factors(d)) == q and v_p(d, q) == i: L |= flat[d]
            pL = fr(L); pLs = fr(L & ~z0)
            total += pLs
            for g in full:
                shape = tuple(sorted((len(t) for t in g.values()), reverse=True)); R = n - sum(shape)
                assert pLs <= w.lam(shape, q, R, True), ('L sigma', B, M, q, i, shape, R, pLs, w.lam(shape, q, R, True))
                assert pL <= w.lam(shape, q, R, False), ('L', B, M, q, i, shape, R, pL, w.lam(shape, q, R, False))
                I.levels.append((q, i, shape, R, pLs, pL))
            if seen_live:
                bd = Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if n - 2 * (q - 1) >= q else Fr(0)
                assert pL <= bd, ('deep', B, M, q, i, pL, bd)
            seen_live = True
    assert I.xbar <= total, ('P', B, M, I.xbar, total)
    assert I.x <= I.xbar
    return I

def masks(I):
    m = np.zeros(I.N, dtype=np.int64)
    for k, d in enumerate(I.D3): m |= I.flat[d].astype(np.int64) << k
    hist = {}
    for mk, zz in zip(m.tolist(), I.z0.tolist()):
        hist[(mk, zz)] = hist.get((mk, zz), 0) + 1
    return hist

def crt(M, comps, n):
    out = []
    for j in range(n):
        x = 0
        for pk, res in comps:
            other = M // pk
            x += res[j] * (other * pow(other, -1, pk) if pk > 1 and other > 1 else 1)
        out.append(x % M)
    return out

def gen_aligned(M, n, rng):
    """a full group of a prime q >= 5 whose subclasses are placed in the tree of 3 so that the slices can be equal:
    single elements at one residue b0 modulo 3^a, a subclass of two at b0 + s, b0 + 2s (s = 3^j), larger ones mostly at b0"""
    ps = prime_factors(M); qs = [p for p in ps if p >= 5 and p <= n]
    if not qs or 3 not in ps: return None
    q = rng.choice(qs); pk3 = 3 ** v_p(M, 3); pkq = q ** v_p(M, q)
    R = rng.choice([0, 0, 0, 0, 2, 3, 4, 5]) if n - q >= 5 else 0
    extra = n - q - R
    sizes = [1] * q
    for _ in range(extra): sizes[rng.choice([0, 0, 0, 0, 1, 1, 2, rng.randrange(q)])] += 1
    b0 = rng.randrange(pk3); st = 3 ** rng.randrange(v_p(M, 3)); pool3 = [b0, (b0 + st) % pk3, (b0 + 2 * st) % pk3]
    i = rng.randint(1, v_p(M, q)); base = rng.randrange(pkq); stq = q ** (i - 1)
    r3 = []; rq = []
    for t in range(q):
        sz = sizes[t]
        if sz == 1: loc = [b0]
        elif sz == 2: loc = rng.choice([[pool3[1], pool3[2]], [pool3[1], pool3[2]], [b0, b0], [rng.choice(pool3), rng.choice(pool3)]])
        else:
            c = rng.random()
            if c < 0.4: loc = [b0] * sz
            elif c < 0.7: loc = [b0] * (sz - 2) + [pool3[1], pool3[2]]
            else: loc = [rng.choice(pool3) for _ in range(sz)]
        r3 += loc; rq += [(base + t * stq) % pkq] * sz
    for _ in range(R):
        r3.append(rng.choice(pool3)); rq.append(rng.choice([(base + stq * q) % pkq, rng.randrange(pkq), (base + 1) % pkq]))
    comps = [(pk3, r3), (pkq, rq)]
    for p in ps:
        if p not in (3, q):
            pk = p ** v_p(M, p); v = rng.randrange(pk)
            comps.append((pk, [v if rng.random() < 0.9 else rng.randrange(pk) for _ in range(n)]))
    return crt(M, comps, n)

def gen(M, n, rng):
    kind = rng.choice(['random', 'few', 'crt', 'crt', 'pairs', 'crt3', 'aligned', 'aligned', 'aligned'])
    ps = prime_factors(M)
    if kind == 'aligned':
        B = gen_aligned(M, n, rng)
        if B is not None: return B
        kind = 'crt'
    if kind == 'random': return [rng.randrange(M) for _ in range(n)]
    if kind == 'few':
        pool = [rng.randrange(M) for _ in range(rng.randint(2, 6))]
        return [rng.choice(pool) for _ in range(n)]
    if kind == 'pairs':
        pool = [rng.randrange(M) for _ in range(n // 2)]
        return pool + pool
    # crt: residues modulo each prime power chosen from patterns, combined
    comps = []
    for p in ps:
        pk = p ** v_p(M, p)
        style = rng.choice(['one', 'full', 'full', 'tree', 'rand'])
        if kind == 'crt3' and p == 3: style = 'tree'
        if style == 'one': res = [rng.randrange(pk)] * n
        elif style == 'rand': res = [rng.randrange(pk) for _ in range(n)]
        elif style == 'full':   # a full group at a random level: p residues c + t*p^(i-1), then the rest heavy or random
            i = rng.randint(1, v_p(M, p)); base = rng.randrange(pk); step = p ** (i - 1)
            res = [(base + t * step) % pk for t in range(p)]
            while len(res) < n:
                res.append(rng.choice(res) if rng.random() < 0.8 else rng.randrange(pk))
            res = res[:n]; rng.shuffle(res)
        else:                   # tree: few residues of the form base + digits
            pool = [rng.randrange(pk)]
            for _ in range(rng.randint(1, 4)):
                pool.append((rng.choice(pool) + rng.choice([1, p - 1, 2]) * p ** rng.randrange(v_p(M, p))) % pk)
            res = [rng.choice(pool) for _ in range(n)]
        comps.append((pk, res))
    out = []
    for j in range(n):
        x = 0
        for pk, res in comps:
            other = M // pk
            x += res[j] * other * pow(other, -1, pk)
        out.append(x % M)
    return out

def summary(stats):
    for key in sorted(stats): print('  ', key, stats[key])

def run_single(Bs, M, label):
    cnt = 0; mx = {}
    npos = {'x>0': 0, 'y>0': 0, 'h>0': 0, 'live levels': 0, 'levels with P(L)>0': 0, 'depth>=1': 0}
    for B in Bs:
        I = analyse(B, M); n = I.n; cnt += 1
        xs = w.XBAR.get(n)
        assert I.xbar <= xs, ('X', B, M, I.xbar, xs)
        if n <= 8: assert I.y == 0, ('B', B, M, I.y)
        assert I.y <= Fr(14671, 10 ** 6), ('B2', B, M, I.y)
        for nm, val in (('x', I.x), ('xbar', I.xbar), ('y', I.y), ('h', I.h), ('z', I.z)):
            if val > mx.get((n, nm), (Fr(-1), None))[0]: mx[(n, nm)] = (val, sorted(B))
        npos['x>0'] += I.x > 0; npos['y>0'] += I.y > 0; npos['h>0'] += I.h > 0; npos['depth>=1'] += I.depth >= 1
        npos['live levels'] += len(I.levels); npos['levels with P(L)>0'] += sum(1 for l in I.levels if l[5] > 0)
        for (q, i, shape, R, pLs, pL) in I.levels:
            key = (n, 'largest P(L_(q,i), sigma != 0)', q)
            if pLs > mx.get(key, (Fr(-1), None))[0]: mx[key] = (pLs, (shape, R, sorted(B)))
    print('%s: %d multisets on Z_%d, no failure.  counts: %s' % (label, cnt, M, npos))
    for key in sorted(mx, key=str): print('   max', key, '=', mx[key][0], 'at', mx[key][1])

if __name__ == '__main__':
    mode = sys.argv[1]; seed = int(sys.argv[2]); count = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    rng = random.Random(seed)
    # x*(n) for the comparison (X): the proved bounds
    w.XBAR.update({2: Fr(0), 4: Fr(0), 6: Fr(1, 32), 8: Fr(1, 32)})
    for n in range(10, 21, 2):
        tot = w.xi(n)
        for q in w.primes_upto(n):
            pv, _ = w.psi(q, n); lev = (n - 1) // (q - 1)
            tot += pv + ((lev - 1) * Fr(1, 2 ** (q - 1)) * w.top(q, n - 2 * (q - 1)) if lev >= 2 and n - 2 * (q - 1) >= q else 0)
        w.XBAR[n] = tot
    t = mode.split('-')
    if t[0].startswith('ex'):
        n = int(t[0][2:]); M = int(t[1])
        Bs = ([0] + list(c) for c in itertools.combinations_with_replacement(range(M), n - 1))
        run_single(Bs, M, mode)
    elif t[0] == 'rnd':
        M = int(t[1]); n = int(t[2])
        run_single((gen(M, n, rng) for _ in range(count)), M, mode + ' seed %d' % seed)
    elif t[0] == 'pairs':
        M = int(t[1]); n1 = int(t[2]); n2 = int(t[3])
        pool = {n1: [], n2: []}
        for n in set((n1, n2)):
            tries = 0
            while len(pool[n]) < 60 and tries < 6000:
                tries += 1
                B = gen(M, n, rng); I = analyse(B, M)
                if I.x > 0 or (I.h > 0 and rng.random() < 0.15) or rng.random() < 0.01:
                    I.hist = masks(I); pool[n].append(I)
        done = 0; pos = 0; eq = 0; mx = (Fr(-1), None); worst = None
        for _ in range(count):
            I1 = rng.choice(pool[n1]); I2 = rng.choice(pool[n2])
            num = 0
            for (m1, z1), c1 in I1.hist.items():
                if m1 == 0: continue
                for (m2, z2), c2 in I2.hist.items():
                    if m1 & m2 and not (z1 and z2): num += c1 * c2
            pG = Fr(num, I1.N * I2.N)
            s, d = (I1, I2) if I1.depth <= I2.depth else (I2, I1)
            def bound(s, d): return s.h * d.x + s.x * (d.z + d.x) + (w.c(s.n) - s.h) * d.y * (1 if s.depth >= 1 else 0)
            bd = bound(s, d)
            if I1.depth == I2.depth: bd = min(bd, bound(d, s))
            assert pG <= bd, ('D', I1.B, I2.B, M, pG, bd)
            crude = I1.x * w.c(n2) + w.c(n1) * I2.x + I1.x * I2.x
            assert pG <= crude
            done += 1; pos += pG > 0; eq += (pG == bd and pG > 0)
            if pG > mx[0]: mx = (pG, (sorted(I1.B), sorted(I2.B), 'bound', bd, 'crude', crude))
        print('%s seed %d: pool %d and %d multisets (with x > 0: %d, %d); %d pairs, no failure; P(G) > 0 in %d; equality with the bound in %d; largest P(G) = %s at %s'
              % (mode, seed, len(pool[n1]), len(pool[n2]), sum(1 for I in pool[n1] if I.x > 0), sum(1 for I in pool[n2] if I.x > 0), done, pos, eq, mx[0], mx[1]))
