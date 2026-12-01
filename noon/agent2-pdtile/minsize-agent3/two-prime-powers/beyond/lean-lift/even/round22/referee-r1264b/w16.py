"""Referee: Lemma B22 (2) on multisets A of sixteen elements on moduli prime to 3.  N'(A) from the definition (cnt.py),
N_5 = {bad at 5^(i_1)} \\ F_0 at the first live level i_1 of 5, the weight sum of (w + 1) for EVERY set of four elements
(1820 sets), held against T16's Lemma N16 (a), (e) as the text reads them and against 2048, 2088, 1960, 1638, 2478.
usage: w16.py seed seconds"""
import sys, time, random, itertools
import numpy as np
import cnt

SUBS = np.array(list(itertools.combinations(range(16), 4)))


def weights_all(idx):
    """for the signings idx (of sixteen elements): for each of the 1820 sets Z, the sum of w(tau) + 1"""
    if idx.size == 0:
        return np.zeros(len(SUBS), dtype=np.int64)
    signs = 2 * ((idx[:, None] >> np.arange(16)[None, :]) & 1) - 1
    a = np.abs(signs[:, SUBS].sum(axis=2))
    w = np.where(a == 0, 21, np.where(a == 2, 16, 7))
    return w.sum(axis=0)


def five_structure(A, n):
    """first live level of 5 and its structure: (i_1, sorted list of the size lists of the full groups, R)"""
    k = 0
    while n % 5 ** (k + 1) == 0:
        k += 1
    for i in range(1, k + 1):
        groups = {}
        for b in A:
            groups.setdefault(b % 5 ** (i - 1), {}).setdefault(b % 5 ** i, 0)
            groups[b % 5 ** (i - 1)][b % 5 ** i] += 1
        full = [tuple(sorted(g.values(), reverse=True)) for g in groups.values() if len(g) == 5]
        if full:
            return i, sorted(full, reverse=True), len(A) - sum(sum(f) for f in full)
    return None, [], len(A)


def crt_list(res, mods):
    n = 1
    for q in mods:
        n *= q
    out = 0
    for r, q in zip(res, mods):
        mq = n // q
        out += r * mq * pow(mq, -1, q)
    return out % n


FG = {(4, 4, 4, 2, 2): (128, 2048), (6, 4, 2, 2, 2): (120, 2088), (8, 2, 2, 2, 2): (112, 1960)}


def gen(rnd):
    mods = rnd.choice([(5,), (25,), (5, 7), (5, 7), (5, 7), (25, 7), (25, 7), (5, 11), (5, 13), (5, 7, 11), (5, 7, 11), (7,), (7, 11), (7, 13),
                       (125,), (25, 11), (5, 7, 13), (49,), (5, 49), (7, 11, 13)])
    kind = rnd.random()
    if kind < 0.75:
        blocks = [2] * 8
    elif kind < 0.9:
        blocks = rnd.choice([[2] * 6 + [1] * 4, [2] * 7 + [1, 1], [3, 3, 2, 2, 2, 2, 1, 1], [4, 2, 2, 2, 2, 2, 1, 1], [1] * 16, [2] * 5 + [1] * 6,
                             [3, 1] + [2] * 6, [5, 3] + [2] * 4, [1] * 6 + [2] * 5, [7, 1, 1, 1, 1, 5], [3, 3, 3, 1, 1, 1, 1, 1, 1, 1]])
    else:
        blocks = [1] * 16
    nb = len(blocks)
    res = []
    for q in mods:
        if q in (5, 25, 125):
            # residues modulo 5 by a list, then deeper digits
            r = rnd.random()
            if r < 0.6 and nb == 8:
                lst = rnd.choice([[2, 2, 2, 1, 1], [3, 2, 1, 1, 1], [4, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1], [2, 1, 1, 1, 1, 1, 1], [8], [3, 2, 2, 1], [5, 1, 1, 1], [1, 1, 1, 1, 1, 3]])
                cls = []
                labels = rnd.sample(range(5), min(5, len(lst)))
                for t, c in enumerate(lst):
                    cls += [labels[t % len(labels)]] * c
                cls = cls[:nb]
                while len(cls) < nb:
                    cls.append(rnd.randrange(5))
                rnd.shuffle(cls)
            else:
                pal = rnd.sample(range(5), rnd.choice((1, 2, 3, 5, 5, 5)))
                cls = [rnd.choice(pal) for _ in range(nb)]
            if q > 5:
                hi = []
                style = rnd.random()
                for c in cls:
                    if style < 0.3:
                        hi.append(0)
                    elif style < 0.6:
                        hi.append(rnd.randrange(q // 5))
                    else:
                        hi.append(rnd.choice((0, 1, 2, 3, 4)) % (q // 5))
                if style >= 0.8:      # one class modulo 5 for all, split at level 2
                    cls = [cls[0]] * nb
                    lst = rnd.choice([[2, 2, 2, 1, 1], [3, 2, 1, 1, 1], [4, 1, 1, 1, 1]]) if nb == 8 else None
                    if lst:
                        hi = []
                        lab = rnd.sample(range(5), 5)
                        for t, c in enumerate(lst):
                            hi += [lab[t]] * c
                        rnd.shuffle(hi)
                    else:
                        hi = [rnd.randrange(5) for _ in range(nb)]
                res.append([c + 5 * h for c, h in zip(cls, hi)])
            else:
                res.append(cls)
        elif q in (7, 49):
            r = rnd.random()
            if r < 0.45 and nb == 8:
                lab = rnd.sample(range(7), 7)
                cls = [lab[0], lab[0]] + lab[1:]
                rnd.shuffle(cls)
            elif r < 0.6 and nb == 8:
                lab = rnd.sample(range(7), 7)
                cls = rnd.choice([[lab[0]] * 5 + lab[1:4], [lab[0]] * 3 + lab[1:6], [lab[0]] * 2 + [lab[1]] * 2 + lab[2:6]])
                rnd.shuffle(cls)
            elif r < 0.8:
                cls = [rnd.randrange(7)] * nb
            else:
                cls = [rnd.randrange(7) for _ in range(nb)]
            if q == 49:
                cls = [c + 7 * rnd.choice((0, 0, rnd.randrange(7))) for c in cls]
            res.append(cls)
        else:
            r = rnd.random()
            if r < 0.5:
                cls = [rnd.randrange(q)] * nb
            elif r < 0.8:
                lab = rnd.sample(range(q), min(q, nb))
                cls = [lab[t % len(lab)] for t in range(nb)]
                rnd.shuffle(cls)
            else:
                cls = [rnd.randrange(q) for _ in range(nb)]
            res.append(cls)
    n = 1
    for q in mods:
        n *= q
    A = []
    for t in range(nb):
        b = crt_list([res[k][t] for k in range(len(mods))], mods)
        A += [b] * blocks[t]
    return A, n


def check(A, n, st):
    assert len(A) == 16 and n % 3 != 0
    divs = cnt.divisors(n)
    NA = cnt.nprime(A, n, divs)
    idx = np.flatnonzero(NA)
    k = idx.size
    assert k <= 136, ('N16 (e): 136', A, n)
    i1, full, R = five_structure(A, n)
    f0 = np.zeros(1 << 16, bool); f0[cnt.bad_at(A, 1)] = True
    if i1 is not None:
        b5 = cnt.bad_at(A, 5 ** i1)
        n5 = b5[~f0[b5]]
    else:
        n5 = np.zeros(0, dtype=np.int64)
    assert NA[n5].all()
    wall = weights_all(idx)
    wmax = int(wall.max()) if k else 0
    assert wmax <= 2478, ('W+ > 2478', A, n)
    key = None
    if n5.size:
        assert k <= n5.size + 8, ('N16 (e): |N\'| <= |N_5| + 8', A, n, k, n5.size)
        w5 = weights_all(n5)
        one = (len(full) == 1 and R == 0 and full[0] in FG)
        if one:
            cnt5, wt5 = FG[full[0]]
            assert n5.size == cnt5, (A, n, n5.size)
            assert int(w5.max()) == wt5, ('largest weight of N_5', A, n, int(w5.max()))
            assert wmax <= wt5 + 168
            # where is the largest weight?  the set Z by its numbers of elements in the five classes
            cl = [b % 5 ** i1 for b in A]
            places = set()
            for s in np.flatnonzero(w5 == wt5):
                cnts = {}
                for p in SUBS[s]:
                    cnts[cl[p]] = cnts.get(cl[p], 0) + 1
                sizes = {c: cl.count(c) for c in cnts}
                places.add(tuple(sorted(((sizes[c], v) for c, v in cnts.items()), reverse=True)))
            st.setdefault('places ' + str(full[0]), set()).update(places)
            key = 'one full group ' + str(full[0])
        else:
            assert n5.size <= 70, ('N16 (a): at most 70 for the other structures', A, n, full, R, n5.size)
            assert wmax <= 1638, ('W+ > 1638 for another structure', A, n)
            key = 'other structure with N_5 not empty'
        outside = k - n5.size
        st['max N\' minus N_5'] = max(st.get('max N\' minus N_5', 0), outside)
        wout = int((wall - w5).max())
        st['max weight outside N_5 (N_5 not empty)'] = max(st.get('max weight outside N_5 (N_5 not empty)', 0), wout)
        if wout > 128:
            st['weight outside N_5 above 128'] = st.get('weight outside N_5 above 128', 0) + 1
    else:
        assert k <= 118, ('N16 (e): 118', A, n, k)
        if k > 96:
            st['N\' > 96 with N_5 empty (against Remark N16\')'] = st.get('N\' > 96 with N_5 empty (against Remark N16\')', 0) + 1
        key = 'N_5 empty'
        st['max N\' with N_5 empty'] = max(st.get('max N\' with N_5 empty', 0), k)
    c = st.setdefault(key, [0, 0, None])
    c[0] += 1
    if wmax > c[1]:
        c[1] = wmax; c[2] = (n, list(A), k, int(n5.size))
    if wmax > 2216:
        st['W+ above 2216'] = st.get('W+ above 2216', 0) + 1
    return wmax


if __name__ == '__main__':
    seed, secs = int(sys.argv[1]), float(sys.argv[2])
    rnd = random.Random(seed)
    st = {}
    t0 = time.time()
    # named: the three full groups on Z_5, and with (4,2^6) at 7 placed to give the largest weights
    for sizes in FG:
        A = [c for c, s in enumerate(sizes) for _ in range(s)]
        check(A, 5, st)
    # (6,4,2,2,2) at 5 with (4,2,2,2,2,2,2) at 7, the class of four at 7 inside the class of six at 5: W+ = 2088 + 128?
    r5 = [0, 0, 0, 1, 1, 2, 3, 4]; r7 = [0, 0, 1, 2, 3, 4, 5, 6]
    A = [crt_list([a, b], (5, 7)) for a, b in zip(r5, r7) for _ in (0, 1)]
    print('named (6,4,2,2,2) at 5 with (4,2^6) at 7, class of four of 7 inside the class of six of 5: largest W+ over all Z =', check(A, 35, st))
    r5 = [0, 0, 1, 1, 2, 2, 3, 4]; r7 = [0, 0, 1, 2, 3, 4, 5, 6]
    A = [crt_list([a, b], (5, 7)) for a, b in zip(r5, r7) for _ in (0, 1)]
    print('named (4,4,4,2,2) at 5 with (4,2^6) at 7, the class of four of 7 a class of four of 5: largest W+ over all Z =', check(A, 35, st))
    nn = 0
    while time.time() - t0 < secs:
        A, n = gen(rnd)
        check(A, n, st)
        nn += 1
    print('multisets of sixteen elements checked (random):', nn, 'in', round(time.time() - t0), 's; no assertion failed')
    for k in sorted(st, key=str):
        print('  ', k, ':', st[k])
