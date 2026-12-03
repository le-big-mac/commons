# satest20.py -- made from satest.py by mk20.py: the same checks at 20 and 22 elements on small moduli (pairs), where a two-prime divisor with NS holding first has a signing.
# satest.py -- exact counts (every signing, every divisor) against the statements of result.md.
# Usage: satest.py SEED PERCASE MLIST(comma)   ; writes a summary to stdout.
import sys, random, json, time
from fractions import Fraction as F
from math import comb, gcd
import numpy as np
import salib as L

seed, percase = int(sys.argv[1]), int(sys.argv[2])
MS = [int(x) for x in sys.argv[3].split(',')]
rng = random.Random(seed)
RMX = max(MS)
t0 = time.time()


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime_factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def polydiv_exact(num, den):
    num = num[:]
    q = [0] * (len(num) - len(den) + 1)
    for i in range(len(q) - 1, -1, -1):
        q[i] = num[i + len(den) - 1] // den[-1]
        for j, dc in enumerate(den):
            num[i + j] -= q[i] * dc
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


_VEC = {}


def vecs(d):
    """vecs(d)[b] = the coefficients of X^b modulo Phi_d, b = 0..d-1."""
    if d not in _VEC:
        phi = cyclo(d)
        deg = len(phi) - 1
        cur = [0] * deg
        if deg == 0:
            raise ValueError
        cur[0] = 1
        out = []
        for b in range(d):
            out.append(cur[:])
            top = cur[-1]
            nxt = [0] + cur[:-1]
            if top:
                for i in range(deg):
                    nxt[i] -= top * phi[i]
            cur = nxt
        _VEC[d] = np.array(out, dtype=np.int16)
    return _VEC[d]


def allsums(elems, d):
    v = vecs(d)
    arr = np.zeros((1, v.shape[1]), dtype=np.int16)
    for b in elems:
        w = v[b % d]
        arr = np.concatenate([arr + w, arr - w])
    return arr


def bad_arrays(B, divs):
    return {d: ~allsums(B, d).any(axis=1) for d in divs}


def rank_exact(rows):
    rows = [[F(x) for x in r] for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col] / rows[rk][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def rank_components(O, p, q):
    """rk_g(O) = #O - (c - 1), c the number of components of the graph of the places NOT in O
    (rows Z_p, columns Z_q); a place y of Z_pq is (y mod p, y mod q)."""
    par = list(range(p + q))

    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        return a
    occ = set((y % p, y % q) for y in O)
    for i in range(p):
        for x in range(q):
            if (i, x) not in occ:
                a, b = find(i), find(p + x)
                if a != b:
                    par[a] = b
    comps = len(set(find(a) for a in range(p + q)))
    return len(O) - (comps - 1)


def structure(B, d):
    """cells of d for B: dict c -> dict place -> number of elements; g, d0."""
    pf = prime_factors(d)
    g = 1
    for p in pf:
        g *= p
    d0 = d // g
    cells = {}
    for b in B:
        bb = b % d
        cc = bb % d0
        y = ((bb - cc) // d0) % g
        cells.setdefault(cc, {})
        cells[cc][y] = cells[cc].get(y, 0) + 1
    return cells, g, d0, pf


def fully_live(B, d):
    cells, g, d0, pf = structure(B, d)
    for p in pf:
        ok = False
        for cc, pl in cells.items():
            if len(set(y % p for y in pl)) == p:
                ok = True
                break
        if not ok:
            return False
    return True


def live_level(B, p, i):
    groups = {}
    for b in B:
        groups.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
    return any(len(s) == p for s in groups.values())


def pattern(B, d):
    pf = prime_factors(d)
    out = []
    for p in sorted(pf):
        j = sum(1 for i in range(1, pf[p] + 1) if live_level(B, p, i))
        out.append((p, j))
    return tuple(out)


def NSB(B, p, a):
    """in every class of B modulo p^(a-1) the p subclasses modulo p^a hold numbers of one parity"""
    groups = {}
    for b in B:
        gk = b % p ** (a - 1)
        groups.setdefault(gk, [0] * p)
        groups[gk][((b % p ** a) - gk) // p ** (a - 1)] += 1
    return all(len(set(x % 2 for x in cnt)) == 1 for cnt in groups.values())


def cell_ab(counts, p):
    """a = P(flat), b = P(flat with value 0) for a cell with subclass counts (dict t -> n)."""
    ns = [counts.get(t, 0) for t in range(p)]
    R = sum(ns)
    occ = [n for n in ns if n > 0]
    b = 1
    for n in occ:
        b *= L.bino(n, 0)
    b = F(b, 2 ** R)
    if len(occ) < p:
        return b, b
    a = 0
    for u in range(-min(ns), min(ns) + 1):
        t = 1
        for n in ns:
            t *= L.bino(n, u)
        a += t
    return F(a, 2 ** R), b


# ---------------------------------------------------------------- tables of the bounds
PATS = L.patterns_upto(33)
DIR = {}
for p in (5, 7, 11, 13, 17):
    Xint, Aint = L.cell_tables(p, 22)
    if p == 5:
        Xint = [L.x_exact(5, R)[0] if R >= 5 else 0 for R in range(23)]
    DIR[p] = L.direct_tables(Xint, Aint, 22, 11)[0]
NPSTAR = {r['m']: r['npstar'] for r in json.load(open('sanum-10-40.json'))}


def direct_bound(p, j, m):
    G = 1 + (j - 1) * (p - 1)
    return max([DIR[p][k][m] for k in range(G, m // 2 + 1)] + [0])


# ---------------------------------------------------------------- one multiset
stats = {}
fails = []


def stat(key, ratio, info):
    s = stats.setdefault(key, dict(cases=0, largest=F(0), at=None))
    s['cases'] += 1
    if ratio > s['largest']:
        s['largest'] = ratio
        s['at'] = info


def check(name, n, B, do_identity):
    m = len(B)
    two = 2 ** m
    Lp = n
    while Lp % 3 == 0:
        Lp //= 3
    divs = divisors(Lp)
    bad = bad_arrays(B, divs)
    only = {}
    for d in divs:
        if d == 1:
            continue
        o = bad[d].copy()
        for e in divs:
            if e < d and d % e == 0:
                o &= ~bad[e]
        only[d] = o
    union = np.zeros(two, dtype=bool)
    anyb = np.zeros(two, dtype=bool)
    for d in divs:
        if d > 1:
            union |= only[d]
            anyb |= bad[d]
    Nprime = anyb & ~bad[1]
    assert (Nprime == union).all()                      # every signing of N' has a least divisor
    nprime = int(Nprime.sum())
    sum_nd = 0
    sum_bound = F(0)
    info = '%s n=%d B=%s' % (name, n, sorted(B))
    for d in divs:
        if d == 1:
            continue
        nd = int(only[d].sum())
        sum_nd += nd
        if nd == 0:
            continue
        assert fully_live(B, d), ('not fully live', info, d)          # point 1 of the lead
        cells, g, d0, pf = structure(B, d)
        k = len(cells)
        pat = pattern(B, d)
        assert L.G_of(pat) <= k
        classes = {}
        for b in B:
            classes[b % d] = classes.get(b % d, 0) + 1
        h = max(classes.values())
        nocc = len(classes)
        key = 'x'.join('%d^%d' % (p, j) for p, j in pat)
        if len(pf) == 1:
            (p, a), = pf.items()
            j = pat[0][1]
            pa = F(1)
            pb = F(1)
            for cc, pl in cells.items():
                a_c, b_c = cell_ab(pl, p)
                pa *= a_c
                pb *= b_c
            assert int(bad[d].sum()) == pa * two                         # Lemma 1 of quarter/two for B
            assert int((bad[d] & ~bad[1]).sum()) <= (pa - pb) * two
            bd = (pa - pb) * two
            assert nd <= bd, ('S2', info, d)
            stat(key + ' | n_d over 2^m(prod a - prod b) of B', F(nd) / bd, info)
            tb = direct_bound(p, j, m)
            assert nd <= tb, ('direct table', info, d, nd, tb)
            assert nd <= DIR[p][k][m]
            stat(key + ' | n_d over the table Direct(p, j, m)', F(nd, tb), info)
            stat(key + ' | m/(5 h_d) at pattern 5 (above 1: the largest class is below m/5)', F(m, 5 * h), info) if pat == ((5, 1),) else None
            lead = L.c(h) * two * (F(257, 32768) if pat == ((5, 1),) else F(1, 2 ** (k - 1) * 4 ** (p - 2)))
            assert nd <= lead, ('E-degree weight with the class', info, d)
            stat(key + ' | n_d over c_h 2^m (weight of E-degree, E5)', F(nd) / lead, info)
            assert NSB(B, p, a)
            sum_bound += bd
        else:
            primes = sorted(pf)
            E0 = L.Emin(pat, k)
            if len(primes) == 2:
                p, q = primes
                rho = 0
                for cc, pl in cells.items():
                    O = sorted(pl)
                    r1 = rank_components(O, p, q)
                    r2 = rank_exact([list(vecs(g)[y]) for y in O])
                    assert r1 == r2, ('rank formula', info, d, O, r1, r2)
                    assert r1 >= L.rho1_table(p, q)[len(O)]
                    rho += r1
                E = rho - 1
                assert E >= E0 and nocc >= E0 + 1, ('Lemma C / R', info, d)
                bd = L.c(h) * two * F(1, 2 ** E)
                assert nd <= bd, ('S3 rank', info, d)
                stat(key + ' | n_d over c_h 2^(m-E), E by the ranks', F(nd) / bd, info)
                # Lemma A6 with S_c = the min(p-1, #O_c) largest classes of every cell
                a6 = F(two)
                for cc, pl in cells.items():
                    order = sorted(pl, key=lambda y: -pl[y])
                    sc = min(p - 1, len(order))
                    assert rank_exact([list(vecs(g)[y]) for y in order[:sc]]) == sc     # independent
                    a6 *= F(1, 2 ** (rank_components(sorted(pl), p, q) - sc))
                    for y in order[:sc]:
                        a6 *= L.c(pl[y])
                nbd = int(bad[d].sum())
                assert nd <= nbd <= a6, ('A6', info, d)
                stat(key + ' | (bad at d) over the bound of Lemma A6 for this B', F(nbd) / a6, info)
                bd = min(bd, a6)
                tC = L.two_prime_term(pat, m, 'C', True, RMX)[0] * two
                assert nd <= tC, ('table C', info, d)
                stat(key + ' | n_d over the table term (branch NS fails)', F(nd) / tC, info)
                for (pp_, qq_) in ((p, q), (q, p)):
                    a = pf[pp_]
                    if NSB(B, pp_, a):
                        wj = L.c(h) * two * L.W_J(pp_, qq_, k)
                        assert nd <= wj, ('Lemma J', info, d, pp_)
                        stat(key + ' | n_d over c_h 2^m W(k) with NS(%d)' % pp_, F(nd) / wj, info)
                        bd = min(bd, wj)
                        if pp_ == p:
                            tJ = L.two_prime_term(pat, m, 'J', True, RMX)[0] * two
                            assert nd <= tJ, ('table J', info, d)
                            stat(key + ' | n_d over the table term (branch NS holds)', F(nd) / tJ, info)
                    else:
                        assert int(bad[pp_ ** a].sum()) == 0, ('NS fails but bad', info)
                        stat(key + ' | cases with NS(%d) failing' % pp_, F(0), info)
                sum_bound += bd
            else:
                bd = L.c(h) * two * F(1, 2 ** E0)
                assert nd <= bd, ('Lemma C three primes', info, d)
                stat(key + ' | n_d over c_h 2^(m-Emin)', F(nd) / bd, info)
                sum_bound += bd
        if do_identity:
            # Lemma J1 (i) with M = d and the largest class: n_d = sum over eta in M_d of C(h, (h+v)/2)
            x = max(classes, key=lambda z: classes[z])
            Dp = [(b - x) % d for b in B if b % d != x]
            r = len(Dp)
            sub = [e for e in divisors(d)]
            val = {}
            ex = {}
            for e in sub:
                if e == 1:
                    arr = np.zeros((1, 1), dtype=np.int16)
                    for b in Dp:
                        arr = np.concatenate([arr + 1, arr - 1])
                    ex[e] = np.ones(arr.shape[0], dtype=bool)
                    val[e] = -arr[:, 0]
                else:
                    arr = allsums(Dp, e)
                    ex[e] = ~arr[:, 1:].any(axis=1)
                    val[e] = -arr[:, 0]
            Md = ex[d].copy()
            Nd = ex[d].copy()
            for e in sub:
                if e < d:
                    same = ex[e] & (val[e] == val[d])
                    Md &= ~same
                    if (d // e) in pf:
                        Nd &= ~same
            vv = val[d][Md]
            cnt = 0
            for v in np.unique(vv):
                cnt += int((vv == v).sum()) * L.bino(h, int(v))
            assert cnt == nd, ('identity', info, d, cnt, nd)
            par = (val[d] - r) % 2 == 0
            assert nd <= L.M(h) * int((Md & par).sum()) <= L.M(h) * int((Nd & par).sum())
            stat(key + ' | identity n_d = sum over M_d (Lemma J1 (i)); n_d over c_h 2^m P(N_d, parity)',
                 F(nd, L.M(h) * int((Nd & par).sum())), info)
    assert nprime <= sum_nd
    if nprime:
        assert nprime <= sum_bound, ('whole sum of B', info)
        stat('m=%d | N-prime over the sum of the bounds of this B' % m, F(nprime) / sum_bound, info)
        assert nprime <= NPSTAR[m], ('NP*', info, nprime)
        stat('m=%d | N-prime over NP*(m) = %d' % (m, NPSTAR[m]), F(nprime, NPSTAR[m]), info)
    return nprime


# ---------------------------------------------------------------- families
def comp_even(m, parts, lo=2):
    """random composition of m into `parts` even parts >= lo"""
    while True:
        cuts = [lo] * parts
        rest = (m - lo * parts) // 2
        if rest < 0:
            return None
        for _ in range(rest):
            cuts[rng.randrange(parts)] += 2
        return cuts


def lift(res, mod, n, clean):
    """an element of Z_n congruent to res modulo mod"""
    if clean:
        return res % n
    return (res + mod * rng.randrange(n // mod)) % n


def fam_lists(m, n, p, clean):
    c = comp_even(m, p)
    if c is None:
        return None
    B = []
    reps = [lift(i, p, n, True) for i in range(p)]
    for i in range(p):
        for _ in range(c[i]):
            B.append(reps[i] if clean else lift(i, p, n, False))
    return B


def fam_twocells(m, n, p):
    """level 1 of p not live (two classes modulo p), level 2 live: p^2 is the first live level, k = 2"""
    assert n % (p * p) == 0
    kind = rng.choice(['odd-odd', 'even-pair', 'even-even', 'odd-heavy'])
    if kind in ('odd-odd', 'odd-heavy'):
        if m < 2 * p:
            return None
        a = [1] * p
        b = [1] * p
        rest = (m - 2 * p) // 2
        for _ in range(rest):
            t = a if (kind == 'odd-heavy' or rng.random() < 0.5) else b
            t[0 if kind == 'odd-heavy' else rng.randrange(p)] += 2
    elif kind == 'even-pair':
        if m < 2 * p + 2:
            return None
        b = [0] * p
        b[rng.randrange(p)] = 2
        a = comp_even(m - 2, p)
    else:
        if m < 4 * p:
            return None
        ma = 2 * p + 2 * rng.randrange((m - 4 * p) // 2 + 1)
        a = comp_even(ma, p)
        b = comp_even(m - ma, p)
    B = []
    for t in range(p):
        B += [(0 + p * t) % n] * a[t]
        B += [(1 + p * t) % n] * b[t]
    return B


def fam_chain25(m, n):
    """heavy element, level 1 and level 2 of 5 (pairs or singles)"""
    a, b = rng.choice([(1, 1), (2, 2), (2, 1), (1, 2)])
    h = m - 4 * a - 4 * b
    if h < 1:
        return None
    B = [0] * h
    for i in range(1, 5):
        B += [lift(i, 5, n, rng.random() < 0.5)] * a
        B += [(5 * i) % n] * b
    return B


def fam_cross(m, n, p, q):
    """heavy class at 0 with the two subgroups of orders p and q (singles or pairs)"""
    opts = [(a, b) for a in (1, 2) for b in (1, 2) if m - (p - 1) * a - (q - 1) * b >= 0]
    if not opts:
        return None
    a, b = rng.choice(opts)
    h = m - (p - 1) * a - (q - 1) * b
    s = n // (p * q)
    B = [0] * h
    for i in range(1, p):
        B += [(q * i * s) % n] * a
    for j in range(1, q):
        B += [(p * j * s) % n] * b
    return B


def fam_175(m):
    if m != 18:
        return None
    B = [35 * i for i in range(1, 5)] + [25 * j for j in range(1, 7)]
    for i in range(1, 5):
        B += [i, i]
    return B


def fam_random(m, n, doubled):
    if doubled:
        B = []
        for _ in range(m // 2):
            x = rng.randrange(n)
            B += [x, x]
        return B
    return [rng.randrange(n) for _ in range(m)]


def perturb(B, n):
    B = B[:]
    for _ in range(rng.choice([1, 1, 2])):
        B[rng.randrange(len(B))] = rng.randrange(n)
    return B


def shift(B, n):
    """the same multiset moved by a random residue (the heavy class is then not at 0)"""
    x = rng.randrange(n)
    return [(b + x) % n for b in B]


def fam_pairs_cross(m):
    h = m - 20
    B = [0] * h
    for i in range(1, 5):
        B += [7 * i] * 2
    for j in range(1, 7):
        B += [5 * j] * 2
    return B


def fam_pairs_rowcol(m):
    """pairs at the ten places (4, x), x != 6, and (i, 6), i != 4, of Z_5 x Z_7; the rest at the corner"""
    def el(i, x):
        return [y for y in range(35) if y % 5 == i and y % 7 == x][0]
    B = []
    for x in range(6):
        B += [el(4, x)] * 2
    for i in range(4):
        B += [el(i, 6)] * 2
    B += [el(4, 6)] * (m - 20)
    return B


def fam_chain22(m):
    h = m - 16
    B = [0] * h
    for i in range(1, 5):
        B += [i] * 2
        B += [5 * i] * 2
    return B


plan = []
for m in MS:
    plan.append(('pairs: cross 5,7 on Z_35', m, 35, lambda m=m: fam_pairs_cross(m)))
    plan.append(('pairs: row and column without the corner on Z_35', m, 35, lambda m=m: fam_pairs_rowcol(m)))
    plan.append(('pairs: chain for 5 on two levels on Z_25', m, 25, lambda m=m: fam_chain22(m)))
    plan.append(('lists mod 5, clean', m, 5, lambda m=m: fam_lists(m, 5, 5, True)))
    plan.append(('lists mod 5, random lifts', m, 25, lambda m=m: fam_lists(m, 25, 5, False)))
    plan.append(('lists mod 5, random lifts', m, 35, lambda m=m: fam_lists(m, 35, 5, False)))
    plan.append(('lists mod 7', m, 7, lambda m=m: fam_lists(m, 7, 7, True)))
    plan.append(('lists mod 7', m, 35, lambda m=m: fam_lists(m, 35, 7, False)))
    plan.append(('two cells at the first live level of 5', m, 25, lambda m=m: fam_twocells(m, 25, 5)))
    plan.append(('random doubled', m, 35, lambda m=m: fam_random(m, 35, True)))
    plan.append(('random doubled', m, 25, lambda m=m: fam_random(m, 25, True)))

count = 0
fam = {}
for (name, m, n, gen) in plan:
    reps = percase
    for rep in range(reps):
        B = gen()
        if B is None:
            break
        assert len(B) == m
        variants = [B]
        if rep % 2 == 1:
            variants = [shift(B, n)]
        if rep % 3 != 0 and 'random' not in name:
            variants.append(perturb(B, n))
            variants.append(perturb(shift(B, n), n))
        for Bv in variants:
            np_ = check(name, n, Bv, do_identity=(count % 2 == 0))
            count += 1
            f = fam.setdefault(name, [0, 0])
            f[0] += 1
            f[1] += 1 if np_ else 0
    if time.time() - t0 > 780:
        print('TIME LIMIT REACHED at', name, m, n)
        break

print('multisets:', count, ' seconds:', round(time.time() - t0, 1))
for name in fam:
    print('family %-45s multisets %5d  with N-prime nonempty %5d' % (name, fam[name][0], fam[name][1]))
for key in sorted(stats):
    s = stats[key]
    print('%-95s cases %5d  largest %.4f  at %s' % (key, s['cases'], float(s['largest']), s['at']))
print('no assertion failed')
