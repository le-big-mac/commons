# Exact counters of |N'(B)|: signings of a multiset B on Z_n (n odd) that do NOT have sum 0 and are bad at some
# divisor d > 1 of n that is prime to 3 (bad at d: the signed sum of the zeta_d^b vanishes).
# Everything is integer arithmetic.  "Bad at d" is decided by reducing sum eps_b x^(b mod d) modulo Phi_d(x).
#
#   brute(n, elems)            plain count over all 2^m signings (the definition; m <= about 18)
#   count_vec(n, res, mult)    over all vectors of sign sums on the distinct residues, weight = product of binomials
#                              (the definition, grouped; a random integer functional only pre-selects candidates,
#                               every candidate is then decided exactly)
#   count_prime(p, sizes)      n = p: p equal class sums other than 0
#   count_p2(p, mu)            n = p^2 (mu[c][k]: class c mod p, subclass k)
#   count_two(p, q, mu)        n = p*q, mu[i][j] = multiplicity of the residue (i mod p, j mod q)
#   new_at_prime(n0, r, ...)   the signings bad at r*e (e | n0), sum != 0, NOT bad at any divisor > 1 of n0: listed
#   count(n, res, mult)        chooses: base (prime, p^2, two primes, or count_vec) + new_at_prime for further primes
#   lstar(n, res, mult)        lcm of the fully live divisors prime to 3, and the largest class modulo it
import itertools
from math import comb, gcd
from functools import lru_cache
import numpy as np


def prime_factors(n):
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
    for p, a in prime_factors(n).items():
        ds = [d * p ** k for d in ds for k in range(a + 1)]
    return sorted(ds)


def part3(n):
    while n % 3 == 0:
        n //= 3
    return n


def _polydiv(num, den):
    num = list(num)
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1]
        q[i] = c
        if c:
            for j, dj in enumerate(den):
                num[i + j] -= c * dj
    assert not any(num)
    return q


@lru_cache(None)
def cyclo(d):
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = _polydiv(num, cyclo(e))
    assert num[-1] == 1
    return tuple(num)


@lru_cache(None)
def redmat(d):
    """integer matrix (phi(d) x d): column r = coefficients of x^r modulo Phi_d"""
    phi = cyclo(d)
    k = len(phi) - 1
    R = np.zeros((k, d), dtype=np.int64)
    cur = [0] * k
    cur[0] = 1
    for r in range(d):
        R[:, r] = cur
        top = cur[-1]
        cur = [0] + cur[:-1]
        if top:
            cur = [c - top * phi[i] for i, c in enumerate(cur)]
    return R


_rc_cache = {}


def redcols(d, rs):
    """integer matrix (phi(d) x len(rs)): column t = coefficients of x^(rs[t] mod d) modulo Phi_d (only these columns)"""
    rs = tuple(r % d for r in rs)
    if d <= 2000:
        return redmat(d)[:, list(rs)]
    key = (d, rs)
    if key in _rc_cache:
        return _rc_cache[key]
    phi = np.array(cyclo(d), dtype=np.int64)
    k = len(phi) - 1
    low = phi[:k]
    need = {}
    for t, r in enumerate(rs):
        need.setdefault(r, []).append(t)
    out = np.zeros((k, len(rs)), dtype=np.int64)
    cur = np.zeros(k, dtype=np.int64)
    cur[0] = 1
    top_r = max(rs) if rs else 0
    for r in range(top_r + 1):
        if r in need:
            for t in need[r]:
                out[:, t] = cur
        top = cur[-1]
        cur = np.roll(cur, 1)
        cur[0] = 0
        if top:
            cur -= top * low
    if len(_rc_cache) > 400:
        _rc_cache.clear()
    _rc_cache[key] = out
    return out


def brute(n, elems):
    m = len(elems)
    L = part3(n)
    union = np.zeros(1 << m, dtype=bool)
    zero = None
    for d in divisors(L):
        R = redmat(d)
        img = np.zeros((1, R.shape[0]), dtype=np.int16)
        for b in elems:
            col = R[:, b % d].astype(np.int16)
            img = np.concatenate([img + col, img - col])
        bad = ~img.any(axis=1)
        if d == 1:
            zero = bad
        else:
            union |= bad
    return int((union & ~zero).sum())


def wd(mu, s):
    if abs(s) > mu or (mu + s) % 2:
        return 0
    return comb(mu, (mu + s) // 2)


_rng = np.random.default_rng(20261202)
_hcache = {}


def _hvec(d):
    if d not in _hcache:
        _hcache[d] = _rng.integers(1, 1 << 16, size=len(cyclo(d)) - 1).astype(np.int64)
    return _hcache[d]


def count_vec(n, res, mult, chunk=1 << 17):
    L = part3(n)
    k = len(res)
    m = sum(mult)
    assert m <= 62
    svals = [np.arange(-mu, mu + 1, 2, dtype=np.int64) for mu in mult]
    wvals = [np.array([comb(mu, (mu + int(s)) // 2) for s in sv], dtype=np.int64) for mu, sv in zip(mult, svals)]
    sizes = [len(s) for s in svals]
    N = 1
    for s in sizes:
        N *= s
    ds = [d for d in divisors(L) if d > 1]
    if not ds:
        return 0
    cols = {d: np.ascontiguousarray(redcols(d, res).T) for d in ds}
    H = np.stack([cols[d] @ _hvec(d) for d in ds], axis=1).astype(np.float64)
    total = 0
    for start in range(0, N, chunk):
        idx = np.arange(start, min(N, start + chunk), dtype=np.int64)
        S = np.empty((len(idx), k), dtype=np.float64)
        Wt = np.ones(len(idx), dtype=np.int64)
        rem = idx
        for j in range(k):
            dj = rem % sizes[j]
            rem = rem // sizes[j]
            S[:, j] = svals[j][dj]
            Wt *= wvals[j][dj]
        T = S.sum(axis=1)
        HV = S @ H
        cand = (HV == 0).any(axis=1) & (T != 0)
        ci = np.nonzero(cand)[0]
        if len(ci):
            Sc = S[ci].astype(np.int64)
            ok = np.zeros(len(ci), dtype=bool)
            for t, d in enumerate(ds):
                sub = np.nonzero(HV[ci, t] == 0)[0]
                if len(sub):
                    img = Sc[sub] @ cols[d]
                    ok[sub] |= ~img.any(axis=1)
            total += int(Wt[ci][ok].sum())
    return total


def _dist(sizes):
    d = {0: 1}
    for mu in sizes:
        if mu == 0:
            continue
        nd = {}
        for a, wa in d.items():
            for s in range(-mu, mu + 1, 2):
                nd[a + s] = nd.get(a + s, 0) + wa * comb(mu, (mu + s) // 2)
        d = nd
    return d


def _equal_sums(rows):
    """signings with all row sums equal and not 0; rows: list of lists of multiplicities"""
    dists = [_dist(r) for r in rows]
    tot = 0
    for t in dists[0]:
        if t == 0:
            continue
        pr = 1
        for d in dists:
            pr *= d.get(t, 0)
            if not pr:
                break
        tot += pr
    return tot


def count_prime(p, sizes):
    assert len(sizes) == p
    return _equal_sums([[s] for s in sizes])


def _identical(M):
    """signings whose vector of cell sums is the same in every row of M, total sum not 0"""
    nr = len(M)
    nc = len(M[0])
    conv = {0: 1}
    tot = 1
    for j in range(nc):
        lo = min(M[i][j] for i in range(nr))
        D = {}
        for w in range(-lo, lo + 1):
            pr = 1
            for i in range(nr):
                pr *= wd(M[i][j], w)
                if not pr:
                    break
            if pr:
                D[w] = pr
        tot *= sum(D.values())
        nc_ = {}
        for a, wa in conv.items():
            for w, ww in D.items():
                nc_[a + w] = nc_.get(a + w, 0) + wa * ww
        conv = nc_
    return tot - conv.get(0, 0)


def count_p2(p, mu):
    """n = p^2; mu[c][k]: multiplicity of the residue c + p*k.  N' = K_p u K_(p^2) without sum 0."""
    assert len(mu) == p and all(len(r) == p for r in mu)
    kp = _equal_sums(mu)
    # bad at p^2: in every class c the p subclass sums are equal (z_c); sum = p * sum z_c
    conv = {0: 1}
    tot = 1
    for c in range(p):
        lo = min(mu[c])
        D = {}
        for z in range(-lo, lo + 1):
            pr = 1
            for k in range(p):
                pr *= wd(mu[c][k], z)
                if not pr:
                    break
            if pr:
                D[z] = pr
        tot *= sum(D.values())
        nc_ = {}
        for a, wa in conv.items():
            for w, ww in D.items():
                nc_[a + w] = nc_.get(a + w, 0) + wa * ww
        conv = nc_
    kp2 = tot - conv.get(0, 0)
    # both: all p^2 cell sums equal z != 0
    lo = min(min(r) for r in mu)
    both = 0
    for z in range(-lo, lo + 1):
        if z == 0:
            continue
        pr = 1
        for c in range(p):
            for k in range(p):
                pr *= wd(mu[c][k], z)
        both += pr
    return kp + kp2 - both


def count_two(p, q, mu, parts=False):
    """n = p*q (two different primes other than 3); mu[i][j] = multiplicity of the residue (i mod p, j mod q).
    N' = (K_p u K_q u K_pq) without sum 0.  For T != 0: K_p n K_q is empty when m is even and m < 2pq (pq | T, T even),
    K_p n K_pq = all rows identical, K_q n K_pq = all columns identical."""
    mu = [list(map(int, r)) for r in mu]
    assert len(mu) == p and all(len(r) == q for r in mu)
    m = sum(map(sum, mu))
    assert (m % 2 == 0 and m < 2 * p * q) or m < p * q
    assert m <= 62
    kp = _equal_sums(mu)
    mut = [[mu[i][j] for i in range(p)] for j in range(q)]
    kq = _equal_sums(mut)
    rid = _identical(mu)
    cid = _identical(mut)
    # K_pq: a_ij = u_i + v_j, u_base = 0.  Rows = the side with fewer classes.
    if p > q:
        M, nr, ncl = mut, q, p
    else:
        M, nr, ncl = mu, p, q
    best = None
    for b in range(nr):
        rng = [min(M[i][j] + M[b][j] for j in range(ncl)) for i in range(nr) if i != b]
        size = 1
        for r_ in rng:
            size *= 2 * r_ + 1
        cost = size * (2 * sum(M[b]) + ncl) ** 2
        if best is None or cost < best[0]:
            best = (cost, b, rng)
    _, b, rng = best
    others = [i for i in range(nr) if i != b]
    shape = tuple(2 * r_ + 1 for r_ in rng)
    nd = len(shape)
    totprod = np.ones(shape, dtype=np.int64)
    poly = np.ones((1,) + shape, dtype=np.int64)
    off = 0
    for j in range(ncl):
        V = M[b][j]
        vs = [v for v in range(-V, V + 1) if wd(V, v)]
        Pj = np.zeros((2 * V + 1,) + shape, dtype=np.int64)
        for v in vs:
            arr = np.full(shape, wd(V, v), dtype=np.int64)
            for a, i in enumerate(others):
                vec = np.array([wd(M[i][j], v + u) for u in range(-rng[a], rng[a] + 1)], dtype=np.int64)
                sh = [1] * nd
                sh[a] = len(vec)
                arr = arr * vec.reshape(sh)
            Pj[v + V] = arr
        totprod *= Pj.sum(axis=0)
        newpoly = np.zeros((poly.shape[0] + 2 * V,) + shape, dtype=np.int64)
        for v in vs:
            newpoly[v + V: v + V + poly.shape[0]] += poly * Pj[v + V]
        poly = newpoly
        off += V
    # T = nr * sum_j v_j + ncl * sum_i u_i ; T = 0 iff sum v = -ncl * U / nr
    U = np.zeros(shape, dtype=np.int64)
    for a in range(nd):
        sh = [1] * nd
        sh[a] = shape[a]
        U = U + np.arange(-rng[a], rng[a] + 1, dtype=np.int64).reshape(sh)
    ok = (U % nr == 0)
    tgt = -(ncl * U) // nr + off
    ok &= (tgt >= 0) & (tgt < poly.shape[0])
    tgt = np.where(ok, tgt, 0)
    zero = np.take_along_axis(poly, tgt[None], axis=0)[0]
    kpq = int(totprod.sum()) - int(zero[ok].sum())
    val = kp + kq + kpq - rid - cid
    if parts:
        return val, dict(kp=kp, kq=kq, kpq=kpq, rows_identical=rid, cols_identical=cid)
    return val


TREE = True


def vanishes(d, items):
    """exact: is sum s * zeta_d^b = 0 for items = [(b, s), ...]?  By the bases of the cyclotomic fields, no polynomial:
    d = p^a * e (p prime, p not dividing e): group by b mod p^(a-1) (cells); in each cell the p sub-multisets by the
    a-th digit of b must have equal values at e (exponents b mod e); with an empty one, all must vanish at e."""
    acc = {}
    for b, c in items:
        b %= d
        acc[b] = acc.get(b, 0) + c
    items = [(b, c) for b, c in acc.items() if c]
    if not items:
        return True
    if d == 1:
        return sum(c for _, c in items) == 0
    f = prime_factors(d)
    p = min(f)
    a = f[p]
    pa1 = p ** (a - 1)
    e = d // (pa1 * p)
    cells = {}
    for b, c in items:
        bp = b % (pa1 * p)
        cells.setdefault(bp % pa1, {}).setdefault(bp // pa1, []).append((b % e, c))
    for sub in cells.values():
        if len(sub) < p:
            for it in sub.values():
                if not vanishes(e, it):
                    return False
        else:
            base = [(b, -c) for b, c in sub[0]]
            for x in range(1, p):
                if not vanishes(e, sub[x] + base):
                    return False
    return True


BIG = 2000


class TooMany(Exception):
    pass


def new_at_prime(n0, r, res, mult, limit=3000000, listing=False):
    """res: distinct residues modulo n0*r (r a prime not dividing n0, not 3), mult their multiplicities.
    Weighted number of the vectors of sign sums that are bad at r*e for some e | n0 (prime to 3), have sum != 0 and are
    NOT bad at any divisor > 1 of n0 prime to 3.  (bad at r*e <=> the r classes modulo r have equal values at e.)"""
    assert n0 % r == 0 or True
    assert gcd(n0, r) == 1 and r != 3
    k = len(res)
    L0 = part3(n0)
    found = {}
    for e in divisors(L0):
        einv = pow(e, -1, r)
        rinv = pow(r, -1, e) if e > 1 else 0
        rowidx = [[] for _ in range(r)]
        for j, b in enumerate(res):
            rowidx[(b * einv) % r].append(j)
        if any(not ri for ri in rowidx):
            continue  # an empty class has value 0: equal values are all 0, so bad at e (or sum 0): nothing new
        order = sorted(range(r), key=lambda x: sum(1 for _ in rowidx[x]))
        if e > BIG:
            # large e: no keys; equal values are decided by vanishes() on differences (rows must be small)
            ys = [(b * rinv) % e for b in res]
            optl = []
            for x in order:
                ri = rowidx[x]
                nopt = 1
                for j in ri:
                    nopt *= mult[j] + 1
                if nopt > 64:
                    raise TooMany('row with %d options at a large e' % nopt)
                ol = []
                for combo in itertools.product(*[range(-mult[j], mult[j] + 1, 2) for j in ri]):
                    w = 1
                    for j, s_ in zip(ri, combo):
                        w *= comb(mult[j], (mult[j] + s_) // 2)
                    ol.append((combo, w, [(ys[j], s_) for j, s_ in zip(ri, combo)]))
                optl.append(ol)
            for ref in optl[0]:
                if vanishes(e, ref[2]):
                    continue
                neg = [(y, -s_) for y, s_ in ref[2]]
                lists = [[ref]]
                okk = True
                for ol in optl[1:]:
                    li = [o for o in ol if vanishes(e, o[2] + neg)]
                    if not li:
                        okk = False
                        break
                    lists.append(li)
                if not okk:
                    continue
                for choice in itertools.product(*lists):
                    vec = [0] * k
                    w = 1
                    for x, (combo, wc, _) in zip(order, choice):
                        for j, s_ in zip(rowidx[x], combo):
                            vec[j] = s_
                        w *= wc
                    found[tuple(vec)] = w
            continue
        Re = redcols(e, [(b * rinv) % e for b in res])
        tabs = []
        keys = None
        dead = False
        for x in order:
            ri = rowidx[x]
            nopt = 1
            for j in ri:
                nopt *= mult[j] + 1
            if nopt > limit:
                raise TooMany('row with %d options' % nopt)
            ecols = [Re[:, j] for j in ri]
            tab = {}
            for combo in itertools.product(*[range(-mult[j], mult[j] + 1, 2) for j in ri]):
                val = ecols[0] * combo[0]
                for c_, s_ in zip(ecols[1:], combo[1:]):
                    val = val + c_ * s_
                key = tuple(int(t) for t in val)
                if not any(key):
                    continue
                if keys is not None and key not in keys:
                    continue
                w = 1
                for j, s_ in zip(ri, combo):
                    w *= comb(mult[j], (mult[j] + s_) // 2)
                tab.setdefault(key, []).append((combo, w))
            tabs.append(tab)
            keys = set(tab.keys())
            if not keys:
                dead = True
                break
        if dead:
            continue
        for key in keys:
            lists = [tab[key] for tab in tabs]
            cnt = 1
            for l_ in lists:
                cnt *= len(l_)
            if cnt > limit:
                raise TooMany('%d vectors at e=%d' % (cnt, e))
            for choice in itertools.product(*lists):
                vec = [0] * k
                w = 1
                for x, (combo, wc) in zip(order, choice):
                    for j, s_ in zip(rowidx[x], combo):
                        vec[j] = s_
                    w *= wc
                found[tuple(vec)] = w
    tot = 0
    kept = []
    d0 = [d for d in divisors(L0) if d > 1]
    for vec, w in found.items():
        if sum(vec) == 0:
            continue
        v = np.array(vec, dtype=np.int64)
        bad0 = False
        for d in d0:
            if d > BIG:
                if vanishes(d, list(zip(res, vec))):
                    bad0 = True
                    break
                continue
            img = redcols(d, res) @ v
            if not img.any():
                bad0 = True
                break
        if not bad0:
            tot += w
            kept.append((vec, w))
    if listing:
        return tot, kept
    return tot


def _grid(res, mult, n, p, q):
    mu = [[0] * q for _ in range(p)]
    for b, c in zip(res, mult):
        mu[b % p][b % q] += c
    return mu


def _collapse(res, mult, n0):
    d = {}
    for b, c in zip(res, mult):
        d[b % n0] = d.get(b % n0, 0) + c
    rs = sorted(d)
    return rs, [d[x] for x in rs]


def count(n, res, mult, parts=False, vec_limit=20000000):
    """exact |N'(B)|; B = residues res (distinct modulo n) with multiplicities mult"""
    L = part3(n)
    res = [b % n for b in res]
    assert len(set(res)) == len(res)
    f = prime_factors(L)
    ps = sorted(f)
    if not ps:
        return (0, {}) if parts else 0
    sq = [p for p in ps if f[p] == 1]
    nsq = [p for p in ps if f[p] > 1]
    info = {}
    # base
    if not nsq and len(ps) >= 2:
        p, q = ps[0], ps[1]
        base_n = p * q
        r0, m0 = _collapse(res, mult, base_n)
        mu = [[0] * q for _ in range(p)]
        for b, c in zip(r0, m0):
            mu[b % p][b % q] += c
        val, pr = count_two(p, q, mu, parts=True)
        info['base %d' % base_n] = pr
        rest = ps[2:]
    elif not nsq and len(ps) == 1:
        p = ps[0]
        base_n = p
        sizes = [0] * p
        for b, c in zip(res, mult):
            sizes[b % p] += c
        val = count_prime(p, sizes)
        info['base %d' % p] = val
        rest = []
    elif len(nsq) == 1 and f[nsq[0]] == 2 and False:
        pass
    else:
        base_n = 1
        for p in nsq:
            base_n *= p ** f[p]
        m_ = sum(mult)
        if len(nsq) == 1 and TREE:
            p = nsq[0]
            q = None
            if sq and ((m_ % 2 == 0 and m_ < 2 * p * sq[0]) or m_ < p * sq[0]):
                q = sq[0]
                sq = sq[1:]
                base_n *= q
            r0, m0 = _collapse(res, mult, base_n)
            val, pr = count_tree(p, f[p], q, r0, m0, parts=True)
            info['tree parts'] = pr
        elif len(nsq) == 1 and f[nsq[0]] == 2:
            p = nsq[0]
            r0, m0 = _collapse(res, mult, base_n)
            mu = [[0] * p for _ in range(p)]
            for b, c in zip(r0, m0):
                mu[b % p][(b // p) % p] += c
            val = count_p2(p, mu)
        else:
            r0, m0 = _collapse(res, mult, base_n)
            N = 1
            for c in m0:
                N *= c + 1
            if N > vec_limit:
                raise TooMany('count_vec with %d vectors' % N)
            val = count_vec(base_n, r0, m0)
        info['base %d' % base_n] = val
        rest = sq
    n0 = base_n
    for r in rest:
        r1, m1 = _collapse(res, mult, n0 * r)
        add = new_at_prime(n0, r, r1, m1)
        info['new at %d over %d' % (r, n0)] = add
        val += add
        n0 *= r
    if parts:
        return val, info
    return val


def fully_live(n, res, mult, d):
    """quarter/two's definition as quoted in the J text's program head: g = rad(d), d0 = d/g; a cell of d = a nonempty
    class of B modulo d0; for b in the cell of c: k_b = (b - c)/d0 mod g; the cell is p-full if the k_b take every
    residue modulo p; d > 1 is fully live if for every prime p | d some cell is p-full."""
    ps = list(prime_factors(d))
    g = 1
    for p in ps:
        g *= p
    d0 = d // g
    cells = {}
    for b in res:
        cells.setdefault(b % d0, []).append(b % d)
    for p in ps:
        if not any(len(set(((b - c) // d0) % p for b in els)) == p for c, els in cells.items()):
            return False
    return True


def lstar(n, res, mult):
    L = part3(n)
    Ls = 1
    for d in divisors(L):
        if d > 1 and fully_live(n, res, mult, d):
            Ls = Ls * d // gcd(Ls, d)
    cl = {}
    for b, c in zip(res, mult):
        cl[b % Ls] = cl.get(b % Ls, 0) + c
    return Ls, max(cl.values())


def to_resmult(elems, n):
    d = {}
    for b in elems:
        d[b % n] = d.get(b % n, 0) + 1
    rs = sorted(d)
    return rs, [d[x] for x in rs]


def crt(residues, moduli):
    x, M = 0, 1
    for a, p in zip(residues, moduli):
        # solve x' = x mod M, x' = a mod p
        t = ((a - x) * pow(M, -1, p)) % p
        x += M * t
        M *= p
    return x


def _conv(a, b):
    out = {}
    for x, cx in a.items():
        for y, cy in b.items():
            out[x + y] = out.get(x + y, 0) + cx * cy
    return out


def _convp(a, b, limit=4000000):
    if len(a) * len(b) > limit:
        raise TooMany('profile convolution %d x %d' % (len(a), len(b)))
    out = {}
    for x, cx in a.items():
        for y, cy in b.items():
            k = tuple(s + t for s, t in zip(x, y))
            out[k] = out.get(k, 0) + cx * cy
    return out


def count_tree(p, K, q, res, mult, parts=False):
    """n = p^K (q None) or n = p^K * q (q another prime, not 3).  Exact |N'|: inclusion-exclusion over the sets S of
    the divisors p^j, q, p^j*q; each term by a recursion over the tree of the classes modulo p^d.
    bad at p^j:   in every class modulo p^(j-1) the p subclasses have equal sums;
    bad at p^j*q: in every class modulo p^(j-1) the table (subclass x, class modulo q) of sums is u_x + v_y;
    bad at q:     the q class sums are equal.
    A set S with q and some p^j has no signing of sum != 0 (pq | T, T = m mod 2, |T| <= m): asserted m < 2pq (m even)."""
    m = sum(mult)
    qq = q or 1
    if q:
        assert (m % 2 == 0 and m < 2 * p * q) or m < p * q
    pk = p ** K
    leaves = {}
    for b, c in zip(res, mult):
        key = b % pk
        leaves.setdefault(key, [0] * qq)[b % qq] += c
    occupied = set()
    colsz = {}
    for key, szs in leaves.items():
        for d in range(K + 1):
            node = (d, key % p ** d)
            occupied.add(node)
            cs = colsz.setdefault(node, [0] * qq)
            for y in range(qq):
                cs[y] += szs[y]
    events = [('p', j) for j in range(1, K + 1)]
    if q:
        events += [('q', 0)] + [('pq', j) for j in range(1, K + 1)]
    total = 0
    info = {}
    for mask in range(1, 1 << len(events)):
        S = [events[i] for i in range(len(events)) if mask >> i & 1]
        J1 = {j for t, j in S if t == 'p'}
        J2 = {j for t, j in S if t == 'pq'}
        Q = ('q', 0) in S
        if Q and J1:
            continue
        minj2 = min(J2) if J2 else None

        def needp(d):
            return Q or (minj2 is not None and minj2 <= d)

        def table(d, r):
            prof = needp(d)
            if (d, r) not in occupied:
                return {((0,) * qq if prof else 0): 1}
            if d == K:
                sizes = leaves[r]
                if not prof:
                    return _dist(sizes)
                tab = {(): 1}
                for y in range(qq):
                    mu = sizes[y]
                    tab = {w + (s,): c * comb(mu, (mu + s) // 2) for w, c in tab.items() for s in range(-mu, mu + 1, 2)}
                return tab
            if not any(j_ > d for j_ in J1) and not any(j_ > d for j_ in J2):
                # no condition below this class: its table directly from its sizes by class modulo q
                sizes = colsz[(d, r)]
                if not prof:
                    return _dist(sizes)
                npr = 1
                for mu in sizes:
                    npr *= mu + 1
                if npr > 3000000:
                    raise TooMany('profile table with %d entries' % npr)
                tab = {(): 1}
                for y in range(qq):
                    mu = sizes[y]
                    tab = {w + (s,): c * comb(mu, (mu + s) // 2) for w, c in tab.items() for s in range(-mu, mu + 1, 2)}
                return tab
            j = d + 1
            kids = [table(d + 1, r + x * p ** d) for x in range(p)]
            cprof = needp(d + 1)
            out = {}
            if j in J2:
                groups = []
                for kt in kids:
                    g = {}
                    for w, c in kt.items():
                        rho = tuple(t - w[0] for t in w)
                        gg = g.setdefault(rho, {})
                        gg[w[0]] = gg.get(w[0], 0) + c
                    groups.append(g)
                common = set(groups[0])
                for g in groups[1:]:
                    common &= set(g)
                for rho in common:
                    if j in J1:
                        res_ = {}
                        for c0, cnt0 in groups[0][rho].items():
                            pr = cnt0
                            for g in groups[1:]:
                                pr *= g[rho].get(c0, 0)
                                if not pr:
                                    break
                            if pr:
                                res_[p * c0] = pr
                    else:
                        res_ = {0: 1}
                        for g in groups:
                            res_ = _conv(res_, g[rho])
                    for C, cnt in res_.items():
                        w = tuple(p * t + C for t in rho)
                        key = w if prof else sum(w)
                        out[key] = out.get(key, 0) + cnt
                return out
            if cprof:
                if j in J1:
                    bys = []
                    for kt in kids:
                        g = {}
                        for w, c in kt.items():
                            g.setdefault(sum(w), {})[w] = c
                        bys.append(g)
                    common = set(bys[0])
                    for g in bys[1:]:
                        common &= set(g)
                    for s in common:
                        acc = bys[0][s]
                        for g in bys[1:]:
                            acc = _convp(acc, g[s])
                        for w, c in acc.items():
                            out[w] = out.get(w, 0) + c
                else:
                    kids_sorted = sorted(kids, key=len)
                    acc = kids_sorted[0]
                    for kt in kids_sorted[1:]:
                        acc = _convp(acc, kt)
                    out = acc
                return out
            if j in J1:
                for t, c0 in kids[0].items():
                    pr = c0
                    for kt in kids[1:]:
                        pr *= kt.get(t, 0)
                        if not pr:
                            break
                    if pr:
                        out[p * t] = pr
                return out
            acc = {0: 1}
            for kt in kids:
                acc = _conv(acc, kt)
            return acc

        if Q and not J2:
            cols = [[0] for _ in range(qq)]
            sz = [0] * qq
            for b, c in zip(res, mult):
                sz[b % qq] += c
            cnt = _equal_sums([[s] for s in sz])
        else:
            tab = table(0, 0)
            cnt = 0
            for key, c in tab.items():
                if Q:
                    if any(t != key[0] for t in key):
                        continue
                    if key[0] == 0:
                        continue
                    cnt += c
                elif needp(0):
                    if sum(key):
                        cnt += c
                else:
                    if key:
                        cnt += c
        if cnt:
            info['+'.join('%s%d' % (t, j) for t, j in S)] = cnt
        total += cnt if len(S) % 2 else -cnt
    if parts:
        return total, info
    return total
