# Referee u22b: families of multisets of twenty-two elements with a class of ten, twelve (or fourteen) at 5 that is
# structured at a higher level of 5, beside the structures of 7, 11, 13, 17 that the two kinds of Statement 3 (IV), (V)
# need; exact counts by uc.py; every clause of my part ASSERTED for every multiset counted (function check).
# usage: fam.py MODE SEED [MAXSECONDS]     MODE in bases | noise | climb
import sys, time, random, itertools
import uc2 as uc

LISTS = {(10, 4, 4, 2, 2): 7522, (10, 6, 2, 2, 2): 7134, (12, 4, 2, 2, 2): 7242, (14, 2, 2, 2, 2): 7688,
         (6, 4, 4, 4, 4): 8206, (6, 6, 4, 4, 2): 7714, (8, 4, 4, 4, 2): 7682, (6, 6, 6, 2, 2): 7264, (8, 6, 4, 2, 2): 7234, (8, 8, 2, 2, 2): 6786}
PS = {(6, 4, 4, 4, 4): 7692, (6, 6, 4, 4, 2): 7200, (8, 4, 4, 4, 2): 7168, (6, 6, 6, 2, 2): 6750, (8, 6, 4, 2, 2): 6720, (8, 8, 2, 2, 2): 6272,
      (10, 4, 4, 2, 2): 6720, (10, 6, 2, 2, 2): 6300, (12, 4, 2, 2, 2): 6336, (14, 2, 2, 2, 2): 6006}
STAT = {}
def bump(k, v=1):
    STAT[k] = STAT.get(k, 0) + v
def top(k, v):
    STAT[k] = max(STAT.get(k, 0), v)

def crt(res):
    """res: dict prime power q -> list of residues; returns (A, n)"""
    n = 1
    for q in res:
        n *= q
    m = len(next(iter(res.values())))
    A = [0] * m
    for q, r in res.items():
        c = n // q
        u = c * pow(c, -1, q)
        for j in range(m):
            A[j] = (A[j] + r[j] * u) % n
    return A, n

def v5(d):
    k = 0
    while d % 5 == 0:
        d //= 5; k += 1
    return k

def structure(A, idx, k):
    """the groups at level k of 5 of the elements idx: sorted list of the sorted sizes of their subclasses, with members"""
    groups = {}
    for j in idx:
        groups.setdefault(A[j] % 5 ** (k - 1), {}).setdefault(A[j] % 5 ** k, []).append(j)
    return groups

def check(A, n, tag=""):
    """exact count and the assertions of my part; returns the summary"""
    m = len(A)
    s = uc.summary(A, n)
    info = s["info"]
    lst, i = s["list5"], s["level5"]
    heavy = lst in LISTS
    bump("multisets counted")
    if s["nprime"]:
        bump("with N' not empty")
    top("largest number of minimal divisors", s["maxmin"])
    if not heavy:
        bump("not heavy")
        top("largest |Exc|, not heavy", s["exc"])
        assert s["nprime"] <= 4614 and s["nprime"] + s["exc"] <= 5174, ("Statement 4 (4)", A, n)
        return s
    bump("heavy %s" % (lst,))
    top("largest |Exc| under %s" % (lst,), s["exc"])
    top("largest |N'| + |Exc| under %s" % (lst,), s["nprime"] + s["exc"])
    cl = uc.classes(A, 5 ** i)
    cls = sorted(cl.values(), key=lambda c: -len(c))
    Dc = cls[0]
    sign = lambda x, j: 1 - 2 * ((x >> j) & 1)
    ssum = lambda x, idx: sum(sign(x, j) for j in idx)
    # Statement 4 (2), (3) (and (1) as an inequality)
    assert s["nprime"] + s["exc"] <= LISTS[lst], ("Statement 4", lst, A, n)
    # the signings with five equal sums number p(s) (Lemma C22 (5))
    pure = 2 * len(s["bs"][5 ** i])
    assert pure == PS[lst], ("p(s)", lst, pure, A, n)
    # Fact T'': bad at some 5^i e'' (e'' > 1 prime to 5) and not at 5^i
    tpp = 0
    pure_set = set(s["bs"][5 ** i].tolist())
    kindI = kindII = 0
    for x, (ds, mins) in info.items():
        sig = abs(uc.sum_of(x, m))
        p5 = [d for d in ds if set(uc.factor(d)) == {5}]
        is_tpp = (x not in pure_set) and any(v5(d) == i and d != 5 ** i for d in ds)
        if is_tpp:
            tpp += 2
            assert lst in ((12, 4, 2, 2, 2), (14, 2, 2, 2, 2)), ("Fact T'': list", lst, A, n)
            if lst == (12, 4, 2, 2, 2):
                t = sign(x, Dc[0])
                assert all(sign(x, j) == t for j in Dc), ("Fact T'': twelve equal signs", A, n)
                assert all(ssum(x, c) == -2 * t for c in cls[1:]), ("Fact T'': the small classes", A, n)
        if len(lst) and lst[0] in (10, 12):
            if p5:
                # (IV) (a), (V) (a)
                assert sig == 10, ("(a): sum", lst, A, n)
                assert len(mins) <= 2 and min(p5) in mins, ("(a): M", lst, A, n)
                if len(mins) == 2:
                    g = [e for e in mins if e != min(p5)][0]
                    assert set(uc.factor(g)) == {7, 17}, ("(a): g", lst, A, n, mins)
                    kindI += 2
            else:
                E5 = [e for e in mins if e % 5 == 0]
                if E5:
                    bump("signings (first sign +) bad at no power of 5 with a minimal divisor divisible by 5, class of %d" % lst[0])
                    assert len(E5) == 1, ("(b): one minimal divisor divisible by 5", lst, A, n, mins)
                    e = E5[0]
                    assert set(uc.factor(e)) == {5, 7}, ("(b): e = 5^k' 7^j", lst, A, n, mins)
                    k = v5(e)
                    assert len(mins) <= 2, ("(b): at most two", lst, A, n, mins)
                    st = structure(A, Dc, k)
                    shape = sorted(tuple(sorted((len(u) for u in g.values()), reverse=True)) for g in st.values())
                    if lst[0] == 10:
                        assert k > i, ("(IV)(b): k' > i", A, n)
                        assert shape == [(6, 1, 1, 1, 1)], ("(IV)(b): (6,1^4)", A, n, shape)
                        g = next(iter(st.values()))
                        six = [u for u in g.values() if len(u) == 6][0]
                        ones = [u[0] for u in g.values() if len(u) == 1]
                        v = sign(x, ones[0])
                        assert all(sign(x, j) == v for j in ones) and all(sign(x, j) == -v for j in six), ("(IV)(b): signs", A, n)
                        assert uc.sum_of(x, m) == -2 * v, ("(IV)(b): sum", A, n)
                        if len(mins) == 2:
                            g2 = [f for f in mins if f != e][0]
                            assert set(uc.factor(g2)) == {11, 13}, ("(IV)(b): g", A, n, mins)
                            kindII += 2
                        bump("(IV)(b) signings met (first sign +)")
                    else:
                        if k == i:
                            assert is_tpp and sig == 4 and mins == [e], ("(V)(b): k' = i", A, n, mins)
                            bump("(V)(b) k' = i signings met (first sign +)")
                        else:
                            assert sig in (2, 12), ("(V)(b): sum", A, n, sig)
                            names = {((1, 1, 1, 1, 1), (7,)): "E", ((2,), (6, 1, 1, 1, 1)): "F", ((6, 3, 1, 1, 1),): "G", ((8, 1, 1, 1, 1),): "H"}
                            assert tuple(shape) in names, ("(V)(b): structure (E) to (H)", A, n, shape)
                            bump("(V)(b) k' > i signings met (first sign +), structure (%s), |sum| %d" % (names[tuple(shape)], sig))
                            if len(mins) == 2:
                                g2 = [f for f in mins if f != e][0]
                                assert sig == 2 and set(uc.factor(g2)) == {11, 13}, ("(V)(b): g", A, n, mins)
                                kindII += 2
                                bump("(V) second kind met (first sign +), structure (%s)" % names[tuple(shape)])
                else:
                    assert len(mins) == 1, ("a signing of Exc without a minimal divisor divisible by 5", lst, A, n, mins)
        elif lst == (14, 2, 2, 2, 2):
            if p5:
                assert sig == 10 and len(mins) <= 2, ("(V'): at a power of 5", A, n)
                if len(mins) == 2:
                    g = [e for e in mins if e != min(p5)][0]
                    assert set(uc.factor(g)) == {7, 17}, ("(V'): g", A, n)
            elif len(mins) >= 2:
                bump("(14,2,2,2,2): signings of Exc (first sign +) bad at no power of 5")
    top("Fact T'': most signings under %s" % (lst,), tpp)
    if lst == (12, 4, 2, 2, 2):
        assert tpp <= 8, ("Fact T'': 8", A, n)
    elif lst == (14, 2, 2, 2, 2):
        assert tpp <= 64 and s["exc"] <= 560, ("Fact T'': 64", A, n)
    else:
        assert tpp == 0
    if lst[0] in (10, 12):
        assert s["exc"] == kindI + kindII, ("(c): kinds", A, n)
        assert kindI <= 2 and kindII <= 2 and not (kindI and kindII) and s["exc"] <= 2, ("(c): |Exc| <= 2", lst, A, n, kindI, kindII)
        if kindI: bump("multisets with the first kind (5^k, 17.7), class of %d" % lst[0])
        if kindII: bump("multisets with the second kind (5^k'.7^j, 13.11), class of %d" % lst[0])
    for key, c in s["pairs"].items():
        kk = (tuple(tuple(sorted(uc.factor(e))) for e in key[0]), key[1])
        bump("pairs of minimal divisors by primes and |sum| %s (signings)" % (kk,), c)
    return s

# ---------------------------------------------------------------- the built multisets
def layout(lst):
    out = []; a = 0
    for sz in lst:
        out.append(list(range(a, a + sz))); a += sz
    return out

def base(lst, kind, rnd, opt7="K", opt17="none", with49=False):
    """a multiset with the structures of the second kind: returns (name, res dict, target signing as list)"""
    cls = layout(lst)
    D = cls[0]
    five = 25 if kind in ("six", "G", "H", "ten2x5", "A4") else 125
    r5 = [0] * 22; r7 = [0] * 22; eta = [0] * 22
    for ci, c in enumerate(cls):
        for j in c:
            r5[j] = ci
    def dig(j, d2, d3=0):
        r5[j] = 0 + 5 * d2 + 25 * d3
    if kind in ("six", "six3"):
        T, S = D[:6], D[6:10]
        for j in T:
            eta[j] = -1; dig(j, 0, 0)
        for t, j in enumerate(S):
            eta[j] = 1
            if kind == "six": dig(j, t + 1)
            else: dig(j, 0, t + 1)
        for t, j in enumerate(T): r7[j] = t + 1
        for j in S: r7[j] = 0
    elif kind == "G":
        T, T3, S = D[:6], D[6:9], D[9:12]
        for j in T: eta[j] = -1; dig(j, 0)
        for j, e in zip(T3, (1, 1, -1)): eta[j] = e; dig(j, 1)
        for t, j in enumerate(S): eta[j] = 1; dig(j, t + 2)
        for t, j in enumerate(T): r7[j] = t + 1
        r = rnd.randrange(7)
        r7[T3[0]] = 0; r7[T3[1]] = r; r7[T3[2]] = r
        for j in S: r7[j] = 0
    elif kind == "H":
        T, S = D[:8], D[8:12]
        for j in T[:7]: eta[j] = -1
        eta[T[7]] = 1
        for j in T: dig(j, 0)
        for t, j in enumerate(S): eta[j] = 1; dig(j, t + 1)
        if rnd.random() < 0.5:
            r7[T[7]] = 6; r7[T[0]] = 6; r7[T[1]] = 6
            for t, j in enumerate(T[2:7]): r7[j] = t + 1
        else:
            r7[T[7]] = 0; r7[T[0]] = 0
            for t, j in enumerate(T[1:7]): r7[j] = t + 1
        for j in S: r7[j] = 0
    elif kind == "F":
        T, S, P = D[:6], D[6:10], D[10:12]
        for j in T: eta[j] = -1; dig(j, 0, 0)
        for t, j in enumerate(S): eta[j] = 1; dig(j, 0, t + 1)
        eta[P[0]] = 1; eta[P[1]] = -1
        for j in P: dig(j, 1, 0)
        for t, j in enumerate(T): r7[j] = t + 1
        for j in S: r7[j] = 0
        r = 0 if opt7 == "K" else rnd.randrange(7)
        for j in P: r7[j] = r
    elif kind == "E":
        F5, S7 = D[:5], D[5:12]
        for t, j in enumerate(F5): eta[j] = 1; dig(j, 0, t)
        for j in S7: eta[j] = -1; dig(j, 1, 0)
        for t, j in enumerate(S7): r7[j] = t
        for j in F5: r7[j] = 0
    else:
        raise ValueError(kind)
    for c in cls[1:]:
        for t in range(0, len(c), 2):
            eta[c[t]] = 1; eta[c[t + 1]] = -1
            r = 0 if opt7 == "K" else rnd.randrange(7)
            r7[c[t]] = r; r7[c[t + 1]] = r
    plus = [j for j in range(22) if eta[j] == 1]
    minus = [j for j in range(22) if eta[j] == -1]
    res = {five: r5, 7: r7}
    if len(plus) == 10:
        r13 = [0] * 22; r11 = [0] * 22
        for t, j in enumerate(minus): r13[j] = t + 1
        for t, j in enumerate(plus): r11[j] = t + 1
        res[13] = r13; res[11] = r11
    if with49:
        # a second level of 7 at random below the first
        r49 = [r7[j] + 7 * rnd.randrange(2) for j in range(22)]
        del res[7]; res[49] = r49
    if opt17 != "none":
        cnt = {}
        for j in range(22): cnt.setdefault(r7[j], []).append(j)
        lone = [v[0] for v in cnt.values() if len(v) == 1]
        if opt17 == "T" and len(lone) == 6:
            six = lone
        elif opt17 == "five":
            # the six placed for five equal sums: every class of s elements holds (s - 2)/2 of them
            six = []
            for c in cls:
                six += rnd.sample(c, (len(c) - 2) // 2)
        elif opt17 == "one":
            # one of the six in the large class, the five others one in each pair of the small classes
            six = [rnd.choice(D)]
            for c in cls[1:]:
                for t in range(0, len(c), 2):
                    six.append(c[t + 1])
            six = six[:6]
        else:
            six = rnd.sample(range(22), 6)
        r17 = [0] * 22
        t = 1
        for j in range(22):
            if j not in six:
                r17[j] = t; t += 1
        res[17] = r17
    name = "%s, D as (%s), 7 option %s, 17 option %s%s" % (lst, kind, opt7, opt17, ", 49" if with49 else "")
    return name, res, eta


def base_first(lst, kind, rnd, keep13=True):
    """the first kind: ((6,1^16); 0) at 17 with (16,1^6) at 7, the six placed for five equal sums, laid over the
    structure of 5 (and 13, 11) of the second kind"""
    name, res, eta = base(lst, kind, rnd, "K", "none")
    cls = layout(lst)
    six = []
    for c in cls:
        six += rnd.sample(c, (len(c) - 2) // 2)
    r7 = [0] * 22; r17 = [0] * 22; t = 1
    for u, j in enumerate(six): r7[j] = u + 1
    for j in range(22):
        if j not in six:
            r17[j] = t; t += 1
    res[7] = r7; res[17] = r17
    if not keep13:
        res.pop(13, None); res.pop(11, None)
    return "%s, D as (%s), FIRST kind placed (17 and 7 for five equal sums)%s" % (lst, kind, "" if keep13 else ", no 13, 11"), res, eta

def all_bases(rnd):
    out = []
    for lst in ((10, 4, 4, 2, 2), (10, 6, 2, 2, 2)):
        for kind in ("six", "six3"):
            for opt7 in ("K", "R"):
                for opt17 in ("none", "T", "five", "one", "rand"):
                    out.append(base(lst, kind, rnd, opt7, opt17))
    for kind in ("G", "H", "F", "E"):
        for opt7 in ("K", "R"):
            for opt17 in ("none", "T", "five", "one", "rand"):
                out.append(base((12, 4, 2, 2, 2), kind, rnd, opt7, opt17))
    for lst, kinds in (((10, 4, 4, 2, 2), ('six', 'six3')), ((10, 6, 2, 2, 2), ('six', 'six3')), ((12, 4, 2, 2, 2), ('G', 'H', 'F', 'E'))):
        for kind in kinds:
            for keep in (True, False):
                for rep in range(2):
                    out.append(base_first(lst, kind, rnd, keep))
    return out

def perturb(res, rnd, steps=1):
    res = {q: list(r) for q, r in res.items()}
    for _ in range(steps):
        q = rnd.choice(list(res))
        j = rnd.randrange(22)
        if rnd.random() < 0.6:
            res[q][j] = res[q][rnd.randrange(22)]
        else:
            res[q][j] = rnd.randrange(q)
    return res

def line(name, A, n, s):
    return "%s: A = %s on Z_%d: |N'| = %d, |Exc| = %d, |A(A)| = %d, list at 5: %s at level %s, pairs (minimal divisors, |sum|): signings: %s" % (
        name, sorted(A), n, s["nprime"], s["exc"], s["aA"], s["list5"], s["level5"], sorted(s["pairs"].items()))

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); maxsec = float(sys.argv[3]) if len(sys.argv) > 3 else 150.0
    rnd = random.Random(seed)
    t0 = time.time()
    bases = all_bases(rnd)
    if mode == "bases":
        for name, res, eta in bases:
            A, n = crt(res)
            s = check(A, n)
            print(line(name, A, n, s))
    elif mode == "noise":
        while time.time() - t0 < maxsec:
            name, res, eta = rnd.choice(bases)
            res2 = perturb(res, rnd, rnd.choice([1, 1, 2, 3]))
            A, n = crt(res2)
            s = check(A, n)
            if s["exc"] > 2 and s["list5"] in LISTS:
                print("NOTE", line(name + ", changed", A, n, s))
    elif mode == "climb":
        while time.time() - t0 < maxsec:
            name, res, eta = rnd.choice(bases)
            A, n = crt(res); s = check(A, n); cur = s["exc"]; want = s["list5"]
            for step in range(25):
                res2 = perturb(res, rnd, 1)
                A, n = crt(res2); s2 = check(A, n)
                if s2["list5"] in LISTS and s2["list5"][0] >= 10 and s2["exc"] >= cur:
                    res, cur = res2, s2["exc"]
                if time.time() - t0 > maxsec:
                    break
    print("MODE %s seed %d: %.0f s; no assertion failed" % (mode, seed, time.time() - t0))
    for k in sorted(STAT):
        print("  %s: %d" % (k, STAT[k]))
