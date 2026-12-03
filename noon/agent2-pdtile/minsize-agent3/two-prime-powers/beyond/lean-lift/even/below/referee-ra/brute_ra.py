"""Referee's exact counts for Statements 1 and 2 of role R (own program; every signing, every divisor).
Exact: x^b mod Phi_d as integer vectors; a signed sum is 0 iff the integer vector is 0.
Bounds are formed with the multiset's OWN numbers |N|, |N'|, |Bad| of the sub-multisets (the sharpest form)."""
import sys, itertools, random
from math import comb
import numpy as np

def polydivmod(a, b):
    a = a[:]
    q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b):
        c = a[-1] // b[-1]
        assert c * b[-1] == a[-1]
        k = len(a) - len(b)
        q[k] = c
        for i, bi in enumerate(b):
            a[k + i] -= c * bi
        a.pop()
    return q, a

_phi = {}
def cyclo(d):
    if d in _phi: return _phi[d]
    p = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            p, r = polydivmod(p, cyclo(e))
            assert not any(r)
    _phi[d] = p
    return p

_pw = {}
def powers(d):
    """matrix d x phi(d): x^b mod Phi_d"""
    if d in _pw: return _pw[d]
    ph = cyclo(d); k = len(ph) - 1
    rows = []
    v = [1] + [0] * (k - 1) if k >= 1 else []
    for b in range(d):
        rows.append(v[:])
        w = [0] + v
        c = w[k]
        w = [w[i] - c * ph[i] for i in range(k)]
        v = w
    _pw[d] = np.array(rows, dtype=np.int64)
    return _pw[d]

_S = {}
def signs(k):
    if k not in _S:
        i = np.arange(2 ** k, dtype=np.int64)
        _S[k] = np.stack([((i >> j) & 1) * 2 - 1 for j in range(k)], axis=1).astype(np.int64)
    return _S[k]

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v

_bc = {}
def badmasks(n, A):
    key = (n, tuple(A))
    if key in _bc: return _bc[key]
    S = signs(len(A)); out = {}
    for d in divisors(n):
        V = powers(d)[[a % d for a in A]]
        out[d] = ~np.any(S @ V, axis=1)
    if len(_bc) > 4000: _bc.clear()
    _bc[key] = out
    return out

def sets_of(n, A):
    """N, N', Bad, sums for the multiset A (ordered list)"""
    bm = badmasks(n, A); S = signs(len(A)); tot = S.sum(axis=1)
    N = np.zeros(2 ** len(A), bool); Bad = np.zeros(2 ** len(A), bool)
    for d, mk in bm.items():
        Bad |= mk
        if d % 3: N |= mk
    return N, N & (tot != 0), Bad, tot

def split(n, B):
    j = 1
    while n % (3 ** j) == 0:
        cl = {}
        for i, b in enumerate(B): cl.setdefault(b % (3 ** j), []).append(i)
        if len(cl) > 1: return j, list(cl.values())
        j += 1
    return None, [list(range(len(B)))]

viol = []
stat = {}
def chk(name, count, bound, applies=True):
    s = stat.setdefault(name, [0, 0, 0, None])   # cases, with a signing, equalities, largest ratio
    s[0] += 1
    if count > 0:
        s[1] += 1
        if s[3] is None or count * s[3][1] > s[3][0] * bound: s[3] = (count, bound)
    if count == bound and count > 0: s[2] += 1
    if count > bound: viol.append((name, count, bound))
def chkb(name, cond):
    s = stat.setdefault(name, [0, 0, 0, None]); s[0] += 1; s[1] += 1
    if not cond: viol.append((name,))

def M(r): return comb(r, r // 2)

def tau_index(k, A, A2):
    """index, among the signings of the list A + A2, of (eps|A, -eps|A2), for every signing eps of k elements"""
    i = np.arange(2 ** k, dtype=np.int64); out = np.zeros(2 ** k, dtype=np.int64)
    for j, pos in enumerate(A): out |= ((i >> pos) & 1) << j
    for j, pos in enumerate(A2): out |= (1 - ((i >> pos) & 1)) << (len(A) + j)
    return out

def run(n, B, label):
    m = len(B); S = signs(m)
    bm = badmasks(n, B)
    N, Np, Bad, tot = sets_of(n, B)
    j0, cls = split(n, B)
    II = np.zeros(2 ** m, bool); III = np.zeros(2 ** m, bool)
    if j0 is not None:
        for d, mk in bm.items():
            if v3(d) == j0: II |= mk
            if v3(d) > j0: III |= mk
    chkb("(T) Bad = N u II u III", np.array_equal(Bad, N | II | III))
    cls.sort(key=lambda c: -len(c))
    sizes = [len(c) for c in cls]
    odd = m % 2 == 1
    notpm3 = (tot != 3) & (tot != -3)
    if len(cls) == 1:
        chkb("(O1) (m): II = III = empty", not II.any() and not III.any())
        return
    sub = [[B[i] for i in c] for c in cls]
    own_bad = [int(sets_of(n, s)[2].sum()) for s in sub]
    chk("III <= product of the classes' own numbers of bad signings", int(III.sum()), int(np.prod(own_bad)))
    if len(cls) == 2:
        chkb("(P2) two classes: II in N(B)", not (II & ~N).any())
        if 1 in sizes:
            chkb("(O1) (m-1,1): II = III = empty", not II.any() and not III.any())
        if odd and min(sizes) in (2, 4):
            ia = 0 if sizes[1] in (2, 4) and sizes[0] % 2 == 1 else 1
            ic = 1 - ia
            if sizes[ia] % 2 == 1 and sizes[ic] in (2, 4):
                Na, Npa, Bada, tota = sets_of(n, sub[ia])
                os_a = int((Bada & (tota != 3) & (tota != -3)).sum())
                chk("Remark O7: III with a sum other than +-3 <= Bad(c)*os_own(a), c=%d" % sizes[ic], int((III & notpm3).sum()), own_bad[ic] * os_a)
        return
    # three classes
    X, Y, Z = cls
    sg = [S[:, c].sum(axis=1) for c in cls]
    pair = {}
    for a, b2 in ((0, 1), (0, 2), (1, 2)):
        Nn, Nnp, _, _ = sets_of(n, sub[a] + sub[b2])
        ti = tau_index(m, cls[a], cls[b2])
        chkb("(P4) pair signing in N, all eps of II", bool(Nn[ti[II]].all()))
        chkb("(P4) pair signing in N' when the sums differ", bool(Nnp[ti[II & (sg[a] != sg[b2])]].all()))
        pair[(a, b2)] = (int(Nn.sum()), int(Nnp.sum()))
    def n_(a, b2): return pair[(min(a, b2), max(a, b2))][0]
    def np_(a, b2): return pair[(min(a, b2), max(a, b2))][1]
    alleq = (sg[0] == sg[1]) & (sg[1] == sg[2])
    D = II & (sg[0] != sg[1]) & (sg[0] != sg[2]) & (sg[1] != sg[2])
    j3 = 3 ** j0
    chkb("(T=) e=1: bad at 3^j0 iff the three sums are equal", np.array_equal(bm[j3], alleq))
    delta = min(np_(0, 1) * 2 ** sizes[2], np_(0, 2) * 2 ** sizes[1], np_(1, 2) * 2 ** sizes[0])
    par = [s % 2 for s in sizes]
    kind = "one parity" if len(set(par)) == 1 else "mixed"
    chk("(D2) |D| <= delta(own), %s" % kind, int(D.sum()), delta)
    if len(set(par)) == 1:
        Sp = II & (tot != 0) & ~alleq
        t = []; u = []; SC = []
        for c in range(3):
            a, b2 = [k for k in range(3) if k != c]
            tc = np_(c, a) * np_(c, b2) / 2
            uc = min(tc, np_(c, a) * M(sizes[b2]), np_(c, b2) * M(sizes[a]))
            Sc = Sp & (sg[a] == sg[b2])
            t.append(tc); u.append(uc); SC.append(Sc)
            chk("|S_C| <= u_C (own), %s classes" % ("odd" if par[0] else "even"), int(Sc.sum()), uc)
            chk("|S_C u D| <= t_C (own), %s classes" % ("odd" if par[0] else "even"), int((Sc | D).sum()), tc)
        bS = min(sum(t), sum(u) + min(t + [delta]), t[0] + u[1] + u[2], t[1] + u[0] + u[2], t[2] + u[0] + u[1])
        chk("(D3) |S'| <= its bound (own), %s classes" % ("odd" if par[0] else "even"), int(Sp.sum()), bS)
        chkb("S' = S_X + S_Y + S_Z + D\\F_0, disjoint", int(Sp.sum()) == sum(int(x.sum()) for x in SC) + int((D & (tot != 0)).sum()))
        if odd:
            Ecount = sum(comb(sizes[0], (sizes[0] + s) // 2) * comb(sizes[1], (sizes[1] + s) // 2) * comb(sizes[2], (sizes[2] + s) // 2)
                         for s in range(-min(sizes), min(sizes) + 1) if s % 2)
            chkb("(O3) |E| = the sum of the products, E in II", int(alleq.sum()) == Ecount and not (alleq & ~II).any())
            chk("(O3) whole row: Bad <= N + E + bound S' + prod Bad(classes), own", int(Bad.sum()), int(N.sum()) + Ecount + bS + int(np.prod(own_bad)))
            E3 = sum(comb(sizes[0], (sizes[0] + s) // 2) * comb(sizes[1], (sizes[1] + s) // 2) * comb(sizes[2], (sizes[2] + s) // 2)
                     for s in range(-min(sizes), min(sizes) + 1) if s % 2 and abs(s) >= 3)
            chk("(O6) three odd classes: Bad with sum other than +-3 <= N + E(|s|>=3) + bound S' + prod, own", int((Bad & notpm3).sum()), int(N.sum()) + E3 + bS + int(np.prod(own_bad)))
    else:
        # one class X0 of a parity other than the two others
        c = [k for k in range(3) if par[k] != par[(k + 1) % 3] and par[k] != par[(k + 2) % 3]][0]
        a, b2 = [k for k in range(3) if k != c]
        chkb("(D4) D = II with sigma(Y) != sigma(Z)", np.array_equal(D, II & (sg[a] != sg[b2])))
        chkb("(O4)(a)/L996(a): no signing of II bad at 3^j0", not (II & bm[j3]).any())
        IIeq = II & (sg[a] == sg[b2]); IIne = II & (sg[a] != sg[b2])
        tag = "odd m" if odd else "even m"
        x1 = ", x=1" if sizes[c] == 1 else ""
        chk("(b) II_= <= min(N(XY)M(z), N(XZ)M(y)), own, %s%s" % (tag, x1), int(IIeq.sum()), min(n_(c, a) * M(sizes[b2]), n_(c, b2) * M(sizes[a])))
        chk("(c) II_!= <= N'(YZ) 2^x, own, %s%s" % (tag, x1), int(IIne.sum()), np_(a, b2) * 2 ** sizes[c])
        r6 = min(n_(c, a) * min(n_(c, b2) // 2, M(sizes[b2]) + np_(a, b2) // 2, 2 ** sizes[b2]),
                 n_(c, b2) * min(n_(c, a) // 2, M(sizes[a]) + np_(a, b2) // 2, 2 ** sizes[a]))
        r6pp = min(n_(c, a) * M(sizes[b2]), n_(c, b2) * M(sizes[a])) + np_(a, b2) * 2 ** sizes[c]
        chk("(R6) with floors, own, %s%s" % (tag, x1), int(II.sum()), r6)
        chk("(R6'') own, %s%s" % (tag, x1), int(II.sum()), r6pp)
    if 1 in sizes:
        k1 = sizes.index(1); a, b2 = [k for k in range(3) if k != k1]
        chkb("(O5) III = empty", not III.any())
        r5 = 2 * (n_(a, k1) // 2) * (n_(b2, k1) // 2)
        chk("(O5)/(R5) |II| <= 2 floor(N(a+1)/2) floor(N(c+1)/2), own, %s" % ("odd m" if odd else "even m"), int(II.sum()), r5)
        if odd and sizes[a] % 2 == 1:
            wo = r5 - 2 * comb(sizes[a], (sizes[a] + 1) // 2) * comb(sizes[b2], (sizes[b2] + 1) // 2)
            chk("(O6) (a,c,1), a,c odd: II with sum other than +-3 <= (R5) without E, own", int((II & notpm3).sum()), wo)

def crt15(t, r):
    return next(b for b in range(15) if b % 3 == t and b % 5 == r)

def designed():
    out = []
    full = [0, 1, 2, 3, 4]
    def mk(cl):   # cl: three lists of residues modulo 5 -> multiset on Z_15
        return [crt15(t, r) for t in range(3) for r in cl[t]]
    for c in range(2):
        out.append(("(6,6,1) full+c, full+c, c", mk([full + [c], full + [c], [c]])))
        out.append(("(8,6,1)", mk([full + [c, 2, 2], full + [c], [c]])))
        out.append(("(6,6,3)", mk([full + [c], full + [c], [c, 3, 3]])))
        out.append(("(11,1,1) two full + c", mk([full + full + [c], [c], [c]])))
        out.append(("(11,3,1)", mk([full + full + [c], [c, 4, 4], [c]])))
        out.append(("(7,5,1)?", mk([full + [c, c + 1], full, [c]])))
    out.append(("(3,7,3)", mk([[0, 1, 2], [3, 4] + full, [0, 1, 2]])))
    out.append(("(7,3,3)b", mk([[3, 4] + full, [0, 1, 2], [3, 4, 0, 0][:3]])))
    out.append(("(5,5,2)", mk([full, full, [1, 1]])))
    out.append(("(5,5,4)", mk([full, full, [1, 1, 2, 2]])))
    out.append(("(5,7,2)", mk([full, full + [3, 3], [1, 1]])))
    out.append(("(6,6,2)", mk([full + [0], full + [0], [0, 0]])))
    out.append(("(6,6,2)b", mk([full + [0], full + [0], [1, 1]])))
    out.append(("(7,7,1)", mk([full + [0, 1], full + [0, 1], [0]])))
    out.append(("(7,6,2)", mk([full + [0, 1], full + [0], [0, 0]])))
    out.append(("(6,4,3)", mk([full + [0], [0, 1, 1, 0], [0, 2, 2]])))
    return out

def main():
    rng = random.Random(20261202)
    nrun = 0
    # 1. every multiset of 3 to 6 elements on Z_9 and of 3 to 5 on Z_15 (0 among the elements: translation)
    for n, top in ((9, 7), (15, 5)):
        for m in range(3, top + 1):
            for rest in itertools.combinations_with_replacement(range(n), m - 1):
                run(n, [0] + list(rest), "all"); nrun += 1
    print("exhaustive part: %d multisets" % nrun)
    # 2. designed
    for lab, B in designed():
        run(15, B, lab); nrun += 1
        for _ in range(3):
            B2 = B[:]
            for _k in range(rng.randrange(0, 2)):
                B2.append(rng.randrange(15))
            if len(B2) <= 15:
                run(15, B2, lab + "+"); nrun += 1
    # 3. random structured: few residues, sizes 6 to 12, on Z_15, Z_45, Z_105
    for n in (15, 45, 105):
        for _ in range(700):
            m = rng.randrange(6, 13)
            pool = rng.sample(range(n), rng.randrange(3, 8))
            B = [rng.choice(pool) for _ in range(m)]
            run(n, B, "random"); nrun += 1
    print("multisets in all: %d" % nrun)
    print("%-100s %8s %8s %8s  %s" % ("check", "cases", "nonempty", "equal", "largest count/bound"))
    for k in sorted(stat):
        s = stat[k]
        print("%-100s %8d %8d %8d  %s" % (k, s[0], s[1], s[2], "-" if s[3] is None else "%s / %s" % s[3]))
    print("VIOLATIONS: %d" % len(viol))
    for v in viol[:40]: print("  ", v)
    assert not viol

main()
