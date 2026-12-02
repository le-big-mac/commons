# Referee's generators for pairs (X, Y): built structures, then climbs on |PP|; every pair goes through
# refpairs.analyse, which asserts the lemmas on it.
import sys, time, random
import refpairs as R


def tree(rng, k, lev, K, pstay=0.3):
    """k units; returns for each unit the list of digits lev..K-1 (a random tree of classes at 3)."""
    if lev >= K:
        return [[] for _ in range(k)]
    if k == 1:
        d = [rng.randrange(3) if rng.random() < 0.3 else 0 for _ in range(lev, K)]
        return [d]
    if rng.random() < pstay:
        c = rng.randrange(3)
        return [[c] + t for t in tree(rng, k, lev + 1, K, pstay)]
    # split into two or three parts
    parts = 3 if (k >= 3 and rng.random() < 0.7) else 2
    cuts = sorted(rng.sample(range(1, k), parts - 1))
    sizes = [b - a for a, b in zip([0] + cuts, cuts + [k])]
    digs = rng.sample(range(3), parts)
    out = []
    for s, dg in zip(sizes, digs):
        out += [[dg] + t for t in tree(rng, s, lev + 1, K, pstay)]
    rng.shuffle(out)
    return out


def digits_to_int(ds):
    return sum(d * 3 ** i for i, d in enumerate(ds))


class Pair:
    """units: lists of [r3, rm] (elements); a multiset X and a multiset Y on Z_(3^K m)."""

    def __init__(self, n):
        self.n = n
        self.K = R.v3(n)
        self.n3 = 3 ** self.K
        self.m = n // self.n3
        self.pp = [p ** k for p, k in R.factor(self.m).items()]
        self.X = []   # elements [r3, rm]
        self.Y = []
        self.fixX = 1  # digits of X below this index are not moved

    def ints(self, L):
        return [R.crt(r3, rm, self.n3, self.m) for r3, rm in L]

    def copy(self):
        q = Pair(self.n)
        q.X = [e[:] for e in self.X]
        q.Y = [e[:] for e in self.Y]
        q.fixX = self.fixX
        return q

    def move(self, rng):
        which = self.X if rng.random() < 0.7 else self.Y
        lo = self.fixX if which is self.X else 0
        i = rng.randrange(len(which))
        # move the element alone or with its equal twins
        idx = [i]
        if rng.random() < 0.7:
            idx = [t for t in range(len(which)) if which[t] == which[i]]
        if self.pp and rng.random() < 0.5:
            q = rng.choice(self.pp)
            t = rng.randrange(1, q)
            for k in idx:
                which[k][1] = (which[k][1] + t * (self.m // q)) % self.m
        else:
            if lo >= self.K:
                return
            pos = rng.randrange(lo, self.K)
            t = rng.randrange(1, 3)
            for k in idx:
                which[k][0] = (which[k][0] + t * 3 ** pos) % self.n3


def rm_palette(rng, m, units, kind):
    """a residue modulo m for each unit (units: number), by a palette."""
    f = R.factor(m)
    res = [0] * units
    mult = 1
    out = [0] * units
    # build residues prime power by prime power, combine by CRT step by step
    cur_mod = 1
    for p, k in f.items():
        q = p ** k
        if kind == 'equal':
            r = [rng.randrange(q)] * units
        elif kind == 'random':
            r = [rng.randrange(q) for _ in range(units)]
        elif kind == 'spread':
            base = list(range(p))
            rng.shuffle(base)
            r = [base[i % p] + p * (rng.randrange(q // p) if rng.random() < 0.3 else 0) for i in range(units)]
        else:  # few classes
            pool = [rng.randrange(q) for _ in range(rng.choice((2, 3)))]
            r = [rng.choice(pool) for _ in range(units)]
        # CRT
        new = []
        for i in range(units):
            x = out[i]
            while x % q != r[i] % q:
                x += cur_mod
            new.append(x)
        out = new
        cur_mod *= q
    return out


def make_Y(rng, P, kind=None):
    K = P.K
    m = P.m
    kind = kind or rng.choice(('222', '222', '222', '222', '33', '411', '42', '6', 'free'))
    if kind == '222':
        lev = rng.randrange(K)  # digit index of the split; split level lev + 1
        pre = [rng.randrange(3) for _ in range(lev)]
        rm = rm_palette(rng, m, 3, rng.choice(('equal', 'equal', 'random', 'few')))
        Y = []
        for c in range(3):
            suf = [rng.randrange(3) if rng.random() < 0.15 else 0 for _ in range(lev + 1, K)]
            r3 = digits_to_int(pre + [c] + suf)
            Y += [[r3, rm[c]], [r3, rm[c]]]
        if rng.random() < 0.15:   # a pair of two different elements
            i = rng.randrange(6)
            if P.pp:
                q = rng.choice(P.pp)
                Y[i][1] = (Y[i][1] + rng.randrange(1, q) * (m // q)) % m
    elif kind == '33':
        lev = rng.randrange(K)
        pre = [rng.randrange(3) for _ in range(lev)]
        rm = rm_palette(rng, m, 6, rng.choice(('equal', 'random', 'few')))
        Y = []
        l2 = rng.randrange(lev + 1, K + 1)
        for c in range(2):
            for t in range(3):
                ds = pre + [c] + [0] * (K - lev - 1)
                if l2 < K:
                    ds[l2] = t
                Y.append([digits_to_int(ds), rm[3 * c + t]])
    elif kind == '411':
        lev = rng.randrange(K)
        pre = [rng.randrange(3) for _ in range(lev)]
        rm = rm_palette(rng, m, 6, rng.choice(('equal', 'random', 'few')))
        Y = []
        for t, c in enumerate((0, 0, 0, 0, 1, 2)):
            Y.append([digits_to_int(pre + [c] + [0] * (K - lev - 1)), rm[t]])
    elif kind == '42':
        lev = rng.randrange(K)
        pre = [rng.randrange(3) for _ in range(lev)]
        rm = rm_palette(rng, m, 6, rng.choice(('equal', 'random', 'few')))
        Y = []
        for t, c in enumerate((0, 0, 0, 0, 1, 1)):
            Y.append([digits_to_int(pre + [c] + [0] * (K - lev - 1)), rm[t]])
    elif kind == '6':
        r3 = rng.randrange(P.n3)
        rm = rng.randrange(m)
        Y = [[r3, rm] for _ in range(6)]
    else:
        ds = tree(rng, 6, 0, K, 0.4)
        rm = rm_palette(rng, m, 6, rng.choice(('equal', 'random', 'few')))
        Y = [[digits_to_int(d), rm[i]] for i, d in enumerate(ds)]
    P.Y = Y


def make_X_split(rng, P, split, lev0=0):
    """X with the 3-split `split` at digit index lev0 (split level lev0 + 1); classes built of pairs and singles."""
    K = P.K
    m = P.m
    pre = [rng.randrange(3) for _ in range(lev0)]
    digs = rng.sample(range(3), len(split))
    units = []   # (class index, size 1 or 2)
    for ci, s in enumerate(split):
        k = s
        while k > 0:
            if k >= 2 and rng.random() < 0.85:
                units.append((ci, 2))
                k -= 2
            else:
                units.append((ci, 1))
                k -= 1
    rm = rm_palette(rng, m, len(units), rng.choice(('spread', 'spread', 'random', 'few', 'equal')))
    X = []
    for ci in range(len(split)):
        us = [u for u in range(len(units)) if units[u][0] == ci]
        sufs = tree(rng, len(us), lev0 + 1, K, rng.choice((0.0, 0.3, 0.6)))
        for u, suf in zip(us, sufs):
            r3 = digits_to_int(pre + [digs[ci]] + suf)
            for _ in range(units[u][1]):
                X.append([r3, rm[u]])
    P.X = X
    P.fixX = lev0 + 1


def make_X_1022(rng, P):
    """X of 3-split (10,2,2) at level 1; X_10 mostly (6,2,2) at a later level, with structures at 5 and 7."""
    K = P.K
    m = P.m
    # X_10: five units (pairs); P, P': one unit each
    shape = rng.choice(('622', '622', '622', '442', 'tree'))
    l10 = rng.randrange(1, K)          # digit index at which X_10 splits
    if shape == '622':
        l6 = rng.randrange(l10 + 1, K + 1)
        sufs = []
        for u in range(5):
            ds = [0] * K
            if u < 3:
                ds[l10] = 0
                if l6 < K:
                    ds[l6] = u
            else:
                ds[l10] = u - 2
            sufs.append(ds)
    elif shape == '442':
        la = rng.randrange(l10 + 1, K + 1)
        sufs = []
        for u, (c, t) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1), (2, 0))):
            ds = [0] * K
            ds[l10] = c
            if la < K:
                ds[la] = t
            sufs.append(ds)
    else:
        sufs = [[0] + t for t in tree(rng, 5, 1, K, 0.3)]
    kind5 = rng.choice(('a', 'a', 'b', 'c', 'd'))
    f = R.factor(m)
    rms = [0] * 7
    cur = 1
    for p, k in f.items():
        q = p ** k
        if p == 5:
            if kind5 == 'a':
                perm = list(range(5))
                rng.shuffle(perm)
                cl = [perm[0], perm[0], perm[1], perm[2], perm[3]]
                rng.shuffle(cl)
                cl += [perm[4], perm[4] if rng.random() < 0.8 else rng.randrange(5)]
            elif kind5 == 'b':
                perm = list(range(5))
                rng.shuffle(perm)
                cl = perm + [rng.randrange(5), rng.randrange(5)]
            elif kind5 == 'c':
                cl = [rng.randrange(5) for _ in range(7)]
            else:
                cl = [0] * 7
            r = [c + 5 * (rng.randrange(q // 5) if rng.random() < 0.3 else 0) for c in cl]
        elif p == 7:
            if rng.random() < 0.5:
                perm = list(range(7))
                rng.shuffle(perm)
                r = perm
            elif rng.random() < 0.5:
                r = [rng.randrange(7) for _ in range(7)]
            else:
                r = [0] * 7
            r = [x + 7 * (rng.randrange(q // 7) if rng.random() < 0.2 else 0) for x in r]
        else:
            r = [rng.randrange(q) if rng.random() < 0.3 else 0 for _ in range(7)]
        new = []
        for i in range(7):
            x = rms[i]
            while x % q != r[i] % q:
                x += cur
            new.append(x)
        rms = new
        cur *= q
    X = []
    for u in range(5):
        r3 = digits_to_int(sufs[u])   # digit 0 is 0
        X += [[r3, rms[u]], [r3, rms[u]]]
    for u, c in ((5, 1), (6, 2)):
        ds = [c] + [rng.randrange(3) if rng.random() < 0.2 else 0 for _ in range(1, K)]
        r3 = digits_to_int(ds)
        X += [[r3, rms[u]], [r3, rms[u]]]
    P.X = X
    P.fixX = 1


def run(mode, seed, seconds):
    rng = random.Random(seed)
    t0 = time.time()
    best_overall = -1
    starts = 0
    while time.time() - t0 < seconds:
        if mode == 'm1022':
            n = rng.choice((81 * 5, 243 * 5, 81 * 35, 243 * 5, 81 * 25, 243 * 35, 243 * 7, 729 * 5))
            P = Pair(n)
            make_X_1022(rng, P)
            make_Y(rng, P, rng.choice(('222', '222', '222', None)))
            steps = 40
        elif mode == 'splits':
            n = rng.choice((27 * 5, 81 * 5, 81 * 7, 81 * 35, 243, 243 * 5, 27 * 25))
            P = Pair(n)
            parts = [s for s in R.T14 if len(s) > 1]
            make_X_split(rng, P, rng.choice(parts), 0 if rng.random() < 0.8 else 1)
            make_Y(rng, P)
            steps = 12
        elif mode == 'c2a':
            n = rng.choice((81 * 5, 81 * 35, 243 * 35, 81 * 5 * 7 * 11, 243 * 5))
            P = Pair(n)
            lev0 = rng.choice((0, 1, 1, 1, 2))
            if rng.random() < 0.6:
                # (10,2,2) at digit lev0
                make_X_1022(rng, P)
                if lev0 > 0 and P.K > lev0 + 2:
                    c0 = rng.randrange(3)
                    for e in P.X:
                        e[0] = (c0 + 3 * e[0]) % P.n3
                    P.fixX = 2
            else:
                parts = [s for s in R.T14 if len(s) > 1]
                make_X_split(rng, P, rng.choice(parts), lev0)
            # Y splits at or before the level of X
            K = P.K
            m = P.m
            jx = P.fixX - 1
            lev = rng.randrange(0, jx + 1)
            rm = rm_palette(rng, m, 3, rng.choice(('equal', 'equal', 'equal', 'random', 'few')))
            Y = []
            kindY = rng.choice(('222', '222', '222', '33', '411'))
            pre = [P.X[0][0] // 3 ** i % 3 for i in range(lev)] if rng.random() < 0.7 else [rng.randrange(3) for _ in range(lev)]
            if kindY == '222':
                for c in range(3):
                    r3 = digits_to_int(pre + [c] + [0] * (K - lev - 1))
                    Y += [[r3, rm[c]], [r3, rm[c]]]
            elif kindY == '33':
                l2 = rng.randrange(lev + 1, K + 1)
                for c in range(2):
                    for t in range(3):
                        ds = pre + [c] + [0] * (K - lev - 1)
                        if l2 < K:
                            ds[l2] = t
                        Y.append([digits_to_int(ds), rm[0]])
            else:
                for c in (0, 0, 0, 0, 1, 2):
                    Y.append([digits_to_int(pre + [c] + [0] * (K - lev - 1)), rm[0]])
            P.Y = Y
            steps = 30
        elif mode == 'c1':
            n = rng.choice((81 * 5, 81 * 35, 27 * 35, 243 * 35, 81 * 25 * 7))
            P = Pair(n)
            if rng.random() < 0.7:
                make_X_1022(rng, P)
            else:
                parts = [s for s in R.T14 if len(s) > 1]
                make_X_split(rng, P, rng.choice(parts), 0)
            make_Y(rng, P, rng.choice(('6', '6', '42', '42', 'free')))
            steps = 30
        else:
            raise ValueError(mode)
        starts += 1
        X = P.ints(P.X)
        Y = P.ints(P.Y)
        res = R.analyse(X, Y, P.n)
        R.record(res, X, Y, P.n)
        cur = res[0]
        for st in range(steps):
            if time.time() - t0 > seconds:
                break
            Q = P.copy()
            Q.move(rng)
            if mode == 'c2a' and rng.random() < 0.5:
                Q.move(rng)
            X = Q.ints(Q.X)
            Y = Q.ints(Q.Y)
            res = R.analyse(X, Y, Q.n)
            R.record(res, X, Y, Q.n)
            if res[0] >= cur and (res[0] > cur or rng.random() < 0.6):
                P = Q
                cur = res[0]
        best_overall = max(best_overall, cur)
    print('mode %s seed %d: %d starts, largest |PP| at the end of a climb %d, %.0f s' % (mode, seed, starts, best_overall, time.time() - t0))
    R.report()


if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]))
