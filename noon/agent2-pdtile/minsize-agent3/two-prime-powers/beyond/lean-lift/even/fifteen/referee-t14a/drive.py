# Referee's tests of Lemma R14, Lemma N14 and of the statement on twelve elements (point 7).
# usage: drive.py MODE SEED SECONDS [args]
import sys, time, itertools
import numpy as np
sys.path.insert(0, '/home/agent3/lean/lift-check/even/fifteen/referee-t14a')
import rlib
from rlib import check14, crt, EXP5, BND7

T0 = time.time()


def tables(rowsums, ncols):
    """all tables with the given row sums, columns in descending lexicographic order and rows of equal sum
    in descending lexicographic order (every orbit under permutations of the columns and of the rows of equal
    sum has such a table: alternate sorting ends)"""
    nr = len(rowsums)
    same = tuple(rowsums[a] == rowsums[a + 1] for a in range(nr - 1))

    def cols_le(rem, prev):
        def rec(a, tight):
            if a == nr:
                yield ()
                return
            hi = rem[a] if not tight else min(rem[a], prev[a])
            for x in range(hi, -1, -1):
                for rest in rec(a + 1, tight and x == prev[a]):
                    yield (x,) + rest
        return rec(0, prev is not None)

    def rec(c, rem, prev, cols, tie):
        left = ncols - c
        if left == 1:
            col = tuple(rem)
            if prev is not None and col > prev:
                return
            if any(tie[a] and col[a] < col[a + 1] for a in range(nr - 1)):
                return
            yield cols + [col]
            return
        for col in cols_le(rem, prev):
            # the later columns are at most col: look at the first row where col is not 0
            a = 0
            ok = True
            while a < nr and col[a] == 0:
                if rem[a]:
                    ok = False
                    break
                a += 1
            if not ok:
                continue
            if a < nr and rem[a] - col[a] > col[a] * (left - 1):
                continue
            if any(tie[t] and col[t] < col[t + 1] for t in range(nr - 1)):
                continue
            newtie = tuple(tie[t] and col[t] == col[t + 1] for t in range(nr - 1))
            yield from rec(c + 1, tuple(r - x for r, x in zip(rem, col)), col, cols + [col], newtie)

    yield from rec(0, tuple(rowsums), None, [], same)


def table_to_multiset(cols, p=5, q=7):
    B = []
    for c, col in enumerate(cols):
        for a, k in enumerate(col):
            B += [crt((a, c), (p, q))] * k
    return sorted(B)


def partitions(n, k, mx=None):
    """partitions of n into exactly k parts >= 0, descending"""
    if mx is None:
        mx = n
    if k == 1:
        if n <= mx:
            yield (n,)
        return
    for x in range(min(n, mx), -1, -1):
        if x * k < n:
            break
        for rest in partitions(n - x, k - 1, x):
            yield (x,) + rest


class Stats:
    def __init__(self):
        self.n = 0
        self.fail = 0
        self.by = {}
        self.vals = {}

    def add(self, B, n, key=None):
        tot, fails, info = check14(B, n)
        self.n += 1
        if fails:
            self.fail += 1
            print('FAILURE', n, B, fails, flush=True)
        k = (info['st5'] if info['n5'] else ('N5 empty',), info['st7x'])
        if info['n7x'] or info['n5']:
            d = self.by.setdefault(k, [0, 0, 0])
            d[0] += 1
            d[1] = max(d[1], info['n7x'])
            d[2] = max(d[2], tot)
        self.vals[tot] = self.vals.get(tot, 0) + 1
        return tot, fails, info


def mode_count(args):
    for rs in [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]:
        t = time.time()
        k = sum(1 for _ in tables(rs, 7))
        print('row sums', rs, 'tables', k, 'seconds %.1f' % (time.time() - t), flush=True)
    t = time.time()
    tot = 0
    for rs in partitions(14, 5):
        k = sum(1 for _ in tables(rs, 7))
        tot += k
    print('all row sums of 14 in five rows:', tot, 'seconds %.1f' % (time.time() - t), flush=True)


def mode_sym(seed, seconds):
    """the profile on Z_35 does not change under permutations of the five classes modulo 5 and the seven modulo 7"""
    rng = np.random.default_rng(seed)
    k = 0
    bad = 0
    while time.time() - T0 < seconds:
        tab = np.zeros((5, 7), dtype=int)
        m = 0
        w = rng.dirichlet(np.ones(35) * rng.choice([0.05, 0.2, 1.0]))
        cells = rng.choice(35, size=14, p=w)
        for c in cells:
            tab[c // 7, c % 7] += 1
        B1 = table_to_multiset([tuple(tab[:, c]) for c in range(7)])
        t2 = tab[rng.permutation(5)][:, rng.permutation(7)]
        B2 = table_to_multiset([tuple(t2[:, c]) for c in range(7)])
        r1 = check14(B1, 35)
        r2 = check14(B2, 35)
        k += 1
        if (r1[0], r1[2]['n5'], r1[2]['n7c'], r1[2]['n7x']) != (r2[0], r2[2]['n5'], r2[2]['n7c'], r2[2]['n7x']):
            bad += 1
            print('SYMMETRY DIFFERS', B1, B2, flush=True)
    print('mode sym seed', seed, ': pairs of tables', k, ', differing', bad, ', seconds %.0f' % (time.time() - T0))


def mode_ex35(seconds, which):
    """exhaustive on Z_35: all tables with the row sums given (classes modulo 5), any columns (classes modulo 7)"""
    if which == 'n5':
        rows = [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]
    elif which == 'rest':
        rows = [rs for rs in partitions(14, 5) if rs not in [(4, 4, 2, 2, 2), (6, 2, 2, 2, 2)]]
    else:
        lo, hi = map(int, which.split(':'))
        rows = [rs for rs in partitions(14, 5)][lo:hi]
    st = Stats()
    done = True
    by7 = {}
    for rs in rows:
        k = 0
        mx = 0
        for cols in tables(rs, 7):
            B = table_to_multiset(cols)
            tot, fails, info = st.add(B, 35)
            k += 1
            mx = max(mx, tot)
            if info['n5']:
                colsizes = tuple(sorted((sum(c) for c in cols), reverse=True))
                d = by7.setdefault((rs, colsizes), [0, 0])
                d[0] += 1
                d[1] = max(d[1], tot - info['n5'])
            if k % 2000 == 0 and time.time() - T0 > seconds:
                done = False
                break
        print('row sums', rs, ': tables', k, ", largest N'", mx, '' if done else 'STOPPED BY TIME, NOT EXHAUSTED', flush=True)
        if not done:
            break
    print('mode ex35', which, ': tables in all', st.n, ', failures', st.fail, ', exhausted:', done, ', seconds %.0f' % (time.time() - T0))
    print("   N' met (value: tables):", sorted(st.vals.items()))
    print("   beside N_5 not empty, by (row sums, column sums): tables, largest N' - |N_5|; only the column sums that are structures of (A), (B), (C) or give more than 0:")
    interesting = [(8, 1, 1, 1, 1, 1, 1), (6, 3, 1, 1, 1, 1, 1), (5, 4, 1, 1, 1, 1, 1), (4, 3, 3, 1, 1, 1, 1), (2,) * 7]
    for (rs, cs), d in sorted(by7.items()):
        if cs in interesting or d[1]:
            print('     ', rs, cs, ': tables', d[0], ", largest N' - |N_5|", d[1])


# ---------- built multisets at chosen levels ----------
def build(p, a, i, full, out, rng, same=0.7):
    base = p ** (i - 1)
    top = p ** (a - i)

    def rand_group():
        return sum(int(rng.integers(0, p - 1)) * p ** j for j in range(i - 1))
    if len(full) + (1 if out else 0) > (p - 1) ** (i - 1):
        return None
    gres = []
    while len(gres) < len(full):
        g = rand_group()
        if g not in gres:
            gres.append(g)
    els = []

    def hi(r, sz, tag):
        h0 = int(rng.integers(0, top))
        res = []
        allsame = rng.random() < same
        for _ in range(sz):
            h = h0 if (allsame or rng.random() < 0.5) else int(rng.integers(0, top))
            res.append((r + h * p ** i, tag))
        return res
    for gi, sizes in enumerate(full):
        digs = rng.permutation(p)
        for si, sz in enumerate(sizes):
            els += hi(gres[gi] + int(digs[si]) * base, sz, ('F', gi, si, sz))
    used = {}
    for oi, sz in enumerate(out):
        for _ in range(60):
            g = rand_group()
            if g in gres:
                continue
            dset = used.setdefault(g, set())
            dg = int(rng.integers(0, p))
            if dg in dset or len(dset) >= p - 2:
                continue
            dset.add(dg)
            break
        else:
            return None
        els += hi(g + dg * base, sz, ('O', oi, 0, sz))
    return els


FORMS5 = list(EXP5.keys()) + [(((10, 1, 1, 1, 1),), ()), (((6, 5, 1, 1, 1),), ()), (((8, 2, 2, 1, 1),), ()),
                              (((7, 4, 1, 1, 1),), ()), (((6, 3, 3, 1, 1),), ()), (((6, 4, 2, 1, 1),), ()),
                              (((7, 2, 2, 2, 1),), ()), (((9, 2, 1, 1, 1),), ()), (((6, 2, 2, 2, 1),), (1,)),
                              (((7, 1, 1, 1, 1),), (3,)), (((6, 1, 1, 1, 1),), (4,)), (((6, 2, 2, 1, 1),), (2,))]
FORMS7 = [(k[0],) and ((k[0],), k[1]) for k in BND7.keys()] + [(((1,) * 7, (1,) * 7), ()), (((2,) * 7,), ())]


def match(E5, E7, rng):
    r = rng.random()
    if r < 0.3:
        perm = rng.permutation(14)
        E7 = [E7[j] for j in perm]
    else:
        # the single elements of the group of 7 first; the largest classes of 5 first
        E7 = sorted(E7, key=lambda e: (e[1][0] != 'F', e[1][3] != 1, -e[1][3], e[1][2], rng.random()))
        cnt = {}
        for e in E5:
            cnt[e[1]] = cnt.get(e[1], 0) + 1
        E5 = sorted(E5, key=lambda e: (-cnt[e[1]], e[1], rng.random()))
        if r < 0.6:
            pass
        elif r < 0.8:
            # spread every subclass of 7 of four elements over classes of 5: a few random transpositions
            E7 = list(E7)
            for _ in range(int(rng.integers(1, 4))):
                x, y = rng.integers(0, 14, size=2)
                E7[x], E7[y] = E7[y], E7[x]
        else:
            # singles into the first class; every other subclass of 7 dealt one by one over the classes of 5 in turn
            singles = [e for e in E7 if e[1][0] == 'F' and e[1][3] == 1]
            others = [e for e in E7 if not (e[1][0] == 'F' and e[1][3] == 1)]
            classes = []
            for e in E5:
                if e[1] not in classes:
                    classes.append(e[1])
            slots = {c: [e for e in E5 if e[1] == c] for c in classes}
            pairs = []
            c0 = classes[0]
            for e in singles:
                if slots[c0]:
                    pairs.append((slots[c0].pop(), e))
                else:
                    others.append(e)
            free = [c for c in classes if slots[c]]
            t = int(rng.integers(0, max(1, len(free))))
            for e in others:
                free = [c for c in classes if slots[c]]
                c = free[t % len(free)]
                pairs.append((slots[c].pop(), e))
                t += 1
            E5 = [x for x, _ in pairs]
            E7 = [y for _, y in pairs]
    return E5, E7


def built_one(rng, a, b):
    f5 = FORMS5[int(rng.integers(0, len(FORMS5)))] if rng.random() < 0.6 else list(EXP5.keys())[int(rng.integers(0, len(EXP5)))]
    f7 = FORMS7[int(rng.integers(0, len(FORMS7)))]
    i = int(rng.integers(1, a + 1))
    l = int(rng.integers(1, b + 1))
    E5 = build(5, a, i, f5[0], f5[1], rng)
    E7 = build(7, b, l, f7[0], f7[1], rng)
    if E5 is None or E7 is None:
        return None
    E5, E7 = match(E5, E7, rng)
    B = sorted(crt((x[0], y[0]), (5 ** a, 7 ** b)) for x, y in zip(E5, E7))
    return B, (f5, i, f7, l)


def mode_built(seed, seconds, a, b):
    rng = np.random.default_rng(seed)
    n = 5 ** a * 7 ** b
    st = Stats()
    met = {}
    while time.time() - T0 < seconds:
        r = built_one(rng, a, b)
        if r is None:
            continue
        B, key = r
        tot, fails, info = st.add(B, n)
        d = met.setdefault(key, [0, 0, 0, 0])
        d[0] += 1
        d[1] = max(d[1], info['n5'])
        d[2] = max(d[2], info['n7x'])
        if info['n5']:
            d[3] = max(d[3], tot - info['n5'])
    print('mode built seed', seed, 'modulus', n, ': multisets', st.n, ', failures', st.fail, ', seconds %.0f' % (time.time() - T0))
    print("   N' met (value: multisets):", sorted(st.vals.items()))
    print('   cases (form of 5, level, form of 7, level) met:', len(met))
    n5forms = [k for k in met if k[0] in EXP5]
    print('   of them with a form of 5 from the list of N_5:', len(n5forms), '; with |N_5| > 0 met:', sum(1 for k in n5forms if met[k][1] > 0),
          "; largest N' - |N_5| beside N_5 not empty, by form of 7:")
    by7 = {}
    for k in n5forms:
        if met[k][1] > 0:
            by7[k[2]] = max(by7.get(k[2], 0), met[k][3])
    for f7, v in sorted(by7.items()):
        print('      ', f7, ':', v)
    print('   largest N_7x met by form of 7 (over all forms of 5):')
    bx = {}
    for k in met:
        bx[k[2]] = max(bx.get(k[2], 0), met[k][2])
    for f7, v in sorted(bx.items()):
        print('      ', f7, ':', v, ' (bound of the proof', BND7.get((f7[0][0], f7[1]), '-'), ')')


# ---------- annealing for N' ----------
def mode_anneal(seed, seconds, moduli):
    rng = np.random.default_rng(seed)
    st = Stats()
    best = {}
    bestx = {}
    runs = 0
    while time.time() - T0 < seconds:
        n = int(moduli[int(rng.integers(0, len(moduli)))])
        a, b = rlib.vp(n, 5), rlib.vp(n, 7)
        rest = n // (5 ** a * 7 ** b)
        if a and b and rng.random() < 0.7:
            r = None
            while r is None:
                r = built_one(rng, a, b)
            B = [crt((x, int(rng.integers(0, rest)) if rng.random() < 0.3 else 0), (5 ** a * 7 ** b, rest)) for x in r[0]] if rest > 1 else list(r[0])
        else:
            pool = rng.integers(0, n, size=int(rng.integers(3, 9)))
            B = [int(pool[int(rng.integers(0, len(pool)))]) for _ in range(14)]
        obj = 'tot' if rng.random() < 0.5 else 'x'
        def score(info, tot):
            if obj == 'tot':
                return tot
            return info['n7x'] + info['n11'] + (8 if info['n5'] else 0) + 0.1 * tot
        tot, fails, info = st.add(sorted(B), n)
        cur = score(info, tot)
        runs += 1
        temp = 2.0
        fac = [q ** rlib.vp(n, q) for q in rlib.primes_of(n)]
        for step in range(400):
            if time.time() - T0 > seconds:
                break
            C = list(B)
            for _ in range(1 if rng.random() < 0.7 else 2):
                j = int(rng.integers(0, 14))
                kind = rng.random()
                other = C[int(rng.integers(0, 14))]
                if kind < 0.25:
                    C[j] = other
                elif kind < 0.75:
                    q = fac[int(rng.integers(0, len(fac)))]
                    # take the residue of another element modulo one prime power (or modulo a smaller power of it)
                    p = rlib.primes_of(q)[0]
                    qq = p ** int(rng.integers(1, rlib.vp(q, p) + 1))
                    C[j] = (C[j] + (other - C[j]) % qq * (n // q) * pow(n // q, -1, q) * 1) % n if qq == q else (C[j] - C[j] % qq + other % qq) % n
                else:
                    C[j] = int(rng.integers(0, n))
            tot2, fails2, info2 = st.add(sorted(C), n)
            new = score(info2, tot2)
            if new >= cur or rng.random() < np.exp((new - cur) / temp):
                B, cur = C, new
            temp = max(0.3, temp * 0.99)
            if tot2 > best.get(n, (-1,))[0]:
                best[n] = (tot2, sorted(C))
            if info2['n7x'] > bestx.get(n, (-1,))[0]:
                bestx[n] = (info2['n7x'], sorted(C), info2['st7x'], info2['st5'])
    print('mode anneal seed', seed, 'moduli', list(moduli), ': runs', runs, ', multisets counted', st.n, ', failures', st.fail, ', seconds %.0f' % (time.time() - T0))
    print("   N' met (value: multisets):", sorted(st.vals.items()))
    for n in sorted(best):
        print("   Z_%d: largest N' %d %s" % (n, best[n][0], best[n][1]))
    for n in sorted(bestx):
        if bestx[n][0] > 0:
            print("   Z_%d: largest N_7x %d %s structure of 7 %s, of 5 %s" % (n, bestx[n][0], bestx[n][1], bestx[n][2], bestx[n][3]))


# ---------- Lemma R14: two live levels ----------
def mode_r14(seed, seconds):
    rng = np.random.default_rng(seed)
    cases = [(5, 2, 7), (5, 2, 1), (5, 2, 11), (5, 2, 13), (5, 2, 49), (5, 3, 7), (5, 3, 1), (7, 2, 5), (7, 2, 25), (7, 2, 1), (7, 2, 11), (7, 3, 5), (5, 2, 77), (7, 2, 55)]
    st = Stats()
    two = {5: 0, 7: 0}
    pairs = 0
    structs = {}
    P5 = [x for x in partitions(14, 5) if x[4] >= 1 and x[0] >= 5]
    while time.time() - T0 < seconds:
        p, a, q = cases[int(rng.integers(0, len(cases)))]
        n = p ** a * q
        # level 1: all p classes occupied; one class with at least p elements is spread again at level 2
        if p == 5:
            sizes = list(P5[int(rng.integers(0, len(P5)))])
        else:
            sizes = [8, 1, 1, 1, 1, 1, 1]
        digs = rng.permutation(p)
        rp = []
        for si, sz in enumerate(sizes):
            c = int(digs[si])
            if si == 0:
                # spread over all p classes at level 2 (and the rest at random among few)
                d2 = list(rng.permutation(p)) + [int(rng.integers(0, p)) for _ in range(sz - p)]
            else:
                k = int(rng.integers(1, 3))
                pool = rng.integers(0, p, size=k)
                d2 = [int(pool[int(rng.integers(0, k))]) for _ in range(sz)]
                if rng.random() < 0.6:
                    d2 = [d2[0]] * sz
            for t in d2:
                r = c + p * t
                if a == 3:
                    r += p * p * (int(rng.integers(0, p)) if rng.random() < 0.2 else 0)
                rp.append((r, (c, t)))
        if q > 1:
            k = int(rng.integers(1, 5))
            pool = rng.integers(0, q, size=k)
            bysub = {}
            B = []
            for r, sub in rp:
                if rng.random() < 0.6:
                    x = bysub.setdefault(sub, int(pool[int(rng.integers(0, k))]))
                else:
                    x = int(pool[int(rng.integers(0, k))])
                B.append(crt((r, x), (p ** a, q)))
        else:
            B = [r for r, _ in rp]
        B = sorted(B)
        tot, fails, info = st.add(B, n)
        lv = info['lv'].get(p, [])
        if len(lv) >= 2:
            two[p] += 1
            key = (p, rlib.struct(B, p, lv[0])[0])
            structs[key] = structs.get(key, 0) + 1
            for d in rlib.divisors(n):
                if d % 3 and rlib.vp(d, p) in lv[1:]:
                    pairs += 1
    print('mode r14 seed', seed, ': multisets', st.n, '; with two live levels of 5:', two[5], ', of 7:', two[7],
          '; pairs (multiset, divisor at a later live level) examined:', pairs, '; failures', st.fail, '; seconds %.0f' % (time.time() - T0))
    print('   structures of the first live level among them (prime, full groups: multisets):', sorted(structs.items(), key=lambda kv: -kv[1])[:30])


# ---------- twelve elements (point 7) ----------
def check12(B, n):
    S = rlib.signs(12)
    nz = S.sum(axis=1) != 0
    divs = [d for d in rlib.divisors(n) if d > 1 and d % 3 != 0]
    M = {d: rlib.badmask(B, d) for d in divs}
    lv5 = rlib.live_levels(B, n, 5)
    lv7 = rlib.live_levels(B, n, 7)
    fails = []
    if len(lv7) > 1:
        fails.append(('two live levels of 7',))
    allowed = []
    if lv5:
        allowed.append(5 ** lv5[0])
        for l in lv7:
            allowed.append(7 ** l * 5 ** lv5[0])
    Np = np.zeros(S.shape[0], dtype=bool)
    npairs = 0
    for e in divs:
        mk = M[e] & nz
        if mk.any():
            npairs += int(mk.sum())
            Np |= mk
            cov = np.zeros(S.shape[0], dtype=bool)
            for e2 in allowed:
                if e % e2 == 0:
                    cov |= M[e2]
            if (mk & ~cov).any():
                fails.append(('not bad at a divisor of the form', e, allowed))
    tot = 2 * int(Np.sum())
    if tot > 8:
        fails.append(("N' > 8", tot))
    return tot, fails, npairs


def mode_twelve35(seconds):
    k = 0
    fail = 0
    vals = {}
    pairs = 0
    done = True
    for rs in partitions(12, 5):
        for cols in tables(rs, 7):
            B = table_to_multiset(cols)
            tot, fails, np_ = check12(B, 35)
            k += 1
            pairs += np_
            vals[tot] = vals.get(tot, 0) + 1
            if fails:
                fail += 1
                print('FAILURE', B, fails, flush=True)
            if k % 2000 == 0 and time.time() - T0 > seconds:
                done = False
                break
        if not done:
            print('STOPPED BY TIME in row sums', rs)
            break
    print('mode twelve35: tables of twelve elements on Z_35 (all row sums, all columns, up to permutations of rows and columns):', k,
          ', exhausted:', done, ', failures', fail, ', pairs (signing with first sign +, divisor) examined:', pairs, ', seconds %.0f' % (time.time() - T0))
    print("   N' met (value: tables):", sorted(vals.items()))


F12_5 = [(((4, 2, 2, 2, 2),), ()), (((3, 1, 1, 1, 1), (1, 1, 1, 1, 1)), ()), (((2, 2, 2, 2, 2),), (2,)), (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2,)),
         (((6, 3, 1, 1, 1),), ()), (((6, 1, 1, 1, 1),), (2,)), (((7, 1, 1, 1, 1),), (1,)), (((8, 1, 1, 1, 1),), ()), (((6, 2, 2, 1, 1),), ()),
         (((7, 2, 1, 1, 1),), ()), (((5, 4, 1, 1, 1),), ()), (((6, 2, 1, 1, 1),), (1,)), (((3, 3, 2, 2, 2),), ()), (((6, 3, 1, 1, 1),), ())]
F12_7 = [(((6, 1, 1, 1, 1, 1, 1),), ()), (((4, 3, 1, 1, 1, 1, 1),), ()), (((4, 1, 1, 1, 1, 1, 1),), (2,)), (((1,) * 7,), (5,)),
         (((5, 1, 1, 1, 1, 1, 1),), (1,)), (((3, 3, 1, 1, 1, 1, 1),), (1,)), (((3, 1, 1, 1, 1, 1, 1),), (3,)), (((2, 2, 2, 2, 2, 1, 1),), ()), (((1,) * 7,), (3, 2))]


def mode_twelve(seed, seconds, moduli):
    rng = np.random.default_rng(seed)
    k = 0
    fail = 0
    vals = {}
    pairs = 0
    while time.time() - T0 < seconds:
        n = int(moduli[int(rng.integers(0, len(moduli)))])
        a, b = rlib.vp(n, 5), rlib.vp(n, 7)
        rest = n // (5 ** a * 7 ** b)
        if a and b and rng.random() < 0.8:
            f5 = F12_5[int(rng.integers(0, len(F12_5)))]
            f7 = F12_7[int(rng.integers(0, len(F12_7)))]
            E5 = build(5, a, int(rng.integers(1, a + 1)), f5[0], f5[1], rng)
            E7 = build(7, b, int(rng.integers(1, b + 1)), f7[0], f7[1], rng)
            if E5 is None or E7 is None:
                continue
            # match: reuse the matcher (it deals with any number of elements through its sorting only for 14)
            r = rng.random()
            if r < 0.4:
                E7 = [E7[j] for j in rng.permutation(12)]
            else:
                E7 = sorted(E7, key=lambda e: (e[1][0] != 'F', e[1][3] != 1, -e[1][3], e[1][2], rng.random()))
                cnt = {}
                for e in E5:
                    cnt[e[1]] = cnt.get(e[1], 0) + 1
                E5 = sorted(E5, key=lambda e: (-cnt[e[1]], e[1], rng.random()))
                if r > 0.7:
                    E7 = list(E7)
                    x, y = rng.integers(0, 12, size=2)
                    E7[x], E7[y] = E7[y], E7[x]
            B = [crt((x[0], y[0]), (5 ** a, 7 ** b)) for x, y in zip(E5, E7)]
            if rest > 1:
                B = [crt((x, int(rng.integers(0, rest)) if rng.random() < 0.2 else 0), (5 ** a * 7 ** b, rest)) for x in B]
        else:
            pool = rng.integers(0, n, size=int(rng.integers(3, 8)))
            B = [int(pool[int(rng.integers(0, len(pool)))]) for _ in range(12)]
        B = sorted(B)
        tot, fails, np_ = check12(B, n)
        k += 1
        pairs += np_
        vals[tot] = vals.get(tot, 0) + 1
        if fails:
            fail += 1
            print('FAILURE', n, B, fails, flush=True)
    print('mode twelve seed', seed, 'moduli', list(moduli), ': multisets of twelve elements', k, ', failures', fail,
          ', pairs (signing with first sign +, divisor) examined:', pairs, ', seconds %.0f' % (time.time() - T0))
    print("   N' met (value: multisets):", sorted(vals.items()))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'count':
        mode_count(sys.argv[2:])
    elif mode == 'sym':
        mode_sym(int(sys.argv[2]), float(sys.argv[3]))
    elif mode == 'ex35':
        mode_ex35(float(sys.argv[2]), sys.argv[3])
    elif mode == 'built':
        mode_built(int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif mode == 'anneal':
        mode_anneal(int(sys.argv[2]), float(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')])
    elif mode == 'r14':
        mode_r14(int(sys.argv[2]), float(sys.argv[3]))
    elif mode == 'twelve35':
        mode_twelve35(float(sys.argv[2]))
    elif mode == 'twelve':
        mode_twelve(int(sys.argv[2]), float(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')])
