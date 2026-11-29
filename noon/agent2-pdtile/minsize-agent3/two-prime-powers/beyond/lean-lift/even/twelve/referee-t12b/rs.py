# Referee's tests of the small statements, from the definition (engine: rt.py, my own).
# seven: Lemma 7s (and (8.7));  nine: Lemma 9 (and (8.9), 96);  r11: (8.11);  mix: Lemma X.
import sys, time, random, itertools
import numpy as np
from rt import eng, signs, vp, live_levels, gen_multiset, propose, divisors


def lpf(d):
    p = 3
    best = 1
    while d > 1:
        if d % p == 0:
            best = p
            while d % p == 0:
                d //= p
        p += 2
    return best


def multisets_with_zero(n, m):
    # all multisets of m elements of Z_n that contain 0
    for c in itertools.combinations_with_replacement(range(n), m - 1):
        yield [0] + list(c)


class Tally:
    def __init__(self):
        self.n = 0
        self.bymod = {}
        self.mx = {}
        self.fail = []
        self.cnt = {}

    def add(self, n):
        self.n += 1
        self.bymod[n] = self.bymod.get(n, 0) + 1

    def top(self, key, val, wit=None):
        if val > self.mx.get(key, (-1, None))[0]:
            self.mx[key] = (val, wit)

    def inc(self, key):
        self.cnt[key] = self.cnt.get(key, 0) + 1

    def bad(self, what, n, A, extra=None):
        self.fail.append((what, n, sorted(A), extra))
        print("FAILURE", what, n, sorted(A), extra, flush=True)

    def report(self, title):
        print("==", title)
        print("multisets:", self.n, "by modulus:", dict(sorted(self.bymod.items())))
        for k in sorted(self.cnt):
            print("  count", k, self.cnt[k])
        for k in sorted(self.mx):
            print("  largest", k, self.mx[k])
        print("FAILURES:", len(self.fail), self.fail[:10])
        sys.stdout.flush()


def check_seven(A, n, T):
    E = eng(n)
    mk = E.masks(A)
    _, sums = signs(7)
    a = np.abs(sums)
    z = np.zeros(len(a), dtype=bool)
    bad = z.copy(); X = z.copy(); L5 = z.copy(); L7 = z.copy(); N = z.copy()
    l5 = live_levels(A, 5, n)
    l7 = live_levels(A, 7, n)
    if len(l5) > 1 or len(l7) > 1:
        T.bad("more than one live level", n, A, (l5, l7))
    for d, m in mk.items():
        bad |= m
        if d > 1 and d == 3 ** vp(d, 3):
            X |= m
        if d % 3:
            N |= m
        if lpf(d) == 5 and vp(d, 5) in l5:
            L5 |= m
        if d % 7 == 0 and vp(d, 7) in l7:
            L7 |= m
    T.add(n)
    b3 = bad & (a == 3); b15 = bad & ((a == 1) | (a == 5)); b7 = bad & (a == 7)
    if (b3 & ~X).any(): T.bad("7s: sum 3 not in X", n, A)
    if (b15 & ~L5).any(): T.bad("7s: sum 1 or 5 not in L5", n, A)
    if (L5 & ~((a == 1) | (a == 5))).any(): T.bad("7s: L5 with another sum", n, A)
    if (L7 & ~(a == 7)).any(): T.bad("7s: live 7 without seven equal signs", n, A)
    if (X & ~(a == 3)).any(): T.bad("Remark 3.3", n, A)
    c3, c15, c7, cN = 2 * int(b3.sum()), 2 * int(b15.sum()), 2 * int(b7.sum()), 2 * int(N.sum())
    if c3 > 20 or c15 > 6 or c7 > 2: T.bad("7s: counts", n, A, (c3, c15, c7))
    if cN > 8: T.bad("(8.7)", n, A, cN)
    T.top("sum 3 (allowed 20)", c3); T.top("sum 1 or 5 (allowed 6)", c15); T.top("sum 7 (allowed 2)", c7)
    T.top("N of seven (allowed 8)", cN, (n, sorted(A)))
    T.top("all bad of seven (28 = 7/32)", c3 + c15 + c7)
    if (bad & (a == 1)).any(): T.inc("with a bad signing of sum 1")
    if b15.any(): T.inc("with a bad signing of sum 1 or 5")
    return c3 + c15 + c7


def check_nine(A, n, T):
    E = eng(n)
    mk = E.masks(A)
    _, sums = signs(9)
    a = np.abs(sums)
    z = np.zeros(len(a), dtype=bool)
    bad = z.copy(); X = z.copy(); N = z.copy()
    for d, m in mk.items():
        bad |= m
        if d > 1 and d == 3 ** vp(d, 3):
            X |= m
        if d % 3:
            N |= m
    T.add(n)
    if (X & ~((a == 3) | (a == 9))).any(): T.bad("9 (a)", n, A)
    other = bad & (a != 3)
    cb, co, cN = 2 * int(bad.sum()), 2 * int(other.sum()), 2 * int(N.sum())
    if co > 30 or cb + co > 126: T.bad("9 (b)", n, A, (cb, co))
    if cb > 96: T.bad("Theorem 1 of N1", n, A, cb)
    if cN > 26: T.bad("(8.9)", n, A, cN)
    T.top("bad (allowed 96)", cb); T.top("other than sum 3 (allowed 30)", co, (n, sorted(A)))
    T.top("bad + other (allowed 126)", cb + co, (n, sorted(A)))
    T.top("N of nine (allowed 26)", cN)
    if (X & (a == 9)).any(): T.inc("with nine equal signs in X")
    if X.any(): T.inc("with X nonempty")
    return cb + co


def check_eleven(A, n, T):
    E = eng(n)
    mk = E.masks(A)
    z = np.zeros(2 ** 10, dtype=bool)
    N = z.copy()
    for d, m in mk.items():
        if d % 3:
            N |= m
    T.add(n)
    cN = 2 * int(N.sum())
    if cN > 94: T.bad("(8.11)", n, A, cN)
    T.top("N of eleven (allowed 94)", cN, (n, sorted(A)))
    if cN >= 90: T.inc("with N >= 90")
    if cN > 0: T.inc("with N nonempty")
    return cN


def check_N(A, n, T):
    # the quoted items (8.5), (8.6), (8.8) and Lemma N of N1, from the definition
    E = eng(n)
    mk = E.masks(A)
    r = len(A)
    _, sums = signs(r)
    a = np.abs(sums)
    N = np.zeros(len(a), dtype=bool)
    for d, m in mk.items():
        if d % 3:
            N |= m
    T.add(n)
    T.inc("multisets of %d elements" % r)
    cp = 2 * int((N & (a != 0)).sum())
    if r == 5 and (N & (a != 5)).any(): T.bad("(8.5)", n, A)
    if r in (6, 8) and cp: T.bad("(8.%d)" % r, n, A, cp)
    if r == 10 and cp > 2: T.bad("Lemma N of N1", n, A, cp)
    T.top("N' of %d elements" % r, cp)
    if cp: T.inc("multisets of %d elements with N' nonempty" % r)
    return cp


def shapes(m, depth):
    # all 3-trees of m leaves of depth at most `depth`, as residues modulo 3^depth, one for each shape
    memo = {}

    def rec(k, dep):
        # list of (canonical form, residues modulo 3^dep) for k elements
        if (k, dep) in memo:
            return memo[(k, dep)]
        out = {}
        if dep == 0:
            out[(k,)] = [0] * k
        else:
            for a in range(k, 0, -1):
                for b in range(min(a, k - a), -1, -1):
                    c = k - a - b
                    if c > b or c < 0:
                        continue
                    parts = [x for x in (a, b, c) if x]
                    subs = [rec(x, dep - 1) for x in parts]
                    import itertools as it
                    for combo in it.product(*[list(s.items()) for s in subs]):
                        canon = tuple(sorted((cf for cf, _ in combo), key=repr, reverse=True))
                        if len(canon) == 1:
                            # one class: the same tree one level down; keep it (it shifts the levels)
                            canon = ("one",) + canon
                        if canon not in out:
                            res = []
                            for t, (cf, rr) in enumerate(combo):
                                res += [t + 3 * x for x in rr]
                            out[canon] = res
        memo[(k, dep)] = out
        return out

    return list(rec(m, depth).values())


def climb(check, m, mods, tend, rng, T, starts=None):
    while time.time() < tend:
        n = rng.choice(mods)
        if starts is not None and rng.random() < 0.5:
            A = starts(n, rng)
        else:
            A = gen_multiset(n, m, rng)
        cur = check(A, n, T)
        stale = 0
        while stale < 60 and time.time() < tend:
            A2 = propose(A, n, rng)
            v = check(A2, n, T)
            if v >= cur:
                stale = 0 if v > cur else stale + 1
                cur = v
                A = A2
            else:
                stale += 1


def crt(n, parts):
    # parts: list of (modulus q, residue r), pairwise coprime with product n
    x = 0
    for q, r in parts:
        mm = n // q
        x = (x + r * mm * pow(mm, -1, q)) % n
    return x


def built_eleven(n, rng):
    # ((7,1,1,1,1);0) at 5 across ((5,1,1,1,1,1,1);0) at 7 and eleven classes at 11, as far as n allows
    q5 = 5 ** vp(n, 5); q7 = 7 ** vp(n, 7); q11 = 11 ** vp(n, 11); q3 = 3 ** vp(n, 3)
    r5 = [0] * 7 + [1, 2, 3, 4]
    r7 = [0] * 5 + [1, 2, 3, 4, 5, 6]
    r11 = list(range(11))
    rng.shuffle(r5); rng.shuffle(r7); rng.shuffle(r11)
    A = []
    for e in range(11):
        parts = []
        if q5 > 1: parts.append((q5, r5[e] * (q5 // 5) if rng.random() < 0.5 else r5[e]))
        if q7 > 1: parts.append((q7, r7[e]))
        if q11 > 1: parts.append((q11, r11[e]))
        if q3 > 1: parts.append((q3, rng.randrange(q3)))
        A.append(crt(n, parts))
    return A


def profile(A, n, kind):
    E = eng(n)
    mk = E.masks(A)
    _, sums = signs(len(A))
    a = np.abs(sums)
    xs = (a == 3)
    ls = (a == 5) if kind == 5 else ((a == 1) | (a == 5))
    xb = 0; lb = 0
    for t, d in enumerate(E.divs):
        m = mk[d]
        if m.any():
            if (m & xs).any(): xb |= 1 << t
            if (m & ls).any(): lb |= 1 << t
    return xb, lb


def mode_mix(argv):
    seed = int(argv[0]); budget = float(argv[1])
    rng = random.Random(seed)
    t0 = time.time()
    plan = [(45, True), (75, False), (225, False), (675, False), (1125, False), (135, False), (315, False), (1575, False), (525, False), (15, True), (105, False)]
    exh7 = ()
    if len(argv) > 2 and argv[2] == "x":
        # second run: ALL seven-element multisets containing 0 on Z_15 and Z_21, ALL five-element ones on Z_15, Z_21, Z_75
        plan = [(15, True), (21, True), (75, True)]
        exh7 = (15, 21)
    per = budget / len(plan)
    tot5 = tot7 = 0; totpairs = 0; fails = []
    for n, exh in plan:
        tend = time.time() + per
        P5 = {}; P7 = {}; c5 = c7 = 0
        if exh:
            for A in multisets_with_zero(n, 5):
                pr = profile(A, n, 5); c5 += 1
                if pr not in P5: P5[pr] = A
        if n in exh7:
            for A in multisets_with_zero(n, 7):
                pr = profile(A, n, 7); c7 += 1
                if pr not in P7: P7[pr] = A
            print("modulus", n, "ALL seven-element multisets containing 0:", c7, flush=True)
        while time.time() < tend:
            A = gen_multiset(n, 5, rng); pr = profile(A, n, 5); c5 += 1
            if pr not in P5: P5[pr] = A
            A = gen_multiset(n, 7, rng); pr = profile(A, n, 7); c7 += 1
            if pr not in P7: P7[pr] = A
            # neighbours
            A2 = propose(A, n, rng); pr = profile(A2, n, 7); c7 += 1
            if pr not in P7: P7[pr] = A2
        m1 = m2 = 0; pairs = 0
        for kind, PP in ((5, P5), (7, P7)):
            for (xc, lc), C in PP.items():
                for (x2, l2), C2 in P5.items():
                    pairs += 1
                    M1 = (xc & l2) != 0; M2 = (lc & x2) != 0
                    m1 += M1; m2 += M2
                    if M1 and M2:
                        fails.append((n, kind, sorted(C), sorted(C2)))
                        print("FAILURE Lemma X", n, kind, sorted(C), sorted(C2), flush=True)
        print("modulus", n, ("ALL five-element multisets containing 0, and " if exh else "") + "tree-shaped random:", "five-element multisets", c5, "distinct profiles", len(P5), "; seven-element multisets", c7, "distinct profiles", len(P7), "; pairs of profiles checked", pairs, "with M1", m1, "with M2", m2, flush=True)
        tot5 += c5; tot7 += c7; totpairs += pairs
    print("== mix, seed", seed, ": five-element multisets", tot5, "seven-element multisets", tot7, "pairs of profiles", totpairs, "seconds %.0f" % (time.time() - t0))
    print("FAILURES:", len(fails), fails[:10])


def main():
    mode = sys.argv[1]; seed = int(sys.argv[2]); budget = float(sys.argv[3])
    rng = random.Random(seed)
    T = Tally()
    t0 = time.time()
    if mode == "seven":
        for n in (15, 21):
            for A in multisets_with_zero(n, 7):
                check_seven(A, n, T)
        ex = T.n
        climb(check_seven, 7, [9, 27, 35, 45, 63, 75, 105, 135, 175, 225, 245, 315, 525, 735, 945, 1575, 3675], time.time() + budget, rng, T)
        T.report("seven, seed %d: ALL multisets of seven containing 0 on Z_15 and Z_21 (%d), then tree-shaped random starts with hill-climbing on the number of bad signings; %.0f s" % (seed, ex, time.time() - t0))
    elif mode == "nine":
        for n in (9, 15):
            for A in multisets_with_zero(n, 9):
                check_nine(A, n, T)
        ex = T.n
        climb(check_nine, 9, [27, 45, 63, 81, 105, 135, 225, 315, 525, 945, 1575, 243, 405], time.time() + budget, rng, T)
        T.report("nine, seed %d: ALL multisets of nine containing 0 on Z_9 and Z_15 (%d), then tree-shaped random starts with hill-climbing on bad + other; %.0f s" % (seed, ex, time.time() - t0))
    elif mode == "r11":
        for n in (5, 7):
            for A in multisets_with_zero(n, 11):
                check_eleven(A, n, T)
        ex = T.n
        climb(check_eleven, 11, [35, 55, 77, 175, 245, 385, 385, 1925, 2695, 275, 1155, 105], time.time() + budget, rng, T, starts=built_eleven)
        T.report("r11, seed %d: ALL multisets of eleven containing 0 on Z_5 and Z_7 (%d), then built ((7,1,1,1,1) at 5, (5,1^6) at 7, eleven classes at 11) and tree-shaped random starts with hill-climbing on |N|; %.0f s" % (seed, ex, time.time() - t0))
    elif mode == "mix":
        mode_mix(sys.argv[2:])
    elif mode == "nq":
        for r in (5, 6, 8, 10):
            for n in (5, 7):
                for A in multisets_with_zero(n, r):
                    check_N(A, n, T)
            climb(check_N, r, [25, 35, 55, 77, 125, 175, 245, 385, 875, 105, 225, 1925], time.time() + budget / 4, rng, T)
        T.report("nq, seed %d: (8.5), (8.6), (8.8), Lemma N of N1: ALL multisets containing 0 on Z_5 and Z_7, then tree-shaped random starts with hill-climbing on |N'|; %.0f s" % (seed, time.time() - t0))
    elif mode == "nine3":
        # Lemma 9 (a) over ALL 3-trees of nine leaves of depth at most 4 (the 3-part alone decides X)
        for dep in (3, 4):
            sh = shapes(9, dep)
            n = 3 ** dep
            for A in sh:
                check_nine(A, n, T)
            print("depth", dep, "shapes", len(sh), flush=True)
        T.report("nine3: Lemma 9 on one multiset for every 3-tree of nine leaves of depth at most 3 (Z_27) and at most 4 (Z_81); %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
