"""Referee r20ha: an exact counter of my own for the row (20,2,2) of twenty-four elements, from the definitions.
For a multiset B = C + P + P' on Z_n: for EVERY divisor d of n the exact set of all 2^24 signings that are bad at d
(meet of two halves of twelve elements; exact arithmetic: coordinates of sum eps_b zeta_d^b in a Z-basis of Z[zeta_d]),
then F_0, N'(B), II, III, T, S', S, W by the definitions, and for A = C + P and A' = C + P' (all 2^22 signings each, every
divisor prime to 3): F_0, N', A(.), Pure_i, Exc (minimal divisors).  It ASSERTS (a failure is printed as a line FAIL and
counted, the run goes on):
 H1  cover and |T| = 335920;  H2  on S': sigma(P) = sigma(P'), eta in N'(A), eta' in N'(A'), bad at e whenever eps is bad at 3^j0 e
 H3  on S: at most two-to-one; a value taken twice has tau = 0 and lies in Exc
 Q   Statement 1: eps in S bad at 3^j0 e  =>  P, P' congruent modulo e as multisets
 I   Statement 2 (when some i has 5^i | n, B in one class mod 5^(i-1), P, P' not congruent mod 5^i): no signing of S bad at
     3^j0 e with 5^i | e; eta(S) in A(A), eta'(S) in A(A'); both one-to-one; |S| <= min(|A(A)|, |A(A')|) <= 514
 II  Statement 3 (B heavy at level i, P u P' inside one class c_a), for A and for A': on S_1: tau = +-2, equal signs on the four,
     sums w on c_t and w + tau on c_a n C; |S_1| <= Q(s,a); one-to-one on S_1; |S \\ S_1| <= |N'(A) \\ Pure| + |Exc(A) \\ Pure|;
     |Pure_i(A) \\ F_0| = p(s^a); |S| <= Q + rho; six lists: Exc(A) inside Pure_i(A), eta one-to-one on S, |S| <= Q + |A(A)| - |Exc(A)|,
     S_5 inside S_1;  s_a = 4: Q = p(s^a)
 U4  (U22's Statement 4, not my part) |N'(A)| + |Exc(A)| <= its number by the list (5174 if not heavy)
"""
import sys, time
import numpy as np
from fractions import Fraction
from refnum import Cw, p as pfun, Q as Qfun, less, U22, SIX22, HEAVY24, HEAVY22

def factor(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for q, k in factor(n).items(): ds = [d * q ** j for d in ds for j in range(k + 1)]
    return sorted(ds)

def coords(elems, d):
    """exact integer coordinates of zeta_d^b: Z[zeta_d] is the tensor product of the Z[zeta_(q^k)], and zeta^r (r mod q^k) with top
    digit q-1 is minus the sum of the q-1 others with the same r mod q^(k-1)"""
    pk = sorted(factor(d).items()); cols = {}; rows = []
    for b in elems:
        terms = [((), 1)]
        for q, k in pk:
            m = q ** k; r = b % m; low = m // q; top = r // low; r0 = r % low
            ax = [(r, 1)] if top < q - 1 else [(r0 + t * low, -1) for t in range(q - 1)]
            terms = [(key + (i,), c * c2) for key, c in terms for i, c2 in ax]
        row = {}
        for key, c in terms:
            j = cols.setdefault(key, len(cols)); row[j] = row.get(j, 0) + c
        rows.append(row)
    V = np.zeros((len(elems), len(cols)), dtype=np.int64)
    for i, row in enumerate(rows):
        for j, c in row.items(): V[i, j] = c
    return V

PRIME = 2147483647
def reduce_cols(V):
    """columns J of V with the same left kernel as V (exact: J independent modulo a prime, then an exact check that the
    rational left kernel of V[:, J] kills all of V); falls back to all columns if the check fails"""
    M = V.copy() % PRIME; J = []
    # reduced row echelon form of V modulo the prime; the pivot columns are independent modulo the prime, hence over Q
    for r in range(M.shape[0]):
        nz = np.flatnonzero(M[r])
        if len(nz) == 0: continue
        c = int(nz[0]); inv = pow(int(M[r, c]), PRIME - 2, PRIME); M[r] = (M[r] * inv) % PRIME
        f = M[:, c].copy(); f[r] = 0
        M = (M - (f[:, None] * M[r][None, :]) % PRIME) % PRIME
        J.append(c)
    VJ = V[:, J]
    # exact left kernel of VJ (k x |J|) over Q
    k, r = VJ.shape
    aug = [[Fraction(int(VJ[i, j])) for j in range(r)] + [Fraction(int(i == t)) for t in range(k)] for i in range(k)]
    row = 0
    for col in range(r):
        pr = next((i for i in range(row, k) if aug[i][col] != 0), None)
        if pr is None: continue
        aug[row], aug[pr] = aug[pr], aug[row]
        for i in range(k):
            if i != row and aug[i][col] != 0:
                f = aug[i][col] / aug[row][col]
                aug[i] = [x - f * y for x, y in zip(aug[i], aug[row])]
        row += 1
    ker = []
    for i in range(k):
        if all(x == 0 for x in aug[i][:r]):
            v = aug[i][r:]; den = 1
            for x in v: den = den * x.denominator // np.gcd(den, x.denominator)
            ker.append([int(x * den) for x in v])
    if ker:
        K = np.array(ker, dtype=object)
        if any(int(x) != 0 for x in (K @ V.astype(object)).ravel()):
            return V
    return VJ

def signmat(k):
    idx = np.arange(1 << k)
    return 1 - 2 * ((idx[:, None] >> np.arange(k)[None, :]) & 1)

SG = {k: signmat(k) for k in (10, 12)}

def badset(left, right, d):
    """bool array [2^len(left), 2^len(right)]: the signing (l, r) is bad at d; bit j of the index set = sign -1 on element j"""
    V = reduce_cols(coords(left + right, d))
    L = (SG[len(left)] @ V[:len(left)]).astype(np.int16); R = (SG[len(right)] @ V[len(left):]).astype(np.int16)
    X = np.ascontiguousarray(np.vstack([L, -R]))
    _, inv = np.unique(X, axis=0, return_inverse=True)
    inv = inv.ravel()
    return inv[:len(L), None] == inv[None, len(L):]

PC = np.array([bin(i).count('1') for i in range(4096)])
Lidx = np.arange(4096); Ridx = np.arange(4096)
sCl = 12 - 2 * PC[Lidx]; sCr = 8 - 2 * PC[Ridx & 0xFF]; sP = 2 - 2 * PC[(Ridx >> 8) & 3]; sPp = 2 - 2 * PC[(Ridx >> 10) & 3]

def same_mod(P, Pp, e):
    return sorted(x % e for x in P) == sorted(x % e for x in Pp)

def classes(U, m):
    d = {}
    for x in U: d.setdefault(x % m, []).append(x)
    return d

def level5(U, n):
    """(i, list) if U is one full group at level i of 5 (U in one class mod 5^(i-1), five classes mod 5^i), else None"""
    k5 = factor(n).get(5, 0)
    for i in range(1, k5 + 1):
        if len(classes(U, 5 ** (i - 1))) != 1: return None
        c = classes(U, 5 ** i)
        if len(c) == 1: continue
        if len(c) == 5: return i, tuple(sorted((len(v) for v in c.values()), reverse=True))
        return None
    return None

def heavy(U, n):
    r = level5(U, n)
    if r and all(x % 2 == 0 for x in r[1]): return r
    return None

def setsA(Cc, Pq, n, want_pure):
    """for the multiset Cc + Pq of twenty-two elements: dict of arrays [4096, 1024]"""
    left = Cc[:12]; right = Cc[12:] + Pq
    es = [e for e in divisors(n) if e % 3]
    bad = {e: badset(left, right, e) for e in es}
    F0 = bad[1]
    Np = np.zeros_like(F0); AA = np.zeros_like(F0); cnt = np.zeros(F0.shape, np.uint8)
    for e in es:
        if e == 1: continue
        Np |= bad[e]
        if e % 5: AA |= bad[e]
        low = np.zeros_like(F0)
        for g in es:
            if 1 < g < e and e % g == 0: low |= bad[g]
        cnt += (bad[e] & ~low)
    Np &= ~F0; AA &= ~F0
    Exc = (cnt >= 2) & Np
    return dict(bad=bad, F0=F0, Np=Np, AA=AA, Exc=Exc, cnt=cnt)

class Fail(Exception): pass

def check(Cc, P, Pp, n, tag=''):
    """returns a dict of numbers; prints FAIL lines; counts are numbers of signings (all 2^24, nothing halved)"""
    fails = []
    def A(cond, what):
        if not cond: fails.append(what)
    B = Cc + P + Pp
    assert len(Cc) == 20 and len(P) == 2 and len(Pp) == 2 and n % 2 == 1 and all(0 <= x < n for x in B)
    k3 = factor(n).get(3, 0)
    j0 = None
    for j in range(1, k3 + 1):
        if len(classes(B, 3 ** j)) > 1: j0 = j; break
    assert j0 is not None, 'no split level'
    cl = classes(B, 3 ** j0)
    assert sorted(map(sorted, cl.values())) == sorted([sorted(Cc), sorted(P), sorted(Pp)]), '3-split is not (20,2,2) with these classes'
    ds = divisors(n); left = B[:12]; right = B[12:]
    F0 = badset(left, right, 1)
    Np = np.zeros_like(F0); II = np.zeros_like(F0); III = np.zeros_like(F0); low3 = np.zeros_like(F0); bII = {}
    for d in ds:
        if d == 1: continue
        v3 = 0; dd = d
        while dd % 3 == 0: dd //= 3; v3 += 1
        bs = badset(left, right, d)
        if v3 == 0: Np |= bs
        elif v3 < j0: low3 |= bs
        elif v3 == j0: II |= bs; bII[dd] = bs
        else: III |= bs
    Bad = F0 | Np | II | III | low3
    Np &= ~F0
    eq = ((sCl[:, None] + sCr[None, :]) == sP[None, :]) & (sP == sPp)[None, :]
    IIo = II & ~F0
    T = IIo & eq; Sp = IIo & ~eq; S = Sp & ~Np; W = III & ~F0 & ~Np
    res = dict(n=n, j0=j0, T=int(T.sum()), Sp=int(Sp.sum()), S=int(S.sum()), W=int(W.sum()), Np=int(Np.sum()), F0=int(F0.sum()),
               out0=int((Bad & ~F0).sum()))
    A(not (Bad & ~F0 & ~(T | S | W | Np)).any(), 'H1 cover'); A(res['T'] == 335920, 'H1 |T| = %d' % res['T'])
    # S' and its maps
    ls, rs = np.nonzero(Sp); inS = S[ls, rs]
    tau = sP[rs]
    A(bool((sP[rs] == sPp[rs]).all()), 'H2 sigma(P) = sigma(P\') on S\'')
    A(bool((sCl[ls] + sCr[rs] != tau).all()), 'H2 tau != sigma(C)')
    i5 = level5(B, n); hv = heavy(B, n)
    res['heavyB'] = hv
    # Statement 1
    nQ = 0
    for e, bs in bII.items():
        hit = bs[ls, rs] & inS
        if hit.any():
            nQ += 1
            A(same_mod(P, Pp, e), 'Q: a signing of S is bad at 3^j0*%d and P, P\' are not congruent modulo %d' % (e, e))
        # second look: the sentence added to Statement 1: tau = +-2 on all of S' (N'(B) included)
        hit2 = bs[ls, rs] & (np.abs(tau) == 2)
        if hit2.any():
            res['Q2pairs'] = res.get('Q2pairs', 0) + 1
            A(same_mod(P, Pp, e), 'Q on S\', tau = +-2: a signing of S\' is bad at 3^j0*%d and P, P\' are not congruent modulo %d' % (e, e))
    res['Qpairs'] = nQ
    # the placement
    k5 = factor(n).get(5, 0); iI = None
    for i in range(1, k5 + 1):
        if len(classes(B, 5 ** (i - 1))) == 1 and not same_mod(P, Pp, 5 ** i): iI = i; break
    res['I'] = iI
    inone = None
    if hv:
        i, s = hv; m5 = 5 ** i
        r4 = set(x % m5 for x in P + Pp)
        if len(r4) == 1:
            ra_ = r4.pop(); sa = len(classes(B, m5)[ra_]); inone = (ra_, sa)
    res['II'] = inone
    Sidx = np.nonzero(inS)[0]
    for name, Pq, shift in (('A', P, 8), ('A\'', Pp, 10)):
        sa_ = setsA(Cc, Pq, n, None)
        ra = (rs & 0xFF) | ((((rs >> shift) & 3) ^ 3) << 8)
        A(bool(sa_['Np'][ls, ra].all()), 'H2 eta(S\') in N\'(%s)' % name)
        for e, bs in bII.items():
            hit = bs[ls, rs]
            A(bool(sa_['bad'][e][ls, ra][hit].all()), 'H2 eta bad at e = %d (%s)' % (e, name))
        # on S
        l1 = ls[Sidx]; r1 = ra[Sidx]; t1 = tau[Sidx]; key = l1.astype(np.int64) * 1024 + r1
        u, first, cn = np.unique(key, return_index=True, return_counts=True)
        A(len(cn) == 0 or int(cn.max()) <= 2, 'H3 at most two-to-one (%s)' % name)
        twice = u[cn == 2]; ntw = len(twice)
        if ntw:
            m2 = np.isin(key, twice)
            A(bool((t1[m2] == 0).all()), 'H3 a value taken twice with tau != 0 (%s)' % name)
            A(bool(sa_['Exc'][l1[m2], r1[m2]].all()), 'H3 a value taken twice outside Exc (%s)' % name)
        nNp = int(sa_['Np'].sum()); nAA = int(sa_['AA'].sum()); nExc = int(sa_['Exc'].sum())
        res[name] = dict(Np=nNp, AA=nAA, Exc=nExc, twice=ntw)
        # second look: Statement 2 (d): whatever the placement, for every i with B in one class modulo 5^(i-1): eta maps S \ S_5
        # one-to-one into A(A), so |S \ S_5| <= 514
        for i_ in range(1, k5 + 1):
            if len(classes(B, 5 ** (i_ - 1))) != 1: break
            s5i = np.zeros(len(l1), bool)
            for e, bs in bII.items():
                if e % 5 ** i_ == 0: s5i |= bs[ls, rs][Sidx]
            rest_ = ~s5i; kk = key[rest_]
            A(bool(sa_['AA'][l1[rest_], r1[rest_]].all()), '2 (d): eta(S \\ S_5) not inside A(%s), i = %d' % (name, i_))
            A(len(np.unique(kk)) == len(kk), '2 (d): eta not one-to-one on S \\ S_5 (%s), i = %d' % (name, i_))
            A(int(rest_.sum()) <= 514, '2 (d): |S \\ S_5| = %d > 514, i = %d' % (int(rest_.sum()), i_))
            res['d2'] = res.get('d2', 0) + 1
            res['d2max'] = max(res.get('d2max', 0), int(rest_.sum())); res['d2s5'] = max(res.get('d2s5', 0), int(s5i.sum()))
        hA = heavy(Cc + Pq, n)
        res[name]['heavy'] = hA
        A(nAA <= 514, 'N22 A22: |A(%s)| = %d' % (name, nAA))
        A(nNp + nExc <= (U22[hA[1]] if hA else 5174), 'U4: |N\'| + |Exc| = %d for %s %s' % (nNp + nExc, name, hA))
        if iI is not None:
            A(bool(sa_['AA'][l1, r1].all()), 'I (b): eta(S) not inside A(%s)' % name)
            A(ntw == 0, 'I (c): eta not one-to-one on S (%s): %d values twice' % (name, ntw))
            A(res['S'] <= nAA, 'I (c): |S| = %d > |A(%s)| = %d' % (res['S'], name, nAA))
            A(res['S'] <= 514, 'I (c): |S| = %d > 514' % res['S'])
            for e, bs in bII.items():
                if e % 5 ** iI == 0: A(not (bs[ls, rs] & inS).any(), 'I (a): a signing of S bad at 3^j0*%d' % e)
        if inone is not None:
            i, s = hv; m5 = 5 ** i; ra_, sa = inone; a = s.index(sa); la = less(s, a); q = Qfun(s, a)
            A(hA is not None and hA[0] == i and hA[1] == la, 'II: the list of %s is %s, not %s' % (name, hA, la))
            pure = sa_['bad'][m5]
            A(int((pure & ~sa_['F0']).sum()) == pfun(la), 'II: |Pure_i \\ F_0| = %d, p = %d (%s)' % (int((pure & ~sa_['F0']).sum()), pfun(la), name))
            in1 = pure[l1, r1]; n1 = int(in1.sum())
            A(bool((np.abs(t1[in1]) == 2).all()), 'II (a): a signing of S_1 with tau = 0 (%s)' % name)
            # the sums on the classes: w on c_t, w + tau on c_a n C
            if n1:
                e_l = l1[in1]; e_r = rs[Sidx][in1]; tt = t1[in1]
                sums = {}
                for jx, x in enumerate(Cc):
                    sg = 1 - 2 * (((e_l >> jx) & 1) if jx < 12 else ((e_r >> (jx - 12)) & 1))
                    sums[x % m5] = sums.get(x % m5, 0) + sg
                others = [v for k_, v in sums.items() if k_ != ra_]
                w = others[0]
                A(all((v == w).all() for v in others) and bool((w != 0).all()), 'II (a): the sums on the classes c_t (%s)' % name)
                ca = sums.get(ra_, np.zeros_like(w))
                A(bool((ca == w + tt).all()), 'II (a): the sum on c_a n C (%s)' % name)
                k1 = key[in1]; A(len(np.unique(k1)) == len(k1), 'II (a): eta not one-to-one on S_1 (%s)' % name)
            A(n1 <= q, 'II (a): |S_1| = %d > Q = %d (%s)' % (n1, q, name))
            if sa == 4: A(q == pfun(la), 'II (a): Q != p for s_a = 4')
            rest = res['S'] - n1
            nNnp = int((sa_['Np'] & ~pure).sum()); nEnp = int((sa_['Exc'] & ~pure).sum())
            A(rest <= nNnp + nEnp, 'II (b): |S \\ S_1| = %d > %d + %d (%s)' % (rest, nNnp, nEnp, name))
            A(res['S'] <= q + nNp + nExc - pfun(la), 'II (b): |S| = %d > Q + |N\'| + |Exc| - p (%s)' % (res['S'], name))
            bound = q + U22[la] - pfun(la)
            A(res['S'] <= bound, 'II (b): |S| = %d > Q + rho = %d (%s)' % (res['S'], bound, name))
            s5 = np.zeros(len(l1), bool)
            for e, bs in bII.items():
                if e % m5 == 0: s5 |= bs[ls, rs][Sidx]
            n5 = int(s5.sum())
            if la in SIX22:
                A(nEnp == 0, 'U22 3 (III) (c): Exc(%s) not inside Pure_i' % name)
                A(ntw == 0, 'II (c): eta not one-to-one on S, six lists (%s)' % name)
                A(res['S'] <= q + nAA - nExc, 'II (c): |S| = %d > Q + |A| - |Exc| = %d (%s)' % (res['S'], q + nAA - nExc, name))
                A(not (s5 & ~in1).any(), 'II (e): S_5 not inside S_1, six lists (%s)' % name)
                A(n5 <= q, 'II (e): |S_5| > Q, six lists')
            # X2 (the referee's own remark, read by nobody): S_1 is the set of the signings of S that are bad at 3^j0 * 5^i itself
            A(bool((bII[m5][ls, rs][Sidx] == in1).all()), 'X2: S_1 is not the set of the signings of S bad at 3^j0*5^i (%s)' % name)
            if sa == 4:
                # X (the referee's own claim, read by nobody): P u P' a class of four: no signing of S is bad at 3^j0 e with 5^(i+1) | e;
                # and for A of the six lists, (10,4,4,2,2), (10,6,2,2,2): eta maps S \ S_1 one-to-one into A(A) \ Pure_i(A)
                for e, bs in bII.items():
                    if e % (5 * m5) == 0: A(not (bs[ls, rs] & inS).any(), 'X: pi1, a signing of S bad at 3^j0*%d (%s)' % (e, name))
                if la in SIX22 or la in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2)):
                    A(bool(sa_['AA'][l1[~in1], r1[~in1]].all()), 'X: pi1, eta(S \\ S_1) not inside A(%s)' % name)
                    A(ntw == 0, 'X: pi1, eta not one-to-one on S (%s)' % name)
                    A(res['S'] <= pfun(la) + int((sa_['AA'] & ~pure).sum()), 'X: pi1, |S| > p + |A(A) \\ Pure| (%s)' % name)
                else:
                    # A is (12,4,2,2,2) or (14,2,2,2,2): at most 8 or 64 more values (U22's Fact T''), none taken twice
                    t2 = 8 if la == (12, 4, 2, 2, 2) else 64
                    A(ntw == 0, 'X: pi1, eta not one-to-one on S (%s)' % name)
                    A(res['S'] <= pfun(la) + t2 + int((sa_['AA'] & ~pure).sum()), 'X: pi1, |S| > p + t2 + |A(A) \\ Pure| (%s)' % name)
            res[name].update(S1=n1, Q=q, bound=bound, S5=n5, S5not1=int((s5 & ~in1).sum()), S1not5=int((in1 & ~s5).sum()), listA=la,
                             Nnp=nNnp, Enp=nEnp)
        del sa_
    res['fails'] = fails
    for f in fails: print('FAIL %s: %s | n = %d C = %s P = %s P\' = %s' % (tag, f, n, Cc, P, Pp), flush=True)
    return res

def crt(res, mods):
    n = 1
    for m in mods: n *= m
    x = 0
    for r, m in zip(res, mods):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n

if __name__ == '__main__':
    # self-test: the record of the brief? no: a named multiset given on the command line as n C.. | P.. | P'..
    t0 = time.time()
    n = int(sys.argv[1]); parts = ' '.join(sys.argv[2:]).split('|')
    Cc, P, Pp = [[int(x) for x in s.replace(',', ' ').replace('[', ' ').replace(']', ' ').split()] for s in parts]
    r = check(Cc, P, Pp, n, 'named')
    print(r); print('%.1f s' % (time.time() - t0))
