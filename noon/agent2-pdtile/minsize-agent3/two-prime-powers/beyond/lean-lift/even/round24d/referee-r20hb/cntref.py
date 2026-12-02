"""Referee's own exact counter for the row (20,2,2) of twenty-four elements, from the definitions.
For every divisor d of the modulus the exact set of the signings that are bad at d: the sum of eps_b x^b
vanishes at the primitive d-th roots exactly if f(x) * prod_(p | d) (1 - x^(d/p)) = 0 modulo x^d - 1 (integer
arithmetic on the positions that occur; two halves of twelve elements are met by exact comparison of the integer
vectors).  From these sets: F_0, N'(B), II, III, T, S', S, W, the cover, X_W, and for the class C of twenty: Z(C).
usage: cntref.py CASEFILE   (a python literal: list of (name, n, C, P, P2, expectations))"""
import sys, time, ast
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, a in factor(n).items(): ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)

def vecs(B, d):
    """integer matrix: row b = coefficients of x^b * prod_(p | d) (1 - x^(d/p)) modulo x^d - 1, on the positions used"""
    ps = list(factor(d)) if d > 1 else []
    rows = []
    for b in B:
        v = {b % d: 1}
        for p in ps:
            w = dict(v)
            for pos, c in v.items():
                q = (pos + d // p) % d; w[q] = w.get(q, 0) - c
            v = {k: c for k, c in w.items() if c != 0}
        rows.append(v)
    pos = sorted(set(k for v in rows for k in v)); ix = {k: i for i, k in enumerate(pos)}
    M = np.zeros((len(B), len(pos)), dtype=np.int16)
    for r, v in enumerate(rows):
        for k, c in v.items(): M[r, ix[k]] = c
    return M

def halfsums(M):
    """all signed sums of the rows of M: index bits, bit j = 0 means sign +1 on row j, 1 means -1"""
    arr = np.zeros((1, M.shape[1]), dtype=np.int16)
    for j in range(M.shape[0]): arr = np.concatenate([arr + M[j], arr - M[j]])
    return arr

def badset(B, d, k):
    """boolean array [2^k, 2^(m-k)]: the signings of B bad at d (left index: the first k elements)"""
    M = vecs(B, d)
    L = halfsums(M[:k]); R = halfsums(M[k:])
    X = np.ascontiguousarray(np.concatenate([L, -R]))
    v = X.view(np.dtype((np.void, X.dtype.itemsize * X.shape[1]))).ravel()
    _, inv = np.unique(v, return_inverse=True)
    inv = inv.ravel()
    return inv[:len(L), None] == inv[None, len(L):]

def sigma(k):
    """sum of the signs of a signing of k elements, by index"""
    idx = np.arange(1 << k); s = np.zeros(1 << k, dtype=np.int16)
    for j in range(k): s += 1 - 2 * ((idx >> j) & 1).astype(np.int16)
    return s

def v3(d):
    j = 0
    while d % 3 == 0: d //= 3; j += 1
    return j, d

def split(B, n):
    """the split level of 3 and the classes there"""
    a = factor(n).get(3, 0)
    for j in range(1, a + 1):
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1: return j, sorted(cl.values(), key=lambda c: -len(c))
    return None, [list(range(len(B)))]

def classes5(B, n):
    a = factor(n).get(5, 0)
    for i in range(1, a + 1):
        cl = {}
        for b in B: cl[b % 5 ** i] = cl.get(b % 5 ** i, 0) + 1
        if len(cl) > 1: return i, tuple(sorted(cl.values(), reverse=True))
    return None, (len(B),)

def nprime(A, n):
    """|N'(A)|: outside sum 0, bad at some e > 1 prime to 3"""
    k = len(A) // 2; F = badset(A, 1, k); acc = np.zeros_like(F)
    for d in divisors(n):
        if d > 1 and d % 3: acc |= badset(A, d, k)
    return int((acc & ~F).sum())

def zc(Cl, n):
    """|Z(C)|: bad at some 3^j e (j >= 1, 3 not dividing e) and at no divisor of this e; and the 3-split of C"""
    k = len(Cl) // 2; ds = divisors(n); bad = {d: badset(Cl, d, k) for d in ds}
    Z = np.zeros_like(bad[1])
    for e in ds:
        if e % 3 == 0: continue
        up = np.zeros_like(Z); low = np.zeros_like(Z)
        for d in ds:
            j, ee = v3(d)
            if j >= 1 and ee == e: up |= bad[d]
            if j == 0 and e % d == 0: low |= bad[d]
        Z |= up & ~low
    j1, cl = split(Cl, n)
    return int(Z.sum()), tuple(len(c) for c in cl), Z

def count(name, n, Cl, P, P2, exp):
    t0 = time.time()
    assert len(Cl) == 20 and len(P) == 2 and len(P2) == 2 and n % 2 == 1
    B = list(Cl) + list(P) + list(P2)
    j0, cl = split(B, n)
    assert [len(c) for c in cl] == [20, 2, 2] and cl[0] == list(range(20)) and sorted(cl[1:]) == [[20, 21], [22, 23]], (j0, cl)
    i5, l5 = classes5(B, n)
    k = 12
    F0 = badset(B, 1, k)
    Nall = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0); LOW = np.zeros_like(F0)
    for d in divisors(n):
        if d == 1: continue
        j, e = v3(d); bd = badset(B, d, k)
        if j == 0: Nall |= bd
        elif j == j0: II |= bd
        elif j > j0: III |= bd
        else: LOW |= bd
    assert not (LOW & ~(Nall | F0)).any()
    BAD = F0 | Nall | II | III
    Np = Nall & ~F0
    # sums on C, P, P': left = C[0..11]; right bits 0..7 = C[12..19], bits 8, 9 = P, bits 10, 11 = P'
    sl = sigma(12); idx = np.arange(1 << 12)
    def part(bits):
        s = np.zeros(1 << 12, dtype=np.int16)
        for j in bits: s += 1 - 2 * ((idx >> j) & 1).astype(np.int16)
        return s
    sC = sl[:, None] + part(range(8))[None, :]; sP = part([8, 9])[None, :]; sP2 = part([10, 11])[None, :]
    eq = (sC == sP) & (sP == sP2)
    T = II & ~F0 & eq
    Sp = II & ~F0 & ~eq
    S = Sp & ~Np
    W = III & ~F0 & ~Np
    out = BAD & ~F0
    cover = not (out & ~(T | S | W | Np)).any()
    # on S': sigma(P) = sigma(P') (a clause of the frame, counted here only)
    h2 = not (Sp & (sP != sP2)).any()
    XW = int(W.reshape(1 << 12, 16, 256).any(axis=1).sum())
    nZ, splitC, _ = zc(Cl, n)
    A = list(Cl) + list(P); A2 = list(Cl) + list(P2)
    nA = nprime(A, n); nA2 = nprime(A2, n)
    res = dict(total=int(BAD.sum()), out=int(out.sum()), F0=int(F0.sum()), T=int(T.sum()), S=int(S.sum()), W=int(W.sum()),
               Np=int(Np.sum()), XW=XW, Z=nZ, splitC=splitC, cover=cover, sigmaPP=h2, j0=j0, level5=i5, list5=l5,
               NA=nA, NA2=nA2, listA=classes5(A, n)[1], listA2=classes5(A2, n)[1], listC=classes5(Cl, n)[1],
               TSWN=int((T | S | W | Np).sum()), secs=round(time.time() - t0, 1))
    fails = []
    def need(c, what):
        if not c: fails.append(what)
    need(res['T'] == 335920, 'T = 335920'); need(cover, 'the cover')
    need(res['W'] <= 4 * XW, 'W <= 4 X_W'); need(XW <= nZ, 'X_W <= Z(C)'); need(nZ <= 32872, 'Z(C) <= 32872')
    if splitC != (16, 2, 2): need(nZ <= 32346, 'Z(C) <= 32346 outside (16,2,2)')
    if splitC == (16, 2, 2): need(nZ <= 32428, 'Z1 (the map)'); need(nZ <= 32328, 'Z1 (Z20b: 32328)')
    for key, val in exp.items():
        if key == 'S<=': need(res['S'] <= val, 'S <= %d' % val)
        elif key == 'N<=': need(res['Np'] <= val, "N'(B) <= %d" % val)
        elif key == 'out<=': need(res['out'] <= val, 'outside sum 0 <= %d' % val)
        elif key == 'Z<=': need(nZ <= val, 'Z(C) <= %d' % val)
        elif key == 'list': need(l5 == tuple(val), 'list %s' % (val,))
        elif key == 'listA': need(res['listA'] == tuple(val) and res['listA2'] == tuple(val), 'list of A, A2 %s' % (val,))
        elif key == 'NA<=': need(nA <= val and nA2 <= val, "N'(A), N'(A') <= %d" % val)
        elif key == 'total=': need(res['total'] == val, 'total = %d' % val)
        elif key == 'S=': need(res['S'] == val, 'S = %d' % val)
        else: raise ValueError(key)
    print('%s | Z_%d | list of B %s at level %s | A %s A2 %s C %s | 3-split of C %s | bad in all %d | outside sum 0 %d | T %d S %d W %d N\' %d (union %d) | X_W %d Z(C) %d | N\'(A) %d N\'(A\') %d | expectations %s | %s | %ss' % (
        name, n, l5, i5, res['listA'], res['listA2'], res['listC'], splitC, res['total'], res['out'], res['T'], res['S'], res['W'], res['Np'], res['TSWN'],
        XW, nZ, nA, nA2, exp, ('FAIL: ' + '; '.join(fails)) if fails else 'all asserted clauses hold', res['secs']), flush=True)
    return res, fails

if __name__ == '__main__':
    cases = ast.literal_eval(open(sys.argv[1]).read())
    nf = 0; t0 = time.time()
    for (name, n, Cl, P, P2, exp) in cases:
        res, fails = count(name, n, Cl, P, P2, exp); nf += len(fails) > 0
    print('multisets counted: %d (each over all 16777216 signings); with a failed clause: %d; %d s' % (len(cases), nf, time.time() - t0))
