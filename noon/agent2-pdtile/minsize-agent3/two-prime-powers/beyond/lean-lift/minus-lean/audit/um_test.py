# Audit of the Lean statement U-minus (card_exists_exists_levelBad_add_card_le), 30 November 2026.
# Every signing of every family, exact integers.  A group is a tuple of moduli (0 stands for Z):
# (0,) = Z, (2,) = Z/2, (3,) = Z/3, (4,) = Z/4, (0,0) = Z^2.  A value is a tuple of that length.
# The four cardinalities of the statement, for pos, systems val[c], K:
#   T1(K) = #{eps | exists c, exists j <= K, levelBad pos (val c) eps j}
#   T2    = #{eps | (exists c, levelBad .. 0) and (exists c, levelBad .. 1)}
#   T3    = #{eps | exists c, levelBad .. 0}
#   T4    = #{eps | exists c, csum pos (val c) eps 2 0 = 0 and csum pos (val c) eps 2 1 = 0}
# statement:  T1(K) + T2 <= 2*T3 + T4.
import sys, itertools, random, time


def red(s, mod):
    return tuple((x % q) if q else x for x, q in zip(s, mod))


def sg(b):
    return 1 if b else -1


# ---- word for word after Pnq/EvenTwice.lean ----
def csum_lit(pos, val, eps, M, r, mod):
    s = [0] * len(mod)
    for k in range(len(pos)):
        if pos[k] % M == r:
            for i in range(len(mod)):
                s[i] += sg(eps[k]) * val[k][i]
        else:
            pass  # adds 0
    return red(s, mod)


def levelBad_lit(pos, val, eps, j, mod):
    zero = tuple(0 for _ in mod)
    if j == 0:
        s = [0] * len(mod)
        for k in range(len(pos)):
            for i in range(len(mod)):
                s[i] += sg(eps[k]) * val[k][i]
        return red(s, mod) == zero
    j0 = j - 1  # level j0 + 1
    for r in range(2 ** j0):
        if csum_lit(pos, val, eps, 2 ** (j0 + 1), r, mod) != csum_lit(pos, val, eps, 2 ** (j0 + 1), r + 2 ** j0, mod):
            return False
    return True


# ---- faster: only the occupied classes (the other class sums are 0 on both sides) ----
def levels_fast(pos, val, eps, Kmax, mod):
    """returns (list of levelBad for j = 0..Kmax, list FU[d] for d = 0..Kmax: every class modulo 2^d has sum 0,
    and the pair (csum 2 0 = 0, csum 2 1 = 0))"""
    nd = len(mod)
    zero = (0,) * nd
    m = len(pos)
    sv = [tuple(sg(eps[k]) * x for x in val[k]) for k in range(m)]
    tot = [0] * nd
    for k in range(m):
        for i in range(nd):
            tot[i] += sv[k][i]
    lv = [red(tot, mod) == zero]
    fu = [lv[0]]
    two = None
    for j in range(1, Kmax + 1):
        M = 1 << j
        h = M >> 1
        d = {}
        for k in range(m):
            r = pos[k] % M
            a = d.get(r)
            if a is None:
                d[r] = list(sv[k])
            else:
                for i in range(nd):
                    a[i] += sv[k][i]
        dd = {r: red(a, mod) for r, a in d.items()}
        ok = True
        for r in dd:
            r0 = r % h
            if dd.get(r0, zero) != dd.get(r0 + h, zero):
                ok = False
                break
        lv.append(ok)
        fu.append(all(v == zero for v in dd.values()))
        if j == 1:
            two = (dd.get(0, zero) == zero, dd.get(1, zero) == zero)
    return lv, fu, two


def counts(pos, systems, Kmax, mod, lit=False):
    """T1 list (K = 0..Kmax), T2, T3, T4, and for the variants: T2same, T4all, T2lev2, FU list"""
    m = len(pos)
    KK = max(Kmax, 2)
    T1 = [0] * (Kmax + 1)
    FUc = [0] * (Kmax + 1)
    T2 = T3 = T4 = T2same = T4all = T2lev2 = 0
    zero = (0,) * len(mod)
    nlit = 0
    for eps in itertools.product((False, True), repeat=m):
        anyc = [False] * (KK + 1)
        anyfu = [False] * (KK + 1)
        t4 = False
        t4all = True
        same = False
        for val in systems:
            lv, fu, two = levels_fast(pos, val, eps, KK, mod)
            if lit:
                for j in range(KK + 1):
                    assert lv[j] == levelBad_lit(pos, val, eps, j, mod), (pos, val, eps, j, mod)
                    nlit += 1
                c0 = csum_lit(pos, val, eps, 2, 0, mod) == zero
                c1 = csum_lit(pos, val, eps, 2, 1, mod) == zero
                assert (c0, c1) == two
                for d in range(KK + 1):
                    assert fu[d] == all(csum_lit(pos, val, eps, 2 ** d, r, mod) == zero for r in range(2 ** d))
            for j in range(KK + 1):
                if lv[j]:
                    anyc[j] = True
                if fu[j]:
                    anyfu[j] = True
            if two[0] and two[1]:
                t4 = True
            else:
                t4all = False
            if lv[0] and lv[1]:
                same = True
        first = None
        for j in range(Kmax + 1):
            if anyc[j]:
                first = j
                break
        if first is not None:
            for K in range(first, Kmax + 1):
                T1[K] += 1
        for K in range(Kmax + 1):
            if anyfu[K]:
                FUc[K] += 1
        T3 += anyc[0]
        T2 += (anyc[0] and anyc[1])
        T4 += t4
        T4all += (t4all and len(systems) > 0)
        T2same += same
        T2lev2 += anyfu[2]   # (name kept) the signings for which, for some c, every class modulo 4 has sum 0
    return T1, T2, T3, T4, T2same, T4all, T2lev2, FUc, nlit


class Stat:
    def __init__(self, name):
        self.name = name
        self.fam = self.sig = self.checks = self.fails = 0
        self.eq = self.eq_pos = self.eq_more = 0
        self.more = self.less = 0          # families with T2 > T4, with T2 < T4
        self.tors = 0                      # families with T2same != T4
        self.v = {k: 0 for k in ("noLast", "oneC2nd", "double2nd", "allCLast", "lastSame", "minusFU_Kge1",
                                 "minusFU_K0", "lastFU2")}
        self.first = {}
        self.nlit = 0
        self.byK = {}
        self.eq_small = None
        self.t0 = time.time()

    def add(self, pos, systems, Kmax, mod, lit=False):
        T1, T2, T3, T4, T2same, T4all, T2lev2, FUc, nlit = counts(pos, systems, Kmax, mod, lit)
        self.nlit += nlit
        self.fam += 1
        self.sig += 2 ** len(pos)
        if T2 > T4:
            self.more += 1
        if T2 < T4:
            self.less += 1
        if T2same != T4:
            self.tors += 1
            assert T2same > T4
        for K in range(Kmax + 1):
            self.checks += 1
            l, r = T1[K] + T2, 2 * T3 + T4
            b = self.byK.setdefault(K, [0, 0, 0])
            b[0] += 1
            if l > r:
                self.fails += 1
                b[1] += 1
                self.first.setdefault("MAIN", (pos, systems, K, mod, T1[K], T2, T3, T4))
            if l == r:
                self.eq += 1
                if T1[K] > 0:
                    self.eq_pos += 1
                    b[2] += 1
                    if T2 > T4:
                        self.eq_more += 1
                        if self.eq_small is None or len(pos) < len(self.eq_small[0]):
                            self.eq_small = (pos, systems, K, mod, T1[K], T2, T3, T4)

            def bad(key, cond):
                if cond:
                    self.v[key] += 1
                    self.first.setdefault(key, (pos, systems, K, mod, T1[K], T2, T3, T4, T2same, T4all, T2lev2, FUc[K]))
            bad("noLast", T1[K] + T2 > 2 * T3)
            bad("oneC2nd", T1[K] + T2same > 2 * T3 + T4)
            bad("double2nd", T1[K] + 2 * T2 > 2 * T3 + T4)
            bad("allCLast", T1[K] + T2 > 2 * T3 + T4all)
            bad("lastSame", T1[K] + T2 > 2 * T3 + T2same)
            if K >= 1:
                bad("minusFU_Kge1", T1[K] + T2 + FUc[K] > 2 * T3 + T4)
            else:
                bad("minusFU_K0", T1[K] + T2 + FUc[K] > 2 * T3 + T4)
            bad("lastFU2", T1[K] + T2 > 2 * T3 + T2lev2)

    def report(self):
        print(f"RUN {self.name}: families {self.fam}, signings {self.sig}, checks (family, K) {self.checks}, "
              f"U-minus FAILS {self.fails}, equality {self.eq} (with T1 > 0: {self.eq_pos}; of these with T2 > T4: {self.eq_more}), "
              f"families with T2 > T4 {self.more}, with T2 < T4 {self.less}, with T2same != T4 {self.tors}, "
              f"literal comparisons {self.nlit}, seconds {time.time() - self.t0:.1f}")
        print("   by K (checks, fails, equality with T1 > 0):", {K: tuple(v) for K, v in sorted(self.byK.items())})
        print("   variants, number of checks where the variant fails:", self.v)
        for k, f in self.first.items():
            print(f"   first failure of {k}: {f}")
        if self.eq_small:
            print(f"   an equality with T2 > T4: {self.eq_small}")
        sys.stdout.flush()


def vals_of(mod, small):
    """the values used in an exhaustive run"""
    rng = [range(q) if q else small for q in mod]
    return list(itertools.product(*rng))


def exhaustive(name, mod, mmax, nsys, Kmax, small=(-1, 0, 1), positions=(0, 1, 2, 3), litevery=97):
    st = Stat(name)
    V = vals_of(mod, small)
    n = 0
    for m in range(0, mmax + 1):
        allsys = list(itertools.product(V, repeat=m))
        for pos in itertools.product(positions, repeat=m):
            for systems in itertools.combinations_with_replacement(allsys, nsys):
                n += 1
                st.add(pos, list(systems), Kmax, mod, lit=(n % litevery == 0))
    st.report()
    return st


def rand_family(rnd, groups):
    mod = rnd.choice(groups)
    m = rnd.choice([0, 1, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8])
    pr = rnd.choice([1, 2, 2, 4, 4, 8, 16, 10 ** 6])
    pos = tuple(rnd.randrange(pr) for _ in range(m))
    nsys = rnd.choice([0, 1, 2, 2, 2, 3, 3, 4])
    small = rnd.choice([(-1, 0, 1), (-1, 1), (-2, -1, 0, 1, 2), (1,)])

    def rv():
        return tuple(rnd.randrange(q) if q else rnd.choice(small) for q in mod)
    systems = []
    for c in range(nsys):
        how = rnd.randrange(6)
        if c == 0 or how == 0:
            s = [rv() for _ in range(m)]
        else:
            b = list(rnd.choice(systems))
            if how == 1 and m:      # one value changed
                b[rnd.randrange(m)] = rv()
            elif how == 2:          # negated on the odd positions (the twist of the statement)
                b = [tuple(-x for x in v) if pos[k] % 2 == 1 else v for k, v in enumerate(b)]
            elif how == 3:          # negated on the positions with second digit 1
                b = [tuple(-x for x in v) if (pos[k] >> 1) % 2 == 1 else v for k, v in enumerate(b)]
            elif how == 4 and m:    # one value negated
                i = rnd.randrange(m)
                b[i] = tuple(-x for x in b[i])
            else:                   # doubled
                b = [tuple(2 * x for x in v) for v in b]
            s = [red(v, mod) for v in b]
        systems.append(tuple(s))
    Kmax = rnd.choice([1, 3, 3, 5, 7])
    return pos, systems, Kmax, mod


def randrun(seed, N):
    rnd = random.Random(seed)
    groups = [(0,), (2,), (3,), (4,), (0, 0)]
    st = Stat(f"random seed {seed}")
    bygroup = {}
    bysys = {}
    for n in range(N):
        pos, systems, Kmax, mod = rand_family(rnd, groups)
        st.add(pos, systems, Kmax, mod, lit=(n % 23 == 0))
        bygroup[mod] = bygroup.get(mod, 0) + 1
        bysys[len(systems)] = bysys.get(len(systems), 0) + 1
    st.report()
    print("   families by group:", bygroup, " by number of systems:", dict(sorted(bysys.items())))


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "self":
        # tiny cases by hand: Z, positions (0, 1), one system (1, 1)
        print(counts((0, 1), [((1,), (1,))], 2, (0,)))
        print(counts((), [()], 2, (0,)), counts((), [], 2, (0,)), counts((0, 1, 2), [], 2, (3,)))
    elif what == "exhA":
        exhaustive("exhaustive Z/3, m<=3, positions 0..3, pairs of systems, K<=4", (3,), 3, 2, 4)
        exhaustive("exhaustive Z values -1,0,1, m<=3, positions 0..3, pairs of systems, K<=4", (0,), 3, 2, 4)
        exhaustive("exhaustive Z/2, m<=4, positions 0..3, pairs of systems, K<=3", (2,), 4, 2, 3)
    elif what == "exhB":
        exhaustive("exhaustive Z/4, m<=3, positions 0..3, pairs of systems, K<=3", (4,), 3, 2, 3)
    elif what == "exhC":
        exhaustive("exhaustive Z^2 coordinates -1,0,1, m<=2, positions 0..3, pairs of systems, K<=3", (0, 0), 2, 2, 3)
        exhaustive("exhaustive Z values -1,0,1,2, m<=2, positions 0..3, THREE systems, K<=3", (0,), 2, 3, 3, small=(-1, 0, 1, 2))
        exhaustive("exhaustive Z/3, m<=2, positions 0..3, FOUR systems, K<=3", (3,), 2, 4, 3)
        exhaustive("exhaustive Z values -2..2, m<=4, positions 0..3, ONE system, K<=4", (0,), 4, 1, 4, small=(-2, -1, 0, 1, 2))
        exhaustive("exhaustive Z/4, m<=4, positions 0..7, NO system, K<=4", (4,), 4, 0, 4, positions=tuple(range(8)))
        exhaustive("exhaustive Z values -1,0,1, m<=4, positions 0..1, pairs of systems, K<=3", (0,), 4, 2, 3, positions=(0, 1))
    elif what == "rand":
        randrun(int(sys.argv[2]), int(sys.argv[3]))
