# Referee's test and search for Statement O12+: multisets X of twelve elements; O*(X) = the signings outside F_0 that are
# bad at some d with 3^j | d (j the split level of X), counted from the definition (rf_lib).  Held against the two
# columns of T12's table, each column by itself and their sum.  A multiset above its row's number is printed as VIOLATION.
# usage: o12.py SEED SECONDS MODE   (MODE: rand | climb | climbtop)
import sys, time, random
import numpy as np
import rf_lib as L

ROW = {(12,): (0, 0), (11, 1): (0, 0), (10, 2): (4, 80), (9, 3): (0, 126), (8, 4): (0, 48), (7, 5): (16, 128),
       (6, 6): (0, 84), (10, 1, 1): (92, 0), (9, 2, 1): (0, 0), (8, 3, 1): (78, 0), (8, 2, 2): (114, 32),
       (7, 4, 1): (70, 0), (7, 3, 2): (26, 72), (6, 5, 1): (80, 0), (6, 4, 2): (120, 24), (6, 3, 3): (78, 48),
       (5, 5, 2): (32, 64), (5, 4, 3): (80, 60), (4, 4, 4): (130, 0)}
TOP = [(8, 2, 2), (6, 4, 2), (7, 5), (5, 4, 3), (4, 4, 4), (9, 3), (6, 3, 3)]
OTHERS = [1, 5, 7, 35, 25, 49, 11, 13, 55, 77, 65, 91, 175, 245]


def two_cols(els, n):
    """(j, split, |II \\ F0|, |III \\ F0|, |O*|) from the definition."""
    j, sizes, parts = L.split3(els, n)
    m = len(els)
    S = L.signs(m)
    f0 = (S.sum(axis=1) == 0)
    II = np.zeros(1 << m, dtype=bool)
    III = np.zeros(1 << m, dtype=bool)
    if j is not None:
        for d in L.divisors(n):
            v = L.v3(d)
            if v == j:
                II |= L.bad_at(els, d)
            elif v > j:
                III |= L.bad_at(els, d)
    return j, sizes, int((II & ~f0).sum()), int((III & ~f0).sum()), int(((II | III) & ~f0).sum())


def units_of(size, rng, pairs):
    """split a class of `size` elements into units of equal elements."""
    u = []
    left = size
    while left:
        if pairs and left >= 2:
            s = rng.choice([2, 2, 2, 2, 4, 1, 3]) if left >= 4 else rng.choice([2, 2, 2, 1])
        else:
            s = 1
        s = min(s, left)
        u.append(s)
        left -= s
    return u


def gen(rng, split, k, j, other):
    """a multiset of twelve elements on Z_(3^k * other) whose first split is `split` at level j (j <= k).
    Returned as a list of units: [size, digits3 (list of k digits), residues at the prime powers of `other`]."""
    qs = [p ** a for p, a in sorted(L.factor(other).items())]
    pairs = rng.random() < 0.7
    prefix = [rng.randrange(3) for _ in range(j - 1)]
    digs = rng.sample([0, 1, 2], len(split))
    units = []
    for size, dg in zip(split, digs):
        us = units_of(size, rng, pairs)
        # the 3-tree below level j, for this class
        style = rng.choice(['const', 'split', 'rand', 'split'])
        tails = []
        for t in range(len(us)):
            if style == 'const':
                tails.append([0] * (k - j))
            elif style == 'rand':
                tails.append([rng.randrange(3) for _ in range(k - j)])
            else:
                tails.append([rng.randrange(3)] + [rng.choice([0, 0, 1, 2]) for _ in range(k - j - 1)] if k > j else [])
        for s, tl in zip(us, tails):
            units.append([s, prefix + [dg] + list(tl), None])
    # residues at the other prime powers: a small set of values, or all distinct, or aligned with the 3-classes
    for q in qs:
        style = rng.choice(['few', 'few', 'cycle', 'rand', 'one'])
        t = rng.randrange(2, min(q, 8) + 1)
        vals = rng.sample(range(q), t)
        order = list(range(len(units)))
        if rng.random() < 0.5:
            rng.shuffle(order)
        for pos, ui in enumerate(order):
            if style == 'few':
                r = rng.choice(vals)
            elif style == 'cycle':
                r = vals[pos % t]
            elif style == 'one':
                r = vals[0] if rng.random() < 0.8 else rng.choice(vals)
            else:
                r = rng.randrange(q)
            if units[ui][2] is None:
                units[ui][2] = []
            units[ui][2].append(r)
    for u in units:
        if u[2] is None:
            u[2] = []
    return units, qs


def build(units, qs, k):
    mods = [3 ** k] + qs
    els = []
    for s, d3, rs in units:
        r3 = sum(dg * 3 ** i for i, dg in enumerate(d3))
        x = L.crt([r3] + list(rs), mods)
        els += [x] * s
    return sorted(els)


def mutate(rng, units, qs, k, j):
    new = [[s, list(d3), list(rs)] for s, d3, rs in units]
    what = rng.random()
    if what < 0.1 and any(u[0] >= 2 for u in new):
        # break one element off a unit
        i = rng.choice([i for i, u in enumerate(new) if u[0] >= 2])
        new[i][0] -= 1
        new.append([1, list(new[i][1]), list(new[i][2])])
        i = len(new) - 1
    else:
        i = rng.randrange(len(new))
    comps = [('q', t) for t in range(len(qs))] + [('3', t) for t in range(j, k)]
    if not comps:
        return new
    for _ in range(1 if rng.random() < 0.7 else 2):
        kind, t = rng.choice(comps)
        o = rng.randrange(len(new))
        if kind == 'q':
            new[i][2][t] = new[o][2][t] if rng.random() < 0.6 else rng.randrange(qs[t])
        else:
            new[i][1][t] = new[o][1][t] if rng.random() < 0.6 else rng.randrange(3)
    return new


def main():
    seed, secs, mode = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    rng = random.Random(seed)
    t0 = time.time()
    stat = {sp: dict(n=0, II=0, III=0, O=0, wII=None, wIII=None, wO=None) for sp in ROW}
    viol = 0
    evals = 0
    moduli = {}
    pat146 = {}

    def record(els, n, kind):
        nonlocal viol, evals
        j, sp, a, b, o = two_cols(els, n)
        evals += 1
        st = stat[sp]
        st['n'] += 1
        moduli[n] = moduli.get(n, 0) + 1
        if a > st['II']:
            st['II'], st['wII'] = a, (n, els)
        if b > st['III']:
            st['III'], st['wIII'] = b, (n, els)
        if o > st['O']:
            st['O'], st['wO'] = o, (n, els, a, b)
        if o >= 146:
            # the structure of a class with 146 at the other primes: sizes of the classes modulo each prime
            key = tuple((p, tuple(sorted((sum(1 for x in els if x % p == t) for t in range(p)), reverse=True)[:6]))
                        for p in sorted(L.factor(n)) if p != 3)
            if key not in pat146:
                pat146[key] = [0, (n, els)]
            pat146[key][0] += 1
        c2, c3 = ROW[sp]
        if a > c2 or b > c3 or o > c2 + c3:
            viol += 1
            print("VIOLATION", kind, "Z_%d" % n, els, "3-split", sp, "level", j, "II\\F0", a, "III\\F0", b, "O*", o,
                  "row", c2, c3, flush=True)
        return sp, o

    splits = list(ROW) if mode != 'climbtop' else TOP
    while time.time() - t0 < secs:
        sp = rng.choice(splits)
        k = rng.choice([1, 2, 2, 3, 3, 4])
        j = rng.randrange(1, k + 1)
        if sp == (12,):
            j = k + 1  # no split level: all digits equal
        other = rng.choice(OTHERS)
        if 3 ** k * other > 20000:
            continue
        if sp == (12,):
            units, qs = gen(rng, (12,), k, k, other)
            for u in units:
                u[1] = list(units[0][1])
        else:
            units, qs = gen(rng, sp, k, j, other)
        n = 3 ** k * other
        els = build(units, qs, k)
        got, o = record(els, n, 'gen')
        assert got == sp, (got, sp, els, n)
        if mode == 'rand':
            continue
        steps = 60 if mode == 'climb' else 150
        for _ in range(steps):
            if time.time() - t0 > secs:
                break
            cand = mutate(rng, units, qs, k, j)
            ce = build(cand, qs, k)
            g2, o2 = record(ce, n, 'climb')
            assert g2 == sp, (g2, sp, ce, n)
            if o2 >= o:
                units, o = cand, o2
    print("seed", seed, "mode", mode, "seconds", round(time.time() - t0), "multisets counted", evals, "violations", viol)
    print("moduli:", dict(sorted(moduli.items())))
    print("| 3-split | multisets | largest II\\F0 met | column | largest III\\F0 met | column | largest O* met | sum |")
    for sp in ROW:
        st = stat[sp]
        print("|", sp, "|", st['n'], "|", st['II'], "|", ROW[sp][0], "|", st['III'], "|", ROW[sp][1], "|", st['O'], "|",
              sum(ROW[sp]), "|")
    print("multisets met with |O*| >= 146, by the sizes of their classes modulo the primes other than 3 (largest six): count, one example")
    for key, (c, ex) in sorted(pat146.items(), key=lambda t: -t[1][0])[:25]:
        print("  ", key, c, "Z_%d" % ex[0], ex[1])
    for sp in ROW:
        st = stat[sp]
        if st['wO']:
            print("  largest O* for", sp, ":", st['O'], "on Z_%d" % st['wO'][0], st['wO'][1], "II", st['wO'][2], "III", st['wO'][3])


if __name__ == '__main__':
    main()
