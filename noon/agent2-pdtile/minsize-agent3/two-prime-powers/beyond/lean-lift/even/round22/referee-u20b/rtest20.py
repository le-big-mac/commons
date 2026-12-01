# Second look: twenty elements, Statements 11 and 12 against exact counts (counter from the definition, as rcount.py,
# here with two halves of ten elements).  usage: rtest20.py MODE SEED SECONDS
import sys, time, random
from math import gcd
import numpy as np
import rcount as rc

M = 20; H = 10
PC = np.array([bin(i).count('1') for i in range(1 << H)], dtype=np.int64)

def bad_at20(B, d):
    # zeta_d = product of primitive roots of the prime powers of d; zeta_d^b = tensor product of x^(b mod p^a) mod Phi_(p^a):
    # the products of the bases are a basis of Z[zeta_d] (the degrees multiply), so the sum vanishes iff the vector is 0.
    V = None
    for pp, ee in sorted(rc.factor(d).items()):
        pe = pp ** ee
        T = rc.powtable(pe).astype(np.int16)
        rows = T[[b % pe for b in B]]
        V = rows if V is None else np.einsum('ij,ik->ijk', V, rows).reshape(len(B), -1)
    V = V.astype(np.int16)
    def hv(Vh):
        U = np.zeros((1, Vh.shape[1]), dtype=np.int16)
        for j in range(Vh.shape[0]):
            U = np.concatenate([U + Vh[j], U - Vh[j]], axis=0)
        return U
    U = np.ascontiguousarray(hv(V[:H])); W = np.ascontiguousarray(-hv(V[H:]))
    rowbytes = U.shape[1] * 2
    ub = U.tobytes(); table = {}
    for a in range(U.shape[0]):
        table.setdefault(ub[a * rowbytes:(a + 1) * rowbytes], []).append(a)
    wb = W.tobytes(); out = []
    for b in range(W.shape[0]):
        hit = table.get(wb[b * rowbytes:(b + 1) * rowbytes])
        if hit is not None:
            out.append(np.array(hit, dtype=np.int64) + (b << H))
    if not out:
        return np.zeros(0, dtype=np.int64)
    return np.concatenate(out)

def sums(codes):
    return M - 2 * (PC[codes & (2 ** H - 1)] + PC[codes >> H])

stats = {}
def bump(k, v=1):
    stats[k] = stats.get(k, 0) + v
def top(k, v, what=None):
    if k not in stats or v > stats[k][0]:
        stats[k] = (v, what)

def vp(d, p):
    k = 0
    while d % p == 0:
        d //= p; k += 1
    return k

FORMS = {(5,), (7,), (5, 7), (7, 11), (5, 11), (7, 13), (5, 13), (5, 17)}

def check20(A, n):
    A = list(A)
    f = rc.factor(n)
    live = {p: rc.live_levels(A, n, p) for p in f}
    divs = [d for d in rc.divisors(n) if d > 1]
    allc = []; alld = []
    for idx, d in enumerate(divs):
        s = bad_at20(A, d)
        if len(s):
            s = s[sums(s) != 0]
        if len(s):
            allc.append(s); alld.append(np.full(len(s), idx, dtype=np.int64))
    bump('multisets')
    info = (n, sorted(A))
    if not allc:
        return {'exc': 0, 'np': 0, 'c7': 0, 'cq': 0, 'cross': 0}
    codes = np.concatenate(allc); di = np.concatenate(alld)
    uc, inv = np.unique(codes, return_inverse=True)
    masks = np.zeros(len(uc), dtype=np.uint64)
    np.bitwise_or.at(masks, inv, (np.uint64(1) << di.astype(np.uint64)))
    sg = np.abs(sums(uc))
    exc = 0; c7 = 0; cq = 0
    K7 = set(); Kq = set()
    key = masks.astype(object) * 100 + sg
    for kv, cnt in zip(*np.unique(np.array([int(m) * 100 + int(s) for m, s in zip(masks, sg)], dtype=object), return_counts=True)):
        mask = int(kv) // 100; s = int(kv) % 100
        D = [divs[i] for i in range(len(divs)) if (mask >> i) & 1]
        Dset = set(D)
        Mn = [d for d in D if not any(e != d and d % e == 0 for e in D)]
        bump("signings of N' (all, both signs)", int(cnt))
        # sanity ((F2)): the top levels of a minimal divisor are live
        for d in Mn:
            for p, e in rc.factor(d).items():
                assert e in live[p], ('minimal divisor with a level that is not live', d, info)
        # Statement 11 (c): the seven forms, with the first live level of 7
        for d in Mn:
            ps = tuple(sorted(rc.factor(d)))
            assert ps in FORMS, ('S11 (c): form', d, Mn, s, info)
            if 7 in ps:
                assert vp(d, 7) == live[7][0], ('S11 (c): level of 7', d, info)
            bump('minimal divisors with primes %s (signings)' % (ps,), int(cnt))
        # Statement 11 (b): (Y) and (Y2) over ALL divisors at which the signing is bad
        for i1 in range(len(D)):
            for i2 in range(i1 + 1, len(D)):
                d1, d2 = D[i1], D[i2]
                t = gcd(d1, d2); a, b = d1 // t, d2 // t
                fa, fb = rc.factor(a) if a > 1 else {}, rc.factor(b) if b > 1 else {}
                if len(fa) == 1 and len(fb) == 1:
                    p, q = list(fa)[0], list(fb)[0]
                    if p != q and t % p and t % q:
                        bump('(Y): pairs p^i t, q^j t met (signings)', int(cnt))
                        assert t in Dset, ('S11 (Y)', d1, d2, t, info)
                if a == 1 and len(fb) == 1:
                    p = list(fb)[0]
                    if d1 % p == 0:
                        t2 = d1 // p ** vp(d1, p)
                        bump('(Y2): pairs p^i t, p^i\' t met (signings)', int(cnt))
                        assert t2 in Dset, ('S11 (Y2)', d1, d2, t2, info)
        # Statement 11 (d): the sums at q^l 5^k
        for d in D:
            fd = rc.factor(d)
            if len(fd) == 2 and 5 in fd:
                q = max(fd)
                if q in (11, 13, 17) and fd[q] in live[q]:
                    assert s in {11: (4, 6, 16), 13: (8, 18), 17: (12,)}[q], ('S11 (d)', d, s, info)
                    bump('(d): signings bad at q^l 5^k, q = %d, |sum| %d' % (q, s), int(cnt))
        # Lemma Z (and item 5 of Statement 12): not bad at both 7^l1 5^k and q^l 5^k', k != k', levels live
        for d1 in D:
            f1 = rc.factor(d1)
            if set(f1) == {5, 7} and f1[7] in live[7] and f1[5] in live[5]:
                for d2 in D:
                    f2 = rc.factor(d2)
                    if len(f2) == 2 and 5 in f2 and max(f2) in (11, 13, 17) and f2[max(f2)] in live[max(f2)] and f2[5] in live[5]:
                        assert f2[5] == f1[5], ('Lemma Z', d1, d2, info)
                        bump('signings bad at 7^l 5^k and q^l 5^k with the SAME k (so bad at 5^k by (Y))', int(cnt))
        # Statement 12
        assert len(Mn) <= 2, ('S12: three minimal divisors', Mn, s, info)
        if len(Mn) == 2:
            exc += int(cnt)
            a, b = sorted(Mn)
            fa, fb = rc.factor(a), rc.factor(b)
            kinds = None
            if set(fa) == {5} and set(fb) == {7, 13}: kinds = ('alpha', 20)
            elif set(fb) == {5} and set(fa) == {7, 13}: kinds = ('alpha', 20)
            elif {tuple(sorted(fa)), tuple(sorted(fb))} == {(5, 11), (7, 13)}: kinds = ('beta', 6)
            elif {tuple(sorted(fa)), tuple(sorted(fb))} == {(5, 13), (7, 11)}: kinds = ('gamma', 18)
            assert kinds is not None and s == kinds[1], ('S12: kind of pair', Mn, s, info)
            bump('pairs of minimal divisors of kind %s (signings)' % kinds[0], int(cnt))
            bump('pairs %s' % (tuple(sorted(Mn)),), int(cnt))
        for d in Mn:
            fd = rc.factor(d)
            if set(fd) == {5, 7}:
                c7 += int(cnt); K7.add(fd[5])
            if len(fd) == 2 and 5 in fd and max(fd) >= 11:
                cq += int(cnt); Kq.add(fd[5])
    # (N) of Statement 11 (d) and (S) of Lemma Z, for every single signing (asserted from the run zq-408 on)
    arrA = np.array(A, dtype=np.int64)
    def signs(code):
        return np.array([1 if not (code >> j) & 1 else -1 for j in range(M)], dtype=np.int64)
    for idx, d in enumerate(divs):
        fd = rc.factor(d)
        if len(fd) != 2 or 5 not in fd:
            continue
        q = max(fd); k = fd[5]
        if q < 7 or fd[q] not in live[q]:
            continue
        hit = uc[(masks >> np.uint64(idx)) & np.uint64(1) == 1]
        if not len(hit):
            continue
        # the class c of the single elements of the full group of q (for q >= 11)
        cres = None
        if q >= 11:
            l = fd[q]
            for rr, mem in rc.classes(A, q ** (l - 1)).items():
                sub = {}
                for b in mem:
                    sub.setdefault(b % (q ** l), []).append(b)
                if len(sub) == q:
                    singles = [v[0] for v in sub.values() if len(v) == 1]
                    if singles:
                        cres = singles[0] % (5 ** k)
        for code in hit.tolist():
            sg = signs(code)
            if q >= 11 and cres is not None:
                cls = {}
                for b, e in zip(A, sg):
                    cls[b % (5 ** k)] = cls.get(b % (5 ** k), 0) + int(e)
                nz = sum(1 for r5, v in cls.items() if v != 0 and r5 != cres)
                assert nz >= 4, ('S11 (N)', d, nz, info)
                bump('(N): signings checked', 1)
            if k >= 2:
                for j2 in range(1, k):
                    cnt = {}; sm = {}
                    for b, e in zip(A, sg):
                        r5 = b % (5 ** j2)
                        cnt[r5] = cnt.get(r5, 0) + 1; sm[r5] = sm.get(r5, 0) + int(e)
                    for r5 in cnt:
                        if cnt[r5] <= 4:
                            assert sm[r5] == 0, ('Lemma Z (S)', d, j2, info)
                bump('(S): signings checked (bad at p^i 5^j with j >= 2)', 1)
    assert exc <= 26, ('S12: |Exc| > 26', exc, info)
    top('largest |Exc|', exc, info)
    cross = 1 if any(k != k2 for k in K7 for k2 in Kq) else 0
    if c7 and cq:
        bump('multisets with minimal divisors 7^l 5^k AND q^l 5^k\' (on different signings)')
    if cross:
        bump('  of them with k != k\'')
        top('  largest min(count at 7^l 5^k, count at q^l 5^k\') with k != k\'', min(c7, cq), info)
    if len(live.get(5, [])) >= 2:
        bump('multisets with two live levels of 5')
    return {'exc': exc, 'np': len(uc), 'c7': c7, 'cq': cq, 'cross': cross}

def crt(res):
    n = 1
    for m in res:
        n *= m
    x = 0
    for m, a in res.items():
        Mm = n // m
        x += a * Mm * pow(Mm, -1, m)
    return x % n

def lift(rnd, r, p, pe, mode):
    """a residue modulo pe = p^e that is r modulo p"""
    if pe == p:
        return r
    return r + p * (mode if isinstance(mode, int) else rnd.randrange(pe // p))

def plan(rnd):
    """a planned signing of kind beta, gamma or alpha by cosets, on a modulus with 5, 7, 11, 13 (some to a second power)"""
    e = rnd.choice([(5, 7, 11, 13)] * 5 + [(25, 7, 11, 13)])
    kind = rnd.choice(['beta', 'beta', 'gamma', 'gamma', 'alpha'])
    idx = list(range(20)); rnd.shuffle(idx)
    r5 = [0] * 20; r7 = [0] * 20; r11 = [0] * 20; r13 = [0] * 20
    if kind == 'beta':
        P = idx[:13]; Q = idx[13:]
        for t, j in enumerate(P): r13[j] = t; r7[j] = 0
        s13 = rnd.randrange(13)
        for t, j in enumerate(Q): r13[j] = s13; r7[j] = t
        PP = P[:]; rnd.shuffle(PP); QQ = Q[:]; rnd.shuffle(QQ)
        for t, j in enumerate(PP[:11]): r11[j] = t; r5[j] = 0
        s11 = rnd.randrange(11)
        for t, j in enumerate(QQ[:5]): r5[j] = t; r11[j] = s11
        for a, b in zip(PP[11:], QQ[5:]):
            x5, x11 = rnd.randrange(5), rnd.randrange(11)
            r5[a] = r5[b] = x5; r11[a] = r11[b] = x11
    elif kind == 'gamma':
        minus = idx[0]; plus = idx[1:]
        pp = plus[:]; rnd.shuffle(pp)
        for t, j in enumerate(pp[:11]): r11[j] = t; r7[j] = 0
        s11 = rnd.randrange(11)
        for t, j in enumerate(pp[11:18]): r7[j] = t; r11[j] = s11
        x7, x11 = rnd.randrange(7), rnd.randrange(11)
        r7[pp[18]] = r7[minus] = x7; r11[pp[18]] = r11[minus] = x11
        pp2 = plus[:]; rnd.shuffle(pp2)
        for t, j in enumerate(pp2[:13]): r13[j] = t; r5[j] = 0
        s13 = rnd.randrange(13)
        for t, j in enumerate(pp2[13:18]): r5[j] = t; r13[j] = s13
        x5, x13 = rnd.randrange(5), rnd.randrange(13)
        r5[pp2[18]] = r5[minus] = x5; r13[pp2[18]] = r13[minus] = x13
    else:
        for t, j in enumerate(idx[:13]): r13[j] = t; r7[j] = 0
        s13 = rnd.randrange(13)
        for t, j in enumerate(idx[13:]): r13[j] = s13; r7[j] = t
        lab = [0, 1, 2, 3, 4] * 4; rnd.shuffle(lab)
        r5 = lab; r11 = [rnd.randrange(11) if rnd.random() < 0.3 else 0 for _ in range(20)]
    m5 = rnd.choice([0, 'r']); m7 = rnd.choice([0, 'r'])
    A = [crt({e[0]: lift(rnd, r5[j], 5, e[0], m5), e[1]: lift(rnd, r7[j], 7, e[1], m7), e[2]: r11[j], e[3]: r13[j]}) for j in range(20)]
    n = e[0] * e[1] * e[2] * e[3]
    return A, n

LISTS = {
    5: [(16, 1, 1, 1, 1), (4, 4, 4, 4, 4), (6, 4, 4, 4, 2), (12, 2, 2, 2, 2), (8, 3, 3, 3, 3), (10, 4, 2, 2, 2), (6, 5, 5, 2, 2), (11, 6, 1, 1, 1), (8, 6, 2, 2, 2), (9, 5, 2, 2, 2)],
    7: [(14, 1, 1, 1, 1, 1, 1), (4, 4, 4, 2, 2, 2, 2), (8, 7, 1, 1, 1, 1, 1), (9, 6, 1, 1, 1, 1, 1), (11, 4, 1, 1, 1, 1, 1), (6, 4, 2, 2, 2, 2, 2), (7, 7, 2, 1, 1, 1, 1), (5, 5, 5, 2, 1, 1, 1), (8, 2, 2, 2, 2, 2, 2)],
    11: [(10,) + (1,) * 10, (8, 3) + (1,) * 9, (6, 5) + (1,) * 9, (7, 4) + (1,) * 9, (4, 4, 4) + (1,) * 8, (6, 3, 3) + (1,) * 8, (5, 5, 2) + (1,) * 8],
    13: [(8,) + (1,) * 12, (6, 3) + (1,) * 11, (4, 4, 2) + (1,) * 10, (5, 4) + (1,) * 11],
}

def blocks(rnd):
    """two live levels of 5 beside 7 and 11 or 13; moduli with 121 and 169"""
    n5 = rnd.choice([25, 25, 25, 125, 5])
    q = rnd.choice([11, 11, 13, 13, 121, 169])
    n7 = rnd.choice([7, 7, 7, 49]) if (n5 * q) < 400 else 7
    if n5 * n7 * q > 26000:
        n5 = 25 if q > 100 else n5
    res = {}
    def col(p, pe):
        sizes = rnd.choice(LISTS[p])
        if rnd.random() < 0.25:
            # a full group of single elements and the others anywhere
            lab = list(range(p)) + [rnd.randrange(p) for _ in range(20 - p)] if p <= 20 else [rnd.randrange(p) for _ in range(20)]
        else:
            lab = []
            perm = list(range(p)); rnd.shuffle(perm)
            for s, t in zip(sizes, perm):
                lab += [t] * s
        rnd.shuffle(lab)
        if pe > p:
            # second level: inside the largest class a full group, the others one lift
            big = max(set(lab), key=lab.count)
            members = [j for j in range(20) if lab[j] == big]
            out = [x + p * 0 for x in lab]
            k = len(members)
            style = rnd.random()
            if k >= p and style < 0.8:
                rnd.shuffle(members)
                sub = list(range(p)) + [rnd.randrange(p) if rnd.random() < 0.5 else 0 for _ in range(k - p)]
                for j, t in zip(members, sub):
                    out[j] = lab[j] + p * t
            if pe == p ** 3:
                out = [x + p * p * (0 if rnd.random() < 0.8 else rnd.randrange(p)) for x in out]
            return out
        return lab
    c5 = col(5, n5) if n5 > 5 else col(5, 5)
    c7 = col(7, n7)
    qp = 11 if q in (11, 121) else 13
    cq = col(qp, q)
    # align: with probability, sort the columns so that large classes meet
    if rnd.random() < 0.5:
        order = sorted(range(20), key=lambda j: (c5[j] % 5, rnd.random()))
        c7s = sorted(c7, key=lambda x: (-c7.count(x), x)); cqs = sorted(cq, key=lambda x: (-cq.count(x), x))
        o7 = sorted(range(20), key=lambda j: (-c5.count(c5[j]), c5[j], rnd.random()))
        c7n = [0] * 20; cqn = [0] * 20
        for pos, j in enumerate(o7):
            c7n[j] = c7s[pos]
        oq = o7[:] if rnd.random() < 0.5 else sorted(range(20), key=lambda j: rnd.random())
        for pos, j in enumerate(oq):
            cqn[j] = cqs[pos]
        c7, cq = c7n, cqn
    A = [crt({n5: c5[j], n7: c7[j], q: cq[j]}) for j in range(20)]
    return A, n5 * n7 * q

def zq(rnd):
    """a signing planned by cosets to be bad at q*5^kq (q = 11, 13, or 121, 169 at the second level of q) in a multiset on a
    modulus with 25 and 7; for kq = 1 level 2 of 5 is made live inside the class of the q-coset"""
    q = rnd.choice([11, 11, 13, 13, 121, 169])
    qp = 11 if q in (11, 121) else 13
    kq = rnd.choice([1, 1, 1, 2])
    idx = list(range(20)); rnd.shuffle(idx)
    r25 = [0] * 20; rq = [0] * 20
    c = rnd.randrange(5)
    co = idx[:qp]; five = idx[qp:qp + 5]; rest = idx[qp + 5:]
    hi = rnd.randrange(q // qp) if q > qp else 0          # the class modulo q/qp when q is a square: all in one class
    def qres(r):
        return r * (q // qp) + hi if q > qp else r          # distinct modulo q, equal modulo q/qp (second level of q)
    perm = list(range(qp)); rnd.shuffle(perm)
    if kq == 1:
        lifts = [0, 1, 2, 3, 4] + [rnd.randrange(5) for _ in range(qp - 5)]; rnd.shuffle(lifts)
        for t, j in enumerate(co):
            r25[j] = c + 5 * lifts[t]; rq[j] = qres(perm[t])
        sq = qres(rnd.randrange(qp))
        l5 = rnd.randrange(5)
        for t, j in enumerate(five):
            r25[j] = t + 5 * (l5 if rnd.random() < 0.6 else rnd.randrange(5)); rq[j] = sq
        for a in range(0, len(rest), 2):
            x5 = rnd.randrange(5); xq = qres(rnd.randrange(qp))
            for j in rest[a:a + 2]:
                r25[j] = x5 + 5 * rnd.randrange(5); rq[j] = xq
    else:
        l0 = rnd.randrange(5)
        for t, j in enumerate(co):
            r25[j] = c + 5 * l0; rq[j] = qres(perm[t])
        sq = qres(rnd.randrange(qp))
        c2 = rnd.randrange(5)
        for t, j in enumerate(five):
            r25[j] = c2 + 5 * t; rq[j] = sq
        for a in range(0, len(rest), 2):
            x = rnd.randrange(25); xq = qres(rnd.randrange(qp))
            for j in rest[a:a + 2]:
                r25[j] = x; rq[j] = xq
    style = rnd.random()
    if style < 0.4:
        r7 = [rnd.randrange(7) for _ in range(20)]
    elif style < 0.7:
        sizes = rnd.choice(LISTS[7]); lab = []
        pm = list(range(7)); rnd.shuffle(pm)
        for sz, t in zip(sizes, pm):
            lab += [t] * sz
        rnd.shuffle(lab); r7 = lab
    else:
        # the q-coset in one class modulo 7 but for a 7-coset inside it
        r7 = [0] * 20
        for t, j in enumerate(co[:7]):
            r7[j] = t
        for j in five + rest:
            r7[j] = rnd.randrange(7)
    A = [crt({25: r25[j], 7: r7[j], q: rq[j]}) for j in range(20)]
    return A, 25 * 7 * q

def climb(rnd, A, n, steps, obj):
    r = check20(A, n); best = obj(r)
    f = rc.factor(n)
    for _ in range(steps):
        C = list(A)
        for _m in range(rnd.choice([1, 1, 2])):
            j = rnd.randrange(20); p = rnd.choice(list(f)); pe = p ** f[p]; other = n // pe
            a2 = C[rnd.randrange(20)] % pe if rnd.random() < 0.5 else rnd.randrange(pe)
            C[j] = crt({pe: a2, other: C[j] % other}) if other > 1 else a2
        r2 = check20(C, n); v = obj(r2)
        if v >= best:
            A, best, r = C, v, r2
    top('climb end: largest objective', best, (n, sorted(A), r))

OBJ = {'exc': lambda r: r['exc'] * 1000 + r['cq'] + r['c7'],
       'cross': lambda r: r['cross'] * 100000 + min(r['c7'], r['cq']) * 100 + r['c7'] + r['cq'] + r['exc'] * 10}

if __name__ == '__main__':
    mode, seed, secs = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    try:
        if mode == 'named':
            for name, n, A in [
                ("R16a's Remark U20", 455, [0, 196, 392, 133, 329, 70, 266, 7, 203, 399, 140, 336, 77, 273, 169, 65, 416, 312, 208, 104]),
                ('text: Exc 2, {55, 91}', 5005, [629, 1716, 1574, 884, 143, 3639, 4164, 1980, 4234, 4899, 3149, 3254, 4374, 4914, 2659, 572, 2589, 489, 4134, 3429]),
                ('text: Exc 2, {65, 77}', 5005, [4340, 2695, 4718, 4991, 4585, 3010, 3717, 1820, 3145, 3695, 2859, 4655, 3325, 1715, 3255, 3535, 340, 1750, 3750, 2430]),
                ('text: Exc 8', 5005, [1189, 143, 2694, 2204, 2939, 715, 3861, 1679, 3432, 4794, 4689, 4584, 3674, 2904, 3184, 4004, 2574, 4444, 3674, 4164]),
            ]:
                r = check20(A, n); print(name, n, r, flush=True)
        else:
            while time.time() - t0 < secs:
                if mode == 'plan':
                    A, n = plan(rnd); check20(A, n)
                elif mode == 'blocks':
                    A, n = blocks(rnd); check20(A, n)
                elif mode == 'zq':
                    A, n = zq(rnd); check20(A, n)
                elif mode == 'seed12':
                    # climbs for |Exc| from the first referee's multiset with |Exc| = 12 (from the text, part 3) and from its 2074
                    seeds = [(5005, [1925, 3850, 2135, 420, 3710, 1995, 280, 3570, 1855, 140, 3430, 1715, 715, 1430, 3146, 4862, 1573, 3289, 3430, 3430]),
                             (5005, [1001, 3003, 2926, 3850, 4137, 3423, 3710, 1995, 4284, 567, 3857, 1141, 427, 4718, 715, 2431, 1144, 1859, 2574, 2288])]
                    n, A = seeds[0] if rnd.random() < 0.8 else seeds[1]
                    r0 = check20(A, n); top('seed: |Exc| of the seed', r0['exc'], (n, A, r0['np']))
                    bump('climbs'); climb(rnd, A, n, 120, OBJ['exc'])
                elif mode.startswith('climb'):
                    o = OBJ[mode.split('-')[1]]
                    A, n = (plan(rnd) if (mode.endswith('exc') and rnd.random() < 0.7) else zq(rnd))
                    if n > 30000:
                        continue
                    bump('climbs'); climb(rnd, A, n, 60, o)
        print('mode', mode, 'seed', seed, ': all assertions passed;', round(time.time() - t0), 'seconds')
    except AssertionError as ex:
        print('ASSERTION FAILED:', ex.args, flush=True)
    for k in sorted(stats):
        v = stats[k]
        print('  ', k, ':', (v if not isinstance(v, tuple) else (str(v[0]) + ('  at ' + str(v[1]) if v[1] is not None else ''))))
