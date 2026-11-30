# Referee's own counter (second referee of R16a): written from the definitions, shares no code with the authors.
# "bad at d": sum_b eps_b x^(b mod d) is divisible by the cyclotomic polynomial Phi_d (integer arithmetic).
# Screen: one random integer functional on the residue vector; every signing that passes is checked on the WHOLE
# integer vector (float64 matmul of integers far below 2^53 is exact).
# Index k of a signing: eps_b = +1 if bit b of k is 0, -1 if it is 1.
import numpy as np, sys, time

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def v3(d):
    c = 0
    while d % 3 == 0:
        d //= 3; c += 1
    return c

def mobius(n):
    r = 1; p = 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0: return 0
            r = -r
        p += 1
    if n > 1: r = -r
    return r

_PHI = {}
def cyclo(d):
    # coefficients of Phi_d, lowest first, python ints
    if d in _PHI: return _PHI[d]
    num = [1]
    for e in divisors(d):
        if mobius(d // e) == 1:
            new = [0] * (len(num) + e)
            for i, a in enumerate(num):
                if a:
                    new[i + e] += a; new[i] -= a
            num = new
    for e in divisors(d):
        if mobius(d // e) == -1:
            # exact division by x^e - 1 :  num[k] = q[k-e] - q[k]
            q = [0] * (len(num) - e)
            for k in range(len(q)):
                q[k] = (q[k - e] if k >= e else 0) - num[k]
            # check remainder
            for k in range(len(q), len(num)):
                assert num[k] == (q[k - e] if k - e < len(q) else 0), "division not exact"
            num = q
    while num[-1] == 0: num.pop()
    assert num[-1] == 1
    _PHI[d] = num
    return num

_ROWS = {}
def rows(d, residues):
    # x^r mod Phi_d for the residues asked; int64 array len(residues) x phi(d)
    phi = cyclo(d); deg = len(phi) - 1
    key = d
    if key in _ROWS:
        tab = _ROWS[key]
        return tab[np.array(residues)].astype(np.int64)
    low = np.array(phi[:deg], dtype=np.int64)
    full = (d * deg <= 40_000_000)
    need = set(residues); top = max(residues)
    tab = np.zeros((d, deg), dtype=np.int8) if full else None
    got = {}
    r = np.zeros(deg, dtype=np.int64); r[0] = 1
    lim = d if full else top + 1
    for k in range(lim):
        if full:
            assert np.abs(r).max() < 127
            tab[k] = r
        elif k in need:
            got[k] = r.copy()
        lead = r[deg - 1]
        r = np.roll(r, 1); r[0] = 0
        if lead: r -= lead * low
    if full:
        # after d steps x^d = 1
        assert r[0] == 1 and not r[1:].any()
        _ROWS[key] = tab
        return tab[np.array(residues)].astype(np.int64)
    return np.array([got[x] for x in residues], dtype=np.int64)

def signed_sums(v):
    s = np.zeros(1, dtype=np.int64)
    for x in v:
        s = np.concatenate([s + x, s - x])
    return s

def badsets(B, n, rng, divs=None):
    # dict d -> boolean array over all 2^m signings, for the divisors d > 1 of n (or those given)
    m = len(B); N = 1 << m; h = m // 2
    out = {}
    bits = np.arange(m)
    for d in (divs if divs is not None else divisors(n)):
        if d == 1: continue
        M = rows(d, [b % d for b in B])
        assert np.abs(M).max() < (1 << 20)
        r = rng.integers(-(1 << 20), 1 << 20, size=M.shape[1])
        v = M @ r
        lo = signed_sums(v[:h]); hi = signed_sums(v[h:])
        tot = (hi[:, None] + lo[None, :]).ravel()
        cand = np.flatnonzero(tot == 0)
        arr = np.zeros(N, dtype=bool)
        if len(cand):
            Mf = M.astype(np.float64)
            step = max(1, 20_000_000 // M.shape[1])
            for a in range(0, len(cand), step):
                cc = cand[a:a + step]
                sg = (1 - 2 * ((cc[:, None] >> bits) & 1)).astype(np.float64)
                res = sg @ Mf
                ok = ~res.any(axis=1)
                arr[cc[ok]] = True
        out[d] = arr
    return out

PC16 = np.array([bin(i).count("1") for i in range(1 << 16)], dtype=np.int64)
def popc(a):
    return PC16[a & 0xFFFF] + PC16[(a >> 16) & 0xFFFF]

def OR(arrs, N):
    r = np.zeros(N, dtype=bool)
    for a in arrs: r |= a
    return r

def split3(B, n):
    # split level and classes (lists of indices), or (None, [all])
    k = v3(n)
    for j in range(1, k + 1):
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=lambda v: (-len(v), v))
    return None, [list(range(len(B)))]

def mask(idx):
    r = 0
    for i in idx: r |= 1 << i
    return r

def sumon(karr, msk):
    return bin(msk).count("1") - 2 * popc(karr & msk)

# T16's table: (II \ F_0, III \ F_0) as in the final text of T16 (typed from the table; checked by rf_tables.py)
T16 = {(16,): (0, 0), (15, 1): (0, 0), (14, 2): (None, 1228), (13, 3): (0, 1886), (12, 4): (None, 924), (11, 5): (None, 2092),
       (10, 6): (None, 1384), (9, 7): (None, 2028), (8, 8): (None, 1184), (14, 1, 1): (1202, 0), (13, 2, 1): (0, 0),
       (12, 3, 1): (990, 0), (12, 2, 2): (1618, 584), (11, 4, 1): (932, 0), (11, 3, 2): (694, 936), (10, 5, 1): (920, 0),
       (10, 4, 2): (1728, 480), (10, 3, 3): (990, 664), (9, 6, 1): (1016, 0), (9, 5, 2): (368, 1140), (9, 4, 3): (1136, 756),
       (8, 7, 1): (910, 0), (8, 6, 2): (1720, 448), (8, 5, 3): (920, 828), (8, 4, 4): (1880, 288), (7, 7, 2): (338, 924),
       (7, 6, 3): (936, 832), (7, 5, 4): (1038, 768), (6, 6, 4): (1890, 336), (6, 5, 5): (1012, 768)}

def rowW(sp):
    # the number of Lemma W20 for X_W by the 3-split of C (without s_C)
    if sp == (12, 2, 2): return 2202
    if sp == (6, 6, 4): return 2208
    a, b = T16[sp]
    if len(sp) <= 2: return b
    return a + b

def analyse16(C, n, rng):
    # a multiset of sixteen elements by itself: II, III, F_0, N' and the pieces of T16's rows
    N = 1 << 16; K = np.arange(N)
    bad = badsets(C, n, rng)
    j1, cl = split3(C, n)
    sp = tuple(len(c) for c in cl)
    tot = 16 - 2 * popc(K)
    F0 = tot == 0
    Np = OR([bad[d] for d in bad if d % 3], N) & ~F0
    if j1 is None:
        II = np.zeros(N, bool); III = np.zeros(N, bool)
    else:
        II = OR([bad[d] for d in bad if v3(d) == j1], N)
        III = OR([bad[d] for d in bad if v3(d) > j1], N)
    low = OR([bad[d] for d in bad if d % 3 == 0 and (j1 is None or v3(d) < j1)], N)
    assert not (low & ~F0 & ~Np).any(), "Lemma T, first case, fails for C"
    BAD = OR(list(bad.values()), N) & ~F0
    res = dict(sp=sp, j1=j1, bad=bad, F0=F0, Np=Np, II=II, III=III, BAD=BAD, cl=cl)
    res['nII'] = int((II & ~F0).sum()); res['nIII'] = int((III & ~F0).sum()); res['nNp'] = int(Np.sum())
    res['nBAD'] = int(BAD.sum())
    res['X'] = int((BAD & ~Np).sum())      # the largest X_W that this C can have (pairs of equal elements)
    res['XIIuIII'] = int(((II | III) & ~F0).sum())
    # U(C, D0) = the signings c outside F_0(C), bad at some 3^j e with j >= j1 and e | D0, and bad at no g > 1 dividing D0:
    # what W can take from C if the two pairs are congruent exactly modulo 3^k D0; the proof of Lemma W20 uses of W
    # only (star), so it bounds every U(C, D0) by the row's number.  D0 = n0 gives X; D0 = 1 the pure powers of 3.
    Z = np.zeros(N, bool)
    for d in bad:
        if d % 3 == 0:
            e = d // 3 ** v3(d)
            z = bad[d] & ~F0
            for g in divisors(e):
                if g > 1: z = z & ~bad[g]
            Z |= z
    res['Z'] = int(Z.sum())
    if j1 is not None: assert not (Z & ~(II | III)).any(), "Z outside II u III"
    else: assert res['Z'] == 0
    res['Umax'] = 0; res['UD'] = None
    if j1 is not None:
        k3 = v3(n); n0 = n // 3 ** k3
        for D0 in divisors(n0):
            good = OR([bad[d] for d in bad if v3(d) >= j1 and D0 % (d // 3 ** v3(d)) == 0], N)
            excl = OR([bad[g] for g in bad if g % 3 and D0 % g == 0], N)
            u = int((good & ~F0 & ~excl).sum())
            if u > res['Umax']: res['Umax'] = u; res['UD'] = D0
    if len(sp) == 3:
        s = [sumon(K, mask(c)) for c in cl]
        eq = (s[0] == s[1]) & (s[1] == s[2])
        res['eq'] = eq
        res['S1C'] = II & ~F0 & ~eq          # for (6,6,4): the set S' of T16's Lemma E664
        res['nS1C'] = int(res['S1C'].sum())
        res['nTC'] = int((II & ~F0 & eq).sum())
    return res

def Zset(r, n):
    N = 1 << 16; Z = np.zeros(N, bool); bad = r['bad']
    for d in bad:
        if d % 3 == 0:
            e = d // 3 ** v3(d)
            z = bad[d] & ~r['F0']
            for g in divisors(e):
                if g > 1: z = z & ~bad[g]
            Z |= z
    return Z

def check16(r):
    # T16's columns as bounds for ALL of II \ F_0 and III \ F_0 (what Lemma W20 takes); returns list of failures
    sp = r['sp']; a, b = T16[sp]; f = []
    if sp == (12, 2, 2):
        if int((r['II'] & ~r['F0'] & ~r['Np']).sum()) > 1618: f.append('II*')
        if int((r['III'] & ~r['F0'] & ~r['Np']).sum()) > 584: f.append('III*')
    else:
        if len(sp) == 3 and r['nII'] > a: f.append('II %d > %d' % (r['nII'], a))
        if r['nIII'] > b: f.append('III %d > %d' % (r['nIII'], b))
    if sp == (6, 6, 4):
        if r['nS1C'] > 18: f.append('S1C')
        if r['nTC'] > 1872: f.append('TC')
    if r['X'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('X %d > row' % r['X'])
    if r['Z'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('Z %d > row' % r['Z'])
    if r['Umax'] > rowW(sp) + (r['nS1C'] if sp == (6, 6, 4) else 0): f.append('U %d > row at D0 = %s' % (r['Umax'], r['UD']))
    return f

H18 = {(4, 4, 4, 4, 2), (6, 4, 4, 2, 2), (6, 6, 2, 2, 2), (8, 4, 2, 2, 2)}
def fullgroup5(A, n):
    # sizes if A is one full group at a level of 5 (first level at which it meets more than one class has five classes)
    q = 5
    while n % q == 0:
        cl = {}
        for b in A: cl[b % q] = cl.get(b % q, 0) + 1
        if len(cl) > 1:
            return tuple(sorted(cl.values(), reverse=True)) if len(cl) == 5 else None
        q *= 5
    return None

def analyseA(A, n0, rng):
    # eighteen elements, divisors prime to 3: N'(A), D(eta), Exc(A)
    N = 1 << len(A); K = np.arange(N)
    bad = badsets([a % n0 for a in A], n0, rng)
    F0 = (len(A) - 2 * popc(K)) == 0
    Np = OR(list(bad.values()), N) & ~F0
    ids = np.flatnonzero(Np)
    D = {}
    ds = sorted(bad)
    for k in ids:
        D[int(k)] = [d for d in ds if bad[d][k]]
    exc = set(k for k, L in D.items() if not any(all(f % g == 0 for f in L) for g in L))
    return dict(Np=Np, D=D, exc=exc, n=int(Np.sum()))

def analyse20(B, n, rng, detail=True):
    # B ordered: C (16 elements), P (2), P' (2).  Returns numbers; raises AssertionError where a statement of
    # Proposition 1, Lemma I20 (a), (b) or Lemma W20 fails.
    N = 1 << 20; K = np.arange(N)
    k3 = v3(n); n0 = n // 3 ** k3
    j0, cl = split3(B, n)
    assert j0 is not None and [sorted(c) for c in cl] == [list(range(16)), [16, 17], [18, 19]], "not ordered (16,2,2)"
    bad = badsets(B, n, rng)
    low16 = K & 0xFFFF
    sC = 16 - 2 * PC16[low16]; sP = 2 - 2 * PC16[(K >> 16) & 3]; sQ = 2 - 2 * PC16[(K >> 18) & 3]
    F0 = (sC + sP + sQ) == 0
    Np = OR([bad[d] for d in bad if d % 3], N) & ~F0
    II = OR([bad[d] for d in bad if v3(d) == j0], N)
    III = OR([bad[d] for d in bad if v3(d) > j0], N)
    low = OR([bad[d] for d in bad if 0 < v3(d) < j0], N)
    BAD = OR(list(bad.values()), N) & ~F0
    eq = (sC == sP) & (sP == sQ)
    T = II & ~F0 & eq
    out = {}
    out['T'] = int(T.sum())
    assert out['T'] == 22880 and int((eq & ~F0).sum()) == 22880, "T"
    assert bad[3 ** j0][eq].all(), "three equal sums not bad at 3^j0"
    S1 = II & ~F0 & ~eq
    S = S1 & ~Np
    W = III & ~F0 & ~Np
    assert not (low & ~F0 & ~Np).any(), "cover: Lemma T first case"
    assert not (BAD & ~(T | S | W | Np)).any(), "cover"
    out.update(S1=int(S1.sum()), S=int(S.sum()), W=int(W.sum()), NP=int(Np.sum()), BAD=int(BAD.sum()), j0=j0)
    out['union'] = int((T | S | W | Np).sum())
    # Proposition 1, second sentence
    s1 = np.flatnonzero(S1)
    assert (sP[s1] == sQ[s1]).all() and (sC[s1] != sP[s1]).all(), "tau"
    A = B[:18]; A2 = B[:16] + B[18:]
    rA = analyseA(A, n0, rng); rA2 = analyseA(A2, n0, rng)
    eta = (s1 & 0x3FFFF) ^ (3 << 16)
    eta2 = (s1 & 0xFFFF) | ((((s1 >> 18) & 3) ^ 3) << 16)
    assert rA['Np'][eta].all() and rA2['Np'][eta2].all(), "eta in N'(A)"
    # each bad at every e such that eps is bad at 3^j0 e
    for d in bad:
        if v3(d) == j0 and d != 3 ** j0:
            e = d // 3 ** j0
            ks = np.flatnonzero(S1 & bad[d])
            if len(ks):
                bA = badsets([a % e for a in A], e, rng, divs=[e])[e]
                bA2 = badsets([a % e for a in A2], e, rng, divs=[e])[e]
                assert bA[(ks & 0x3FFFF) ^ (3 << 16)].all() and bA2[(ks & 0xFFFF) | ((((ks >> 18) & 3) ^ 3) << 16)].all(), "eta bad at e"
    # Lemma I20
    s = np.flatnonzero(S)
    for (rr, et, nm) in ((rA, (s & 0x3FFFF) ^ (3 << 16), 'A'), (rA2, (s & 0xFFFF) | ((((s >> 18) & 3) ^ 3) << 16), 'A2')):
        u, cnt = np.unique(et, return_counts=True)
        assert len(cnt) == 0 or cnt.max() <= 2, "two-to-one"
        dbl = [int(x) for x in u[cnt == 2]]
        assert all(x in rr['exc'] for x in dbl), "double fibre outside Exc"
        assert len(s) <= rr['n'] + len(rr['exc']) and len(rr['exc']) <= 34
        out['n' + nm] = rr['n']; out['exc' + nm] = len(rr['exc']); out['img' + nm] = len(u); out['dbl' + nm] = len(dbl)
        fg = fullgroup5(A if nm == 'A' else A2, n0)
        out['fg' + nm] = fg
        if fg in H18:
            assert len(rr['exc']) == 0 and len(u) == len(s) and len(s) <= rr['n'] <= 544, "I20 (b), H18"
        else:
            assert rr['n'] <= 484 and len(s) <= 518, "I20 (b), other"
    assert out['S'] <= 544
    out['minfail'] = int(out['S'] > min(out['nA'], out['nA2']))
    # Lemma W20
    C = B[:16]
    rc = analyse16(C, n, rng)
    sp = rc['sp']; out['splitC'] = sp
    w = np.flatnonzero(W)
    xw = np.zeros(1 << 16, bool); xw[w & 0xFFFF] = True
    out['XW'] = int(xw.sum())
    assert out['W'] <= 4 * out['XW']
    # every eps in W: pairs opposite
    assert (sP[w] == 0).all() and (sQ[w] == 0).all()
    # (star)
    for d in bad:
        if v3(d) > j0:
            ks = np.flatnonzero(W & bad[d])
            if len(ks):
                e = d // 3 ** v3(d)
                cs = np.unique(ks & 0xFFFF)
                assert rc['bad'][d][cs].all(), "Lemma T third case for C"
                for g in divisors(e):
                    if g > 1: assert not rc['bad'][g][cs].any(), "(star)"
    j1 = rc['j1']
    # where the restrictions lie
    if j1 is None or len(sp) == 1:
        assert out['XW'] == 0
    else:
        inII = xw & rc['II'] & ~rc['F0']; inIII = xw & rc['III'] & ~rc['F0']
        assert not (xw & ~(inII | inIII)).any(), "restriction outside II(C) u III(C)"
        if len(sp) == 2:
            assert not (xw & ~inIII).any(), "two classes: restriction outside III(C)"
    out['sC'] = 0
    if sp == (6, 6, 4):
        out['sC'] = int((xw & rc['S1C']).sum())
        assert rc['nS1C'] <= 18
        out['S1C'] = rc['nS1C']
    assert out['XW'] <= rowW(sp) + out['sC'], "X_W above the number of its row"
    assert out['sC'] <= 18 and out['XW'] <= 2208 + out['sC']
    f = check16(rc)
    assert not f, "T16 column: %s %s" % (sp, f)
    assert not (xw & ~Zset(rc, n)).any(), 'a restriction of W outside Z(C)'
    out['ZC'] = rc['Z']
    out['XC'] = rc['X']; out['NC'] = rc['nNp']; out['IIC'] = rc['nII']; out['IIIC'] = rc['nIII']
    if sp == (12, 2, 2):
        cl = rc['cl']; mQ = mask(cl[1]); m12Q = mask(cl[0]) | mQ
        wj = np.flatnonzero(W & OR([bad[d] for d in bad if v3(d) == j1], N))
        cj = np.unique(wj & 0xFFFF)
        e1 = rc['eq'][cj]
        out['c1'] = int(e1.sum()); Y = cj[~e1]; out['Y'] = len(Y)
        th = (Y & m12Q) ^ mQ
        assert out['c1'] <= 1584 and len(Y) <= 34 and len(np.unique(th)) == len(Y), "(12,2,2) cases (1), (2)"
        wh = np.flatnonzero(W & OR([bad[d] for d in bad if v3(d) > j1], N))
        out['c3'] = len(np.unique(wh & 0xFFFF))
        assert out['c3'] <= 584, "(12,2,2) case (3)"
    return out
