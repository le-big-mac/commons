# Referee's own test of Theorem R (a),(b), Lemma G, Lemma L, Theorem P of the W3 text; all signings, exact integers.
# usage: mytest.py seed seconds mode     mode: 'three' (moduli 9..243), 'comp' (composite moduli), 'big' (r up to 16)
import sys, time, random
import numpy as np
from fractions import Fraction as Fr
from collections import Counter
import mytable as T
seed = int(sys.argv[1]); secs = float(sys.argv[2]); mode = sys.argv[3]
rng = random.Random(seed); t0 = time.time()
def divisors(L): return [d for d in range(1, L+1) if L % d == 0]
def primes(d): return [p for p in range(2, d+1) if d % p == 0 and all(p % q for q in range(2, int(p**.5)+1))]
_cy = {}
def cyclo(d):
    if d in _cy: return _cy[d]
    num = [0]*(d+1); num[0] = -1; num[d] = 1
    for e in divisors(d):
        if e < d:
            den = cyclo(e); q = [0]*(len(num)-len(den)+1); rem = num[:]
            for i in range(len(q)-1, -1, -1):
                q[i] = rem[i+len(den)-1]
                for j, cf in enumerate(den): rem[i+j] -= q[i]*cf
            assert not any(rem); num = q
    _cy[d] = num; return num
_rm = {}
def redmat(d):
    if d in _rm: return _rm[d]
    ph = cyclo(d); k = len(ph)-1
    rows = []; cur = [0]*k; cur[0] = 1
    if k == 0: raise ValueError
    for j in range(d):
        rows.append(cur[:])
        top = cur[-1]; nxt = [0] + cur[:-1]
        if top:
            for i in range(k): nxt[i] -= top*ph[i]
        cur = nxt
    assert cur == rows[0]          # X^d = 1 mod Phi_d
    _rm[d] = np.array(rows, dtype=np.float64); return _rm[d]
_S = {}
def signs(r):
    if r not in _S:
        a = np.arange(2**r, dtype=np.int64)
        _S[r] = np.stack([1 - 2*((a >> i) & 1) for i in range(r)], axis=1).astype(np.float64)
        if len(_S) > 3: _S.pop(next(iter(_S)))
    return _S[r]
def evals(S, cols, res, mod):
    out = {}
    Ssub = S[:, cols] if len(cols) else np.zeros((S.shape[0], 0))
    for d in divisors(mod):
        R = redmat(d)[np.array(res, dtype=np.int64) % d] if len(cols) else np.zeros((0, redmat(d).shape[1]))
        A = Ssub @ R
        ex = ~np.any(A[:, 1:] != 0, axis=1)
        out[d] = (ex, -np.rint(A[:, 0]).astype(np.int64))
    return out
BIG = 10**6
def distinct(pairs_):
    if not pairs_: return 0
    M = np.stack([np.where(ok, v, BIG) for ok, v in pairs_], axis=1); M.sort(axis=1)
    cnt = (M[:, 0] != BIG).astype(np.int64)
    if M.shape[1] > 1: cnt += ((M[:, 1:] != BIG) & (M[:, 1:] != M[:, :-1])).sum(1)
    return cnt
stats = Counter(); kinds = Counter(); maxes = {}
def note(key, val, D=None):
    if key not in maxes or val > maxes[key][0]: maxes[key] = (val, D)
fails = 0
def fail(msg, L, D):
    global fails
    fails += 1; print("FAILURE:", msg, "L =", L, "D =", D, flush=True)
def check(L, D, kind):
    r = len(D); S = signs(r); NS = 2**r
    a = 0
    while L % 3**(a+1) == 0: a += 1
    idx = {t: [i for i, b in enumerate(D) if b % 3 == t] for t in range(3)}
    n1, n2 = len(idx[1]), len(idx[2])
    assert n1 % 2 == 0 and n2 % 2 == 0
    sig = {t: (S[:, idx[t]].sum(1).astype(np.int64) if idx[t] else np.zeros(NS, dtype=np.int64)) for t in range(3)}
    E = evals(S, list(range(r)), D, L)
    Ein = evals(S, idx[0], [D[i]//3 for i in idx[0]], L//3)
    Ec = {t: evals(S, idx[t], [D[i] for i in idx[t]], L) for t in (1, 2)}
    Eth = {t: evals(S, idx[t], [(D[i]-t)//3 for i in idx[t]], L//3) for t in (1, 2)}
    flat = {t: {d: Ec[t][d][0] & (Ec[t][d][1] == 0) for d in Ec[t]} for t in (1, 2)}
    v1 = E[1][1]; same = lambda v: ((v - r) % 2 == 0)
    assert np.all(v1 == -(sig[0]+sig[1]+sig[2]))
    dl = divisors(L)
    # Lemma L
    for t in (1, 2):
        for d in dl:
            if d % 3 == 0:
                stats['L: (class, d) pairs'] += 1
                fl3 = Eth[t][d//3][0] & (Eth[t][d//3][1] == 0)
                if not np.array_equal(flat[t][d], fl3): fail("Lemma L t=%d d=%d" % (t, d), L, D)
                if idx[t] and flat[t][d].any() and d % 9 == 0: stats['L: occupied class flat for some signing at d, 9|d'] += 1
    # divisor 3
    ex3, v3 = E[3]
    if not np.array_equal(ex3, sig[1] == sig[2]) or np.any((v3 - v1 - 3*sig[1])[ex3] != 0): fail("divisor 3", L, D)
    A3 = (sig[1] == sig[2]) & (sig[1] != 0)
    if Fr(int(A3.sum()), NS) != T.t1(n1, n2) if (n1 and n2) else A3.any(): fail("t_1", L, D)
    # stripping (E1 Lemma 1) at 9 | d
    for d in dl:
        if d % 9 == 0:
            exd = flat[1][d] & flat[2][d] & Ein[d//3][0]
            if not np.array_equal(E[d][0], exd) or np.any((E[d][1] - Ein[d//3][1])[exd] != 0): fail("stripping d=%d" % d, L, D)
    # counts
    Vs = distinct([(E[d][0] & same(E[d][1]), E[d][1]) for d in dl])
    new = {}
    for d in dl:
        nw = E[d][0].copy()
        for p in primes(d): nw &= ~(E[d//p][0] & (E[d//p][1] == E[d][1]))
        new[d] = nw & same(E[d][1])
    pow3 = [3**i for i in range(0, a+1)]
    NA = sum((new[d].astype(np.int64) for d in dl if d % 9 and d not in (1, 3)), np.zeros(NS, dtype=np.int64))
    NBn = sum((new[d].astype(np.int64) for d in dl if d % 9 == 0 and d not in pow3), np.zeros(NS, dtype=np.int64))
    NB = distinct([(Ein[d2][0] & flat[1][3*d2] & flat[2][3*d2] & same(Ein[d2][1]) & (Ein[d2][1] != v1), Ein[d2][1]) for d2 in divisors(L//3) if d2 % 3 == 0])
    if isinstance(NB, int): NB = np.zeros(NS, dtype=np.int64)
    F = np.zeros(NS, dtype=bool); Ft = {1: np.zeros(NS, dtype=bool), 2: np.zeros(NS, dtype=bool)}
    for d in dl:
        if d % 9 == 0:
            F |= flat[1][d] & flat[2][d]; Ft[1] |= flat[1][d]; Ft[2] |= flat[2][d]
    Vin = distinct([(Ein[d2][0] & same(Ein[d2][1]), Ein[d2][1]) for d2 in divisors(L//3)])
    s0 = (sig[1] + sig[2] == 0)
    # Theorem R (a)
    if np.any(Vs > 1 + A3 + NA + NB): fail("R(a) first", L, D)
    if np.any(NB > F*(Vin - s0)): fail("R(a) N_B", L, D)
    Z = F & (sig[1] == 0) & (sig[2] == 0); G = F & ~Z; Zp = F & s0; Gp = F & ~s0
    if np.any(Vs > 1 + A3 + NA + Z*(Vin - 1) + G*Vin): fail("R(a) weak form", L, D)
    # (b) and independence
    sF, sVin = int(F.sum()), int(Vin.sum())
    if int((F*Vin).sum())*NS != sF*sVin: fail("independence F, V_same(D')", L, D)
    lhs = int(Vs.sum()); rhs = NS + int(A3.sum()) + int(NA.sum()) + int((F*Vin).sum()) - int(Zp.sum())
    if lhs > rhs: fail("R(b)", L, D)
    stats['R(b) equality'] += (lhs == rhs)
    # Lemma G
    z = {t: Fr(int((Ft[t] & (sig[t] == 0)).sum()), NS) for t in (1, 2)}; x = {t: Fr(int((Ft[t] & (sig[t] != 0)).sum()), NS) for t in (1, 2)}
    PZ, PG = Fr(int(Z.sum()), NS), Fr(int(G.sum()), NS)
    c1, c2 = T.c(n1), T.c(n2)
    if PZ > z[1]*z[2] or z[1] > c1 or z[2] > c2: fail("Lemma G, Z", L, D)
    if PG > x[1]*z[2] + z[1]*x[2] + x[1]*x[2]: fail("Lemma G, G", L, D)
    for t, n in ((1, n1), (2, n2)):
        if n >= 2:
            stats['x: occupied classes'] += 1; stats['x: classes with x > 0'] += (x[t] > 0)
            note('x, n=%d' % n, x[t], (L, sorted(D[i] for i in idx[t])))
            if x[t] > T.XB(n): fail("x(T) > X^B_n, t=%d" % t, L, D)
    # third-text events of the first layer at the powers of 3
    J = np.zeros(NS, dtype=bool); U3 = {1: np.zeros(NS, dtype=bool), 2: np.zeros(NS, dtype=bool)}
    for i in range(2, a+1):
        J |= flat[1][3**i] & flat[2][3**i]; U3[1] |= flat[1][3**i]; U3[2] |= flat[2][3**i]
    X3 = {t: Fr(int((U3[t] & (sig[t] != 0)).sum()), NS) for t in (1, 2)}
    PZ3, PYe = Fr(int((J & s0).sum()), NS), Fr(int((J & ~s0).sum()), NS)
    xi1, xi2 = T.xi(n1) if n1 else Fr(0), T.xi(n2) if n2 else Fr(0)
    h1, h2 = min(Fr(1, 4), c1), min(Fr(1, 4), c2)
    if X3[1] > xi1 or X3[2] > xi2: fail("X(B) > xi(n)", L, D)
    if PZ3 > c1*c2 + xi1*xi2: fail("third text's bound for P(Z)", L, D)
    if PYe > max(h1*xi2 + xi1*c2, c1*xi2 + xi1*h2) + xi1*xi2: fail("Lemma 5 bound for P(Y_e)", L, D)
    # Theorem P
    N3 = distinct([(E[d][0] & same(E[d][1]) & (E[d][1] != v1), E[d][1]) for d in pow3[1:]])
    if np.any(Vs > 1 + N3 + NA + NBn): fail("P: count", L, D)
    Ebar = evals(S, list(range(r)), [b % 3**a for b in D], 3**a)
    Vbar = distinct([(Ebar[d][0] & same(Ebar[d][1]), Ebar[d][1]) for d in pow3])
    if np.any(Vbar != 1 + N3): fail("P: E N_3 = K_same(D mod 3^a) - 1 (signing by signing)", L, D)
    EN3 = Fr(int(N3.sum()), NS); K = Fr(lhs, NS); uA = Fr(int(NA.sum()), NS); uB = Fr(int(NBn.sum()), NS)
    Kin = Fr(sVin, NS)
    t1v = T.t1(n1, n2) if (n1 and n2) else Fr(0)
    Phi = T.phi(t1v, c1, c2, xi1, xi2)
    if n1 + n2 > 0:
        if EN3 > Phi: fail("E N_3 > Phi(n1,n2): %s > %s" % (EN3, Phi), L, D)
        if EN3 > t1v + Fr(1, 6)*PZ3 + Fr(7, 6)*PYe: fail("E N_3 > left side of (I)", L, D)
        note('E N_3 / Phi, sizes (%d,%d)' % (min(n1, n2), max(n1, n2)), EN3/Phi, (L, D))
    if n1 >= 2 and n2 >= 2:
        stats['divided decorations of shape (1b)'] += 1
        if K - 1 > Phi + uA + uB: fail("Theorem P", L, D)
        Ub = T.U1s if max(n1, n2) <= 4 else T.U1
        if uA > Ub or uB > T.U2: fail("Lemma U: uA=%s uB=%s" % (uA, uB), L, D)
        kap = Fr(226173266, 10**9)
        g = T.XB(n1)*c2 + c1*T.XB(n2) + T.XB(n1)*T.XB(n2)
        Rv = t1v + Ub + c1*c2*kap + g*(1 + kap); Pv = Phi + Ub + T.U2
        if K - 1 > min(Rv, Pv): fail("Theorem 1 at this decoration", L, D)
        if Kin - 1 <= kap and K - 1 > t1v + uA + PZ*(Kin - 1) + PG*Kin: fail("R displayed", L, D)
        note('K_same', K, (L, D)); note('u_A', uA, (L, D)); note('u_B', uB, (L, D))
    note('P(G)', PG, (L, D)); note('P(Y_e)', PYe, (L, D))
    stats['decorations'] += 1; stats['signings'] += NS
    stats['decorations with P(G) > 0'] += (PG > 0); stats["decorations with P(G') > 0"] += bool(Gp.any())
    stats['decorations with sigma_1 = -sigma_2 != 0 and both flat at a common d (9|d)'] += bool((F & s0 & (sig[1] != 0)).any())
    stats['decorations with N_B > 0 at a signing in G'] += bool(((NB > 0) & G).any())
    stats['decorations with P(Y_e) > 0'] += (PYe > 0)
    stats['decorations with E N_3 > 1/8'] += (EN3 > Fr(1, 8))
    kinds['sizes (%d,%d)' % (n1, n2)] += 1; kinds['modulus %d' % L] += 1; kinds['elements %d' % r] += 1; kinds['kind ' + kind] += 1
# ---------- generators (thirds on Z_(L/3)) ----------
def third(n, L3, kind):
    a3 = 0
    while L3 % 3**(a3+1) == 0: a3 += 1
    out = []
    def tri():
        k = rng.randint(1, a3) if a3 else 0
        if not k: return [rng.randrange(L3) for _ in range(3)]
        y = rng.randrange(L3); s = L3 // 3**k
        return [(y + j*s) % L3 for j in range(3)]
    if kind == 'copies': return [rng.randrange(L3)]*n
    if kind == 'pairs':
        while len(out) < n: out += [rng.randrange(L3)]*2
        return out
    if kind == 'rand': return [rng.randrange(L3) for _ in range(n)]
    if kind == 'few':
        pool = [rng.randrange(L3) for _ in range(rng.randint(2, 4))]
        return [rng.choice(pool) for _ in range(n)]
    if kind == 'alpha':                       # a triple of pairs (fours), then pairs
        m = 2 if n < 12 or rng.random() < .5 else 4
        if n >= 3*m:
            t_ = tri(); out = [b for b in t_ for _ in range(m)]
        while len(out) < n: out += [rng.randrange(L3)]*2
        return out[:n]
    if kind == 'tri':                         # an even number of triples, then pairs; sometimes triples around one point
        if n < 6: return third(n, L3, 'pairs')
        nt = 2 if n < 12 or rng.random() < .5 else 4
        y0 = rng.randrange(L3)
        for _ in range(nt):
            t_ = tri()
            if rng.random() < .4 and a3:
                k = rng.randint(1, a3); s = L3 // 3**k
                t_ = [(y0 + rng.choice([0, 1, 2])*(L3//3**rng.randint(1, a3)) + j*s) % L3 for j in range(3)]
            out += t_
        while len(out) < n: out += [rng.randrange(L3)]*2
        return out
    if kind == 'penta' and L3 % 15 == 0 and n >= 6:
        y = rng.randrange(L3)
        out = [(y + j*L3//5) % L3 for j in range(1, 5)] + [(y + L3//3) % L3, (y + 2*L3//3) % L3]
        if n >= 10 and rng.random() < .5: out = [(y + j*L3//5) % L3 for j in range(5)] + [(rng.randrange(L3) + j*L3//5) % L3 for j in range(5)]
        while len(out) < n: out += ([rng.randrange(L3)]*2 if rng.random() < .6 or n - len(out) < 6 else tri() + tri())
        return out[:n] if len(out[:n]) == n else third(n, L3, 'rand')
    return third(n, L3, rng.choice(['tri', 'alpha', 'pairs']))
def inner(m, L3, kind):
    a3 = 0
    while L3 % 3**(a3+1) == 0: a3 += 1
    out = []
    if m <= 0: return out
    if kind == 'chain' and a3:
        j = 1
        while len(out) + 4 <= m and j <= a3:
            for t in (1, 2):
                x = t*3**(j-1) + 3**j*rng.randrange(L3//3**j) if rng.random() < .5 else (t*3**(j-1)) % L3
                out += [x % L3]*2
            j += 1
        while len(out) < m: out.append(0 if rng.random() < .5 else rng.randrange(L3))
        return out
    if kind == 'fours' and a3 and m >= 4:
        t = rng.choice((1, 2)); out = [t]*min(4, m)
        if m >= 8: out += [3 - t]*4
        while len(out) < m: out.append((3*rng.randrange(max(1, L3//3))) % L3)
        return out
    if kind == 'layered' and a3 and m >= 4:   # the inner decoration has a first layer of its own
        na = rng.choice([2, 4, 6]) if m >= 6 else 2
        nb = max(0, min(m - na, rng.choice([0, 2, 2, 4, 6])))
        if a3 >= 2:
            A = [1 + 3*b for b in third(na, L3//3, rng.choice(['tri', 'alpha', 'pairs', 'copies']))]
            B = [2 + 3*b for b in third(nb, L3//3, rng.choice(['tri', 'alpha', 'pairs', 'copies']))] if nb else []
        else:
            A = [1 + 3*rng.randrange(L3//3)]*na; B = [2 + 3*rng.randrange(L3//3)]*nb
        out = A + B
        while len(out) < m: out.append((3*rng.randrange(max(1, L3//3))) % L3)
        return out
    if kind == 'pairs':
        while len(out) + 2 <= m: out += [rng.randrange(L3)]*2
        while len(out) < m: out.append(rng.randrange(L3))
        return out
    if kind == 'mult3': return [(3*rng.randrange(max(1, L3//3))) % L3 for _ in range(m)]
    return [rng.randrange(L3) for _ in range(m)]
if mode == 'three': mods, rmax = [9, 27, 27, 81, 81, 243], 14
elif mode == 'comp': mods, rmax = [45, 135, 135, 405, 63, 189, 315, 225], 13
elif mode == 'comp2': mods, rmax = [675, 945, 567, 1215, 99, 495], 12
else: mods, rmax = [27, 81, 135, 45, 243], 16
sizes = [(2, 2), (2, 4), (4, 4), (2, 6), (4, 6), (6, 6), (6, 6), (2, 8), (4, 8), (6, 8), (2, 10), (4, 10), (2, 12), (0, 6), (0, 8), (0, 2), (6, 2), (6, 4), (8, 2), (10, 2), (0, 10)]
if mode == 'big': sizes = [(6, 6), (6, 8), (8, 8), (6, 10), (4, 10), (2, 12), (4, 12), (2, 14), (2, 10), (8, 6), (10, 6), (10, 4)]
ckinds = ['tri', 'alpha', 'penta', 'pairs', 'copies', 'rand', 'few', 'tri', 'alpha']
ikinds = ['chain', 'chain', 'fours', 'layered', 'pairs', 'mult3', 'rand']
while time.time() - t0 < secs:
    L = rng.choice(mods); n1, n2 = rng.choice(sizes)
    if n1 + n2 > rmax: continue
    if L >= 300 and n1 + n2 > 14: continue
    cap = rmax if L < 300 else min(rmax, 14)
    m = rng.randint(0, cap - n1 - n2) if mode != 'big' else cap - n1 - n2 - rng.choice([0, 0, 1, 2])
    m = max(m, 0)
    k1, k2, ki = rng.choice(ckinds), rng.choice(ckinds), rng.choice(ikinds)
    D = [(1 + 3*b) % L for b in third(n1, L//3, k1)] + [(2 + 3*b) % L for b in third(n2, L//3, k2)] + [(3*b) % L for b in inner(m, L//3, ki)]
    if sum(1 for b in D if b % 3 == 1) != n1 or sum(1 for b in D if b % 3 == 2) != n2: print("generator error", L, D); continue
    check(L, D, "classes %s/%s" % tuple(sorted((k1, k2))))
    kinds['inner ' + ki] += 1; kinds['class1 ' + k1] += 1; kinds['class2 ' + k2] += 1
print("seed", seed, "mode", mode, "seconds", int(time.time() - t0), "failures", fails)
for k in sorted(stats): print("  %-80s %d" % (k, stats[k]))
for pre in ('sizes', 'modulus', 'elements', 'class1', 'class2', 'inner'):
    print("by " + pre + ": " + ", ".join("%s: %d" % (k[len(pre)+1:], v) for k, v in sorted(kinds.items()) if k.startswith(pre + ' ')))
for k in sorted(maxes):
    v, D = maxes[k]; print("largest %-28s %s = %.6f   %s" % (k, v, float(v), D))
