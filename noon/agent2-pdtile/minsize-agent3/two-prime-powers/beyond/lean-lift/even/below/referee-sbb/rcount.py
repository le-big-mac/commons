# Referee's exact counts: every signing, every divisor of the part of n prime to 3; "bad at d" is decided exactly
# (the polynomial of the signed class sums is reduced modulo the cyclotomic polynomial Phi_d in integer arithmetic).
# Against each bound of Lemmas 2, 3 (c), 3 (d), 4 (a), (b), (c) of the text sb, at each fully live divisor.
import sys, random, time
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from math import comb
import numpy as np
import rlib as L

T0 = time.time()


def factor(n):
    f, p = {}, 2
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
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


_CY = {}


def cyclo(d):
    """coefficients of Phi_d, low to high"""
    if d in _CY:
        return _CY[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            den = cyclo(e)
            q = [0] * (len(num) - len(den) + 1)
            num = num[:]
            for i in range(len(q) - 1, -1, -1):
                q[i] = num[i + len(den) - 1]          # den is monic
                if q[i]:
                    for j, dj in enumerate(den):
                        num[i + j] -= q[i] * dj
            assert not any(num), 'division not exact'
            num = q
    _CY[d] = num
    return num


_RED = {}


def red(d):
    """integer matrix d x phi(d): row x = X^x modulo Phi_d"""
    if d in _RED:
        return _RED[d]
    ph = cyclo(d)
    f = len(ph) - 1
    rows, r = [], [1] + [0] * (f - 1)
    for x in range(d):
        rows.append(r)
        new = [0] + r
        lead = new[f]
        new = new[:f]
        if lead:
            new = [a - lead * b for a, b in zip(new, ph[:f])]
        r = new
    # X^d = 1 modulo Phi_d
    assert r == [1] + [0] * (f - 1)
    M = np.array(rows, dtype=np.int64)
    _RED[d] = M
    return M


_S = {}


def signs(m):
    if m not in _S:
        i = np.arange(2 ** m, dtype=np.int64)
        _S[m] = np.stack([1 - 2 * ((i >> j) & 1) for j in range(m)], axis=1).astype(np.int32)
    return _S[m]


def bad_set(B, d):
    """boolean array over all signings: bad at d, exactly"""
    m = len(B)
    S = signs(m)
    Mb = red(d)[[b % d for b in B]]                       # m x phi
    assert int(np.abs(Mb).sum(axis=0).max()) < 2 ** 30
    Mb = Mb.astype(np.int32)
    cols = [j for j in range(Mb.shape[1]) if Mb[:, j].any()]
    cols.sort(key=lambda j: -int(np.count_nonzero(Mb[:, j])))
    idx = None
    for t, j in enumerate(cols):
        if idx is None:
            v = S @ Mb[:, j]
            idx = np.nonzero(v == 0)[0]
        elif len(idx) <= 4096:
            rest = cols[t:]
            v = S[idx] @ Mb[:, rest]
            idx = idx[~v.any(axis=1)]
            break
        else:
            v = S[idx] @ Mb[:, j]
            idx = idx[v == 0]
        if len(idx) == 0:
            break
    out = np.zeros(2 ** m, dtype=bool)
    if idx is None:
        out[:] = True
    else:
        out[idx] = True
    return out


def structure(B, n, d):
    """from the words of part 1 of the text: cells, p-full, fully live, live levels, ranks, pattern, k, N_d, h_d"""
    fd = factor(d)
    g = 1
    for p in fd:
        g *= p
    d0 = d // g
    cells = defaultdict(Counter)
    for b in B:
        bd = b % d
        cc = bd % d0
        y = (bd - cc) // d0
        cells[cc][y] += 1
    k = len(cells)
    full = {p: any(len({y % p for y in cell}) == p for cell in cells.values()) for p in fd}
    fully = all(full.values())
    classes = Counter(b % d for b in B)
    info = dict(k=k, N=len(classes), h=max(classes.values()), g=g, fully=fully, cells=cells)
    if fully:
        pat = []
        for p, e in sorted(fd.items()):
            live = []
            for i in range(1, factor(n)[p] + 1):
                sub = defaultdict(set)
                for b in B:
                    sub[b % p ** (i - 1)].add(b % p ** i)
                if any(len(v) == p for v in sub.values()):
                    live.append(i)
            assert e in live, ('the level of a fully live d is not live', n, d, p)
            pat.append((p, live.index(e) + 1))
        info['pat'] = tuple(pat)
    return info


def five_formula(cells):
    """pattern 5: the number of signings with all cells flat and not all values 0 (integers): prod A_c - prod B_c"""
    PA, PB = 1, 1
    for cell in cells.values():
        sizes = sorted(cell.values(), reverse=True)
        Bc = 1
        for nn in sizes:
            Bc *= comb(nn, nn // 2) if nn % 2 == 0 else 0
        Ac = L.prodsum(tuple(sizes), True) if len(sizes) == 5 else Bc
        PA *= Ac
        PB *= Bc
    return PA - PB


BOUNDS = ['Lemma 2', 'Lemma 3 (c)', 'Lemma 3 (d)', 'Lemma 4 (a)', 'Lemma 4 (b)', 'Lemma 4 (c)']
stat = {b: dict(cases=0, signing=0, ratio=Fr(0), arg=None) for b in BOUNDS}
bypat = defaultdict(lambda: dict(cases=0, signing=0, ratio={b: Fr(0) for b in BOUNDS}))
bysize = defaultdict(lambda: dict(multisets=0, withN=0, pairs=0, pairs_signing=0, maxN=0))
viol = []
least = Counter()
other = Counter()
sumratio = [Fr(0), None]
k_seen = Counter()


_TS = {}


def process(n, B, tag=''):
    m = len(B)
    assert m % 2 == 0 and n % 2 == 1
    Lp = n
    while Lp % 3 == 0:
        Lp //= 3
    ds = divisors(Lp)
    bad = {d: bad_set(B, d) for d in ds}
    Nprime = np.zeros(2 ** m, dtype=bool)
    for d in ds:
        if d > 1:
            Nprime |= bad[d]
    Nprime &= ~bad[1]
    nN = int(Nprime.sum())
    assert nN % 2 == 0
    bysize[m]['multisets'] += 1
    bysize[m]['withN'] += nN > 0
    bysize[m]['maxN'] = max(bysize[m]['maxN'], nN)
    covered = np.zeros(2 ** m, dtype=bool)
    total, pats, res, sumbound = 0, {}, [], Fr(0)
    for d in ds:
        if d == 1:
            continue
        lower = np.zeros(2 ** m, dtype=bool)
        for p in factor(d):
            lower |= bad[d // p]
        Ad = int((bad[d] & ~lower).sum())
        st = structure(B, n, d)
        if not st['fully']:
            other['divisors not fully live'] += 1
            if Ad != 0:
                viol.append(('a signing new at a divisor that is not fully live', n, sorted(B), d, Ad))
            continue
        proper = np.zeros(2 ** m, dtype=bool)
        for e in ds:
            if e < d and d % e == 0:
                proper |= bad[e]
        covered |= bad[d] & ~proper
        pat, k, N, h, g = st['pat'], st['k'], st['N'], st['h'], st['g']
        if pat in pats:
            viol.append(('two fully live divisors with one pattern', n, sorted(B), d, pats[pat]))
        pats[pat] = d
        G, P = L.Gof(pat), L.Pof(pat)
        if not (k >= G and k - 1 + P <= N <= k * g and h >= L.ceildiv(m, N)):
            viol.append(('(T5) or Lemma 3 (a)', n, sorted(B), d, pat, k, N, h))
        total += Ad
        b1, b2, b3 = L.three(m, pat, k, N, hsize=h)
        bs = {'Lemma 2': b1, 'Lemma 3 (c)': b2, 'Lemma 3 (d)': b3}
        if pat == ((5, 1),):
            ff = five_formula(st['cells'])
            if ff != Ad:
                viol.append(('pattern 5: count is not prod A - prod B', n, sorted(B), d, Ad, ff))
            other['pattern 5: count = prod A - prod B checked'] += 1
            k_seen[k] += 1
            if k == 1:
                bs['Lemma 4 (a)'] = Fr(L.F5(m)[0], 2 ** m)
            else:
                bs['Lemma 4 (b)'] = L.L4b(m, k)
                if k == 2:
                    bs['Lemma 4 (c)'] = L.F2(m)[0]
        bypat[pat]['cases'] += 1
        bypat[pat]['signing'] += Ad > 0
        bysize[m]['pairs'] += 1
        bysize[m]['pairs_signing'] += Ad > 0
        share = Fr(Ad, 2 ** m)
        for nm, b in bs.items():
            r = share / b
            stat[nm]['cases'] += 1
            stat[nm]['signing'] += Ad > 0
            if r > stat[nm]['ratio']:
                stat[nm]['ratio'], stat[nm]['arg'] = r, (n, sorted(B), d, pat, k, N, h, Ad)
            if r > bypat[pat]['ratio'][nm]:
                bypat[pat]['ratio'][nm] = r
            if r > 1:
                viol.append(('ABOVE ' + nm, n, sorted(B), d, pat, k, N, h, Ad, float(r)))
        if Ad > 0:
            mn = min(bs.values())
            least[tuple(sorted(nm for nm, b in bs.items() if b == mn))] += 1
        sumbound += min(bs.values())
        res.append((d, pat, k, N, h, Ad, {nm: share / b for nm, b in bs.items()}))
    if (Nprime & ~covered).any():
        viol.append(('a signing of N\' that is at no fully live divisor as a least one', n, sorted(B)))
    if nN > total:
        viol.append(('|N\'| above the sum of the A_d', n, sorted(B), nN, total))
    if sumbound > 0:
        r = Fr(nN, 2 ** m) / sumbound
        if r > sumratio[0]:
            sumratio[0], sumratio[1] = r, (n, sorted(B), nN)
    if m not in _TS:
        _TS[m] = L.tau_star(m)[0]
    if Fr(nN, 2 ** m) > _TS[m]:
        viol.append(('|N\'| above tau*', n, sorted(B), nN))
    return nN, res


# ---------------- families ----------------

def compose(total, parts_, rng, mode):
    """sizes >= 1 of the given number of parts; mode: 'heavy', 'flat', 'rand', 'even', 'odd'"""
    if mode in ('even', 'odd'):
        base = 2 if mode == 'even' else 1
        rest = total - base * parts_
        if rest < 0 or rest % 2:
            return None
        s = [base] * parts_
        heavy = rng.random() < 0.4
        for _ in range(rest // 2):
            s[0 if heavy and rng.random() < 0.8 else rng.randrange(parts_)] += 2
        return s
    if total < parts_:
        return None
    s = [1] * parts_
    rest = total - parts_
    if mode == 'heavy':
        s[0] += rest
    else:
        for _ in range(rest):
            s[rng.randrange(parts_)] += 1
    return s


def lift(Bres, base, n, rng, clean):
    out = []
    memo = {}
    for b in Bres:
        if clean:
            t = memo.setdefault(b, rng.randrange(n // base))
        else:
            t = rng.randrange(n // base)
        out.append((b + base * t) % n)
    return out


def fam_list5(m, rng):
    mode = rng.choice(['even', 'even', 'even', 'odd', 'rand', 'heavy'])
    s = compose(m, 5, rng, mode)
    if s is None:
        s = compose(m, 5, rng, 'even')
    rng.shuffle(s)
    B = [y for y in range(5) for _ in range(s[y])]
    n = rng.choice([5, 5, 25, 35, 55, 65, 125, 175, 385, 15])
    return n, lift(B, 5, n, rng, rng.random() < 0.6)


def fam_cells5(m, rng):
    """several cells at the first live level of 5: classes modulo 5^(i-1) (not a live level below), one full"""
    lev = rng.choice([2, 2, 2, 3])
    if lev == 2:
        k = rng.choice([2, 2, 3, 3, 4])
        cellids = rng.sample(range(5), k)
        d0 = 5
    else:
        # cells are classes modulo 25: no class modulo 5 with five subclasses, not all five classes modulo 5
        k = rng.choice([2, 3, 4, 5, 6])
        pool = [a + 5 * t for a in rng.sample(range(5), rng.choice([1, 2, 3, 4])) for t in rng.sample(range(5), 4)]
        if len(pool) < k:
            k = len(pool)
        cellids = rng.sample(pool, k)
        d0 = 25
    shape = []
    for i, cc in enumerate(cellids):
        q = 5 if i == 0 else rng.choice([1, 1, 2, 3, 4, 5, 5])
        shape.append((cc, rng.sample(range(5), q)))
    ncl = sum(len(ys) for _, ys in shape)
    if ncl > m:
        return None
    mode = rng.choice(['heavy', 'rand', 'rand', 'cellpar', 'cellpar'])
    if mode == 'cellpar':
        # one parity inside each cell
        sizes = []
        for cc, ys in shape:
            base = rng.choice([1, 1, 2])
            sizes.append([base] * len(ys))
        rest = m - sum(sum(x) for x in sizes)
        if rest < 0 or rest % 2:
            return None
        heavy = (rng.randrange(len(shape)), 0) if rng.random() < 0.5 else None
        for _ in range(rest // 2):
            if heavy and rng.random() < 0.8:
                i, j = heavy
            else:
                i = rng.randrange(len(shape))
                j = rng.randrange(len(sizes[i]))
            sizes[i][j] += 2
    else:
        flat = compose(m, ncl, rng, mode)
        rng.shuffle(flat)
        sizes, pos = [], 0
        for cc, ys in shape:
            sizes.append(flat[pos:pos + len(ys)])
            pos += len(ys)
    d = 5 * d0
    B = []
    for (cc, ys), sz in zip(shape, sizes):
        for y, s in zip(ys, sz):
            B += [cc + d0 * y] * s
    n = rng.choice([d, d, d * 7, d * 5]) if d == 25 else rng.choice([d, d, d * 7])
    return n, lift(B, d, n, rng, rng.random() < 0.6)


def fam_25(m, rng):
    """two live levels of 5: all five classes modulo 5, and a class with its five subclasses modulo 25"""
    shape = [(0, list(range(5)))]
    for cc in range(1, 5):
        shape.append((cc, rng.sample(range(5), rng.choice([1, 1, 1, 2, 5, 5]))))
    ncl = sum(len(ys) for _, ys in shape)
    if ncl > m:
        return None
    if rng.random() < 0.7:
        # one parity inside each cell; cells that are not full get even classes
        sizes = [[rng.choice([1, 1, 2]) if len(ys) == 5 else 2] * len(ys) for cc, ys in shape]
        rest = m - sum(sum(x) for x in sizes)
        if rest < 0 or rest % 2:
            return None
        for _ in range(rest // 2):
            i = rng.randrange(5)
            sizes[i][rng.randrange(len(sizes[i]))] += 2
        flat = [x for sz in sizes for x in sz]
    else:
        flat = compose(m, ncl, rng, rng.choice(['heavy', 'rand', 'rand']))
        rng.shuffle(flat)
    B, pos = [], 0
    for cc, ys in shape:
        for y in ys:
            B += [cc + 5 * y] * flat[pos]
            pos += 1
    n = rng.choice([25, 25, 125, 175])
    return n, lift(B, 25, n, rng, rng.random() < 0.6)


def fam_cross(m, rng):
    """cosets of order p and q in Z_pq (a 'cross'), with extras"""
    p, q = rng.choice([(5, 7), (5, 7), (5, 7), (5, 11), (5, 13), (7, 11)])
    n0 = p * q
    a, b = rng.randrange(n0), rng.randrange(n0)
    Cp = [(a + q * t) % n0 for t in range(p)]          # coset of order p
    Cq = [(a + p * t) % n0 for t in range(q)]
    kind = rng.choice(['cross', 'cross', 'union', 'two p', 'p and shifted q'])
    if kind == 'cross':
        B = [x for x in Cp if x != a] + [x for x in Cq if x != a]
    elif kind == 'union':
        B = Cp + Cq
    elif kind == 'two p':
        B = Cp + [(x + b) % n0 for x in Cp] + Cq
    else:
        B = Cp + [(x + b) % n0 for x in Cq]
    if len(B) > m:
        return None
    rest = m - len(B)
    how = rng.choice(['heavy', 'double', 'random', 'pairs'])
    if how == 'heavy':
        B += [rng.choice(B + [rng.randrange(n0)])] * rest
    elif how == 'double':
        B += [rng.choice(B) for _ in range(rest)]
    elif how == 'pairs':
        for _ in range(rest // 2):
            B += [rng.randrange(n0)] * 2
        B += [rng.choice(B)] * (rest % 2)
    else:
        B += [rng.randrange(n0) for _ in range(rest)]
    n = rng.choice([n0, n0, n0 * 5 if p == 5 else n0, n0 * 11 if n0 == 35 else n0])
    return n, lift(B, n0, n, rng, rng.random() < 0.7)


def fam_7(m, rng):
    kind = rng.choice(['list', 'list', 'two cells', 'rand'])
    if kind == 'two cells':
        if m < 14:
            return None
        cellids = rng.sample(range(7), 2)
        B = [cellids[0] + 7 * y for y in range(7)]
        s = compose(m - 7, 7, rng, 'odd') or compose(m - 7, rng.choice([1, 2, 3]), rng, 'rand')
        ys = rng.sample(range(7), len(s))
        for y, sz in zip(ys, s):
            B += [cellids[1] + 7 * y] * sz
        n = rng.choice([49, 49, 245])
        return n, lift(B, 49, n, rng, True)
    s = compose(m, 7, rng, 'even' if kind == 'list' else 'rand')
    if s is None:
        return None
    rng.shuffle(s)
    B = [y for y in range(7) for _ in range(s[y])]
    n = rng.choice([7, 7, 49, 35, 77])
    return n, lift(B, 7, n, rng, rng.random() < 0.6)


def fam_random(m, rng):
    n = rng.choice([25, 35, 55, 175, 385, 125, 49, 245, 75, 15, 105, 65])
    if rng.random() < 0.5:
        half = [rng.randrange(n) for _ in range(m // 2)]
        return n, half + half
    supp = [rng.randrange(n) for _ in range(rng.randrange(5, m + 1))]
    return n, [rng.choice(supp) for _ in range(m)]


FAMS = [('lists modulo 5 (one cell), lifted', fam_list5), ('several cells at the first live level of 5', fam_cells5),
        ('two live levels of 5', fam_25), ('cosets of two primes (crosses) with extras', fam_cross),
        ('lists modulo 7 and two cells of 7', fam_7), ('random and random doubled', fam_random)]


def special(m):
    """the shapes at which the text says its bounds are attained, and their like"""
    out = []
    # five singles beside (m-9, 1, 1, 1, 1) on Z_25
    out.append((25, [0, 5, 10, 15, 20] + [1] * (m - 9) + [6, 11, 16, 21]))
    # three cells: five singles, five singles, and the rest in one class or in (m-14, 1,1,1,1)
    if m >= 16:
        out.append((25, [0, 5, 10, 15, 20] + [1, 6, 11, 16, 21] + [2] * (m - 14) + [7, 12, 17, 22]))
        out.append((25, [0, 5, 10, 15, 20] + [1, 6, 11, 16, 21] + [2] * (m - 10)))
    out.append((25, [0, 5, 10, 15, 20] + [1] * (m - 5)))
    out.append((25, [0, 5, 10, 15, 20] + [1] * (m - 7) + [2] * 2))
    if m >= 12:
        out.append((25, [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] + [1] * (m - 10)))
        out.append((25, [0, 0, 5, 5, 10, 10, 15, 15, 20, 20] + [1] * (m - 12) + [2, 2]))
    # the cross of 5 and 7 with a heavy element or doubled
    cross = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]
    out.append((35, cross + [0] * (m - 10)))
    out.append((35, cross + [7] * (m - 10)))
    out.append((35, cross + [1] * (m - 10)))
    out.append((35, (cross * 2)[:m] if m <= 20 else cross))
    # pattern 25 with singles
    out.append((25, [0, 5, 10, 15, 20, 1, 2, 3, 4] + [1] * (m - 9)))
    out.append((25, [0, 5, 10, 15, 20, 1, 2, 3, 4] + [0] * (m - 9)))
    # five even classes
    for s in L.parts(m, 5, 2, 2):
        out.append((5, [y for y in range(5) for _ in range(s[y])]))
    return [(n, B) for n, B in out if len(B) == m]


def climb(n, B, target, steps, rng, moves_mod):
    """hill climb on one multiset: move single elements; keep if the largest ratio count/bound for the target does not fall"""
    def val(BB):
        nN, res = process(n, BB)
        v = Fr(0)
        for d, pat, k, N, h, Ad, rs in res:
            if target in rs and rs[target] > v:
                v = rs[target]
        return v
    cur = val(B)
    B = list(B)
    for _ in range(steps):
        C = list(B)
        i = rng.randrange(len(C))
        if rng.random() < 0.5:
            C[i] = rng.choice(C)
        else:
            C[i] = rng.randrange(n)
        if rng.random() < 0.3:
            j = rng.randrange(len(C))
            C[j] = rng.choice(C)
        v = val(C)
        if v >= cur:
            B, cur = C, v
    return cur, B


def main():
    seed, reps, limit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    sizes = [int(x) for x in sys.argv[4].split(',')]
    rng = random.Random(seed)
    famcount = defaultdict(lambda: [0, 0])
    print('seed %d, reps %d, sizes %s, time limit %.0f s' % (seed, reps, sizes, limit))
    for m in sizes:
        for n, B in special(m):
            nN, res = process(n, B)
            famcount['special shapes and all lists of five even sizes'][0] += 1
            famcount['special shapes and all lists of five even sizes'][1] += nN > 0
    stop = False
    for rep in range(reps):
        for m in sizes:
            w = {10: 4, 12: 4, 14: 3, 16: 2, 18: 1}.get(m, 1)
            for _ in range(w):
                for name, fam in FAMS:
                    got = fam(m, rng)
                    if got is None:
                        continue
                    n, B = got
                    assert len(B) == m
                    nN, res = process(n, B)
                    famcount[name][0] += 1
                    famcount[name][1] += nN > 0
            if time.time() - T0 > limit:
                stop = True
                break
        if stop:
            print('stopped by the time limit in rep', rep)
            break
    # hill climbs for Lemma 3 (d) and Lemma 4 (b)
    climbs = []
    if len(sys.argv) > 5:
        csteps = int(sys.argv[5])
        for m in [x for x in sizes if x <= 16]:
            two = [0, 5, 10, 15, 20] + [1] * (m - 9) + [6, 11, 16, 21]
            cross = [7, 14, 21, 28, 5, 10, 15, 20, 25, 30]
            seeds = [(25, two, 'Lemma 4 (b)'), (25, two, 'Lemma 3 (d)'), (125, two, 'Lemma 4 (b)'),
                     (35, cross + [0] * (m - 10), 'Lemma 3 (d)'), (35, cross + [7] * (m - 10), 'Lemma 3 (d)'),
                     (35, cross + [7] * (m - 10), 'Lemma 2'), (175, cross + [7] * (m - 10), 'Lemma 3 (d)'),
                     (5, [y for y in range(5) for _ in range(2)] + [0] * (m - 10), 'Lemma 3 (d)')]
            if m >= 12:
                seeds.append((25, [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [2] * (m - 10), 'Lemma 4 (b)'))
                seeds.append((25, [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [2] * (m - 10), 'Lemma 3 (d)'))
            if m >= 16:
                seeds.append((25, [0, 5, 10, 15, 20, 1, 6, 11, 16, 21] + [2] * (m - 14) + [7, 12, 17, 22], 'Lemma 4 (b)'))
                seeds.append((25, [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4] + [0] * (m - 16), 'Lemma 3 (d)'))
            for n, B, target in seeds:
                v, BB = climb(n, B, target, csteps, rng, n)
                climbs.append((m, n, target, float(v), sorted(BB)))
                famcount['multisets met in the hill climbs'][0] += csteps + 1
    print('multisets counted: %d; with N\' not empty: %d' % (sum(v['multisets'] for v in bysize.values()), sum(v['withN'] for v in bysize.values())))
    print('by family (multisets, with N\' not empty; the hill climbs count every multiset they met):')
    for name, (a, b) in famcount.items():
        print('   %-60s %6d %6s' % (name, a, b if 'climb' not in name else '-'))
    print('by size m (multisets, with N\' not empty, pairs of a multiset and a fully live divisor, of them with a signing new at it, largest |N\'|):')
    for m in sorted(bysize):
        v = bysize[m]
        print('   %3d %7d %7d %7d %7d %8d' % (m, v['multisets'], v['withN'], v['pairs'], v['pairs_signing'], v['maxN']))
    print('by bound (pairs at which the bound applies, of them with a signing new at the divisor, largest count/bound, where):')
    for nm in BOUNDS:
        s = stat[nm]
        print('   %-12s %7d %7d   %.6f   %s' % (nm, s['cases'], s['signing'], float(s['ratio']), s['arg']))
    print('by pattern (pairs, with a signing; largest count/bound for Lemma 2, 3 (c), 3 (d), 4 (a), 4 (b), 4 (c)):')
    for pat in sorted(bypat, key=lambda p: -bypat[p]['cases']):
        v = bypat[pat]
        print('   %-26s %6d %6d   %s' % (pat, v['cases'], v['signing'], ' '.join('%.4f' % float(v['ratio'][b]) for b in BOUNDS)))
    print('pattern 5: pairs by the number of cells:', dict(sorted(k_seen.items())))
    print('which bounds are the least at the pairs with a signing:', dict(least))
    print('other:', dict(other))
    print('largest |N\'| / (2^m * sum over the fully live d of the least bound): %.6f at %s' % (float(sumratio[0]), sumratio[1]))
    for c in climbs:
        print('hill climb m = %d on Z_%d for %s: ended at count/bound = %.6f at %s' % c)
    print('VIOLATIONS: %d' % len(viol))
    for v in viol[:40]:
        print('   ', v)
    print('seconds: %.0f' % (time.time() - T0))


if __name__ == '__main__':
    main()
