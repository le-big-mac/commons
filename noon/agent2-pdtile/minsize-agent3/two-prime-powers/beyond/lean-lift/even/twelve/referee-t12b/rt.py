# Referee's engine and tests (part: the eighteen rows other than (8,2,2)).
# Written from the definition: a signing eps of a multiset B on Z_n is bad at d (d | n) when
# sum_b eps_b x^(b mod d) is divisible by the cyclotomic polynomial Phi_d (exact integers).
# Nothing here is taken from the author's programs.
import sys, time, random
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def vp(x, p):
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a


def polydiv(a, b):
    a = a[:]
    db = len(b) - 1
    q = [0] * (len(a) - db)
    for k in range(len(a) - 1, db - 1, -1):
        c = a[k]
        if c:
            q[k - db] = c
            for i in range(db + 1):
                a[k - db + i] -= c * b[i]
    assert not any(a)
    return q


_cyc = {}


def cyclo(d):
    if d in _cyc:
        return _cyc[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in divisors(d):
        if e < d:
            num = polydiv(num, cyclo(e))
    _cyc[d] = num
    return num


def redtable(d):
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    T = np.zeros((d, deg), dtype=np.int64)
    v = np.zeros(deg, dtype=np.int64)
    v[0] = 1
    for k in range(d):
        T[k] = v
        c = v[deg - 1]
        w = np.zeros(deg, dtype=np.int64)
        w[1:] = v[:-1]
        if c:
            w -= c * low
        v = w
    e0 = np.zeros(deg, dtype=np.int64)
    e0[0] = 1
    assert (v == e0).all()  # x^d = 1 modulo Phi_d
    return T


_signs = {}


def signs(m):
    # half of the signings: the first sign is +1 (bad sets are closed under negation)
    if m not in _signs:
        k = np.arange(2 ** (m - 1))
        S = np.ones((2 ** (m - 1), m))
        for i in range(1, m):
            S[:, i] = 1 - 2 * ((k >> (i - 1)) & 1)
        _signs[m] = (S, S.sum(axis=1).astype(np.int64))
    return _signs[m]


class Eng:
    def __init__(self, n):
        self.n = n
        self.divs = divisors(n)
        rng = np.random.RandomState(12345 + n)
        self.T = {}
        self.P = {}
        for d in self.divs:
            T = redtable(d).astype(np.float64)
            assert np.abs(T).max() < 1e6
            r = rng.randint(-999, 1000, size=T.shape[1]).astype(np.float64)
            self.T[d] = T
            self.P[d] = T @ r

    def masks(self, B):
        S, _ = signs(len(B))
        Ba = np.asarray(B)
        out = {}
        for d in self.divs:
            idx = Ba % d
            p = S @ self.P[d][idx]
            cand = np.nonzero(p == 0)[0]
            m = np.zeros(S.shape[0], dtype=bool)
            if len(cand):
                full = S[cand] @ self.T[d][idx]
                ok = ~full.any(axis=1)
                m[cand[ok]] = True
            out[d] = m
        return out


_eng = {}


def eng(n):
    if n not in _eng:
        _eng[n] = Eng(n)
    return _eng[n]


def split3(B, n):
    a = vp(n, 3)
    for j in range(1, a + 1):
        cl = {}
        q = 3 ** j
        for b in B:
            cl[b % q] = cl.get(b % q, 0) + 1
        if len(cl) > 1:
            return j, tuple(sorted(cl.values(), reverse=True))
    return None, (len(B),)


def live_levels(B, p, n):
    res = []
    for i in range(1, vp(n, p) + 1):
        g = {}
        for b in B:
            g.setdefault(b % p ** (i - 1), set()).add(b % p ** i)
        if any(len(s) == p for s in g.values()):
            res.append(i)
    return res


# Theorem A's table: split -> (II \ F0, III \ F0, Bad \ F0)
TABLE = {
    (12,): (0, 0, 8), (11, 1): (0, 0, 8), (10, 2): (4, 80, 92), (9, 3): (0, 126, 134), (8, 4): (0, 48, 56),
    (7, 5): (16, 128, 152), (6, 6): (0, 84, 92), (10, 1, 1): (94, 0, 102), (9, 2, 1): (0, 0, 8),
    (8, 3, 1): (78, 0, 86), (8, 2, 2): (114, 32, 154), (7, 4, 1): (70, 0, 78), (7, 3, 2): (26, 72, 106),
    (6, 5, 1): (80, 0, 88), (6, 4, 2): (120, 24, 152), (6, 3, 3): (78, 48, 134), (5, 5, 2): (32, 64, 104),
    (5, 4, 3): (80, 60, 148), (4, 4, 4): (130, 0, 138),
}


def analyse(B, n):
    E = eng(n)
    mk = E.masks(B)
    _, sums = signs(len(B))
    F0 = sums == 0
    assert (mk[1] == F0).all()
    j0, sp = split3(B, n)
    z = np.zeros(len(sums), dtype=bool)
    II = z.copy()
    III = z.copy()
    N = z.copy()
    low = z.copy()
    bad = z.copy()
    for d, m in mk.items():
        bad |= m
        a = vp(d, 3)
        if a == 0:
            N |= m
        elif j0 is None or a < j0:
            low |= m
        elif a == j0:
            II |= m
        else:
            III |= m
    nz = ~F0
    assert not (low & ~N).any()  # Lemma T, first case
    return sp, 2 * int((II & nz).sum()), 2 * int((III & nz).sum()), 2 * int((N & nz).sum()), 2 * int((bad & nz).sum())


# ---------- generators ----------
def crt_coeffs(n):
    # prime powers of n and the idempotents
    out = []
    x = n
    p = 3
    while x > 1:
        if x % p == 0:
            q = p ** vp(x, p)
            x //= q
            m = n // q
            out.append((p, q, m * pow(m, -1, q) % n))
        p += 2
    return out


def tree_residues(m, p, k, rng, top=None):
    # m residues modulo p^k laid as a random tree with few classes; top: forced sizes of the classes at the first level
    res = [0] * m
    groups = [list(range(m))]
    for lev in range(k):
        new = []
        for g in groups:
            if lev == 0 and top is not None:
                digs = rng.sample(range(p), len(top))
                idx = g[:]
                rng.shuffle(idx)
                pos = 0
                parts = []
                for dg, sz in zip(digs, top):
                    parts.append((dg, idx[pos:pos + sz]))
                    pos += sz
            else:
                if len(g) == 1 or rng.random() < 0.35:
                    c = 1
                else:
                    c = rng.randint(2, min(p, len(g)))
                digs = rng.sample(range(p), c)
                # weights: often one heavy class
                if rng.random() < 0.6:
                    w = [4.0] + [1.0] * (c - 1)
                else:
                    w = [1.0] * c
                parts = {dg: [] for dg in digs}
                # make every chosen digit occupied when possible
                idx = g[:]
                rng.shuffle(idx)
                for t, e in enumerate(idx):
                    if t < c:
                        parts[digs[t]].append(e)
                    else:
                        parts[rng.choices(digs, w)[0]].append(e)
                parts = list(parts.items())
            for dg, els in parts:
                if els:
                    for e in els:
                        res[e] += dg * p ** lev
                    new.append(els)
        groups = new
    return res


def gen_multiset(n, m, rng, top3=None, j0=1):
    cc = crt_coeffs(n)
    B = [0] * m
    for p, q, idem in cc:
        k = vp(q, p)
        if p == 3 and top3 is not None:
            if j0 == 1 or k < 3:
                r = tree_residues(m, p, k, rng, top=top3)
            else:
                r = [3 * x for x in tree_residues(m, p, k - 1, rng, top=top3)]
        else:
            r = tree_residues(m, p, k, rng)
        for e in range(m):
            B[e] = (B[e] + r[e] * idem) % n
    return B


def propose(B, n, rng):
    cc = crt_coeffs(n)
    B = B[:]
    for _ in range(1 if rng.random() < 0.7 else 2):
        e = rng.randrange(len(B))
        p, q, idem = rng.choice(cc)
        k = vp(q, p)
        o = rng.randrange(len(B))
        t = rng.randint(0, k)
        r_new = (B[o] % p ** t) + p ** t * rng.randrange(p ** (k - t))
        r_old = B[e] % q
        B[e] = (B[e] + (r_new - r_old) * idem) % n
    return B


MODS_III = [45, 135, 225, 315, 405, 675, 945, 1575, 63, 189, 495, 3465]
MODS_II = [15, 45, 75, 105, 135, 225, 315, 525, 165, 1155, 175 * 3, 945]


class Rec:
    def __init__(self):
        self.best = {}
        self.count = {}
        self.fail = []
        self.total = 0
        self.above = []

    def see(self, B, n):
        sp, a2, a3, an, ab = analyse(B, n)
        self.total += 1
        key = (sp, n)
        self.count[key] = self.count.get(key, 0) + 1
        b = self.best.setdefault(sp, [0, 0, 0, 0, None, None, None])
        if a2 > b[0]:
            b[0] = a2
            b[4] = (n, sorted(B))
        if a3 > b[1]:
            b[1] = a3
            b[5] = (n, sorted(B))
        if ab > b[2]:
            b[2] = ab
            b[6] = (n, sorted(B))
        if an > b[3]:
            b[3] = an
        t = TABLE[sp]
        if a2 > t[0] or a3 > t[1] or ab > t[2] or an > 8:
            self.fail.append((sp, n, sorted(B), a2, a3, an, ab))
            print("FAILURE", sp, n, sorted(B), "II", a2, "III", a3, "N'", an, "Bad\\F0", ab, flush=True)
        if ab > 154:
            self.above.append((n, sorted(B), ab))
            print("ABOVE 154:", n, sorted(B), ab, flush=True)
        return sp, a2, a3, an, ab

    def report(self, title):
        print("==", title)
        print("multisets evaluated:", self.total)
        bysplit = {}
        bymod = {}
        for (sp, n), c in self.count.items():
            bysplit[sp] = bysplit.get(sp, 0) + c
            bymod[n] = bymod.get(n, 0) + c
        print("by modulus:", dict(sorted(bymod.items())))
        print("split | multisets | max II (allowed) | max III (allowed) | max Bad\\F0 (allowed) | max N'")
        for sp in TABLE:
            if sp in self.best:
                b = self.best[sp]
                t = TABLE[sp]
                print(" ", sp, "|", bysplit[sp], "|", b[0], "(%d)" % t[0], "|", b[1], "(%d)" % t[1], "|", b[2], "(%d)" % t[2], "|", b[3])
                print("     witness II:", b[4])
                print("     witness III:", b[5])
                print("     witness Bad:", b[6])
        print("FAILURES:", len(self.fail), self.fail[:20])
        print("above 154:", self.above[:20])
        sys.stdout.flush()


def climb(rec, target, obj, tend, rng, mods):
    # hill-climb for one split and one objective (0: II, 1: III, 2: Bad \ F0) until time tend
    while time.time() < tend:
        n = rng.choice(mods)
        j0 = 1
        if vp(n, 3) >= 3 and rng.random() < 0.2:
            j0 = 2
        # a batch of starts; keep the best
        cur = None
        for _ in range(12):
            B = gen_multiset(n, 12, rng, top3=target if target != (12,) else None, j0=j0)
            r = rec.see(B, n)
            if r[0] != target:
                continue
            val = (r[1], r[2], r[4])[obj]
            if cur is None or val > cur[0]:
                cur = (val, B)
        if cur is None:
            continue
        stale = 0
        while stale < 120 and time.time() < tend:
            B2 = propose(cur[1], n, rng)
            if split3(B2, n)[1] != target:
                continue
            r = rec.see(B2, n)
            val = (r[1], r[2], r[4])[obj]
            if val > cur[0]:
                cur = (val, B2)
                stale = 0
            elif val == cur[0]:
                cur = (val, B2)
                stale += 1
            else:
                stale += 1


def mode_rows(argv):
    seed = int(argv[0])
    budget = float(argv[1])
    which = [int(x) for x in argv[2].split(",")]
    rng = random.Random(seed)
    splits = [sp for sp in TABLE if sp != (8, 2, 2)]
    todo = [splits[i] for i in which]
    jobs = []
    for sp in todo:
        t = TABLE[sp]
        if t[0] > 0:
            jobs.append((sp, 0))
        if t[1] > 0:
            jobs.append((sp, 1))
        jobs.append((sp, 2))
    per = budget / len(jobs)
    rec = Rec()
    t0 = time.time()
    for sp, obj in jobs:
        mods = MODS_II if obj == 0 else MODS_III
        if sp in ((12,), (11, 1), (9, 2, 1)):
            mods = MODS_II + MODS_III
        climb(rec, sp, obj, time.time() + per, rng, mods)
    rec.report("rows, seed %d, splits %s, hill-climbing per split for II, III, Bad\\F0; %.0f s" % (seed, todo, time.time() - t0))


def mode_search(argv):
    # aimed at 1080 or more: perturbations of the known multisets carried to larger moduli, hill-climbing on Bad \ F0
    seed = int(argv[0])
    budget = float(argv[1])
    rng = random.Random(seed)
    rec = Rec()
    base = [(45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]),
            (315, [48, 132, 172, 180, 180, 186, 219, 225, 230, 234, 266, 298])]
    mults = {45: [1, 3, 5, 7, 11, 15, 21, 35, 9, 25], 315: [1, 3, 5]}
    tend = time.time() + budget
    best = 0
    t0 = time.time()
    while time.time() < tend:
        n0, B0 = rng.choice(base)
        k = rng.choice(mults[n0])
        n = n0 * k
        if rng.random() < 0.5:
            # carry up as k*B (the same structure, room for new residues)
            B = [(k * b) % n for b in B0]
        else:
            # lift each residue at random
            B = [(b + n0 * rng.randrange(k)) % n for b in B0]
        r = rec.see(B, n)
        cur = (r[4], B)
        stale = 0
        while stale < 150 and time.time() < tend:
            B2 = propose(cur[1], n, rng)
            r = rec.see(B2, n)
            if r[4] >= cur[0]:
                stale = 0 if r[4] > cur[0] else stale + 1
                cur = (r[4], B2)
            else:
                stale += 1
            if r[4] > best:
                best = r[4]
    rec.report("search aimed at 1080 (Bad\\F0 >= 156), seed %d, %.0f s; largest Bad\\F0 met %d" % (seed, time.time() - t0, best))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "rows":
        mode_rows(sys.argv[2:])
    elif mode == "search":
        mode_search(sys.argv[2:])
    elif mode == "one":
        n = int(sys.argv[2])
        B = [int(x) for x in sys.argv[3].split(",")]
        print(n, B, analyse(B, n))
