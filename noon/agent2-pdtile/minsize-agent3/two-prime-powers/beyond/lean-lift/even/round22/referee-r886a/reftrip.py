# Referee's own tests of R866's Lemmas L6, L8 (as Lemma III886 uses them), of Lemma III886 and of Remark L.
# Everything from the definition (exactdef.py): every signing of each class at every divisor.
import sys, time, random, itertools
from collections import Counter
import numpy as np
from exactdef import divisors, v3, bad_masks, three_split, signs

ZC = {8: 70, 6: 20}
OB = {8: 8, 6: 2}
ZB = {8: 24, 6: 8}


class Prof:
    pass


def profile(elems, n):
    m = len(elems)
    divs = [d for d in divisors(n) if d > 1]
    masks = bad_masks(elems, n, divs)
    S = signs(m)
    sums = S.sum(axis=1)
    p = Prof()
    p.elems = tuple(elems)
    p.n = n
    p.m = m
    p.j, p.split, p.classes = three_split(elems, n)
    # signature: bitmask over the divisors > 1
    sig = np.zeros(1 << m, dtype=object)
    lev = [set() for _ in range(1 << m)]
    for i, d in enumerate(divs):
        idx = np.nonzero(masks[d])[0]
        for x in idx:
            sig[x] |= (1 << i)
            lev[x].add(v3(d))
    p.divs = divs
    p.sig = sig
    p.sums = sums
    # O: bad outside sum 0
    p.O = [(x, lev[x]) for x in range(1 << m) if sums[x] != 0 and sig[x] != 0]
    p.one_level = all(len(l) == 1 for (_, l) in p.O)
    p.o = Counter()
    for (_, l) in p.O:
        for v in l:
            p.o[v] += 1
    p.Olevels = sorted(p.o)
    # sum-0 signings: the exponents at which they are bad (divisors > 1)
    p.zlev = [lev[x] for x in range(1 << m) if sums[x] == 0]
    p.z = Counter()
    for l in p.zlev:
        for v in l:
            p.z[v] += 1
    p.groups = Counter()
    for x in range(1 << m):
        if sig[x] != 0:
            p.groups[(sig[x], bool(sums[x] == 0))] += 1
    return p


def zge(p, v0):
    return sum(1 for l in p.zlev if any(v >= v0 for v in l))


def sub_split_level(cls, n):
    j, sp, _ = three_split(cls, n)
    return j


def check_class(p, stats):
    """assert Lemmas L6 / L8 (with K6 / S8 by 3-split) for the class; raise AssertionError on failure."""
    m, j, sp = p.m, p.j, p.split
    nO = len(p.O)
    key = (m, sp)
    stats['classes'][key] += 1
    if nO:
        stats['withO'][key] += 1
    assert p.one_level, ("a signing of O with two levels", p.elems, p.n)
    assert nO <= OB[m], ("|O| too large", p.elems, p.n, nO)
    if j is None:
        assert nO == 0, ("O nonempty without a split", p.elems, p.n)
        return
    assert all(v >= j for v in p.Olevels), ("level below the split level", p.elems, p.n)
    if nO:
        mC = p.Olevels[0]
        zz = zge(p, mC)
        assert zz <= ZB[m], ("sum-0 signings from the first level on", p.elems, p.n, zz)
        stats['maxz'][key] = max(stats['maxz'][key], zz)
        stats['maxO'][key] = max(stats['maxO'][key], nO)
        if len(p.Olevels) > 1:
            stats['twolevels'][key] += 1
    zj = zge(p, j)
    stats['maxzj'][key] = max(stats['maxzj'][key], zj)
    if m == 6:
        if sp in [(6,), (5, 1), (3, 2, 1), (4, 2)]:
            assert nO == 0, (p.elems, p.n)
        if sp in [(5, 1), (3, 2, 1)]:
            assert zj == 0, (p.elems, p.n)
        if sp == (4, 2):
            assert zj <= 12
        if nO:
            assert len(p.Olevels) == 1
            assert zj <= 8, ("L6: 8 from the split level on", p.elems, p.n, zj)
            b = p.Olevels[0]
            if sp in [(2, 2, 2), (4, 1, 1)]:
                assert b == j, (p.elems, p.n)
            if sp == (4, 1, 1):
                assert zj == 0
            if sp == (3, 3):
                jj = [sub_split_level(c, p.n) for c in p.classes]
                assert jj[0] == jj[1] == b and b > j, (p.elems, p.n)
                assert zj <= 2
    if m == 8:
        if sp in [(8,), (7, 1), (4, 4), (5, 2, 1)]:
            assert nO == 0, (p.elems, p.n)
        if sp == (4, 2, 2):
            assert all(v == j for v in p.Olevels)
            assert zj <= 24
        if sp == (6, 2):
            assert nO <= 4
            assert zj <= 40
            if nO:
                assert len(p.Olevels) == 1 and p.Olevels[0] > j
                assert zge(p, p.Olevels[0]) <= 16, (p.elems, p.n)
        if sp == (5, 3):
            assert zj <= 6, (p.elems, p.n, zj)
            if nO:
                T = [c for c in p.classes if len(c) == 3][0]
                assert p.Olevels == [sub_split_level(T, p.n)], (p.elems, p.n)
        if sp == (6, 1, 1):
            assert all(v == j for v in p.Olevels)
            assert zj == 0, (p.elems, p.n, zj)          # Remark L5 (L8 has "at most 8")
        if sp == (4, 3, 1):
            assert all(v == j for v in p.Olevels)
            assert nO <= 6 and zj == 0, (p.elems, p.n, nO, zj)
        if sp == (3, 3, 2):
            assert zj <= 4, (p.elems, p.n)
            assert p.o.get(j, 0) <= 2
            others = [v for v in p.Olevels if v != j]
            if others:
                jj = [sub_split_level(c, p.n) for c in p.classes if len(c) == 3]
                assert len(others) == 1 and jj[0] == jj[1] == others[0], (p.elems, p.n)
                assert p.o[others[0]] <= 4


def Gval(levels):
    """levels: list of three entries (m, a) with a the level or None (class without O); m the size."""
    tot = 0
    for v in sorted(set(a for (_, a) in levels if a is not None)):
        pp = 1
        qq = 1
        for (m, a) in levels:
            if a is None:
                zeta, o = ZC[m], 0
            else:
                zeta = ZC[m] if v < a else ZB[m]
                o = OB[m] if v == a else 0
            pp *= (o + zeta)
            qq *= zeta
        tot += pp - qq
    return tot


def triple_count(p1, p2, p3):
    tot = 0
    for (s1, f1), c1 in p1.groups.items():
        for (s2, f2), c2 in p2.groups.items():
            s12 = s1 & s2
            if not s12:
                continue
            for (s3, f3), c3 in p3.groups.items():
                if (s12 & s3) and not (f1 and f2 and f3):
                    tot += c1 * c2 * c3
    return tot


def triple_bounds(ps):
    """F from the exact profiles; the largest G over the own levels of each class; number of exponents."""
    allv = sorted(set().union(*[set(p.o) | set(p.z) for p in ps]))
    F = 0
    for v in allv:
        a = 1
        b = 1
        for p in ps:
            a *= p.o.get(v, 0) + p.z.get(v, 0)
            b *= p.z.get(v, 0)
        F += a - b
    choices = [[(p.m, a) for a in p.Olevels] if p.Olevels else [(p.m, None)] for p in ps]
    Gm = max(Gval(list(c)) for c in itertools.product(*choices))
    E = len(set().union(*[set(p.Olevels) for p in ps]))
    return F, Gm, E


def check_triple(ps, stats, tag='rand'):
    cnt = triple_count(*ps)
    F, Gm, E = triple_bounds(ps)
    assert cnt <= F, ("count above the formula from exact profiles", [p.elems for p in ps], ps[0].n, cnt, F)
    assert cnt <= 16192, ("LEMMA III886 FAILS", [p.elems for p in ps], ps[0].n, cnt)
    assert cnt <= Gm, ("count above G of the order", [p.elems for p in ps], ps[0].n, cnt, Gm)
    if E <= 1:
        assert cnt <= 11200, ("Remark L: one exponent", [p.elems for p in ps], ps[0].n, cnt)
    if E == 2:
        assert cnt <= 15040, ("Remark L: two exponents", [p.elems for p in ps], ps[0].n, cnt)
    if cnt > 16096:
        # the referee's Proposition R1: both classes of eight (4,2,2) at different split levels,
        # O(K) not empty, at a level above both
        stats['above16096'][tag] += 1
        assert ps[0].split == (4, 2, 2) and ps[1].split == (4, 2, 2), ("R1 fails: 3-splits", [p.elems for p in ps], ps[0].n)
        assert ps[0].j != ps[1].j, ("R1 fails: equal levels", [p.elems for p in ps], ps[0].n)
        assert ps[2].Olevels and ps[2].Olevels[0] > max(ps[0].j, ps[1].j), ("R1 fails: K", [p.elems for p in ps], ps[0].n)
        stats['above_values'][cnt] += 1
    if cnt == 16096:
        stats['at16096'][tag] += 1
    # the referee's formula R2: both classes of eight (4,2,2) at levels a < a', O(K) at one level b > a',
    # K in one class modulo 3^a':  count <= 11200 + 160 z_C(a') + 2 z_C(b) z_C'(b), with equality for K of
    # 3-split (2,2,2) or (3,3); z_X(v) = the signings of X of sum 0 that are bad at 3^v; each z is 0, 16 or 24
    if ps[0].split == (4, 2, 2) and ps[1].split == (4, 2, 2) and ps[0].j != ps[1].j and len(ps[2].Olevels) == 1:
        lo, hi = (ps[0], ps[1]) if ps[0].j < ps[1].j else (ps[1], ps[0])
        K = ps[2]
        b = K.Olevels[0]
        if b > hi.j and (K.j is not None and K.j > hi.j):
            def zat(p, v):
                i = p.divs.index(3 ** v)
                return sum(1 for x in range(1 << p.m) if p.sums[x] == 0 and (p.sig[x] >> i) & 1)
            z1, z2, z3 = zat(lo, hi.j), zat(lo, b), zat(hi, b)
            assert z1 in (0, 16, 24) and z2 in (0, 16, 24) and z3 in (0, 16, 24), ("R2: z", [p.elems for p in ps], ps[0].n)
            val = 11200 + 160 * z1 + 2 * z2 * z3
            assert cnt <= val, ("R2 fails: count above the formula", [p.elems for p in ps], ps[0].n, cnt, val)
            stats['R2'][K.split] += 1
            if K.split in [(2, 2, 2), (3, 3)]:
                assert cnt == val, ("R2 fails: no equality", [p.elems for p in ps], ps[0].n, cnt, val)
            else:
                # K of 3-split (4,1,1): the least divisor d* at which O(K) is bad divides every such divisor,
                # and count = 11200 + 160 z_C(3^a') + 2 z_C(d*) z_C'(d*)
                assert K.split == (4, 1, 1), ("R2: K", K.elems, K.n)
                x0 = K.O[0][0]
                ds = [d for i, d in enumerate(K.divs) if (K.sig[x0] >> i) & 1]
                dmin = min(ds)
                assert all(d % dmin == 0 for d in ds), ("R2: no least divisor", K.elems, K.n, ds)
                assert all(sorted(d for i, d in enumerate(K.divs) if (K.sig[x] >> i) & 1) == sorted(ds) for (x, _) in K.O)

                def zd(p, d):
                    i = p.divs.index(d)
                    return sum(1 for x in range(1 << p.m) if p.sums[x] == 0 and (p.sig[x] >> i) & 1)
                y2, y3 = zd(lo, dmin), zd(hi, dmin)
                assert y2 in (0, 16, 24) and y3 in (0, 16, 24)
                val2 = 11200 + 160 * z1 + 2 * y2 * y3
                assert cnt == val2, ("R2 fails for (4,1,1)", [p.elems for p in ps], ps[0].n, cnt, val2)
                if cnt == val:
                    stats['R2eq'][K.split] += 1
            stats['R2values'][cnt] += 1
    stats['triples'][tag] += 1
    stats['byE'][E] += 1
    if cnt > stats['maxE'][E]:
        stats['maxE'][E] = cnt
        stats['argE'][E] = ([p.elems for p in ps], ps[0].n)
    if cnt == Gm and cnt > 0:
        stats['metG'][tag] += 1
    return cnt, F, Gm, E


# ---------------------------------------------------------------- generators

def crt(res, mods):
    n = 1
    for q in mods:
        n *= q
    x = 0
    for r, q in zip(res, mods):
        nq = n // q
        x += r * nq * pow(nq, -1, q)
    return x % n


SPLITS = {8: [(4, 2, 2), (6, 2), (5, 3), (6, 1, 1), (4, 3, 1), (3, 3, 2), (7, 1), (4, 4), (5, 2, 1), (8,)],
          6: [(2, 2, 2), (4, 1, 1), (3, 3), (4, 2), (5, 1), (3, 2, 1), (6,)]}
WEIGHT = {8: [8, 4, 3, 2, 2, 4, 1, 1, 1, 1], 6: [6, 3, 3, 2, 1, 1, 1]}


def tails3(size, k, j, rng, depth=0):
    """residues modulo 3^k for `size` elements that agree below level j (digits 0..j-1 fixed to 0 here);
    structured at random above."""
    if j >= k:
        return [0] * size
    mode = rng.random()
    if size == 1 or mode < 0.35:
        # all equal at this digit, go on
        dgt = rng.randrange(3)
        return [dgt * 3 ** j + t for t in tails3(size, k, j + 1, rng)]
    # split at this digit into random parts
    digs = [rng.randrange(3) for _ in range(size)]
    if mode < 0.6 and size >= 3:
        digs = [i % 3 for i in range(size)]
        rng.shuffle(digs)
    out = [0] * size
    for dgt in range(3):
        ids = [i for i in range(size) if digs[i] == dgt]
        if ids:
            sub = tails3(len(ids), k, j + 1, rng)
            for i, t in zip(ids, sub):
                out[i] = dgt * 3 ** j + t
    return out


def gen3(m, k, rng, pairs=False):
    """residues modulo 3^k of a class of m elements: a chosen split at a chosen level."""
    if pairs:
        if rng.random() < 0.3:
            half = tails3(m // 2, k, rng.randrange(0, k), rng)
            return half + half
    sp = rng.choices(SPLITS[m], WEIGHT[m])[0]
    if len(sp) == 1:
        j = k + 1
    else:
        j = rng.randrange(1, k + 1)
    base = rng.randrange(3 ** min(j - 1, k)) if j > 1 else 0
    out = []
    if j > k:
        x = rng.randrange(3 ** k)
        return [x] * m
    digs = [0, 1, 2]
    rng.shuffle(digs)
    for part, dgt in zip(sp, digs):
        if pairs and part % 2 == 0 and rng.random() < 0.7:
            sub = tails3(part // 2, k, j, rng)
            sub = sub + sub
        elif rng.random() < 0.4:
            sub = [tails3(1, k, j, rng)[0]] * part
        else:
            sub = tails3(part, k, j, rng)
        out += [base + dgt * 3 ** (j - 1) + t for t in sub]
    return out


def genq(m, q, rng):
    r = rng.random()
    if r < 0.4:
        x = rng.randrange(q)
        return [x] * m
    if r < 0.6:
        pool = [rng.randrange(q) for _ in range(rng.randrange(2, 4))]
        return [rng.choice(pool) for _ in range(m)]
    if r < 0.8:
        # runs of a coset of the subgroup of order p (p the prime of q)
        p = 5 if q % 5 == 0 else 7
        step = q // p
        start = rng.randrange(q)
        cos = [(start + i * step) % q for i in range(p)]
        out = [cos[i % p] for i in range(m)]
        if rng.random() < 0.5:
            out = [rng.choice(cos) for _ in range(m)]
        rng.shuffle(out)
        return out
    return [rng.randrange(q) for _ in range(m)]


def rainbow(r3, k, q, rng):
    """residues modulo q by the 3-classes at the split level: the largest class takes the members of a coset
    of order p in turn, every other class starts at 0, at the first member that the largest class leaves free,
    or at random, and either goes on in turn or stays on one member."""
    m = len(r3)
    p = 5 if q % 5 == 0 else 7
    step = q // p
    start = rng.randrange(q)
    cos = [(start + i * step) % q for i in range(p)]
    j = None
    for jj in range(1, k + 1):
        if len(set(x % 3 ** jj for x in r3)) > 1:
            j = jj
            break
    if j is None:
        return [cos[i % p] for i in range(m)]
    cl = {}
    for i, x in enumerate(r3):
        cl.setdefault(x % 3 ** j, []).append(i)
    groups = sorted(cl.values(), key=len, reverse=True)
    out = [0] * m
    big = len(groups[0])
    for g, ids in enumerate(groups):
        if g == 0:
            off, inc = 0, 1
            if rng.random() < 0.15:
                inc = 0
        else:
            off = rng.choice([0, big % p, big % p, rng.randrange(p)])
            inc = rng.choice([0, 1])
        for t, i in enumerate(ids):
            out[i] = cos[(off + inc * t) % p]
    return out


def gen_class(m, k, qs, rng):
    mods = [3 ** k] + list(qs)
    r3 = gen3(m, k, rng, pairs=(rng.random() < 0.4))
    rq = [genq(m, q, rng) for q in qs]
    if qs and rng.random() < 0.45:
        t = rng.randrange(len(qs))
        rq[t] = rainbow(r3, k, qs[t], rng)
        if rng.random() < 0.7:
            for u in range(len(qs)):
                if u != t:
                    rq[u] = [rng.randrange(qs[u])] * m
        return sorted(crt([r3[i]] + [rq[u][i] for u in range(len(qs))], mods) for i in range(m))
    if qs and rng.random() < 0.3:
        # tie the other primes to the 3-part: equal 3-residue -> equal other residues
        seen = {}
        for i in range(m):
            keyv = r3[i]
            if keyv in seen and rng.random() < 0.8:
                for t in range(len(qs)):
                    rq[t][i] = rq[t][seen[keyv]]
            seen.setdefault(keyv, i)
    return sorted(crt([r3[i]] + [rq[t][i] for t in range(len(qs))], mods) for i in range(m))


MODS = [(2, ()), (3, ()), (4, ()), (5, ()), (1, (5,)), (2, (5,)), (3, (5,)), (4, (5,)), (1, (7,)), (2, (7,)),
        (3, (7,)), (4, (7,)), (1, (5, 7)), (2, (5, 7)), (3, (5, 7)), (2, (25,)), (3, (25,)), (1, (25,)), (1, (25, 7))]


def new_stats():
    return dict(classes=Counter(), withO=Counter(), maxz=Counter(), maxO=Counter(), maxzj=Counter(),
                twolevels=Counter(), triples=Counter(), byE=Counter(), maxE=Counter(), argE={}, metG=Counter(),
                above16096=Counter(), above_values=Counter(), at16096=Counter(),
                R2=Counter(), R2eq=Counter(), R2values=Counter())


def print_stats(stats):
    print("classes by (size, 3-split): number, with O nonempty, largest |O|, largest sum-0 from the first level on,"
          " largest sum-0 from the split level on, with two levels")
    for key in sorted(stats['classes']):
        print("   ", key, stats['classes'][key], stats['withO'][key], stats['maxO'][key], stats['maxz'][key],
              stats['maxzj'][key], stats['twolevels'][key])
    print("total classes:", sum(stats['classes'].values()))
    print("triples counted:", dict(stats['triples']), " by number of exponents:", dict(sorted(stats['byE'].items())))
    print("largest count by number of exponents:", dict(sorted(stats['maxE'].items())))
    for E in sorted(stats['argE']):
        print("   E =", E, "at", stats['argE'][E])
    print("triples whose count equals the largest G of their levels:", dict(stats['metG']))
    print("triples with more than 16096 (Proposition R1 asserted for each):", dict(stats['above16096']),
          " their counts:", dict(sorted(stats['above_values'].items())), " with exactly 16096:", dict(stats['at16096']))
    print("triples in the setting of the referee's formula R2, by the 3-split of K (inequality asserted; equality asserted"
          " for (2,2,2) and (3,3)):", dict(stats['R2']), "; with equality among the other K:", dict(stats['R2eq']))
    print("   the counts in that setting:", dict(sorted(stats['R2values'].items())))


def built(stats):
    """the 13 weak orders, built from pairs of equal elements, on several moduli; count == G asserted."""
    print("== built triples")
    C8 = [0, 0, 0, 0, 1, 1, 2, 2]
    K6 = [0, 0, 1, 1, 2, 2]
    res = Counter()
    for (k, qs) in [(3, ()), (4, ()), (5, ()), (3, (5,)), (3, (7,)), (3, (5, 7)), (4, (5,)), (3, (25,))]:
        n = 3 ** k
        for q in qs:
            n *= q
        mult = n // 3 ** k
        for a in itertools.product(range(1, 4), repeat=3):
            ps = []
            for (base, aa) in zip((C8, C8, K6), a):
                el = [(mult * x * 3 ** (aa - 1)) % n for x in base]
                ps.append(profile(el, n))
            for p in ps:
                check_class(p, stats)
            cnt, F, Gm, E = check_triple(ps, stats, tag='built')
            g = Gval([(8, a[0]), (8, a[1]), (6, a[2])])
            assert cnt == g == Gm, (a, n, cnt, g, Gm)
            vals = sorted(set(a))
            res[(n, tuple(vals.index(x) for x in a))] = cnt
    by_order = {}
    for (n, r), c in res.items():
        by_order.setdefault(r, set()).add(c)
    for r in sorted(by_order):
        print("   order (ranks of C, C', K):", r, " counts on the 8 moduli:", sorted(by_order[r]))
    print("   built triples in all:", len(res), "on moduli 27, 81, 243, 135, 189, 945, 405, 675 (27 level triples each)")
    # classes without O: six equal elements, eight equal elements
    for (k, n) in [(2, 9), (3, 27), (2, 45)]:
        mult = n // 3 ** k
        p1 = profile([(mult * x) % n for x in C8], n)
        p2 = profile([(mult * 3 * x) % n for x in C8], n)
        p3 = profile([0] * 6, n)
        cnt, F, Gm, E = check_triple([p1, p2, p3], stats, tag='built')
        print("   n = %d: C at level 1, C' at level 2, K six equal elements: count %d (two exponents)" % (n, cnt))
        assert cnt == 15040
        p2 = profile([0] * 8, n)
        cnt, F, Gm, E = check_triple([p1, p2, p3], stats, tag='built')
        print("   n = %d: C at level 1, C' eight equal, K six equal: count %d (one exponent)" % (n, cnt))
        assert cnt == 11200


def main():
    mode = sys.argv[1]
    seed = int(sys.argv[2])
    secs = float(sys.argv[3])
    rng = random.Random(seed)
    stats = new_stats()
    t0 = time.time()
    if mode == 'built':
        built(stats)
    elif mode == 'classes':
        cnt = 0
        while time.time() - t0 < secs:
            k, qs = rng.choice(MODS)
            n = 3 ** k
            for q in qs:
                n *= q
            if n > 2100:
                continue
            m = rng.choice([6, 8, 8])
            el = gen_class(m, k, qs, rng)
            p = profile(el, n)
            check_class(p, stats)
            cnt += 1
    elif mode == 'triples':
        skipped = 0
        while time.time() - t0 < secs:
            k, qs = rng.choice(MODS)
            n = 3 ** k
            for q in qs:
                n *= q
            if n > 2100:
                continue
            if k >= 3 and rng.random() < 0.3:
                # near the extremal shape: three classes of pairs at three different levels, in a random order,
                # the pairs given residues modulo the other primes, and up to two elements moved
                mult = n // 3 ** k
                lev = rng.sample(range(1, k + 1), 3)
                cl = []
                for base, lv in zip(([0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 1, 1, 2, 2]), lev):
                    el = [(mult * x * 3 ** (lv - 1)) % n for x in base]
                    if rng.random() < 0.5:
                        mp = {x: (x + 3 ** k * rng.randrange(mult)) % n for x in set(el)}
                        el = [mp[x] for x in el]
                    if rng.random() < 0.5:
                        i = rng.randrange(len(el))
                        el[i] = (el[i] + rng.choice([n // 3, n // 9, n // 27, 3 ** k, rng.randrange(n)])) % n
                    if rng.random() < 0.2:
                        el[rng.randrange(len(el))] = rng.randrange(n)
                    cl.append(el)
                ps = [profile(c, n) for c in cl]
            else:
                ps = [profile(gen_class(m, k, qs, rng), n) for m in (8, 8, 6)]
            for p in ps:
                check_class(p, stats)
            if not any(p.O for p in ps):
                skipped += 1
                continue
            check_triple(ps, stats)
        print("triples with all three O empty (not counted):", skipped)
    print("mode", mode, "seed", seed, "seconds %.0f" % (time.time() - t0))
    print_stats(stats)
    print("ALL ASSERTIONS HELD")


if __name__ == '__main__':
    main()
