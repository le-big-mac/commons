# Referee's engine (nine and eleven elements), written from the definitions of the texts,
# not from the author's code.  "Bad at d" is decided exactly: a modular filter (a signing whose
# signed sum is nonzero modulo a prime P = 1 mod n at a primitive d-th root is certainly not bad
# at d), and every signing that passes the filter is confirmed by reducing the signed polynomial
# modulo the cyclotomic polynomial Phi_d over the integers.
import numpy as np, math, random, itertools
from fractions import Fraction as Fr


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


def polydiv_exact(f, g):
    f = f.copy()
    n = len(f) - 1
    k = len(g) - 1
    q = np.zeros(n - k + 1, dtype=np.int64)
    for i in range(n, k - 1, -1):
        c = f[i]
        if c != 0:
            q[i - k] = c
            f[i - k:i + 1] -= c * g
    assert not f.any()
    return q


_cyc = {}


def cyclo(d):
    if d in _cyc:
        return _cyc[d]
    f = np.zeros(d + 1, dtype=np.int64)
    f[0] = -1
    f[d] = 1
    for e in divisors(d):
        if e < d:
            f = polydiv_exact(f, cyclo(e))
    assert f[-1] == 1
    _cyc[d] = f
    return f


_red = {}


def redtable(d):
    """row r: X^r modulo Phi_d, integer vector of length phi(d)"""
    if d in _red:
        return _red[d]
    g = cyclo(d)
    k = len(g) - 1
    R = np.zeros((d, k), dtype=np.int64)
    v = np.zeros(k, dtype=np.int64)
    v[0] = 1
    low = -g[:k]
    for r in range(d):
        R[r] = v
        top = v[k - 1]
        v = np.roll(v, 1)
        v[0] = 0
        if top:
            v = v + top * low
    e = np.zeros(k, dtype=np.int64)
    e[0] = 1
    assert (v == e).all()
    assert np.abs(R).max() < 30000
    R = R.astype(np.int16)
    _red[d] = R
    return R


def is_prime(N):
    if N < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if N % p == 0:
            return N == p
    d = N - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, N)
        if x in (1, N - 1):
            continue
        for _ in range(s - 1):
            x = x * x % N
            if x == N - 1:
                break
        else:
            return False
    return True


def find_prime(n, start=None):
    k = (start if start else (2 ** 30)) // n + 1
    while True:
        P = k * n + 1
        if P < 2 ** 31 and is_prime(P):
            break
        k += 1
    primes = list(factor(n))
    a = 2
    while True:
        g = pow(a, (P - 1) // n, P)
        if all(pow(g, n // p, P) != 1 for p in primes) and pow(g, n, P) == 1:
            return P, g
        a += 1


class Ctx:
    def __init__(self, n, m):
        assert n % 2 == 1
        self.n, self.m = n, m
        self.fac = factor(n)
        self.divs = divisors(n)
        self.dix = {d: k for k, d in enumerate(self.divs)}
        self.H = 2 ** (m - 1)
        s = np.arange(self.H)
        S = np.ones((self.H, m), dtype=np.int64)
        for j in range(1, m):
            S[:, j] = 1 - 2 * ((s >> (j - 1)) & 1)
        self.S = S
        self.Sf = S.astype(np.float64)
        self.P, self.g = find_prime(n)
        self.pw = [np.array([pow(self.g, (n // d) * r, self.P) for r in range(d)], dtype=np.float64)
                   for d in self.divs]
        self.a3 = vp(n, 3)
        self.bigprimes = [p for p in self.fac if p >= 5]
        self.Ldivs = {}
        for d in self.divs:
            if d > 1:
                q = max(factor(d))
                if q >= 5:
                    self.Ldivs.setdefault((q, vp(d, q)), []).append(d)
        self.falsepos = 0

    def filt(self, B):
        Bn = np.asarray(B)
        W = np.stack([self.pw[k][Bn % d] for k, d in enumerate(self.divs)], axis=1)
        vals = self.Sf @ W
        return np.mod(vals, self.P) == 0, Bn

    def count_upper(self, B):
        """number of signings passing the filter at some d: an upper bound of the bad count"""
        flag, _ = self.filt(B)
        return 2 * int(flag.any(axis=1).sum())

    def badmat(self, B):
        """bool (H, D): signing (first sign +) is bad at divisor d, exactly"""
        flag, Bn = self.filt(B)
        for k, d in enumerate(self.divs):
            idx = np.nonzero(flag[:, k])[0]
            if len(idx):
                V = redtable(d)[Bn % d].astype(np.int64)
                T = self.S[idx] @ V
                ok = ~T.any(axis=1)
                if not ok.all():
                    self.falsepos += int((~ok).sum())
                    flag[idx[~ok], k] = False
        return flag

    def count_exact(self, B):
        return 2 * int(self.badmat(B).any(axis=1).sum())


def count_slow(B, n):
    """all 2^m signings, polynomial remainder by Phi_d for every d | n, pure Python integers"""
    m = len(B)
    tabs = [(d, redtable(d)) for d in divisors(n)]
    cnt = 0
    for bits in range(2 ** m):
        eps = [1 - 2 * ((bits >> j) & 1) for j in range(m)]
        isbad = False
        for d, R in tabs:
            v = [0] * R.shape[1]
            for e, b in zip(eps, B):
                row = R[b % d]
                for t in range(len(v)):
                    v[t] += e * int(row[t])
            if not any(v):
                isbad = True
                break
        cnt += isbad
    return cnt


# ---------- the numbers of the texts, recomputed ----------

def cshare(r):
    return Fr(math.comb(r, r // 2), 2 ** r) if r % 2 == 0 else Fr(0)


def psum(r, v):
    """P(S_r = v)"""
    if (r + v) % 2 or abs(v) > r:
        return Fr(0)
    return Fr(math.comb(r, (r + v) // 2), 2 ** r)


_E3 = {1: Fr(0), 2: Fr(0)}


def gfun(rs):
    tot = Fr(0)
    for v in range(-max(rs), max(rs) + 1):
        if v != 0:
            x = Fr(1)
            for r in rs:
                x *= psum(r, v)
            tot += x
    return tot


def term3(rs):
    """the term of Proposition 3 (third text) for the class sizes rs (one, two or three classes)"""
    rs = tuple(sorted(rs, reverse=True))
    if len(rs) == 1:
        return Fr(0)
    if len(rs) == 2:
        r0, r1 = rs
        if r0 in (3, 5) and r1 in (3, 5):
            return E3(r0) * E3(r1) / 2
        return cshare(r0) * E3(r1) + cshare(r1) * E3(r0) + E3(r0) * E3(r1)
    a = Fr(1)
    b = Fr(1)
    for r in rs:
        a *= cshare(r) + E3(r)
        b *= cshare(r)
    return gfun(rs) + a - b


def partitions(m, k, maxpart=None):
    """partitions of m into exactly k parts >= 1, largest first"""
    if maxpart is None:
        maxpart = m
    if k == 0:
        if m == 0:
            yield ()
        return
    for first in range(min(m - (k - 1), maxpart), 0, -1):
        for rest in partitions(m - first, k - 1, first):
            yield (first,) + rest


def E3(m):
    if m in _E3:
        return _E3[m]
    best = Fr(0)
    for k in (2, 3):
        for rs in partitions(m, k):
            best = max(best, term3(rs))
    _E3[m] = best
    return best


BETA = {1: Fr(0), 2: Fr(1, 2), 3: Fr(1, 4), 4: Fr(3, 8), 5: Fr(1, 4), 6: Fr(11, 32), 7: Fr(7, 32), 8: Fr(39, 128)}


def lam_prop5(sizes, R, q, BB=BETA):
    """lambda(G, R) of Proposition 5 as it stands in the third text (no bound of the text under review)"""
    if R == 1:
        return Fr(0)
    om = Fr(1) if R == 0 else Fr(1, 2)
    k = sum(1 for r in sizes if r == 1)
    if k >= 1:
        phi = Fr(1, 2 ** (k - 1))
        for r in sizes:
            if r >= 2:
                phi *= BB[r + 1]
        return phi * om
    # no single element: least over the ways to choose floor(q/2) disjoint pairs
    best = None
    idx = list(range(len(sizes)))

    def rec(rem, npairs, val):
        nonlocal best
        if npairs == 0:
            if best is None or val < best:
                best = val
            return
        a = rem[0]
        # either a is left out (only one may be left out when q is odd) or paired
        for j in range(1, len(rem)):
            b = rem[j]
            rec([t for t in rem if t not in (a, b)], npairs - 1, val * BB[sizes[a] + sizes[b]])
        if len(rem) > 2 * npairs:
            rec(rem[1:], npairs, val)

    rec(idx, len(sizes) // 2, Fr(1))
    phi = best
    if q == 5 and tuple(sizes) == (2, 2, 2, 2, 2):
        phi = Fr(2, 1024) if R == 0 else Fr(34, 1024)
    if q == 5 and tuple(sizes) == (4, 2, 2, 2, 2) and R == 0:
        phi = Fr(2, 1024) + (BB[6] - cshare(6)) / 8
    if q == 5 and tuple(sizes) == (3, 3, 2, 2, 2):
        phi = min(phi, BB[5] ** 2 / 2)
    return phi * om


def lam_text(sizes, R, q):
    """Lemma 3 of the text under review: Proposition 5, and 1/32 for ((3,2,2,2,2); 0)"""
    if q == 5 and tuple(sizes) == (3, 2, 2, 2, 2) and R == 0:
        return Fr(1, 32)
    return lam_prop5(sizes, R, q)


def structures(m, q):
    out = []
    for tot in range(q, m + 1):
        for sizes in partitions(tot, q):
            out.append((sizes, m - tot))
    return out


# ---------- the trees ----------

def cls(idx, B, M):
    d = {}
    for t in idx:
        d.setdefault(B[t] % M, []).append(t)
    return d


def three_split(B, n):
    m = len(B)
    a = vp(n, 3)
    allidx = list(range(m))
    for j in range(1, a + 1):
        c = cls(allidx, B, 3 ** j)
        if len(c) > 1:
            parts = sorted(c.values(), key=lambda L: -len(L))
            return j, tuple(len(L) for L in parts), parts
    return None, (m,), [allidx]


def tree_levels(B, n, q):
    m = len(B)
    a = vp(n, q)
    out = []
    for i in range(1, a + 1):
        groups = []
        for r, mem in cls(range(m), B, q ** (i - 1)).items():
            subs = sorted(cls(mem, B, q ** i).values(), key=lambda L: -len(L))
            groups.append((mem, subs, len(subs) == q))
        out.append((i, groups))
    return out


# ---------- the statements of the text, asserted on one multiset ----------

def new_stats():
    return {'n': 0, 'max': 0, 'argmax': None, 'fail': [], 'deeper': 0, 'top': 0, 'pattern': 0,
            'Emet': 0, 'Enot': 0, 'L7out911': 0, 'L7out_other': 0, 'L7heavy': 0, 'lem4': 0,
            'live5': 0, 'live7': 0, 'live11': 0, 'max_nonpattern': 0, 'twofull5': 0}


def check(ctx, B, st):
    n, m, S, H = ctx.n, ctx.m, ctx.S, ctx.H
    dix = ctx.dix
    flag = ctx.badmat(B)
    bad = flag.any(axis=1)
    cnt = 2 * int(bad.sum())
    st['n'] += 1
    if cnt > st['max']:
        st['max'] = cnt
        st['argmax'] = list(B)
    top = 96 if m == 9 else 344

    def fail(msg):
        st['fail'].append((msg, n, list(B), cnt))

    if cnt > top:
        fail('REFUTATION: count %d' % cnt)
    j0, split, parts = three_split(B, n)
    F0 = flag[:, dix[1]]
    X = np.zeros(H, bool)
    for j in range(1, ctx.a3 + 1):
        X |= flag[:, dix[3 ** j]]
    X &= ~F0
    nx = int(X.sum())
    term = term3(split)
    if Fr(nx, H) > term:
        fail('Lemma 1: P(X) above the term of the split %s' % (split,))
    key = ('split', split)
    st[key] = max(st.get(key, 0), nx)
    heavy3 = (split == (m - 2, 1, 1))
    u1 = u2 = None
    if heavy3:
        big, u1, u2 = parts[0], parts[1][0], parts[2][0]
        ev = (S[:, u1] == S[:, u2]) & (S[:, big].sum(axis=1) == S[:, u1])
        if not (X == ev).all():
            fail('Lemma 1: X is not the event named')
        if not (flag[:, dix[3 ** j0]] == ev).all():
            fail('Lemma 1: F_j0 is not the event named')
        if Fr(nx, H) != term:
            fail('Lemma 1: exact share')
    cover = X | F0
    L = {}
    struct0 = {}
    for q in ctx.bigprimes:
        lv = tree_levels(B, n, q)
        live = [(i, [g for g in groups if g[2]]) for i, groups in lv if any(g[2] for g in groups)]
        if len(live) > (m - 1) // (q - 1):
            fail('F3: too many live levels of %d' % q)
        Lq = np.zeros(H, bool)
        for pos, (i, fulls) in enumerate(live):
            Lqi = np.zeros(H, bool)
            for d in ctx.Ldivs[(q, i)]:
                Lqi |= flag[:, dix[d]]
            nl = int(Lqi.sum())
            if pos == 0:
                Lq = Lqi
                if q in (5, 7, 11):
                    st['live%d' % q] += 1
            else:
                st['deeper'] += 1
                if nl:
                    fail('Lemma 2: the deeper live level of %d has a nonempty event' % q)
            if len(fulls) > 1:
                st['twofull5'] += 1
            for (mem, subs, _) in fulls:
                sizes = tuple(len(s) for s in subs)
                R = m - len(mem)
                bnd = lam_text(sizes, R, q)
                if Fr(nl, H) > bnd:
                    fail('Lemma 3: structure %s' % ((q, sizes, R),))
                key = ('str', q, sizes, R)
                st[key] = max(st.get(key, -1), nl)
                if R == 0 and pos == 0:
                    struct0[q] = (i, sizes, subs)
        cover |= Lq
        L[q] = Lq
    if not (cover == bad).all():
        fail('Lemma 2: the cover')
    z = np.zeros(H, bool)
    L5, L7, L11 = L.get(5, z), L.get(7, z), L.get(11, z)
    n5, n7, n11 = int(L5.sum()), int(L7.sum()), int(L11.sum())
    s5 = struct0[5][1] if 5 in struct0 else None
    s7 = struct0[7][1] if 7 in struct0 else None
    s11 = struct0[11][1] if 11 in struct0 else None
    if m == 9:
        if n5 > 11 or (s5 != (5, 1, 1, 1, 1) and n5 > 9):
            fail('Lemma 3 (a): L_5')
        if n7 > 3 or (s7 != (3, 1, 1, 1, 1, 1, 1) and n7 > 2):
            fail('Lemma 3 (a): L_7')
    else:
        if n5 > 39 or (s5 != (7, 1, 1, 1, 1) and n5 > 33) or (s5 == (6, 2, 1, 1, 1) and n5 > 14):
            fail('Lemma 3 (b): L_5')
        if n7 > 11 or (s7 != (5, 1, 1, 1, 1, 1, 1) and n7 > 9):
            fail('Lemma 3 (b): L_7')
        if n11 > 1:
            fail('Lemma 3 (b): L_11')
    heavy5 = (s5 == (m - 4, 1, 1, 1, 1))
    heavy7 = (s7 == (m - 6, 1, 1, 1, 1, 1, 1))
    bad5 = bad7 = None
    if heavy5:
        i5, _, subs = struct0[5]
        T = subs[0]
        sing = [s[0] for s in subs[1:]]
        v = S[:, sing[0]]
        same = np.ones(H, bool)
        for t in sing[1:]:
            same &= (S[:, t] == v)
        M = same & (S[:, T].sum(axis=1) == v)
        bad5 = flag[:, dix[5 ** i5]]
        if not (bad5 == M).all():
            fail('bad at 5^i is not the event named (heavy structure of 5)')
        if heavy3:
            st['lem4'] += 1
            if not (L5 == M).all():
                fail('Lemma 4: L_(5,i) is not "bad at 5^i"')
            if Fr(int(M.sum()), H) != psum(m - 4, 1) / 8:
                fail('Lemma 4: share')
        if m == 9:
            allminus = np.ones(H, bool)
            for t in T:
                allminus &= (S[:, t] == -v)
            E = same & allminus
            if (L5 & ~(M | E)).any():
                fail('Lemma 6: L_(5,i) not inside M u E')
            if (L5 & E).any():
                st['Emet'] += 1
                if split not in ((5, 2, 2), (6, 3)):
                    fail('Lemma 6: E met under the split %s' % (split,))
            else:
                st['Enot'] += 1
    if heavy7:
        i7, _, subs = struct0[7]
        T = subs[0]
        sing = [s[0] for s in subs[1:]]
        v = S[:, sing[0]]
        same = np.ones(H, bool)
        for t in sing[1:]:
            same &= (S[:, t] == v)
        M7 = same & (S[:, T].sum(axis=1) == v)
        bad7 = flag[:, dix[7 ** i7]]
        if not (bad7 == M7).all():
            fail('bad at 7^i is not the event named (heavy structure of 7)')
        if m == 11:
            st['L7heavy'] += 1
            out = L7 & ~M7
            if out.any():
                if heavy3:
                    st['L7out911'] += 1
                    if not (u1 in T and u2 in T):
                        fail('Lemma 7: outside M_7 but u_1, u_2 not both in T')
                    else:
                        E7 = same & (S[:, u1] == v) & (S[:, u2] == v)
                        for t in T:
                            if t not in (u1, u2):
                                E7 &= (S[:, t] == -v)
                        if (out & ~E7).any():
                            fail('Lemma 7: L_7 not inside M_7 u E_7')
                    if s5 != (6, 2, 1, 1, 1):
                        fail('Lemma 7: no level of 5 with ((6,2,1,1,1); 0)')
                else:
                    st['L7out_other'] += 1
    if m == 9:
        pat = heavy3 and heavy5 and heavy7
        if pat:
            st['pattern'] += 1
            if cnt != 96:
                fail('Theorem 2: pattern without 96')
            else:
                if not (bad == (X | bad5 | bad7)).all() or (int(X.sum()), int(bad5.sum()), int(bad7.sum())) != (35, 10, 3):
                    fail('Theorem 2: the list of the bad signings')
        else:
            st['max_nonpattern'] = max(st['max_nonpattern'], cnt)
            if cnt > 94:
                fail('Theorem 2: %d without the pattern' % cnt)
    else:
        pat = heavy3 and heavy5 and heavy7 and (s11 == (1,) * 11)
        if pat:
            st['pattern'] += 1
            if cnt != 344:
                fail('Theorem 4: pattern without 344')
            else:
                i11 = struct0[11][0]
                b11 = flag[:, dix[11 ** i11]]
                if not (bad == (X | bad5 | bad7 | b11)).all() or \
                        (int(X.sum()), int(bad5.sum()), int(bad7.sum()), int(b11.sum())) != (126, 35, 10, 1):
                    fail('Theorem 4: the list of the bad signings')
        else:
            st['max_nonpattern'] = max(st['max_nonpattern'], cnt)
            if cnt >= 344:
                fail('Theorem 4: %d without the pattern' % cnt)
    if cnt == top:
        st['top'] += 1
    return cnt


def report(st, name):
    print('==', name)
    print('multisets', st['n'], '| largest count', st['max'], 'at', st['argmax'])
    print('with the top count', st['top'], '| with the full pattern', st['pattern'],
          '| largest count without the pattern', st['max_nonpattern'])
    print('first live levels of 5/7/11:', st['live5'], st['live7'], st['live11'], '| deeper live levels met', st['deeper'],
          '| levels with two full groups', st['twofull5'])
    print('Lemma 4 cases (heavy 3-split with heavy structure of 5):', st['lem4'],
          '| Lemma 6: E met / not met', st['Emet'], st['Enot'])
    print('heavy structure at 7 (m=11):', st['L7heavy'], '| outside M_7 under (9,1,1):', st['L7out911'],
          '| outside M_7 otherwise:', st['L7out_other'])
    for k in sorted(k for k in st if isinstance(k, tuple) and k[0] == 'split'):
        print('  split', k[1], 'largest |X| (half signings):', st[k])
    for k in sorted(k for k in st if isinstance(k, tuple) and k[0] == 'str'):
        print('  structure q=%d sizes=%s R=%d: largest |L| (half signings) %d' % (k[1], k[2], k[3], st[k]))
    print('FAILURES:', len(st['fail']))
    for f in st['fail'][:20]:
        print('   ', f)


# ---------- generators ----------

def crt_units(n):
    out = {}
    for p, a in factor(n).items():
        P = p ** a
        M = n // P
        out[p] = (M * pow(M, -1, P)) % n
    return out


def combine(n, comps, units):
    m = len(next(iter(comps.values())))
    return [sum(comps[p][t] * units[p] for p in comps) % n for t in range(m)]


def rand_tree(idx, p, a, rng, stay=0.3, heavy=0.5, res=None, level=1):
    """residues modulo p^a for the elements idx, drawn as a random tree"""
    if res is None:
        res = {}
        for t in idx:
            res[t] = 0
    if level > a or not idx:
        return res
    if len(idx) == 1:
        res[idx[0]] += rng.randrange(p ** (a - level + 1)) * p ** (level - 1)
        return res
    if rng.random() < stay:
        dg = rng.randrange(p)
        for t in idx:
            res[t] += dg * p ** (level - 1)
        return rand_tree(idx, p, a, rng, stay, heavy, res, level + 1)
    kmax = min(p, len(idx))
    k = min(rng.choice([2, 3, kmax, kmax]), kmax)
    idx = idx[:]
    rng.shuffle(idx)
    if rng.random() < heavy:
        sizes = [len(idx) - (k - 1)] + [1] * (k - 1)
    else:
        cuts = sorted(rng.sample(range(1, len(idx)), k - 1))
        sizes = [y - x for x, y in zip([0] + cuts, cuts + [len(idx)])]
    digs = rng.sample(range(p), k)
    pos = 0
    for sz, dg in zip(sizes, digs):
        part = idx[pos:pos + sz]
        pos += sz
        for t in part:
            res[t] += dg * p ** (level - 1)
        rand_tree(part, p, a, rng, stay, heavy, res, level + 1)
    return res


def pattern_tree(parts, p, a, level, rng, deep='tree'):
    """all elements agree below `level`; at `level` the given parts (lists of indices) get distinct digits;
    deeper digits: a random tree inside each part"""
    res = {}
    base = rng.randrange(p ** (level - 1))
    digs = rng.sample(range(p), len(parts))
    for part, dg in zip(parts, digs):
        sub = rand_tree(list(part), p, a - level, rng) if a > level else {t: 0 for t in part}
        for t in part:
            res[t] = base + dg * p ** (level - 1) + sub[t] * p ** level
    return res
