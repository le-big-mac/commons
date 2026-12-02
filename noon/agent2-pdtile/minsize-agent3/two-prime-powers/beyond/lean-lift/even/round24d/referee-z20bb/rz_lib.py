"""Referee's own counter (written from the definitions of the text, not from the author's code).

bad at d  <=>  P(X) * prod_{p | d} (1 - X^(d/p)) == 0 modulo X^d - 1   (exact, integers),
where P(X) = sum_b eps_b X^(b mod d).  For all signings: two halves are met through one random
integer combination of the columns (a necessary condition), and every candidate is then checked
exactly against all columns.
"""
import numpy as np
from itertools import combinations
from math import comb


def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, a in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def gmat(B, d):
    ps = list(factor(d).keys())
    cols = {}
    ent = []
    for t, b in enumerate(B):
        for r in range(len(ps) + 1):
            for S in combinations(ps, r):
                pos = (b + sum(d // p for p in S)) % d
                j = cols.setdefault(pos, len(cols))
                ent.append((t, j, (-1) ** r))
    G = np.zeros((len(B), len(cols)), dtype=np.int64)
    for t, j, s in ent:
        G[t, j] += s
    return G


def sign_table(k):
    idx = np.arange(1 << k)
    return (1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)).astype(np.int64)


class Counter:
    def __init__(self, B, n, seed=12345):
        self.B = list(B)
        self.n = n
        m = len(B)
        self.m = m
        self.m1 = m // 2
        self.m2 = m - self.m1
        self.SL = sign_table(self.m1)
        self.SH = sign_table(self.m2)
        self.divs = divisors(n)
        self.bit = {d: i for i, d in enumerate(self.divs)}
        assert len(self.divs) <= 63
        self.G = {d: gmat(self.B, d) for d in self.divs}
        rng = np.random.default_rng(seed)
        self.bad = np.zeros(1 << m, dtype=np.uint64)
        for d in self.divs:
            G = self.G[d]
            if G.shape[1] > 1:
                w = rng.integers(-(1 << 20), (1 << 20) + 1, size=G.shape[1])
            else:
                w = np.ones(1, dtype=np.int64)
            h = G @ w
            A = self.SL @ h[:self.m1]
            Bv = self.SH @ h[self.m1:]
            hi, lo = np.nonzero(Bv[:, None] + A[None, :] == 0)
            if len(hi):
                val = self.SL[lo] @ G[:self.m1] + self.SH[hi] @ G[self.m1:]
                ok = ~val.any(axis=1)
                idx = (hi[ok].astype(np.int64) << self.m1) | lo[ok].astype(np.int64)
                self.bad[idx] |= np.uint64(1 << self.bit[d])

    def vec(self, s):
        return np.array([1 - 2 * ((int(s) >> t) & 1) for t in range(self.m)], dtype=np.int64)

    def bad_vec(self, v, d):
        return not (v @ self.G[d]).any()

    def subset_sum(self, T):
        """array over all signings (index hi<<m1 | lo) of the sum of the signs on the index set T"""
        lo = [t for t in T if t < self.m1]
        hi = [t - self.m1 for t in T if t >= self.m1]
        a = self.SL[:, lo].sum(axis=1) if lo else np.zeros(1 << self.m1, dtype=np.int64)
        b = self.SH[:, hi].sum(axis=1) if hi else np.zeros(1 << self.m2, dtype=np.int64)
        return (b[:, None] + a[None, :]).ravel().astype(np.int8)

    def has(self, d):
        return ((self.bad >> np.uint64(self.bit[d])) & np.uint64(1)).astype(bool)


SIGE = {14: {14, -14}, 16: {14, -14, 4, -4}, 18: {14, -14, 4, -4, 18, -18, 6, -6}}
EPS = {14: 2, 16: 8, 18: 32}
III_ROW = {(8, 6, 6): 4544, (16, 2, 2): 8832, (12, 4, 4): 5256, (10, 6, 4): 4968, (12, 6, 2): 7408,
           (8, 8, 4): 4512, (14, 4, 2): 6960, (10, 8, 2): 7008}
YE_ROW = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 32, (10, 6, 4): 32,
          (8, 8, 4): 32, (8, 6, 6): 2}
YE_ROW9 = {(16, 2, 2): 32, (14, 4, 2): 48, (12, 6, 2): 30, (12, 4, 4): 48, (10, 8, 2): 0, (10, 6, 4): 8,
           (8, 8, 4): 0, (8, 6, 6): 2}
YNEW_ROW = {(16, 2, 2): 48, (12, 6, 2): 48, (12, 4, 4): 32, (14, 4, 2): 32}


def E_num(ks):
    tot = 0
    for u in range(-20, 21):
        if u == 0:
            continue
        pr = 1
        for k in ks:
            if (k + u) % 2 or abs(u) > k:
                pr = 0
                break
            pr *= comb(k, (k + u) // 2)
        tot += pr
    return tot


def structure_of_D(Dres, n, i5):
    """Dres: the residues of the ten elements of D.  Returns (name, k) or None."""
    kmax = vp(n, 5)
    found = []
    for k in range(i5 + 1, kmax + 1):
        low = {}
        for b in Dres:
            low.setdefault(b % 5 ** (k - 1), []).append(b % 5 ** k)
        if len(low) == 1:
            cl = list(low.values())[0]
            sizes = sorted([cl.count(x) for x in set(cl)], reverse=True)
            if sizes == [2, 2, 2, 2, 2]:
                found.append(('b', k))
            if sizes == [6, 1, 1, 1, 1]:
                found.append(('c', k))
        if len(low) == 2 and all(len(v) == 5 and len(set(v)) == 5 for v in low.values()):
            found.append(('a', k))
    assert len(found) <= 1, found
    return found[0] if found else None


def live7(Bres, n):
    for l in range(1, vp(n, 7) + 1):
        grp = {}
        for b in Bres:
            grp.setdefault(b % 7 ** (l - 1), set()).add(b % 7 ** l)
        if any(len(v) == 7 for v in grp.values()):
            return True
    return False


def analyse(B, n, i5=1, want_form=True, relax=False):
    """B: twenty (or another number of) residues modulo n.  Returns a dict; 'viol' lists every
    violation of a clause of Statements 5 to 10 that was met.  relax=True: (H10) is not required
    (for the planted controls, which must give violations)."""
    ct = Counter(B, n)
    m = ct.m
    res = {'n': n, 'viol': []}
    viol = res['viol']
    a3 = vp(n, 3)
    j1 = None
    for j in range(1, a3 + 1):
        if len(set(b % 3 ** j for b in B)) > 1:
            j1 = j
            break
    assert j1 is not None
    cls = {}
    for t, b in enumerate(B):
        cls.setdefault(b % 3 ** j1, []).append(t)
    K = sorted(cls.values(), key=lambda T: -len(T))
    split = tuple(len(T) for T in K)
    res['split'] = split
    # classes modulo 5^i5
    assert len(set(b % 5 ** (i5 - 1) for b in B)) == 1
    c5 = {}
    for t, b in enumerate(B):
        c5.setdefault(b % 5 ** i5, []).append(t)
    F = sorted(c5.values(), key=lambda T: -len(T))
    sizes5 = tuple(len(T) for T in F)
    res['sizes5'] = sizes5
    if not relax:
        assert len(F) <= 4 and sizes5[0] <= 10 and all(s <= 4 for s in sizes5[1:]), sizes5
    Dset = F[0]
    nD = len(Dset)
    st = structure_of_D([B[t] for t in Dset], n, i5) if nD == 10 else None
    res['struct'] = st
    # Z by the definition
    n3 = 3 ** a3
    np_ = n // n3
    es = divisors(np_)
    Zlow = np.zeros(1 << m, dtype=bool)
    ZII = np.zeros(1 << m, dtype=bool)
    ZIII = np.zeros(1 << m, dtype=bool)
    witII = {}
    for e in es:
        mask = 0
        for d in divisors(e):
            mask |= 1 << ct.bit[d]
        nodiv = (ct.bad & np.uint64(mask)) == 0
        for j in range(1, a3 + 1):
            w = ct.has(3 ** j * e) & nodiv
            if j < j1:
                Zlow |= w
            elif j == j1:
                ZII |= w
                witII[e] = w
            else:
                ZIII |= w
    Z = Zlow | ZII | ZIII
    res['Z'] = int(Z.sum())
    res['ZIII'] = int(ZIII.sum())
    if Zlow.any():
        viol.append('a witness below the split level')
    if len(K) != 3:
        res['E'] = 0
        res['Y'] = res['YE'] = res['Ynew'] = 0
        if ZII.any():
            viol.append('Z_II not empty with fewer than three classes')
        if res['Z'] > 30688:
            viol.append('other row above 30688: %d' % res['Z'])
        return res
    a = [ct.subset_sum(T) for T in K]
    alleq = (a[0] == a[1]) & (a[1] == a[2])
    Eset = alleq & (a[0] != 0)
    res['E'] = int(Eset.sum())
    if (Eset & ~Z).any():
        viol.append('E not inside Z')
    Y = ZII & ~alleq
    res['Y'] = int(Y.sum())
    if (Z & ~(Eset | Y | ZIII)).any():
        viol.append('Z outside E, Y, Z_III')
    even = all(s % 2 == 0 for s in split)
    Yidx = np.nonzero(Y)[0]
    eprime15 = [d for d in ct.divs if d > 1 and d % 3 and d % 5]
    YE = []
    Ynew = []
    mixed = 0
    info = []
    for s in Yidx:
        v = ct.vec(s)
        sums = [int(v[T].sum()) for T in K]
        wits = [e for e in es if witII[e][s]]
        isE = False
        nonE = []
        for (p, q) in ((0, 1), (0, 2), (1, 2)):
            if sums[p] == sums[q]:
                continue
            eta = np.zeros(m, dtype=np.int64)
            eta[K[p]] = v[K[p]]
            eta[K[q]] = -v[K[q]]
            kE = any(ct.bad_vec(eta, d) for d in eprime15)
            r = len(K[p]) + len(K[q])
            diff = sums[p] - sums[q]
            if even:
                # Statement 5
                if kE != (diff in SIGE.get(r, set())):
                    viol.append('S5: kind E %s but difference %d on a union of %d' % (kE, diff, r))
                if not kE:
                    U = set(K[p]) | set(K[q])
                    if nD != 10 or not set(Dset) <= U:
                        viol.append('S5: a pair not of the kind E whose union does not hold ten elements of D')
                    elif st is None:
                        viol.append('S5: a pair not of the kind E and D has no structure')
                    else:
                        want = (2,) if st[0] == 'c' else (10,)
                        if abs(diff) not in want:
                            viol.append('S5: difference %d with structure %s' % (diff, st[0]))
                        for e in wits:
                            if vp(e, 5) != st[1]:
                                viol.append('S5: witness e=%d with v_5 not k_D=%d' % (e, st[1]))
            if kE:
                isE = True
            else:
                nonE.append((p, q))
        if isE:
            YE.append(s)
            if nonE:
                mixed += 1
        else:
            Ynew.append(s)
            if want_form and even:
                check_form(B, n, i5, K, F, Dset, st, v, sums, wits, viol)
        info.append((int(s), sums, wits, isE))
    res['YE'] = len(YE)
    res['Ynew'] = len(Ynew)
    res['mixed'] = mixed
    res['info'] = info
    res['K'] = K
    res['ct'] = ct
    if not even:
        if res['Z'] > 30688:
            viol.append('other row above 30688: %d' % res['Z'])
        return res
    # Statement 6, the numbers
    if Ynew:
        if sizes5 != (10, 4, 3, 3):
            viol.append('S6: Y_new not empty with sizes %s' % (sizes5,))
        if len(Ynew) > YNEW_ROW.get(split, 0):
            viol.append('S6: |Y_new| = %d in the row %s' % (len(Ynew), split))
    # Statement 7
    if nD <= 9:
        if len(YE) > YE_ROW9[split]:
            viol.append('S7b: |Y_E| = %d above %d (at most nine of D) in %s' % (len(YE), YE_ROW9[split], split))
    if len(YE) > YE_ROW[split]:
        viol.append('S7b: |Y_E| = %d above %d in %s' % (len(YE), YE_ROW[split], split))
    res['YE_above_sharp'] = len(YE) > YE_ROW9[split]
    if split == (16, 2, 2):
        for q in (1, 2):
            keep = K[0] + K[q]
            seen = set()
            for s in YE:
                key = tuple(ct.vec(s)[keep])
                if key in seen:
                    viol.append('S7a: two signings of Y_E over one eta')
                seen.add(key)
    if split == (8, 6, 6):
        for s in YE:
            v = ct.vec(s)
            t = v[K[0][0]]
            if not (all(v[K[0]] == t) and all(v[K[1]] == -t) and all(v[K[2]] == -t)):
                viol.append('S7c: a signing of Y_E of another form')
    if YE and not live7([B[t] for t in range(m)], n):
        viol.append('S7d: Y_E not empty without a live level of 7')
    # Statements 9, 10
    Eexp = E_num(split)
    if res['E'] != Eexp:
        viol.append('E differs from the binomial sum')
    if res['ZIII'] > III_ROW[split]:
        viol.append('Z_III = %d above the III of the row %s' % (res['ZIII'], split))
    if res['Z'] > Eexp + III_ROW[split] + len(YE) + len(Ynew):
        viol.append('Z above E + III + Y_E + Y_new')
    if nD <= 9 and res['Z'] > 31778:
        viol.append('S9: Z = %d' % res['Z'])
    if res['Z'] > 31792:
        viol.append('S10: Z = %d' % res['Z'])
    if 3 not in sizes5 and res['Z'] > 31778:
        viol.append('S10: Z = %d without a class of three' % res['Z'])
    if res['Z'] > 31778 and not (split == (16, 2, 2) and Ynew):
        viol.append('S10: Z > 31778 outside (16,2,2) with Y_new')
    if nD <= 9 and res['Z'] > 31776 and not (split == (8, 6, 6) and len(YE) == 2):
        viol.append('S9: Z > 31776 outside (8,6,6) with the two signings')
    return res


def check_form(B, n, i5, K, F, Dset, st, v, sums, wits, viol):
    """the form of Statement 6 for one signing of Y_new"""
    nD = len(Dset)
    if nD != 10 or st is None:
        viol.append('S6: Y_new with |D| = %d, structure %s' % (nD, st))
        return
    inK = [t for t in range(3) if set(Dset) <= set(K[t])]
    if len(inK) != 1:
        viol.append('S6: D not inside one class of C')
        return
    t3 = inK[0]
    t1, t2 = [t for t in range(3) if t != t3]
    if not (sums[t1] == sums[t2] != sums[t3]):
        viol.append('S6: sums %s with D in class %d' % (sums, t3))
    for e in wits:
        if vp(e, 5) != st[1]:
            viol.append('S6: witness e = %d, k_D = %d' % (e, st[1]))
    # pi_D
    k = st[1]
    if st[0] in ('a', 'b'):
        pi = {t: 1 for t in Dset}
    else:
        cl = {}
        for t in Dset:
            cl.setdefault(B[t] % 5 ** k, []).append(t)
        pi = {}
        for T in cl.values():
            for t in T:
                pi[t] = 1 if len(T) == 6 else -1
    sg = v[Dset[0]] * pi[Dset[0]]
    if any(v[t] != sg * pi[t] for t in Dset):
        viol.append('S6: c on D is not +-pi_D')
    if sums[t1] - sums[t3] != -int(v[Dset].sum()):
        viol.append('S6: a_1 - a_3 is not -sigma(c|D)')
    three = 0
    for Fc in F[1:]:
        parts = [[t for t in Fc if t in set(K[q])] for q in range(3)]
        if len(set(len(p) % 2 for p in parts)) != 1:
            viol.append('S6: parts of a class of other parities')
        if len(set(int(v[p].sum()) if p else 0 for p in parts)) != 1:
            viol.append('S6: parts of a class with unequal sums')
        if len(Fc) == 3:
            three += 1
            if [len(p) for p in parts] != [1, 1, 1]:
                viol.append('S6: a class of three not one, one, one')
            else:
                for e in wits:
                    if len(set(B[t] % e for t in Fc)) != 1:
                        viol.append('S6: a class of three not congruent modulo e = %d' % e)
                if len(set(int(v[t]) for t in Fc)) != 1:
                    viol.append('S6: a class of three with two signs')
        if len(Fc) == 4:
            ls = sorted(len(p) for p in parts)
            if ls not in ([0, 0, 4], [0, 2, 2]):
                viol.append('S6: the class of four cut %s' % ls)
    if three == 0:
        viol.append('S6: no class of three')
