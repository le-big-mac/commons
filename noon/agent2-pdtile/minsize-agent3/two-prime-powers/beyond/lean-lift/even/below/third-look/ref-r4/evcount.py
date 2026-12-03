# Counts for Statement 4 (the Rules for an even number of elements), written from the statement's words.
# Every signing, every divisor, exact integers (Z[x]/(Phi_d)).  N, N', II, III from the definitions.
# usage: evcount.py SEED SECONDS FAMILY SIZES...      FAMILY in struct, rand, plantd
import sys, time, random
from math import comb
import numpy as np

# ---------------- exact arithmetic
def pdiv(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(num) - len(den), -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert not any(num)
    return q

_phi = {}
def cyclo(d):
    if d not in _phi:
        p = [-1] + [0] * (d - 1) + [1]
        for e in range(1, d):
            if d % e == 0:
                p = pdiv(p, cyclo(e))
        _phi[d] = p
    return _phi[d]

_red = {}
def redtable(d):
    if d not in _red:
        P = cyclo(d)
        deg = len(P) - 1
        assert P[deg] == 1
        rows = []
        v = [1] + [0] * (deg - 1)
        for r in range(d):
            rows.append(v)
            w = [0] + v
            c = w[deg]
            if c:
                w = [w[i] - c * P[i] for i in range(deg + 1)]
            v = w[:deg]
        assert v == [1] + [0] * (deg - 1)      # x^d = 1
        _red[d] = np.array(rows, dtype=np.int16)
    return _red[d]

def divs(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def v3(d):
    k = 0
    while d % 3 == 0:
        d //= 3
        k += 1
    return k

def allsums(vecs):
    S = np.zeros((1, vecs.shape[1]), dtype=np.int16)
    for v in vecs:
        S = np.concatenate([S + v, S - v])
    return S

def badsets(B, n):
    out = {}
    for d in divs(n):
        T = redtable(d)
        S = allsums(T[[b % d for b in B]])
        out[d] = ~S.any(axis=1)
    return out

def signsums(m, idx):
    s = np.zeros(1, dtype=np.int8)
    for k in range(m):
        if k in idx:
            s = np.concatenate([s + 1, s - 1])
        else:
            s = np.concatenate([s, s])
    return s

_own = {}
def own(elems, n):
    key = (n, tuple(sorted(elems)))
    if key in _own:
        return _own[key]
    r = len(elems)
    bs = badsets(list(key[1]), n)
    s = signsums(r, set(range(r)))
    Bad = np.zeros(1 << r, dtype=bool)
    N = Bad.copy()
    for d, a in bs.items():
        Bad |= a
        if d % 3:
            N |= a
    F0 = (s == 0)
    res = dict(T=int(Bad.sum()), oF=int((Bad & ~F0).sum()), o3=int((Bad & (np.abs(s) != 3)).sum()),
               N=int(N.sum()), Np=int((N & ~F0).sum()))
    if len(_own) > 40000:
        _own.clear()
    _own[key] = res
    return res

# ---------------- the numbers of T24's "Given"
b_tab = dict(zip(range(1, 24), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604,
                               65526, 219190, 248462, 836930, 947100]))
NP_tab = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NU_odd = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
os_tab = {1: 0, 3: 0, 5: 2, 7: 8, 9: 30, 11: 124, 13: 626, 15: 4384, 17: 15344, 19: 57346, 21: 248462}

def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0
def M(r): return comb(r, r // 2)
def NP(r): return NP_tab[r]
def NU(r): return NU_odd[r] if r % 2 else Z(r) + NP_tab[r]
def O(r): return b_tab[r] - Z(r)
def osn(r): return os_tab[r]
def f_pp(T, o, T2, o2): return (2 * T * T2 - (T - o) * (T2 - o2)) // 2      # floor(T T' - (T-o)(T'-o')/2)
def PP(a, c): return f_pp(O(a), osn(a), O(c), osn(c))

def tu(Pxy, Pxz, Pyz, x, y, z):
    tX = Pxy * Pxz // 2; tY = Pxy * Pyz // 2; tZ = Pxz * Pyz // 2
    uX = min(tX, Pxy * M(z), Pxz * M(y))
    uY = min(tY, Pxy * M(z), Pyz * M(x))
    uZ = min(tZ, Pxz * M(y), Pyz * M(x))
    delta = min(Pxy * 2 ** z, Pxz * 2 ** y, Pyz * 2 ** x)
    return (tX, tY, tZ), (uX, uY, uZ), delta

def r6_bound(NUxy, NUxz, NPyz, y, z):
    o1 = NUxy * min(NUxz // 2, M(z) + NPyz // 2, 2 ** z)
    o2 = NUxz * min(NUxy // 2, M(y) + NPyz // 2, 2 ** y)
    return min(o1, o2)

# ---------------- records
stats = {}
viol = []
def rec(name, count, bound, B, n):
    count = int(count); bound = int(bound)
    st = stats.setdefault(name, dict(cases=0, non=0, room=None, roompos=None, ex=None, viol=0, eq=0))
    st['cases'] += 1
    room = bound - count
    if st['room'] is None or room < st['room']:
        st['room'] = room
    if count > 0:
        st['non'] += 1
        if room == 0:
            st['eq'] += 1
        if st['roompos'] is None or room < st['roompos']:
            st['roompos'] = room
            st['ex'] = (n, sorted(B), count, bound)
    if room < 0:
        st['viol'] += 1
        viol.append((name, n, sorted(B), count, bound))
        print("VIOLATION", name, n, sorted(B), count, bound, flush=True)

def chk(name, ok, B, n):
    st = stats.setdefault(name, dict(cases=0, non=0, room=None, roompos=None, ex=None, viol=0, eq=0))
    st['cases'] += 1
    st['non'] += 1
    if not ok:
        st['viol'] += 1
        viol.append((name, n, sorted(B)))
        print("VIOLATION", name, n, sorted(B), flush=True)

kinds = {}

def analyse(B, n):
    m = len(B)
    assert m % 2 == 0
    k3 = v3(n)
    j0 = None
    classes = []
    for j in range(1, k3 + 1):
        cl = {}
        for i, b in enumerate(B):
            cl.setdefault(b % 3 ** j, []).append(i)
        if len(cl) > 1:
            j0 = j
            classes = sorted(cl.values(), key=lambda c: -len(c))
            break
    bs = badsets(B, n)
    tot = signsums(m, set(range(m)))
    F0 = (tot == 0)
    assert (bs[1] == F0).all()
    nF0 = ~F0
    Bad = np.zeros(1 << m, dtype=bool); N = Bad.copy(); II = Bad.copy(); III = Bad.copy()
    for d, a in bs.items():
        Bad |= a
        if d % 3:
            N |= a
        if j0 is not None:
            if v3(d) == j0: II |= a
            if v3(d) > j0: III |= a
    Np = N & nF0
    badout = int((Bad & nF0).sum())
    IIIo = III & nF0
    nIIIo = int(IIIo.sum())
    chk("(R0) Bad\\F0 = N' u (II\\F0) u (III\\F0), as sets", bool(((Bad & nF0) == (Np | (II & nF0) | IIIo)).all()), B, n)
    rec("given numbers: |N'(B)| <= NP(m)", Np.sum(), NP(m), B, n)
    rec("given numbers: |N(B)| <= NU(m)", N.sum(), NU(m), B, n)
    rec("given numbers: |Bad(B)\\F0| <= O(m)", badout, O(m), B, n)
    sizes = [len(c) for c in classes]
    nc = len(classes)
    sub = [[B[i] for i in c] for c in classes]
    sig = [signsums(m, set(c)).astype(np.int16) for c in classes]
    for s_t in sub:
        r_t = len(s_t)
        o_t = own(s_t, n)
        if r_t % 2:
            rec("given numbers: a class of odd size r, bad signings <= b(r)", o_t['T'], b_tab[r_t], s_t, n)
            rec("given numbers: a class of odd size r, bad with a sum other than +-3 <= os(r)", o_t['o3'], os_tab[r_t], s_t, n)
            if r_t in (15, 17):
                rec("the numbers 3538, 13072 that T200 forms by (O6) with Remark O7: a class of 15 or 17, sum other than +-3",
                    o_t['o3'], {15: 3538, 17: 13072}[r_t], s_t, n)
        else:
            rec("given numbers: a class of even size r, bad outside F0 <= O(r)", o_t['oF'], O(r_t), s_t, n)
    row = None
    kind = None
    if nc == 0 or (nc == 2 and sizes[1] == 1):
        kind = "(m)" if nc == 0 else "(m-1,1)"
        chk("(R1) %s: II = III = empty" % kind, (not II.any()) and (not III.any()), B, n)
        row = NP(m)
    if nc == 2:
        chk("(R1) two classes: II subset N(B)", not (II & ~N).any(), B, n)
        a, c = sizes
        oa = own(sub[0], n); oc = own(sub[1], n)
        if a % 2 == 0:
            kind = "two even"
            r2 = (Z(a) + O(a)) * (Z(c) + O(c)) - Z(a) * Z(c)
            rec("(R2) two even classes, table numbers", nIIIo, r2, B, n)
            rec("(R2) two even classes, own numbers", nIIIo, (Z(a) + oa['oF']) * (Z(c) + oc['oF']) - Z(a) * Z(c), B, n)
            row = NP(m) + r2
        else:
            if c > 1:
                kind = "two odd"
            rec("(R3) two odd classes%s, table numbers" % ("" if c > 1 else " (one of one element)"), nIIIo, PP(a, c), B, n)
            rec("(R3) two odd classes%s, own numbers" % ("" if c > 1 else " (one of one element)"), nIIIo,
                f_pp(oa['T'], oa['o3'], oc['T'], oc['o3']), B, n)
            if c > 1:
                row = NP(m) + PP(a, c)
                if oa['o3'] > 0 and oc['o3'] > 0 and oa['T'] > oa['o3'] and oc['T'] > oc['o3']:
                    kk = "tally: (R3) rows in which both classes have bad signings of sum +-3 and of another sum"
                    kinds[kk] = kinds.get(kk, 0) + 1
                    if nIIIo > 0:
                        kk = "tally: the same, with a signing of III outside F0"
                        kinds[kk] = kinds.get(kk, 0) + 1
    if nc == 3:
        odd = [i for i in range(3) if sizes[i] % 2]
        if not odd:
            kind = "three even"
            x, y, z = sizes
            sx, sy, sz = sig
            alleq = (sx == sy) & (sy == sz)
            E = alleq & (sx != 0)
            chk("(R4) E subset II", not (E & ~II).any(), B, n)
            fE = sum(comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
                     for s in range(-min(sizes), min(sizes) + 1, 2) if s != 0)
            chk("(R4) |E| by the formula", int(E.sum()) == fE, B, n)
            chk("(R4) II\\F0 subset E u S' (S' = II\\F0, sums not all equal)", not ((II & nF0) & alleq & ~E).any(), B, n)
            Sp = II & nF0 & ~alleq
            D = II & (sx != sy) & (sx != sz) & (sy != sz)
            SX = Sp & (sy == sz); SY = Sp & (sx == sz); SZ = Sp & (sx == sy)
            chk("(D3) S' = S_X + S_Y + S_Z + D\\F0, disjoint", bool((Sp == (SX | SY | SZ | (D & nF0))).all())
                and int(Sp.sum()) == int(SX.sum()) + int(SY.sum()) + int(SZ.sum()) + int((D & nF0).sum()), B, n)
            nS = int(Sp.sum())
            pxy = own(sub[0] + sub[1], n); pxz = own(sub[0] + sub[2], n); pyz = own(sub[1] + sub[2], n)
            for lab, (Pxy, Pxz, Pyz) in (("table numbers", (NP(x + y), NP(x + z), NP(y + z))),
                                         ("own numbers", (pxy['Np'], pxz['Np'], pyz['Np']))):
                t, u, delta = tu(Pxy, Pxz, Pyz, x, y, z)
                for C, S_C in zip(range(3), (SX, SY, SZ)):
                    rec("(R4) |S_C| <= u_C, per class, " + lab, S_C.sum(), u[C], B, n)
                    rec("(R4) |S_C u D| <= t_C, per class, " + lab, (S_C | D).sum(), t[C], B, n)
                rec("rule D: |D| <= delta, three even classes, " + lab, D.sum(), delta, B, n)
                r4 = min(sum(t), sum(u) + min(t))
                r4p = min(t[C] + sum(u) - u[C] for C in range(3))
                rD = sum(u) + delta
                rec("(R4) |S'| <= min(t+t+t, u+u+u+min t), " + lab, nS, r4, B, n)
                rec("(R4') |S'| <= min_C (t_C+u_A+u_B), " + lab, nS, r4p, B, n)
                rec("rule D beside (R4): |S'| <= u+u+u+delta, " + lab, nS, rD, B, n)
                if lab == "table numbers":
                    sbound = min(r4, r4p, rD)
            r2 = 1
            zz = 1
            r2o = 1
            for r_t, s_t in zip(sizes, sub):
                r2 *= Z(r_t) + O(r_t); zz *= Z(r_t); r2o *= Z(r_t) + own(s_t, n)['oF']
            rec("(R2) three even classes, table numbers", nIIIo, r2 - zz, B, n)
            rec("(R2) three even classes, own numbers", nIIIo, r2o - zz, B, n)
            row = NP(m) + fE + sbound + (r2 - zz)
        else:
            assert len(odd) == 2
            ev = [i for i in range(3) if sizes[i] % 2 == 0][0]
            if 1 in sizes:
                kind = "(a,c,1)" if sizes.count(1) == 1 else "(m-2,1,1)"
                iu = sizes.index(1)
                others = [i for i in range(3) if i != iu]
                a, c = sizes[others[0]], sizes[others[1]]
                chk("(R5) III = empty", not III.any(), B, n)
                r5 = 2 * (NU(a + 1) // 2) * (NU(c + 1) // 2)
                rec("(R5) |II|, table numbers", II.sum(), r5, B, n)
                na = own(sub[others[0]] + sub[iu], n)['N']; ncc = own(sub[others[1]] + sub[iu], n)['N']
                rec("(R5) |II|, own numbers", II.sum(), 2 * (na // 2) * (ncc // 2), B, n)
                row = NP(m) + r5
            else:
                kind = "one even, two odd"
            tag = "" if 1 not in sizes else " [rows with a class of one element]"
            oi = odd
            x, y, z = sizes[ev], sizes[oi[0]], sizes[oi[1]]
            X, Y, Zc = sub[ev], sub[oi[0]], sub[oi[1]]
            sx, sy, sz = sig[ev], sig[oi[0]], sig[oi[1]]
            nII = int(II.sum())
            pxy = own(X + Y, n); pxz = own(X + Zc, n); pyz = own(Y + Zc, n)
            r6 = r6_bound(NU(x + y), NU(x + z), NP(y + z), y, z)
            rec("(R6) |II|, table numbers" + tag, nII, r6, B, n)
            rec("(R6) |II|, own numbers" + tag, nII, r6_bound(pxy['N'], pxz['N'], pyz['Np'], y, z), B, n)
            chk("(R6'') (a) no signing of II bad at 3^j0" + tag, not (II & bs[3 ** j0]).any(), B, n)
            IIeq = II & (sy == sz); IIne = II & (sy != sz)
            rec("(R6'') (b) |II_=|, table numbers" + tag, IIeq.sum(), min(NU(x + y) * M(z), NU(x + z) * M(y)), B, n)
            rec("(R6'') (b) |II_=|, own numbers" + tag, IIeq.sum(), min(pxy['N'] * M(z), pxz['N'] * M(y)), B, n)
            rec("(R6'') (c) |II_/=|, table numbers" + tag, IIne.sum(), NP(y + z) * 2 ** x, B, n)
            rec("(R6'') (c) |II_/=|, own numbers" + tag, IIne.sum(), pyz['Np'] * 2 ** x, B, n)
            r6pp = min(NU(x + y) * M(z), NU(x + z) * M(y)) + NP(y + z) * 2 ** x
            rec("(R6'') |II|, table numbers" + tag, nII, r6pp, B, n)
            rec("(R6'') |II|, own numbers" + tag, nII, min(pxy['N'] * M(z), pxz['N'] * M(y)) + pyz['Np'] * 2 ** x, B, n)
            r6iii = Z(x) * PP(y, z) + O(x) * O(y) * O(z)
            oX = own(X, n); oY = own(Y, n); oZ = own(Zc, n)
            rec("(R6) |III\\F0|, table numbers" + tag, nIIIo, r6iii, B, n)
            rec("(R6) |III\\F0|, own numbers" + tag, nIIIo,
                Z(x) * f_pp(oY['T'], oY['o3'], oZ['T'], oZ['o3']) + oX['oF'] * oY['T'] * oZ['T'], B, n)
            if 1 not in sizes:
                row = NP(m) + min(r6, r6pp) + r6iii
            else:
                row = min(row, NP(m) + min(r6, r6pp) + r6iii)
    assert row is not None, (B, n, sizes)
    rec("(Rows) all bad signings outside F0 against the row's number [%s]" % kind, badout, row, B, n)
    kinds[kind] = kinds.get(kind, 0) + 1
    # class shape tallies
    if nc >= 2:
        tagc = []
        if min(sizes) <= 2: tagc.append("with a class of one or two")
        else: tagc.append("no class of one or two")
        tagc.append("heavy" if max(sizes) >= 2 * (m - max(sizes)) else "balanced")
        key = "shape: %d classes, %s" % (nc, ", ".join(tagc))
        kinds[key] = kinds.get(key, 0) + 1

# ---------------- families
def crt(r3, m3, rq, q):
    for t in range(q):
        b = r3 + m3 * t
        if b % q == rq:
            return b
    raise ValueError

def partitions3(m):
    out = [(m,)]
    for a in range(m - 1, 0, -1):
        c = m - a
        if a >= c: out.append((a, c))
    for a in range(m - 2, 0, -1):
        for c in range(min(a, m - a - 1), 0, -1):
            e = m - a - c
            if 1 <= e <= c: out.append((a, c, e))
    return out

def primes_of(q):
    return [p for p in (5, 7, 11, 13) if q % p == 0]

def gen_struct(rng, m, n, sizes):
    k3 = v3(n); m3 = 3 ** k3; q = n // m3
    j0 = 1 if (k3 == 1 or rng.random() < 0.7) else rng.randint(1, k3)
    base = rng.randrange(3 ** (j0 - 1))
    tl = rng.sample([0, 1, 2], len(sizes))
    rho = rng.randrange(q)
    pal = [rng.randrange(q) for _ in range(rng.randint(1, 3))]
    ps = primes_of(q)
    hr = 3 ** (k3 - j0)
    hstyle = rng.choice(["uniform", "few", "three"])
    hpal = [rng.randrange(hr) for _ in range(3)]
    B = []
    for size, t in zip(sizes, tl):
        qs = []
        while len(qs) < size:
            rem = size - len(qs)
            opts = ["single", "rand"]
            if rem >= 2: opts += ["pair", "pair"]
            for p in ps:
                if rem >= p: opts += ["full%d" % p] * 3
            ch = rng.choice(opts)
            if ch == "single": qs.append(rho)
            elif ch == "rand": qs.append(rng.choice(pal))
            elif ch == "pair":
                r = rng.choice(pal + [rng.randrange(q)]); qs += [r, r]
            else:
                p = int(ch[4:]); a = rng.randrange(q)
                qs += [(a + (q // p) * i) % q for i in range(p)]
        for rq in qs:
            if len(sizes) == 1:
                r3 = base
            else:
                if hstyle == "uniform": h = rng.randrange(hr)
                elif hstyle == "few": h = rng.choice(hpal)
                else: h = rng.randrange(min(hr, 3))
                r3 = base + t * 3 ** (j0 - 1) + 3 ** j0 * h
            B.append(crt(r3 % m3, m3, rq, q))
    return B

def gen_plant(rng, m, n, sizes):
    # q-structure planted so that the slices of the classes can be equal with unequal sums:
    # every class = k elements at one residue rho + full sets modulo a prime of q + pairs
    k3 = v3(n); m3 = 3 ** k3; q = n // m3
    ps = primes_of(q)
    j0 = 1 if (k3 == 1 or rng.random() < 0.7) else rng.randint(1, k3)
    base = rng.randrange(3 ** (j0 - 1))
    tl = rng.sample([0, 1, 2], len(sizes))
    rho = rng.randrange(q)
    k = 1 if 1 in sizes else rng.choice([0, 0, 1, 1, 2])
    hr = 3 ** (k3 - j0)
    hpal = [rng.randrange(hr) for _ in range(2)]
    B = []
    for size, t in zip(sizes, tl):
        kk = min(k, size)
        qs = [rho] * kk
        while len(qs) < size:
            rem = size - len(qs)
            opts = []
            if rem >= 2: opts += ["pair"]
            for p in ps:
                if rem >= p: opts += ["full%d" % p] * 4
            if not opts: opts = ["one"]
            ch = rng.choice(opts)
            if ch == "one": qs.append(rng.randrange(q))
            elif ch == "pair":
                r = rng.randrange(q); qs += [r, r]
            else:
                p = int(ch[4:]); a = rng.randrange(q)
                qs += [(a + (q // p) * i) % q for i in range(p)]
        for rq in qs:
            if len(sizes) == 1: r3 = base
            else: r3 = base + t * 3 ** (j0 - 1) + 3 ** j0 * rng.choice(hpal)
            B.append(crt(r3 % m3, m3, rq, q))
    return B

def gen_deep(rng, m, n, sizes):
    # 3-adic structure inside the classes (for III): triples over the three subclasses one level down, pairs, full sets
    k3 = v3(n); m3 = 3 ** k3; q = n // m3
    assert k3 >= 2
    ps = primes_of(q)
    tl = rng.sample([0, 1, 2], len(sizes))
    pal = [rng.randrange(q) for _ in range(2)]
    gr = 3 ** (k3 - 2)
    B = []
    for size, t in zip(sizes, tl):
        el = []
        while len(el) < size:
            rem = size - len(el)
            opts = ["one"]
            if rem >= 2: opts += ["pair"] * 2
            if rem >= 3: opts += ["triple"] * 5
            for p in ps:
                if rem >= p: opts += ["full%d" % p] * 2
            ch = rng.choice(opts)
            if ch == "one": el.append((t + 3 * rng.randrange(3 * gr), rng.choice(pal)))
            elif ch == "pair":
                e = (t + 3 * rng.randrange(3 * gr), rng.choice(pal)); el += [e, e]
            elif ch == "triple":
                g = rng.randrange(gr); rq = rng.choice(pal)
                el += [(t + 3 * i + 9 * g, rq) for i in range(3)]
            else:
                p = int(ch[4:]); a = rng.randrange(q); r3 = t + 3 * rng.randrange(3 * gr)
                el += [(r3, (a + (q // p) * i) % q) for i in range(p)]
        for r3, rq in el:
            B.append(crt(r3 % m3, m3, rq, q))
    return B

def gen_plantd(rng, m, n):
    # three even classes with a signing of II whose three sums are pairwise different (moduli 105, 315)
    k3 = v3(n); m3 = 3 ** k3; q = n // m3
    assert q == 35
    rho = rng.randrange(q)
    def full(p):
        a = rng.randrange(q); return [(a + (q // p) * i) % q for i in range(p)]
    if m == 20: parts = [full(7) + [rho], full(5) + [rho], full(5) + [rho]]
    elif m == 22: parts = [full(7) + [rho], full(7) + [rho], full(5) + [rho]]
    else: raise ValueError
    tl = rng.sample([0, 1, 2], 3)
    B = []
    for t, qs in zip(tl, parts):
        for rq in qs:
            h = rng.randrange(3 ** (k3 - 1))
            B.append(crt((t + 3 * h) % m3, m3, rq, q))
    return B

def main():
    seed = int(sys.argv[1]); secs = float(sys.argv[2]); fams = sys.argv[3].split(","); fam = sys.argv[3]
    it = 0
    msizes = [int(a) for a in sys.argv[4:]]
    rng = random.Random(seed)
    t0 = time.time()
    nB = 0
    per = {}
    mods = [9, 27, 15, 45, 21, 63, 75, 105, 135, 315, 81, 225]
    rmods = [9, 15, 27, 45]
    cyc = {m: 0 for m in msizes}
    share = secs / max(1, len(msizes))
    if fams == ["exh"]:
        # every multiset that contains 0 (badness and the classes do not change under translation)
        from itertools import combinations_with_replacement
        done = []
        for (m, n) in [(4, 9), (4, 15), (4, 27), (4, 45), (6, 9), (6, 15), (8, 9), (10, 9)]:
            if time.time() - t0 > secs:
                break
            for rest in combinations_with_replacement(range(n), m - 1):
                analyse([0] + list(rest), n)
                nB += 1
                per[(m, n)] = per.get((m, n), 0) + 1
            done.append((m, n))
        print("exhaustive, every multiset containing 0, (size, modulus):", done)
        msizes = sorted(set(m for m, n in done))
        loop_sizes = []
    else:
        loop_sizes = msizes
    for mi, m in enumerate(loop_sizes):
        tm = time.time()
        parts = partitions3(m)
        while time.time() - tm < share:
            fam = fams[it % len(fams)]; it += 1
            if fam == "struct":
                n = rng.choice(mods if m <= 16 else [9, 27, 15, 45, 21, 63, 105, 135])
                sizes = parts[cyc[m] % len(parts)]; cyc[m] += 1
                B = gen_struct(rng, m, n, sizes)
            elif fam == "plant":
                n = rng.choice([15, 15, 21, 45, 63, 75, 105, 105, 315] if m <= 16 else [15, 15, 21, 45, 105, 105])
                sizes = parts[cyc[m] % len(parts)]
                if it % (2 * len(fams)) < len(fams): cyc[m] += 1
                B = gen_plant(rng, m, n, sizes)
            elif fam == "deep":
                n = rng.choice([9, 9, 27, 45, 45, 63, 135, 315, 225] if m <= 16 else [9, 9, 27, 45, 45, 63])
                sizes = parts[(cyc[m] + 7) % len(parts)]
                B = gen_deep(rng, m, n, sizes)
            elif fam == "rand":
                n = rng.choice(rmods)
                B = [rng.randrange(n) for _ in range(m)]
            elif fam == "r399":
                # two classes of nine, each three elements in each of its three subclasses modulo 9, lifted at random:
                # both classes have bad signings of sum +-3 and of sum +-9 (for (R3) with both kinds on both sides)
                assert m == 18
                n = rng.choice([9, 9, 27, 45, 63])
                t2 = rng.sample([0, 1, 2], 2)
                B = [(t + 3 * i) + 9 * rng.randrange(n // 9) for t in t2 for i in range(3) for _ in range(3)]
            elif fam == "plantd":
                n = 105 if m >= 22 else rng.choice([105, 105, 105, 315])
                B = gen_plantd(rng, m, n)
            analyse(B, n)
            nB += 1
            per[(m, n)] = per.get((m, n), 0) + 1
    print("family", sys.argv[3], "seed", seed, "sizes", msizes, "multisets", nB, "seconds %.0f" % (time.time() - t0))
    print("by size:", {m: sum(v for (mm, n), v in per.items() if mm == m) for m in msizes})
    print("by modulus:", {n: sum(v for (mm, nn), v in per.items() if nn == n) for n in sorted(set(k[1] for k in per))})
    print("kinds:")
    for k in sorted(kinds, key=str): print("   ", k, kinds[k])
    print("check | cases | with a signing | equalities | least room (all) | least room (with a signing) | example (n, B, count, bound)")
    for k in sorted(stats):
        st = stats[k]
        print("| %s | %d | %d | %d | %s | %s | %s | viol %d" % (k, st['cases'], st['non'], st['eq'], st['room'], st['roompos'], st['ex'], st['viol']))
    print("VIOLATIONS:", len(viol))
    for v in viol[:50]: print("   ", v)

if __name__ == "__main__":
    main()
