# brute.py -- the referee's counter: every signing, every divisor, from the definitions.
# "bad at d": the signed sum of X^b reduced modulo Phi_d (Phi_d by exact division) is the zero vector.
# Checks, each counted:
#  A1   N'(B) = union over the fully live d | L of {bad at d, at no proper divisor}; n_d > 0 only at fully live d
#  A2   for d > 1 and classes H modulo d: n_d = sum over eta in M_d of C(h,(h+v_d)/2); for even m the two
#       inequalities; for odd m whether the first one fails; (iii) the structure of "D' with 0 added" on Z_d
#       against that of B, at d and at every divisor of d
#  A3   prime powers: #(bad at d) = prod of the flat counts; #(bad at d, not at 1) <= prod a - prod b; n_d <= that
#  A4   NS(p, a) of D' (the definition of kpairs/p2) against NSB(p, a) of B; NSB fails => nothing bad at p^a
#  A7a  n_d <= 2^m Direct(p, j, m) (my tables, mydirect.py) for fully live prime powers d with n_d > 0
# Usage: brute.py FAMILY SEED SECONDS
import sys, time, random, json
from math import comb
import numpy as np
import mydirect as my

t0 = time.time()
FAMILY = sys.argv[1]
SEED = int(sys.argv[2])
BUDGET = float(sys.argv[3])
rng = random.Random(SEED)


# ------------------------------------------------------------------ arithmetic
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_of(n):
    out = []
    p = 2
    while n > 1:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return out


def rad(n):
    r = 1
    for p in primes_of(n):
        r *= p
    return r


def vp(n, p):
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = num[i + len(den) - 1] // den[-1]
        q[i] = c
        for j, dj in enumerate(den):
            num[i + j] -= c * dj
    assert not any(num)
    return q


_PHI = {}


def cyclo(d):
    if d not in _PHI:
        num = [-1] + [0] * (d - 1) + [1]
        for e in divisors(d):
            if e < d:
                num = polydiv_exact(num, cyclo(e))
        _PHI[d] = num
    return _PHI[d]


_TAB = {}


def xpow_table(d):
    """row b: X^b modulo Phi_d, whole numbers, length phi(d)"""
    if d not in _TAB:
        phi = cyclo(d)
        deg = len(phi) - 1
        rows = []
        v = [1] + [0] * (deg - 1) if deg >= 1 else []
        for b in range(d):
            rows.append(v[:])
            w = [0] + v
            top = w[deg]
            if top:
                for j in range(deg + 1):
                    w[j] -= top * phi[j]
            v = w[:deg]
        _TAB[d] = np.array(rows, dtype=np.float32)
        assert np.abs(_TAB[d]).max() <= 64
    return _TAB[d]


_SG = {}


def signs(m):
    if m not in _SG:
        idx = np.arange(2 ** m, dtype=np.int64)[:, None]
        bits = (idx >> np.arange(m)[None, :]) & 1
        _SG[m] = (1 - 2 * bits).astype(np.float32)
        if len(_SG) > 6:
            for k in list(_SG):
                if k != m and len(_SG) > 6:
                    del _SG[k]
    return _SG[m]


def reduced(els, d):
    """the 2^len x phi(d) table of the signed sums of X^b modulo Phi_d"""
    T = xpow_table(d)
    Vm = T[[b % d for b in els], :]
    return signs(len(els)) @ Vm


# ------------------------------------------------------------------ structure, from the definitions
def cells_of(B, d):
    """quarter/two §1: cell = nonempty class modulo d0 = d/rad(d); place k_b = (b - c)/d0 mod g."""
    g = rad(d)
    d0 = d // g
    cells = {}
    for b in B:
        c = b % d0
        k = ((b % d) - c) // d0
        assert 0 <= k < g
        cells.setdefault(c, []).append(k)
    return cells


def p_full(places, p):
    return len(set(k % p for k in places)) == p


def fully_live(B, d):
    cells = cells_of(B, d)
    return all(any(p_full(pl, p) for pl in cells.values()) for p in primes_of(d))


def level_live(B, p, i):
    """some class modulo p^(i-1) has all its p subclasses modulo p^i occupied"""
    cl = {}
    for b in B:
        cl.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
    return any(len(s) == p for s in cl.values())


def rank(B, d, p):
    """position of the level v_p(d) among the live levels of p (None if that level is not live)"""
    a = vp(d, p)
    if not level_live(B, p, a):
        return None
    return sum(1 for i in range(1, a + 1) if level_live(B, p, i))


def structure(B, d):
    """what Lemma A2 (iii) names, for the multiset B at the divisor d"""
    cells = cells_of(B, d)
    ps = primes_of(d)
    return dict(k=len(cells),
                cells=sorted((c, tuple(sorted(set(pl)))) for c, pl in cells.items()),
                full=sorted((c, tuple(p for p in ps if p_full(pl, p))) for c, pl in cells.items()),
                fl=fully_live(B, d),
                ranks=tuple(rank(B, d, p) for p in ps))


def subclass_sizes(B, p, a):
    """cells of p^a: classes modulo p^(a-1); their p subclasses modulo p^a with numbers of elements"""
    cl = {}
    for b in B:
        c = b % p ** (a - 1)
        t = ((b % p ** a) - c) // p ** (a - 1)
        cl.setdefault(c, [0] * p)[t] += 1
    return cl


def NSB(B, p, a):
    return all(len(set(x % 2 for x in sizes)) == 1 for sizes in subclass_sizes(B, p, a).values())


def NS_decoration(Dp, p, a):
    """kpairs/p2 §1 for the decoration Dp (a list of residues): blocks = classes modulo p^(a-1) occupied by
    Dp with one element 0 added; (1) every block other than the zero block has its p subclass numbers (of Dp)
    of one parity; (2) the p - 1 subclasses of the zero block other than the class of 0 hold numbers = F_o
    (mod 2), F_o the number of blocks other than the zero block with an odd number of elements."""
    blocks = {0: [0] * p}
    for b in Dp:
        c = b % p ** (a - 1)
        t = ((b % p ** a) - c) // p ** (a - 1)
        blocks.setdefault(c, [0] * p)[t] += 1
    Fo = 0
    for c, sizes in blocks.items():
        if c == 0:
            continue
        if len(set(x % 2 for x in sizes)) != 1:
            return False
        if sum(sizes) % 2:
            Fo += 1
    return all((x - Fo) % 2 == 0 for x in blocks[0][1:])


def flat_counts(sizes, p):
    """(number of signings of the cell that are flat, number flat with value 0); Lemma A3's a_c, b_c times 2^R"""
    occ = [x for x in sizes if x > 0]
    b = 1
    for x in occ:
        b *= my.bino(x, 0)
    a = b
    if len(occ) == p:
        for u in range(1, min(occ) + 1):
            t = 1
            for x in occ:
                t *= my.bino(x, u)
            a += 2 * t
    return a, b


# ------------------------------------------------------------------ one multiset
C = dict(multisets=0, with_Nprime=0, A1_sets=0, A1_notlive_zero=0, two_least=0, two_least_signings=0,
         A3_exact=0, A3_exact_pos=0, A3_ii=0, A3_ii_equal=0, A3_ii_strict=0, A3_nd=0,
         A7a=0, A7a_equal=0, A7_kG=0,
         A4_NS=0, A4_NS_holds=0, A4_fail_zero=0, A4_odd_m_differs=0,
         A2_identity=0, A2_identity_pos=0, A2_ineq=0, A2_M_strictly_inside_N=0, A2_odd_first_fails=0, A2_odd_cases=0,
         A2iii=0)
FAILS = []
best_ratio = {}      # (p, j, m) -> (n_d, direct, B, n)
pattern_seen = {}


def fail(what, *info):
    FAILS.append((what,) + info)
    if len(FAILS) <= 40:
        print('FAIL', what, info, flush=True)


def one(B, n, do_A2=True):
    m = len(B)
    B = [b % n for b in B]
    C['multisets'] += 1
    L = n
    while L % 3 == 0:
        L //= 3
    divs = divisors(n)
    bad = {}
    for d in divs:
        S = reduced(B, d)
        bad[d] = ~S.any(axis=1)
    least = {}
    for d in divs:
        x = bad[d].copy()
        for e in divs:
            if e < d and d % e == 0:
                x &= ~bad[e]
        least[d] = x
    nd = {d: int(least[d].sum()) for d in divs}
    # ---- A1
    Np = np.zeros(2 ** m, dtype=bool)
    for d in divs:
        if d > 1 and L % d == 0:
            Np |= bad[d]
    Np &= ~bad[1]
    FL = [d for d in divs if d > 1 and L % d == 0 and fully_live(B, d)]
    U = np.zeros(2 ** m, dtype=bool)
    cnt = np.zeros(2 ** m, dtype=np.int16)
    for d in FL:
        U |= least[d]
        cnt += least[d]
    C['A1_sets'] += 1
    if not np.array_equal(U, Np):
        fail('A1 set equality', B, n)
    if Np.any():
        C['with_Nprime'] += 1
    t2 = int((cnt >= 2).sum())
    if t2:
        C['two_least'] += 1
        C['two_least_signings'] += t2
    for d in divs:
        if d > 1:
            C['A1_notlive_zero'] += 1
            if nd[d] > 0 and not fully_live(B, d):
                fail('n_d > 0 at a divisor that is not fully live', B, n, d)
    # ---- A3, A4 (second half), A7 (a)
    for d in divs:
        ps = primes_of(d)
        if d == 1 or len(ps) != 1:
            continue
        p = ps[0]
        a = vp(d, p)
        cl = subclass_sizes(B, p, a)
        pa = 1
        pb = 1
        for sizes in cl.values():
            x, y = flat_counts(sizes, p)
            pa *= x
            pb *= y
        nbad = int(bad[d].sum())
        C['A3_exact'] += 1
        C['A3_exact_pos'] += (nbad > 0)
        if nbad != pa:
            fail('A3 (i) exact count', B, n, d, nbad, pa)
        not1 = int((bad[d] & ~bad[1]).sum())
        C['A3_ii'] += 1
        if not1 > pa - pb:
            fail('A3 (ii)', B, n, d, not1, pa - pb)
        elif pa - pb > 0:
            if not1 == pa - pb:
                C['A3_ii_equal'] += 1
            else:
                C['A3_ii_strict'] += 1
        C['A3_nd'] += 1
        if nd[d] > not1:
            fail('n_d above #(bad at d, not at 1)', B, n, d)
        nsb = NSB(B, p, a)
        if not nsb:
            C['A4_fail_zero'] += 1
            if nbad:
                fail('A4: NSB fails but a signing is bad at p^a', B, n, d)
        if nd[d] > 0 and m % 2 == 0 and p >= 5 and L % d == 0:
            j = rank(B, d, p)
            k = len(cl)
            G = 1 + (j - 1) * (p - 1)
            C['A7_kG'] += 1
            if k < G:
                fail('k < G', B, n, d, k, G)
            dv = my.direct_int(p, j, m)[0]
            C['A7a'] += 1
            if nd[d] > dv:
                fail('A7 (a): n_d above 2^m Direct', B, n, d, nd[d], dv)
            if nd[d] == dv:
                C['A7a_equal'] += 1
            key = (p, j, m)
            pattern_seen[key] = pattern_seen.get(key, 0) + 1
            if key not in best_ratio or nd[d] * best_ratio[key][1] > best_ratio[key][0] * dv:
                best_ratio[key] = (nd[d], dv, sorted(B), n, d)
    # ---- A2, A4 (first half), with classes modulo d
    if not do_A2:
        return nd
    for d in divs:
        if d == 1:
            continue
        classes = {}
        for i, b in enumerate(B):
            classes.setdefault(b % d, []).append(i)
        keys = sorted(classes, key=lambda x: (len(classes[x]), x))
        pick = {keys[0], keys[-1], rng.choice(keys)}
        for x in sorted(pick):
            H = classes[x]
            h = len(H)
            r = m - h
            Dp = [(B[i] - x) % d for i in range(m) if B[i] % d != x]
            assert len(Dp) == r
            # (iii): the structure of "D' with one element 0 added" on Z_d against that of B (moved by -x)
            D0 = Dp + [0]
            Bx = [(b - x) % n for b in B]
            for e in divisors(d):
                if e == 1:
                    continue
                C['A2iii'] += 1
                s1 = structure(D0, e)
                s2 = structure(Bx, e)
                s3 = structure(B, e)
                if s1 != s2 or (s1['k'], s1['fl'], s1['ranks']) != (s3['k'], s3['fl'], s3['ranks']):
                    fail('A2 (iii)', B, n, d, x, e, s1, s2, s3)
            # NS against NSB
            for p in primes_of(d):
                for a in range(1, vp(d, p) + 1):
                    ns = NS_decoration(Dp, p, a)
                    nsb = NSB(B, p, a)
                    if m % 2 == 0:
                        C['A4_NS'] += 1
                        C['A4_NS_holds'] += ns
                        if ns != nsb:
                            fail('A4: NS(D\') differs from NSB(B)', B, n, d, x, p, a, ns, nsb)
                    elif ns != nsb:
                        C['A4_odd_m_differs'] += 1
            if r > 18:
                continue
            # the identity
            ex = {}
            val = {}
            for e in divisors(d):
                if r == 0:
                    Se = np.zeros((1, max(1, len(cyclo(e)) - 1)), dtype=np.float32)
                else:
                    Se = reduced(Dp, e)
                ex[e] = ~Se[:, 1:].any(axis=1)
                val[e] = (-Se[:, 0]).astype(np.int64)
            Md = ex[d].copy()
            for e in divisors(d):
                if e < d:
                    Md &= ~(ex[e] & (val[e] == val[d]))
            Nd = ex[d].copy()
            for p in primes_of(d):
                e = d // p
                Nd &= ~(ex[e] & (val[e] == val[d]))
            if (Md & ~Nd).any():
                fail('M_d not inside N_d', B, n, d, x)
            if (Nd & ~Md).any():
                C['A2_M_strictly_inside_N'] += 1
            vals = val[d][Md]
            tot = 0
            if len(vals):
                uv, ct = np.unique(vals, return_counts=True)
                for v, c_ in zip(uv.tolist(), ct.tolist()):
                    tot += c_ * my.bino(h, v)
            C['A2_identity'] += 1
            C['A2_identity_pos'] += (nd[d] > 0)
            if tot != nd[d]:
                fail('A2 (ii) identity', B, n, d, x, tot, nd[d])
            Mh = comb(h, h // 2)
            nM = int((Md & ((val[d] - r) % 2 == 0)).sum())
            nN = int((Nd & ((val[d] - r) % 2 == 0)).sum())
            if m % 2 == 0:
                C['A2_ineq'] += 1
                if not (nd[d] <= Mh * nM <= Mh * nN):
                    fail('A2 (ii) inequalities, even m', B, n, d, x, nd[d], Mh * nM, Mh * nN)
            else:
                C['A2_odd_cases'] += 1
                if nd[d] > Mh * nM:
                    C['A2_odd_first_fails'] += 1
                if nM > nN:
                    fail('second inequality, odd m', B, n, d, x)
    return nd


# ------------------------------------------------------------------ families
def partitions(n, k, lo=1):
    """nondecreasing k-tuples >= lo with sum n"""
    if k == 1:
        if n >= lo:
            yield (n,)
        return
    x = lo
    while x * k <= n:
        for rest in partitions(n - x, k - 1, x):
            yield (x,) + rest
        x += 1


def from_cells(p, cells, lift=None):
    """cells: list of lists of subclass sizes; cell i sits in the class i modulo p (of Z_(p^2)), its
    subclass t at i + p*t.  lift: None, or a function giving a further digit for Z_(p^3)."""
    B = []
    for i, sizes in enumerate(cells):
        perm = list(range(p))
        rng.shuffle(perm)
        for t, s in enumerate(sizes):
            for _ in range(s):
                B.append(i + p * perm[t])
    return B


MENU5 = [(1, 1, 1, 1, 1), (2, 2, 2, 2, 2), (1, 1, 1, 1, 3), (1, 1, 1, 3, 3), (1, 1, 1, 1, 5), (2, 2, 2, 2, 4), (2, 2, 2, 4, 4),
         (2,), (4,), (2, 2), (6,), (2, 4), (3, 1, 1, 1), (1, 1), (3,), (1, 1, 1, 1, 2), (2, 2, 2, 2), (1, 1, 1, 1, 7), (1, 1, 3, 3, 3)]
MENU7 = [(1,) * 7, (2,) * 7, (1,) * 6 + (3,), (1,) * 5 + (3, 3), (2,), (4,), (2, 2), (1, 1), (1,) * 6 + (5,), (2,) * 6 + (4,), (1,) * 6]


def lists_from_menu(menu, kmax, sizes):
    out = []

    def rec(start, chosen, tot):
        if chosen and tot in sizes:
            out.append(list(chosen))
        if len(chosen) == kmax:
            return
        for i in range(start, len(menu)):
            if tot + sum(menu[i]) <= max(sizes):
                rec(i, chosen + [menu[i]], tot + sum(menu[i]))

    rec(0, [], 0)
    return out


def gen():
    """yields (B, n)"""
    if FAMILY == 'one5':        # one cell of 5: every list, on Z_5; and odd m
        for m in (10, 12, 14, 16, 18, 11, 13, 15):
            for k in range(1, 6):
                for ps in partitions(m, k):
                    B = []
                    for t, s in enumerate(ps):
                        B += [t] * s
                    yield B, 5
    elif FAMILY == 'one7':
        for m in (14, 16, 18, 15, 17):
            for ps in partitions(m, 7):
                if len(set(x % 2 for x in ps)) == 1 or rng.random() < 0.05:
                    B = []
                    for t, s in enumerate(ps):
                        B += [t] * s
                    yield B, 7
    elif FAMILY == 'cells25':   # several cells on Z_25: 1 to 5 cells from the menu; five cells: two live levels
        ls = lists_from_menu(MENU5, 5, set(range(10, 19)))
        rng.shuffle(ls)
        # the lists with five cells first (two live levels of 5), then the rest
        ls.sort(key=lambda c: -len(c))
        five = [c for c in ls if len(c) == 5]
        rest = [c for c in ls if len(c) < 5]
        rng.shuffle(five)
        rng.shuffle(rest)
        mix = []
        while five or rest:
            if five:
                mix.append(five.pop())
            if rest:
                mix.append(rest.pop())
        for cells in mix:
            cells = list(cells)
            rng.shuffle(cells)
            yield from_cells(5, cells), 25
    elif FAMILY == 'designed':  # two live levels of 5 with a signing; a first live level with several cells; Z_125
        o5, e5 = (1, 1, 1, 1, 1), (2, 2, 2, 2, 2)
        two_levels = [[o5, o5, (2,), (2,), (2,)], [o5, (1, 1, 1, 1, 3), (2,), (2,), (2,)], [e5, (2,), (2,), (2,), (2,)],
                      [o5, o5, (2,), (2,), (4,)], [o5, o5, (2,), (2,), (2, 2)], [o5, o5, o5, (2,), (1,)],
                      [o5, o5, (2,), (2,), (1, 1)], [o5, (2,), (2,), (2,), (2,)], [o5, o5, (2,), (2,), (3,)],
                      [(1, 1, 1, 1, 3), (1, 1, 1, 1, 3), (2,), (2,), (2,)], [o5, o5, (2, 2), (2,), (2,)], [o5, o5, (4,), (2,), (2,)]]
        first_level = [[o5, o5], [e5], [o5, o5, (2,)], [o5, o5, (2,), (2,)], [o5, (1, 1, 1, 1, 3)], [o5, (1, 1, 1, 1, 5)], [o5, (1, 1, 1, 1, 7)],
                       [o5, (1, 1, 1, 1, 9)], [e5, (2,)], [e5, (2,), (2,)], [e5, (4,)], [(2, 2, 2, 2, 4), (2,)], [(2, 2, 2, 4, 4), (2,)],
                       [(2, 2, 4, 4, 4), (2,)], [o5, o5, (4,)], [o5, (1, 1, 1, 3, 3)], [(1, 1, 1, 1, 3), (1, 1, 1, 1, 3)], [o5, o5, (2,), (2,), ],
                       [(2, 2, 2, 2, 4), (4,)], [(2, 2, 2, 2, 4), (2,), (2,)], [o5, (1, 1, 1, 1, 3), (2,), (2,)], [e5, e5][:1] + [(2, 2), (2,)],
                       [o5, o5, o5, (1, 1, 1)][:2] + [(2, 2), (2,)], [(1, 1, 3, 3, 3), o5], [(1, 1, 1, 1, 3), (1, 1, 1, 1, 5)]]
        for rep in range(3):
            for cells in two_levels:
                cells = list(cells)
                rng.shuffle(cells)
                if sum(map(sum, cells)) <= 18:
                    B = from_cells(5, cells)
                    yield B, 25
                    # the same list with a dead middle level: levels 1 and 3 of Z_125 live, rank 2 at 125
                    if sum(map(sum, cells)) <= 16:
                        yield [(b % 5) + 25 * (b // 5) for b in B], 125
                        # levels 2 and 3 live, level 1 dead
                        yield [5 * b + 3 for b in B], 125
            for cells in first_level:
                cells = list(cells)
                rng.shuffle(cells)
                if sum(map(sum, cells)) <= 18:
                    B = from_cells(5, cells)
                    yield B, 25
                    if sum(map(sum, cells)) <= 16:
                        # first live level at 125, cells in classes 0, 1, 5, 6, ... modulo 25
                        spots = [0, 1, 5, 6, 2, 10]
                        yield [spots[b % 5] + 25 * (b // 5) for b in B], 125
                        yield [5 * b + 1 for b in B], 125
                        # on Z_75 and Z_175 with random further digits
                        yield [b + 25 * rng.randrange(3) for b in B], 75
                        if sum(map(sum, cells)) <= 14:
                            yield [b + 25 * rng.randrange(7) for b in B], 175
    elif FAMILY == 'cells49':
        ls = lists_from_menu(MENU7, 4, set(range(12, 19)))
        rng.shuffle(ls)
        for cells in ls:
            cells = list(cells)
            rng.shuffle(cells)
            yield from_cells(7, cells), 49
    elif FAMILY == 'lift125':   # three levels of 5: a list on Z_25 with a third digit
        ls = lists_from_menu(MENU5, 5, set(range(10, 17)))
        rng.shuffle(ls)
        for cells in ls:
            cells = list(cells)
            rng.shuffle(cells)
            B = from_cells(5, cells)
            mode = rng.randrange(4)
            out = []
            for b in B:
                if mode == 0:
                    t = rng.randrange(5)
                elif mode == 1:
                    t = rng.choice([0, 0, 0, 1])
                elif mode == 2:
                    t = (b // 5 + b) % 5
                else:
                    t = rng.choice([0, 1])
                out.append(b + 25 * t)
            yield out, 125
    elif FAMILY in ('mixed', 'mixed2'):     # moduli with two primes, with 3, random lifts of lists of 5 and 7, random multisets
        mods = [35, 15, 75, 175, 45, 105, 245, 35, 175, 35] if FAMILY == 'mixed' else [55, 65, 77, 385, 385, 55, 77]
        while True:
            n = rng.choice(mods)
            m = rng.choice([10, 12, 14, 16, 11, 13, 12, 14, 16, 18] if n in (35, 15, 45, 75) else [10, 12, 14, 16, 13])
            kind = rng.randrange(7)
            if kind == 0:      # a list modulo 5 of one parity, other digits random
                ps = rng.choice([q for q in partitions(m // 2, 5)]) if m % 2 == 0 else rng.choice([q for q in partitions(m, 5)])
                mult = 2 if m % 2 == 0 else 1
                B = []
                for t, s in enumerate(ps):
                    for _ in range(s * mult):
                        B.append(t + 5 * rng.randrange(n // 5) if n % 5 == 0 else rng.randrange(n))
            elif kind == 1 and FAMILY == 'mixed2':    # the two subgroups of two primes of n without 0, and pairs
                pq = rng.sample(primes_of(n), 2)
                B = [(n // pq[0]) * t for t in range(1, pq[0])] + [(n // pq[1]) * t for t in range(1, pq[1])]
                if len(B) > 16:
                    B = [rng.randrange(n) for _ in range(m)]
                m = max(m, len(B))
            elif kind == 1 and n % 35 == 0:    # the ten single elements and pairs
                B = [(n // 5) * t for t in range(1, 5)] + [(n // 7) * t for t in range(1, 7)]
                while len(B) < m:
                    x = rng.randrange(n)
                    B += [x, x]
                B = B[:m]
            elif kind == 2:    # doubled random
                B = []
                for _ in range(m // 2):
                    x = rng.randrange(n)
                    B += [x, x]
                while len(B) < m:
                    B.append(rng.randrange(n))
            elif kind == 3 and n % 7 == 0:     # a list modulo 7
                if m >= 14:
                    ps = rng.choice([q for q in partitions(m, 7) if len(set(x % 2 for x in q)) == 1])
                    B = []
                    for t, s in enumerate(ps):
                        for _ in range(s):
                            B.append(t + 7 * rng.randrange(n // 7))
                else:
                    B = [rng.randrange(n) for _ in range(m)]
            elif kind == 4:    # few residues, many repetitions
                pool = [rng.randrange(n) for _ in range(rng.choice([3, 4, 5, 6]))]
                B = [rng.choice(pool) for _ in range(m)]
            elif kind == 5 and n % 5 == 0:     # elements on the multiples of n/5 and n/25 etc.
                step = rng.choice([q for q in divisors(n) if q < n])
                B = [step * rng.randrange(n // step) for _ in range(m)]
            else:
                B = [rng.randrange(n) for _ in range(m)]
            sh = rng.randrange(n)
            yield [(b + sh) % n for b in B], n
    else:
        raise SystemExit('family?')


count = 0
for B, n in gen():
    if time.time() - t0 > BUDGET:
        print('time budget reached; stopped before the next multiset')
        break
    one(B, n)
    count += 1
    # a moved copy and a copy with one element replaced, now and then
    if rng.random() < 0.25 and time.time() - t0 < BUDGET:
        sh = rng.randrange(n)
        B2 = [(b + sh) % n for b in B]
        if rng.random() < 0.5:
            B2[rng.randrange(len(B2))] = rng.randrange(n)
        one(B2, n)
        count += 1

print('family', FAMILY, 'seed', SEED, ': multisets', count, ' seconds %.1f' % (time.time() - t0))
print(json.dumps(C))
print('pattern (p, j, m): fully live prime powers with n_d > 0 | largest n_d | 2^m Direct | quotient | where')
for key in sorted(best_ratio):
    ndv, dv, Bs, n, d = best_ratio[key]
    print(key, ':', pattern_seen[key], '|', ndv, '|', dv, '|', '%.4f' % (ndv / dv), '|', 'd =', d, 'on Z_%d' % n, Bs)
print('FAILURES:', len(FAILS))
