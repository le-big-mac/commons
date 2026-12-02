# y20.py -- the counts copy of the second look of referee z20b.  From the definitions of the text Z20 (W18's words):
# Y(C) = S'(C) n Z_II(C); Y_E(C) = the c of Y(C) for which some eta_st(c) = (c|K_s, -c|K_t) with a_s != a_t is bad, as a
# signing of K_s u K_t, at some e > 1 prime to 15 (decided on eta itself); Y_5 = Y \ Y_E; N'(C); "kind E" for C itself;
# live levels; FORM(l) and the shapes (A), (B) of Proposition 5+ from residues.  Exact (zc20.bad_at).
import sys
import numpy as np
sys.path.insert(0, '../counts')
from zc20 import bad_at, divisors, popcount

def vp(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

_IDX = {}
def idx_arr(m):
    if m not in _IDX: _IDX[m] = np.arange(1 << m, dtype=np.int64)
    return _IDX[m]

def live_levels(C, p, n):
    out = []
    for l in range(1, vp(n, p) + 1):
        groups = {}
        for b in C: groups.setdefault(b % p**(l - 1), set()).add(b % p**l)
        if any(len(s) == p for s in groups.values()): out.append(l)
    return out

def form_one(U, l):
    groups = {}
    for b in U: groups.setdefault(b % 7**(l - 1), []).append(b % 7**l)
    for g, lst in groups.items():
        cnt = {}
        for r in lst: cnt[r] = cnt.get(r, 0) + 1
        if len(cnt) != 7 or len(set(cnt.values())) != 1: return False
    return True

def shape(C, K8, K6, K6p, l):
    """'A', 'B' or None, from the words of Proposition 5+; for A also the sorted sizes of C modulo 7^l"""
    g = sorted(set(C[i] % 7**(l - 1) for i in range(len(C))))
    cls = sorted(set(C[i] % 7**l for i in range(len(C))))
    def cnt(K, q): return sum(1 for i in K if C[i] % 7**l == q)
    if len(g) == 1:
        qs = [g[0] + 7**(l - 1) * t for t in range(7)]
        nq = [cnt(K8, q) for q in qs]
        ok = all(x in (0, 1, 2) for x in nq) and sum(nq) == 8 and all(cnt(K6, q) == 2 - x and cnt(K6p, q) == 2 - x for q, x in zip(qs, nq))
        if ok: return 'A', tuple(sorted((4 - x for x in nq), reverse=True))
        return None, None
    if len(g) == 2:
        if len(cls) != 14: return None, None
        n8 = 0; n66 = 0
        for q in cls:
            a, b, c = cnt(K8, q), cnt(K6, q), cnt(K6p, q)
            if (a, b, c) == (1, 0, 0): n8 += 1
            elif (a, b, c) == (0, 1, 1): n66 += 1
            else: return None, None
        per = [sum(1 for q in cls if q % 7**(l - 1) == x) for x in g]
        if n8 == 8 and n66 == 6 and per == [7, 7]: return 'B', None
    return None, None

def study(n, C, need_full=False):
    m = len(C); C = [b % n for b in C]
    a3 = vp(n, 3); n3 = n // 3**a3
    n15 = n3 // 5**vp(n3, 5)
    es = divisors(n3)
    bad = {d: bad_at(C, d, m // 2) for d in divisors(n)}
    idx = idx_arr(m)
    F0 = (2 * popcount(idx) - m) == 0
    j1 = None; classes = None
    for j in range(1, a3 + 1):
        cl = {}
        for i, b in enumerate(C): cl.setdefault(b % 3**j, []).append(i)
        if len(cl) > 1: j1 = j; classes = sorted(cl.values(), key=lambda K: (-len(K), K)); break
    res = dict(n=n, C=C, split=tuple(len(K) for K in classes) if classes else (m,), j1=j1, classes=classes)
    clean = {}
    for e in es:
        c = np.ones(1 << m, dtype=bool)
        for g in divisors(e): c &= ~bad[g]
        clean[e] = c
    Z = np.zeros(1 << m, dtype=bool); ZII = Z.copy()
    for j in range(1, a3 + 1):
        for e in es:
            W = bad[3**j * e] & clean[e]
            Z |= W
            if j == j1: ZII |= W
    res['Z'] = int(Z.sum())
    Np = np.zeros(1 << m, dtype=bool); KE = Np.copy()
    for e in es:
        if e > 1:
            Np |= bad[e]
            if e % 5 != 0: KE |= bad[e]
    Np &= ~F0
    res['Np'] = int(Np.sum()); res['Np_not_kindE'] = int((Np & ~KE).sum())
    res['live7'] = live_levels(C, 7, n); res['live11'] = live_levels(C, 11, n); res['live13'] = live_levels(C, 13, n)
    res['live5'] = live_levels(C, 5, n)
    if classes is None or len(classes) != 3:
        res['Y'] = None; return res
    sums = []
    for K in classes:
        mask = sum(1 << i for i in K)
        sums.append(2 * popcount(idx & mask) - len(K))
    eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
    Yidx = np.nonzero(ZII & ~eq)[0]
    res['E'] = int((eq & (sums[0] != 0)).sum())
    # the kind E of eta_st, on eta itself
    e15 = [e for e in divisors(n15) if e > 1]
    inE = np.zeros(len(Yidx), dtype=bool)
    if len(Yidx) and e15:
        for s in range(3):
            for t in range(s + 1, 3):
                Ks, Kt = classes[s], classes[t]
                U = [C[i] for i in Ks] + [C[i] for i in Kt]
                T = np.zeros(1 << len(U), dtype=bool)
                for e in e15: T |= bad_at(U, e, len(U) // 2)
                eta = np.zeros(len(Yidx), dtype=np.int64)
                for p, i in enumerate(Ks): eta |= ((Yidx >> i) & 1) << p
                for p, i in enumerate(Kt): eta |= (1 - ((Yidx >> i) & 1)) << (len(Ks) + p)
                uneq = sums[s][Yidx] != sums[t][Yidx]
                inE |= uneq & T[eta]
    res['Y'] = [int(x) for x in Yidx]; res['YE'] = [int(x) for x in Yidx[inE]]; res['Y5'] = [int(x) for x in Yidx[~inE]]
    # witnesses at the split level of the signings of Y_E
    wit = {}
    for c in res['YE']:
        wit[c] = [e for e in es if bad[3**j1 * e][c] and clean[e][c]]
    res['wit'] = wit
    res['sums'] = {c: (int(sums[0][c]), int(sums[1][c]), int(sums[2][c])) for c in res['YE']}
    return res

def crt(n, mods, rs):
    """the element of Z_n with the residues rs modulo the pairwise coprime mods (their product is n)"""
    x = 0
    for q, r in zip(mods, rs):
        M = n // q
        x += r * M * pow(M, -1, q)
    return x % n
