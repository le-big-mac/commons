# rt19.py -- referee's own library.
# (1) An exact counter FROM THE DEFINITION: a signing e is bad at d iff a := sum_b e_b z^b = 0 for a primitive d-th root z.
#     Exact test: Tr(a * conj(a)) = sum_{b,b'} e_b e_b' c_d(b - b') (c_d = Ramanujan's sum) is 0 iff a = 0 (a sum of
#     |conjugate|^2).  To be fast: first the necessary condition "sum_b e_b g^b = 0 modulo l" for a prime l = 1 mod d and
#     g of exact order d modulo l (a ring homomorphism Z[z] -> F_l), over all signings by doubling; then every candidate
#     is confirmed or thrown out by the exact quadratic form in integers.  No slices, no trees.
# (2) The structure READ from a multiset (single structure at 3, 5, 7; the live level of q with its pieces) and the sets
#     of Propositions M1 and M2 AS STATED (W as E_3, E_5, E_7, E_357; Z_q as the union of the admissible F_q(P; v, e)).
# (3) A builder of multisets from residues modulo prime powers (CRT).
import numpy as np
from itertools import product, combinations
from collections import defaultdict

M = 19
NS = 1 << (M - 1)
FULL = (1 << M) - 1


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


def divisors(f):
    out = [(1, {})]
    for p, a in sorted(f.items()):
        new = []
        for d, fd in out:
            for i in range(0, a + 1):
                g = dict(fd)
                if i:
                    g[p] = i
                new.append((d * p ** i, g))
        out = new
    return sorted(out, key=lambda t: t[0])


def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


_root = {}


def prime_and_root(d, fd):
    if d in _root:
        return _root[d]
    k = 1
    while True:
        l = 2 * k * d + 1
        if l > 40 and is_prime(l):
            for h in range(2, 200):
                g = pow(h, (l - 1) // d, l)
                if all(pow(g, d // p, l) != 1 for p in fd) and pow(g, d, l) == 1:
                    _root[d] = (l, g)
                    return l, g
        k += 1


def cpa(p, a, x):
    if x % p ** a == 0:
        return (p - 1) * p ** (a - 1)
    if x % p ** (a - 1) == 0:
        return -p ** (a - 1)
    return 0


def signs_of(idx):
    """rows of signs (+1/-1) of the signings with index idx (element 0 has +; bit b-1 of idx is the sign of element b)"""
    idx = np.asarray(idx, dtype=np.int64)
    E = np.ones((len(idx), M), dtype=np.int64)
    for b in range(1, M):
        E[:, b] = 2 * ((idx >> (b - 1)) & 1) - 1
    return E


def bad_at(B, d, fd):
    """indices (first sign +) of the signings of B bad at d, exactly"""
    if d == 1:
        l, g = 1000003, 1
    else:
        l, g = prime_and_root(d, fd)
    w = [pow(g, b % d, l) for b in B]
    arr = np.array([w[0] % l], dtype=np.int64)
    for b in range(1, M):
        arr = np.concatenate(((arr - w[b]) % l, (arr + w[b]) % l))
    cand = np.flatnonzero(arr == 0)
    if len(cand) == 0:
        return cand
    C = np.ones((M, M), dtype=np.int64)
    for p, a in fd.items():
        for i in range(M):
            for j in range(M):
                C[i, j] *= cpa(p, a, B[i] - B[j])
    E = signs_of(cand)
    qf = np.einsum('ij,jk,ik->i', E, C, E)
    return cand[qf == 0]


def live(B, p, a):
    g = defaultdict(set)
    for b in B:
        g[b % p ** (a - 1)].add(b % p ** a)
    return any(len(s) == p for s in g.values())


def exact(B, n):
    """returns dict: 'bad' (bool array over the signings with first sign +), 'W', 'Z' {q: array}, 'least' {d: count of
    signings whose least bad divisor is d, counted with both signs}, 'f' factorisation"""
    assert len(B) == M and n % 2 == 1
    f = factor(n)
    bad = np.zeros(NS, dtype=bool)
    W = np.zeros(NS, dtype=bool)
    Z = {q: np.zeros(NS, dtype=bool) for q in (11, 13, 17, 19)}
    other = np.zeros(NS, dtype=bool)   # bad at a divisor with all levels live whose largest prime is above 19
    least = {}
    lv = {(p, a): live(B, p, a) for p in f for a in range(1, f[p] + 1)}
    for d, fd in divisors(f):
        idx = bad_at(B, d, fd)
        if len(idx) == 0:
            continue
        new = idx[~bad[idx]]
        if len(new):
            least[d] = 2 * len(new)
        bad[idx] = True
        if all(p in (3, 5, 7) for p in fd):
            W[idx] = True
        if d > 1 and all(lv[(p, a)] for p, a in fd.items()):
            q = max(fd)
            if q in Z:
                Z[q][idx] = True
            elif q > 19:
                other[idx] = True
    return {'bad': bad, 'W': W, 'Z': Z, 'least': least, 'f': f, 'other': other, 'live': lv}


# ---------------------------------------------------------------- reading the structure from the multiset

def read_single(B, n, p):
    """the single structure at p: (level, S_p, T_p) or None"""
    f = factor(n)
    for i in range(1, f.get(p, 0) + 1):
        cls = defaultdict(list)
        for j, b in enumerate(B):
            cls[b % p ** i].append(j)
        if len(cls) > 1:
            big = [c for c in cls.values() if len(c) >= 2]
            one = [c[0] for c in cls.values() if len(c) == 1]
            if len(cls) == p and len(big) == 1 and len(one) == p - 1:
                return i, frozenset(one), frozenset(big[0])
            return None
    return None


def read_q(B, n, q):
    """the live level of q: (level, singles, T-pieces, U-pieces) or None"""
    f = factor(n)
    lives = [a for a in range(1, f.get(q, 0) + 1) if live(B, q, a)]
    if not lives:
        return None
    assert len(lives) == 1, 'two live levels of %d' % q
    a = lives[0]
    grp = defaultdict(lambda: defaultdict(list))
    for j, b in enumerate(B):
        grp[b % q ** (a - 1)][b % q ** a].append(j)
    full = [g for g in grp.values() if len(g) == q]
    assert len(full) == 1
    singles, Tp, Up = [], [], []
    for g in grp.values():
        for c in g.values():
            if g is full[0]:
                if len(c) == 1:
                    singles.append(c[0])
                else:
                    Tp.append(frozenset(c))
            else:
                Up.append(frozenset(c))
    return a, frozenset(singles), Tp, Up


def read(B, n):
    S = {}
    lev = {}
    for p in (3, 5, 7):
        r = read_single(B, n, p)
        if r is None:
            return None
        lev[p], S[p], _ = r
    Q = {q: read_q(B, n, q) for q in (11, 13, 17, 19)}
    return {'S': S, 'lev': lev, 'Q': Q}


# ---------------------------------------------------------------- the sets of M1 and M2 as stated

def norm(m):
    if not (m & 1):
        m ^= FULL
    return m >> 1


def piece_signings(elems, fixed, target):
    free = [x for x in elems if x not in fixed]
    base = 0
    s0 = 0
    for x in elems:
        if x in fixed:
            s0 += fixed[x]
            if fixed[x] > 0:
                base |= 1 << x
    need = target - s0
    fr = len(free)
    if abs(need) > fr or (fr + need) % 2:
        return []
    out = []
    for cb in combinations(free, (fr + need) // 2):
        mm = base
        for x in cb:
            mm |= 1 << x
        out.append(mm)
    return out


def admissible(P, singles, Tp, Up, S):
    for a, b in combinations(P, 2):
        if S[a] & S[b]:
            return False
    for p in P:
        if S[p] & singles:
            return False
        if not any(S[p] <= piece for piece in list(Tp) + list(Up)):
            return False
    return True


def F_set(singles, Tp, Up, S, P, v, e):
    """F_q(P; v, e) by its definition (not by the formula (c)); 19-bit masks"""
    fixed = {}
    for p, ep in zip(P, e):
        for x in S[p]:
            fixed[x] = ep
    base = 0
    if v > 0:
        for x in singles:
            base |= 1 << x
    res = [base]
    for kind, pcs in (('T', Tp), ('U', Up)):
        for piece in pcs:
            target = (v if kind == 'T' else 0) + sum(ep * p for p, ep in zip(P, e) if S[p] <= piece)
            L = piece_signings(sorted(piece), fixed, target)
            if not L:
                return set()
            res = [a | b for a in res for b in L]
    return set(res)


def Zq_parts(st, S):
    """{(P, v, e): set of normalised indices} over the admissible (P; v, e); st = (level, singles, Tp, Up) or None"""
    out = {}
    if st is None:
        return out
    _, singles, Tp, Up = st
    if any(len(U) == 1 for U in Up):
        return out
    for r in range(0, 4):
        for P in combinations((3, 5, 7), r):
            if not admissible(P, singles, Tp, Up, S):
                continue
            for v in (1, -1):
                for e in product((1, -1), repeat=r):
                    s = F_set(singles, Tp, Up, S, P, v, e)
                    if s:
                        out[(P, v, e)] = set(norm(m) for m in s)
    return out


_pop = None


def popcounts():
    global _pop
    if _pop is None:
        idx = np.arange(NS, dtype=np.int64)
        c = np.zeros(NS, dtype=np.int64)
        for b in range(M - 1):
            c += (idx >> b) & 1
        _pop = c + 1          # element 0 has +
    return _pop


def const_sign(Sp):
    """array: +1 where the signing is + on all of Sp, -1 where - on all, 0 otherwise"""
    idx = np.arange(NS, dtype=np.int64)
    m = (idx << 1) | 1
    mask = 0
    for x in Sp:
        mask |= 1 << x
    r = np.zeros(NS, dtype=np.int64)
    r[(m & mask) == mask] = 1
    r[(m & mask) == 0] = -1
    return r


def W_model(S):
    """E_3, E_5, E_7, E_357 as stated in Proposition M1: bool arrays"""
    tot = 2 * popcounts() - M
    cs = {p: const_sign(S[p]) for p in (3, 5, 7)}
    E = {}
    for p in (3, 5, 7):
        E[p] = (cs[p] != 0) & (tot == cs[p] * p)
    disj = not (S[3] & S[5] or S[3] & S[7] or S[5] & S[7])
    if disj:
        E[357] = (cs[3] != 0) & (cs[5] != 0) & (cs[7] != 0) & (tot == 3 * cs[3] + 5 * cs[5] + 7 * cs[7])
    else:
        E[357] = np.zeros(NS, dtype=bool)
    return E, disj


def in_W(i, S, disj):
    """is the signing with normalised index i in W (as stated in M1)?"""
    m = (i << 1) | 1
    tot = 2 * bin(m).count('1') - M
    cs = {}
    for p in (3, 5, 7):
        mask = 0
        for x in S[p]:
            mask |= 1 << x
        cs[p] = 1 if (m & mask) == mask else (-1 if (m & mask) == 0 else 0)
        if cs[p] and tot == cs[p] * p:
            return True
    if disj and cs[3] and cs[5] and cs[7] and tot == 3 * cs[3] + 5 * cs[5] + 7 * cs[7]:
        return True
    return False


def model_count(S, Q):
    """the number of bad signings that M1 and M2 as stated give (both signs): |W| + |union of the Z_q outside W|;
    also the sizes |Z_q| and the union"""
    disj = not (S[3] & S[5] or S[3] & S[7] or S[5] & S[7])
    Zs = {}
    for q in (11, 13, 17, 19):
        z = set()
        for s in Zq_parts(Q[q], S).values():
            z |= s
        Zs[q] = z
    U = Zs[11] | Zs[13] | Zs[17] | Zs[19]
    out = sum(1 for i in U if not in_W(i, S, disj))
    w = 64922 + 252 * disj
    return w + 2 * out, {q: 2 * len(Zs[q]) for q in Zs}, 2 * len(U), Zs


# ---------------------------------------------------------------- the conditions of Theorem 2, read from the structure

def conditions(st):
    S, Q = st['S'], st['Q']
    c = {}
    c['iv'] = not (S[3] & S[5] or S[3] & S[7] or S[5] & S[7])
    c['v'] = c['vi'] = c['vii'] = c['viii'] = False
    T11 = T13 = None
    if Q[11] is not None:
        _, sg, Tp, Up = Q[11]
        if len(sg) == 10 and len(Tp) == 1 and len(Tp[0]) == 9 and not Up:
            T11 = Tp[0]
            c['v'] = S[3] <= T11 and S[5] <= T11
    if Q[13] is not None:
        _, sg, Tp, Up = Q[13]
        if len(sg) == 12 and len(Tp) == 1 and len(Tp[0]) == 7 and not Up:
            T13 = Tp[0]
            c['vi'] = S[3] <= T13 and S[5] <= T13
    if Q[17] is not None:
        _, sg, Tp, Up = Q[17]
        c['vii'] = len(sg) == 16 and len(Tp) == 1 and len(Tp[0]) == 3 and not Up
    if c['iv'] and c['v'] and c['vi']:
        z = list(T13 - S[3] - S[5])
        assert len(z) == 1
        c['viii'] = z[0] not in T11
    c['top11'] = T11 is not None
    c['top13'] = T13 is not None
    return c


# ---------------------------------------------------------------- building multisets

def crt(res, mods):
    x, m = 0, 1
    for r, md in zip(res, mods):
        # x' = x mod m, = r mod md
        t = ((r - x) * pow(m, -1, md)) % md
        x += m * t
        m *= md
    return x % m, m


def res_single(p, a, Sp, rng, extra=0):
    """residues modulo p^(a+extra): the single structure at level a with single elements Sp; extra random higher digits"""
    labels = list(range(p))
    rng.shuffle(labels)
    c = rng.randrange(p ** (a - 1))
    out = []
    it = iter(labels[1:])
    lab = {}
    for x in sorted(Sp):
        lab[x] = next(it)
    for j in range(M):
        r = c + p ** (a - 1) * lab.get(j, labels[0])
        for t in range(extra):
            r += p ** (a + t) * rng.randrange(p)
        out.append(r)
    return out, p ** (a + extra)


def res_q(q, a, singles, Tp, Up, rng):
    """residues modulo q^a: the full group with the given single elements and T-pieces at level a (a = 2 if there are
    U-pieces), the U-pieces in other groups"""
    assert len(singles) + len(Tp) == q
    assert a >= 2 or not Up
    labels = list(range(q))
    rng.shuffle(labels)
    out = [None] * M
    c0 = rng.randrange(q ** (a - 1))
    it = iter(labels)
    for x in singles:
        out[x] = c0 + q ** (a - 1) * next(it)
    for T in Tp:
        l = next(it)
        for x in T:
            out[x] = c0 + q ** (a - 1) * l
    used = set()
    for U in Up:
        while True:
            c = rng.randrange(q ** (a - 1))
            # another group at level a: another class modulo q^(a-1); for a = 2 another class modulo q
            l = rng.randrange(q)
            if c != c0 and (c, l) not in used:
                used.add((c, l))
                break
        for x in U:
            out[x] = c + q ** (a - 1) * l
    assert all(r is not None for r in out)
    return out, q ** a


def build(parts):
    """parts: list of (residues, modulus) for pairwise coprime moduli; returns (B, n)"""
    mods = [md for _, md in parts]
    B = []
    n = 1
    for md in mods:
        n *= md
    for j in range(M):
        x, _ = crt([r[j] for r, _ in parts], mods)
        B.append(x)
    return B, n
