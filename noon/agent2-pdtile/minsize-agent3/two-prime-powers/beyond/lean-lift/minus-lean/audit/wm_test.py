# Audit of the Lean statement Corollary U-minus (card_exists_badAt_add_card_le), 30 November 2026.
# Every signing of every family; exact integers (Python integers for the polynomials, 64-bit integers of small size
# for the signed sums of remainders; the size is asserted).
#   BadAt e eps d : the cyclotomic polynomial Phi_d divides sum_i sg(eps_i) X^(e_i) in Z[X]
#   flipOdd e eps : the signing with eps_i negated where e_i % 2 == 1  (e_i as given, a natural number)
#   T1 = #{eps | exists d | 2^k n', BadAt e eps d}
#   T2 = #{eps | (exists d | n', BadAt e eps d) and (exists d | n', BadAt e (flipOdd e eps) d)}
#   T3 = #{eps | exists d | n', BadAt e eps d}
#   T4 = #{eps | exists d | n', BadAt e eps d and BadAt e (flipOdd e eps) d}
# statement:  T1 + T2 <= 2*T3 + T4.
import sys, itertools, random, time
import numpy as np


def polydivmod(a, b):
    """a, b lists of integers, lowest coefficient first, b monic; returns quotient and remainder"""
    a = a[:]
    db = len(b) - 1
    assert b[-1] == 1
    q = [0] * max(len(a) - db, 1)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return q, a[:db]


_cyc = {}


def cyclo(d):
    """Phi_d = (X^d - 1) divided exactly by the Phi_t, t | d, t < d"""
    if d in _cyc:
        return _cyc[d]
    p = [-1] + [0] * (d - 1) + [1]
    for t in range(1, d):
        if d % t == 0:
            p, r = polydivmod(p, cyclo(t))
            assert not any(r)
            while len(p) > 1 and p[-1] == 0:
                p.pop()
    _cyc[d] = p
    return p


_rem = {}


def remtable(d, amax):
    """row a: the remainder of X^a on division by Phi_d, got by multiplying by X and subtracting (exponent not reduced)"""
    t = _rem.get(d)
    if t is not None and t.shape[0] > amax:
        return t
    amax = max(amax, 64)
    phi = cyclo(d)
    deg = len(phi) - 1
    low = np.array(phi[:deg], dtype=np.int64)
    tab = np.zeros((amax + 1, deg), dtype=np.int64)
    row = np.zeros(deg, dtype=np.int64)
    row[0] = 1
    tab[0] = row
    for a in range(1, amax + 1):
        lead = row[deg - 1]
        new = np.zeros(deg, dtype=np.int64)
        new[1:] = row[:-1]
        new -= lead * low
        row = new
        tab[a] = row
    assert np.abs(tab).max() < 2 ** 40
    _rem[d] = tab
    return tab


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


_S = {}


def signs(m):
    if m not in _S:
        codes = np.arange(2 ** m, dtype=np.int64)
        _S[m] = np.array([[1 if (c >> i) & 1 else -1 for i in range(m)] for c in range(2 ** m)], dtype=np.int64).reshape(2 ** m, m)
    return _S[m]


def bad_sets(e, ds):
    """for each d: the Boolean vector over the signings (code: bit i set = eps_i true = +) of BadAt e eps d"""
    m = len(e)
    S = signs(m)
    out = {}
    amax = max(e) if m else 0
    for d in ds:
        R = remtable(d, amax)[list(e)] if m else np.zeros((0, len(cyclo(d)) - 1), dtype=np.int64)
        out[d] = ~((S @ R).any(axis=1))
    return out


def bad_lit(e, code, d):
    """one long division of the whole signed mask by Phi_d"""
    if not e:
        return True
    p = [0] * (max(e) + 1)
    for i, a in enumerate(e):
        p[a] += 1 if (code >> i) & 1 else -1
    q, r = polydivmod(p, cyclo(d))
    return not any(r)


def mask_of(bits):
    return sum(1 << i for i, b in enumerate(bits) if b)


def four(e, k, n1, lit=0, rnd=None):
    m = len(e)
    n = 2 ** k * n1
    D0 = divisors(n1)
    D1 = divisors(n)
    bs = bad_sets(e, D1)
    nl = 0
    if lit:
        for _ in range(lit):
            code = rnd.randrange(2 ** m)
            for d in D1:
                assert bool(bs[d][code]) == bad_lit(e, code, d), (e, code, d)
                nl += 1
    codes = np.arange(2 ** m)
    A = np.zeros(2 ** m, dtype=bool)
    for d in D0:
        A |= bs[d]
    B = np.zeros(2 ** m, dtype=bool)
    for d in D1:
        B |= bs[d]

    def twist(mask):
        idx = codes ^ mask
        t2 = int((A & A[idx]).sum())
        C = np.zeros(2 ** m, dtype=bool)
        for d in D0:
            C |= bs[d] & bs[d][idx]
        return t2, int(C.sum())
    T1, T3 = int(B.sum()), int(A.sum())
    mpar = mask_of([a % 2 == 1 for a in e])
    T2, T4 = twist(mpar)
    res = {"T": (T1, T2, T3, T4), "nl": nl}
    # variants: the twist by the second binary digit; the twist by the parity of the exponent reduced modulo n'
    res["dig2"] = twist(mask_of([(a >> 1) % 2 == 1 for a in e]))
    res["parred"] = twist(mask_of([(a % n1) % 2 == 1 for a in e]))
    # the text's form: the lowest binary digit (below k) of e mod 2^k that is not the same for all elements
    low = None
    for j in range(k):
        bits = [((a % 2 ** k) >> j) % 2 for a in e]
        if len(set(bits)) > 1:
            low = j
            res["textmask"] = twist(mask_of([b == 1 for b in bits]))
            break
    res["low"] = low
    res["allpar"] = len(set(a % 2 for a in e)) <= 1
    return res


class Stat:
    def __init__(self, name):
        self.name = name
        self.fam = self.sig = self.fails = self.eq = self.eq_pos = self.eq_more = 0
        self.more = self.less = self.maxdiff = 0
        self.beyondU = 0     # families where the bound 2*T3 - (T2 - T4) is below 2*T3 and T1 > 0
        self.text_checked = self.text_fail = self.text_const = self.text_const_fail = 0
        self.text_low_gt0 = 0
        self.v = {"noLast": 0, "double2nd": 0, "digit2 (k>=2)": 0, "parity of e mod n' (k>=1)": 0}
        self.first = {}
        self.nl = 0
        self.bykey = {}
        self.ex_more = None
        self.t0 = time.time()

    def add(self, e, k, n1, lit=0, rnd=None):
        r = four(e, k, n1, lit, rnd)
        T1, T2, T3, T4 = r["T"]
        self.nl += r["nl"]
        self.fam += 1
        self.sig += 2 ** len(e)
        b = self.bykey.setdefault((n1, k), [0, 0, 0, 0])
        b[0] += 1
        if T1 + T2 > 2 * T3 + T4:
            self.fails += 1
            b[1] += 1
            self.first.setdefault("MAIN", (e, k, n1, r["T"]))
        if T1 + T2 == 2 * T3 + T4:
            self.eq += 1
            if T1 > 0:
                self.eq_pos += 1
                b[2] += 1
                if T2 > T4:
                    self.eq_more += 1
        if T2 > T4:
            self.more += 1
            b[3] += 1
            self.maxdiff = max(self.maxdiff, T2 - T4)
            if self.ex_more is None or (len(e), T4 - T2) < (len(self.ex_more[0]), self.ex_more[3][3] - self.ex_more[3][1]):
                self.ex_more = (e, k, n1, r["T"])
            if T1 > 0:
                self.beyondU += 1
        if T2 < T4:
            self.less += 1

        def bad(key, cond, extra=None):
            if cond:
                self.v[key] += 1
                self.first.setdefault(key, (e, k, n1, r["T"], extra))
        bad("noLast", T1 + T2 > 2 * T3)
        bad("double2nd", T1 + 2 * T2 > 2 * T3 + T4)
        if k >= 2:
            t2, t4 = r["dig2"]
            bad("digit2 (k>=2)", T1 + t2 > 2 * T3 + t4, (t2, t4))
        if k >= 1:
            t2, t4 = r["parred"]
            bad("parity of e mod n' (k>=1)", T1 + t2 > 2 * T3 + t4, (t2, t4))
        # the text's inequality, with the lowest digit that is not constant
        if k >= 1:
            if r["low"] is None:
                self.text_const += 1
                if T1 != T3:
                    self.text_const_fail += 1
                    self.first.setdefault("TEXT all digits constant, |Bad| != |A|", (e, k, n1, r["T"]))
            else:
                self.text_checked += 1
                if r["low"] > 0:
                    self.text_low_gt0 += 1
                t2, t4 = r["textmask"]
                if T1 + t2 > 2 * T3 + t4:
                    self.text_fail += 1
                    self.first.setdefault("TEXT lowest digit not constant", (e, k, n1, r["T"], (t2, t4)))

    def report(self):
        print(f"RUN {self.name}: families {self.fam}, signings {self.sig}, FAILS {self.fails}, equality {self.eq} "
              f"(with T1 > 0: {self.eq_pos}; of these with T2 > T4: {self.eq_more}), families with T2 > T4 {self.more} "
              f"(largest T2 - T4: {self.maxdiff}; with T1 > 0: {self.beyondU}), with T2 < T4 {self.less}, "
              f"long divisions compared {self.nl}, seconds {time.time() - self.t0:.1f}")
        print(f"   text's form (lowest digit not constant, k >= 1): checked {self.text_checked} (digit above the parity: "
              f"{self.text_low_gt0}), fails {self.text_fail}; all digits constant: {self.text_const}, |Bad| != |A| in {self.text_const_fail}")
        print("   variants, families where the variant fails:", self.v)
        print("   by (n', k): (families, fails, equality with T1 > 0, T2 > T4):", {key: tuple(v) for key, v in sorted(self.bykey.items())})
        for key, f in self.first.items():
            print(f"   first failure of {key}: {f}")
        if self.ex_more:
            print(f"   a family with T2 > T4: {self.ex_more}")
        sys.stdout.flush()


def exhaustive(plan, name):
    st = Stat(name)
    rnd = random.Random(5)
    c = 0
    for (n1, k, mmax) in plan:
        n = 2 ** k * n1
        for m in range(0, mmax + 1):
            for e in itertools.combinations_with_replacement(range(n), m):
                c += 1
                st.add(e, k, n1, lit=(2 if c % 211 == 0 else 0), rnd=rnd)
    st.report()


def rand_family(rnd, n1s, ks, mmax):
    n1 = rnd.choice(n1s)
    k = rnd.choice(ks)
    n = 2 ** k * n1
    m = rnd.randrange(0, mmax + 1)
    mode = rnd.randrange(5)
    if mode == 0:
        e = [rnd.randrange(n) for _ in range(m)]
    elif mode == 1:   # exponents not reduced: up to 3n
        e = [rnd.randrange(3 * n) for _ in range(m)]
    elif mode == 2:   # few residues, repeated
        pool = [rnd.randrange(n) for _ in range(rnd.choice([1, 2, 3]))]
        e = [rnd.choice(pool) + n * rnd.randrange(2) for _ in range(m)]
    elif mode == 3:   # progressions with a step n/p, and pairs a, a + n/2
        e = []
        while len(e) < m:
            a = rnd.randrange(n)
            ps = [p for p in (2, 3, 5, 7) if n % p == 0]
            if not ps:
                e.append(a)
                continue
            p = rnd.choice(ps)
            e += [(a + j * (n // p)) % n for j in range(p)]
        e = e[:m]
    else:             # the residues modulo n' from progressions, the residues modulo 2^k free
        e = []
        while len(e) < m:
            a = rnd.randrange(n1)
            ps = [p for p in (3, 5, 7) if n1 % p == 0]
            if not ps:
                e.append(rnd.randrange(n))
                continue
            p = rnd.choice(ps)
            for j in range(p):
                x = (a + j * (n1 // p)) % n1
                r = rnd.randrange(2 ** k)
                e.append(next(t for t in range(x, n + n1, n1) if t % 2 ** k == r) if n1 % 2 == 1 else rnd.randrange(n))
        e = e[:m]
    return tuple(e), k, n1


def randrun(seed, N, n1s, ks, mmax, name):
    rnd = random.Random(seed)
    st = Stat(f"{name}, seed {seed}")
    for c in range(N):
        e, k, n1 = rand_family(rnd, n1s, ks, mmax)
        st.add(e, k, n1, lit=(1 if c % 61 == 0 else 0), rnd=rnd)
    st.report()


def crt(res, mods):
    """the least natural number with the given residues (moduli pairwise coprime)"""
    N = 1
    for q in mods:
        N *= q
    for t in range(N):
        if all(t % q == r for r, q in zip(res, mods)):
            return t
    raise ValueError


def designed(rnd, n1, k):
    """a family with a signing (all +) bad at p, and whose twist by the parity is bad at q; p, q primes dividing n'"""
    primes = [p for p in (3, 5, 7) if n1 % p == 0]
    for _ in range(1000):
        p, q = rnd.sample(primes, 2)
        t = rnd.choice([1, 2, 3])
        m = p * t
        if not 7 <= m <= 11:
            continue
        cs = [c for c in range(-3, 4) if (q * c - m) % 2 == 0 and abs(q * c) <= m]
        if not cs:
            continue
        c = rnd.choice(cs)
        plus, minus = (m + q * c) // 2, (m - q * c) // 2
        if c < 0:
            plus, minus = minus, plus
        # 'minus' pairs with one y each and opposite twists, and |c| of the twist + at every y
        ys = [rnd.randrange(q) for _ in range(minus)]
        yt = [(y, 1) for y in ys] + [(y, 0) for y in ys] + [(y, 0) for y in range(q) for _ in range(abs(c))]
        assert len(yt) == m
        rnd.shuffle(yt)
        xs = [x for x in range(p) for _ in range(t)]
        others = [r for r in (3, 5, 7) if n1 % r == 0 and r not in (p, q)]
        flip = rnd.randrange(2)
        e = []
        for x, (y, tw) in zip(xs, yt):
            res = [x, y] + [rnd.randrange(r) for r in others]
            mods = [p, q] + others
            par = tw ^ flip
            hi = rnd.randrange(2 ** (k - 1)) if k >= 1 else 0
            res.append(par + 2 * hi if k >= 1 else 0)
            mods.append(2 ** k)
            # n' may have further factors (none in the list used); the residue modulo n' is then the least one
            assert n1 == p * q * (others[0] if others else 1)
            e.append(crt(res, mods) + (2 ** k * n1) * rnd.choice([0, 0, 0, 1]))
        return tuple(e)
    raise ValueError


def designedrun(seed, N):
    rnd = random.Random(seed)
    st = Stat(f"designed families of 7 to 11 elements on n' = 15, 21, 35, 105, k = 1, 2, 3, seed {seed}")
    sizes = {}
    for c in range(N):
        n1 = rnd.choice([15, 21, 35, 105])
        k = rnd.choice([1, 1, 2, 3])
        e = designed(rnd, n1, k)
        sizes[len(e)] = sizes.get(len(e), 0) + 1
        st.add(e, k, n1, lit=(1 if c % 97 == 0 else 0), rnd=rnd)
    st.report()
    print("   families by number of elements:", dict(sorted(sizes.items())))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "self":
        try:
            import sympy
            X = sympy.Symbol("x")
            ok = all(list(reversed(sympy.Poly(sympy.cyclotomic_poly(d, X), X).all_coeffs())) == cyclo(d) for d in range(1, 211))
            print("cyclotomic polynomials 1..210 equal to sympy's:", ok)
        except ImportError:
            print("sympy not available; Phi_105 has the coefficient -2:", -2 in cyclo(105), "; degrees:",
                  [len(cyclo(d)) - 1 for d in (1, 2, 3, 4, 5, 6, 7, 8, 9, 15, 105)])
        for e, k, n1 in [((0, 1), 1, 1), ((0, 2), 2, 1), ((0, 1, 2), 0, 3), ((), 2, 3), ((7,), 3, 5), ((0, 3), 1, 3), ((0, 1, 2, 3, 4, 5), 1, 3)]:
            print(e, k, n1, four(e, k, n1))
    elif what == "exh":
        exhaustive([(1, 0, 7), (1, 1, 8), (1, 2, 8), (1, 3, 6), (3, 0, 7), (3, 1, 7), (3, 2, 5), (3, 3, 4),
                    (5, 0, 6), (5, 1, 6), (5, 2, 4), (5, 3, 3), (7, 0, 5), (7, 1, 5), (7, 2, 4), (9, 0, 5), (9, 1, 5),
                    (9, 2, 3), (15, 0, 4), (15, 1, 4), (15, 2, 3)], "exhaustive: every multiset of 0..n-1, n' odd")
    elif what == "rand":
        randrun(int(sys.argv[2]), int(sys.argv[3]), [1, 3, 5, 7, 9, 15, 21, 25, 27, 35, 45, 105], [0, 1, 2, 3], 9, "random, n' odd, m <= 9")
    elif what == "randbig":
        randrun(int(sys.argv[2]), int(sys.argv[3]), [3, 9, 15, 21, 35, 105], [1, 2, 3], 11, "random, n' odd, m <= 11")
    elif what == "designed":
        designedrun(int(sys.argv[2]), int(sys.argv[3]))
    elif what == "even":
        randrun(int(sys.argv[2]), int(sys.argv[3]), [2, 4, 6, 8, 10, 12, 18, 20, 30], [0, 1, 2], 9, "n' EVEN (excluded by the hypothesis), random, m <= 9")
        exhaustive([(2, 0, 6), (2, 1, 7), (2, 2, 5), (4, 1, 5), (4, 2, 4), (6, 0, 5), (6, 1, 5), (6, 2, 3), (10, 1, 4), (12, 1, 3)],
                   "n' EVEN (excluded by the hypothesis), exhaustive: every multiset of 0..n-1")
