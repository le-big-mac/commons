# Referee u22b, second look: Statement 7 of the revised text (the list (14,2,2,2,2)) held clause by clause against
# exact counts (my counter uc2), on the multisets of my copy B, of referee u22a (three primes), of my first look, and on
# walks from them; with the option THREE the modulus gets a factor 3 or 9 with residues that follow the classes of 5, so
# that signings bad at divisors divisible by 3 exist (D(eta), M(eta), N', Exc are taken over divisors prime to 3, as the
# text defines them).
# usage: st7.py MODE SEED MAXSECONDS      MODE in plain | three
import sys, re, time, random
import uc2 as uc
import fam2 as F

def read_multisets(path, pat=r"A = \[([^\]]*)\] on Z_(\d+)"):
    out = []
    for l in open(path):
        m = re.search(pat, l)
        if m:
            out.append(([int(t) for t in m.group(1).split(",")], int(m.group(2))))
    return out

def first_live(A, p, n):
    a = uc.factor(n).get(p, 0)
    for j in range(1, a + 1):
        groups = {}
        for b in A:
            groups.setdefault(b % p ** (j - 1), set()).add(b % p ** j)
        if any(len(s) == p for s in groups.values()):
            return j
    return None

ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, 0), v)

def check7(A, n):
    m = len(A)
    s = uc.summary(A, n)
    info = s["info"]; lst, i = s["list5"], s["level5"]
    bump("multisets counted")
    sign = lambda x, j: 1 - 2 * ((x >> j) & 1)
    primes = lambda d: set(uc.factor(d))
    # (a), for every A: 5^k 7^j in M and bad at a divisor prime to 15  =>  g of primes {11,13} or {11}
    for x, (ds, mins) in info.items():
        if any(primes(e) == {5, 7} for e in mins):
            g = [e for e in mins if e % 5]
            if g:
                bump("(a): signings (first sign +) with 5^k 7^j in M and a divisor prime to 15")
                assert primes(g[0]) in ({11, 13}, {11}), ("7 (a)", A, n, mins)
    if lst != (14, 2, 2, 2, 2):
        bump("not (14,2,2,2,2)")
        return s
    bump("with the list (14,2,2,2,2)")
    l = first_live(A, 7, n); a = first_live(A, 11, n)
    cl = uc.classes(A, 5 ** i)
    cls = sorted(cl.values(), key=lambda c: -len(c)); Dc = cls[0]; Qs = cls[1:]
    pure = set(s["bs"][5 ** i].tolist())
    assert 2 * len(pure) == 6006
    k1 = k2 = k3 = 0; tpp = 0
    for x, (ds, mins) in info.items():
        sig = abs(uc.sum_of(x, m))
        p5 = [d for d in ds if primes(d) == {5}]
        if (x not in pure) and any(F.v5(d) == i and d != 5 ** i for d in ds):
            tpp += 2
        if p5:
            assert sig == 10 and len(mins) <= 2 and min(p5) in mins, ("7 (c): at a power of 5", A, n, mins)
            if len(mins) == 2:
                g = [e for e in mins if e != min(p5)][0]
                assert primes(g) == {7, 17}, ("7 (c): first kind", A, n, mins)
                k1 += 2
                assert (x in pure) or any(F.v5(d) > i for d in ds), ("7 (e)", A, n)
            continue
        E5 = [e for e in mins if e % 5 == 0]
        if not E5:
            assert len(mins) == 1, ("a signing of Exc without a member divisible by 5", A, n, mins)
            continue
        assert len(E5) == 1, ("7 (b): the only member divisible by 5", A, n, mins)
        e = E5[0]; k = F.v5(e); pr = primes(e); f = uc.factor(e)
        if k == i:
            assert pr in ({5, 7}, {5, 7, 11}), ("7 (b1): the primes", A, n, mins)
            assert f[7] == l, ("7 (b1): the exponent of 7 is l", A, n, e, l)
            if pr == {5, 7}:
                assert sig in (14, 4), ("7 (b1): sums of 5^i 7^l", A, n, sig)
                bump("(b1) signings (first sign +) with e = 5^i 7^l, |sum| %d" % sig)
            else:
                assert f[11] == a and sig in (4, 14, 6), ("7 (b1): three primes", A, n, e, sig)
                bump("(b1) signings (first sign +) with e = 5^i 11^a 7^l, |sum| %d" % sig)
            assert mins == [e], ("7 (b1): M = {e}", A, n, mins)
        else:
            assert pr in ({5, 7}, {5, 11}), ("7 (b2), (b3): the primes", A, n, mins)
            assert len(mins) <= 2, ("7: at most two", A, n, mins)
            if pr == {5, 7}:
                assert sig in (2, 12), ("7 (b2): sums", A, n, sig)
                bump("(b2) signings (first sign +), |sum| %d" % sig)
                if len(mins) == 2:
                    g = [d for d in mins if d != e][0]
                    assert primes(g) == {11, 13} and sig == 2, ("7 (b2): g", A, n, mins)
                    k2 += 2
                    assert any(d % 5 for d in ds) and any(F.v5(d) > i for d in ds)
            else:
                assert f[11] == a, ("7 (b3): the exponent of 11", A, n, e)
                st = F.structure(A, Dc, k)
                shape = sorted(tuple(sorted((len(u) for u in g.values()), reverse=True)) for g in st.values())
                assert shape == [(10, 1, 1, 1, 1)], ("7 (b3): (10,1^4)", A, n, shape)
                g0 = next(iter(st.values()))
                ten = [u for u in g0.values() if len(u) == 10][0]; ones = [u[0] for u in g0.values() if len(u) == 1]
                u_ = sign(x, ones[0])
                assert all(sign(x, j) == u_ for j in ones) and all(sign(x, j) == -u_ for j in ten), ("7 (b3): signs", A, n)
                assert all(sign(x, q[0]) == -sign(x, q[1]) for q in Qs), ("7 (b3): the classes of two", A, n)
                assert uc.sum_of(x, m) == -6 * u_, ("7 (b3): sum", A, n)
                bump("(b3) signings (first sign +)")
                if len(mins) == 2:
                    g = [d for d in mins if d != e][0]
                    assert primes(g) == {7, 13} and uc.factor(g)[7] == l, ("7 (b3): g = 13^c 7^l", A, n, mins)
                    k3 += 2
    assert tpp <= 64, ("Fact T'': 64", A, n)
    top("Fact T'': most signings in a multiset", tpp)
    assert s["exc"] == k1 + k2 + k3, ("7 (c): three kinds", A, n, s["exc"], k1, k2, k3)
    assert k1 <= 2 and k2 <= 2 and k3 <= 8, ("7 (c): 2, 2, 8", A, n, k1, k2, k3)
    assert not (k3 and (k1 or k2)), ("7 (d): the third kind stands alone", A, n, k1, k2, k3)
    assert s["exc"] <= 8, ("7 (d): 8", A, n)
    assert s["nprime"] + s["exc"] <= 7128, ("Statement 4 (3): 7128", A, n, s["nprime"], s["exc"])
    top("largest |Exc|", s["exc"]); top("largest |N'| + |Exc|", s["nprime"] + s["exc"])
    bump("multisets by (first, second, third kind) = (%d, %d, %d)" % (k1, k2, k3))
    return s

def to_res(A, n):
    return {p ** a: [b % p ** a for b in A] for p, a in uc.factor(n).items()}

def add_three(res, rnd):
    """a factor 3 or 9: residues that follow the classes of 5 (so that divisors 3.5^k, 3.7 ... can carry signings)"""
    q5 = [q for q in res if q % 5 == 0][0]
    q = rnd.choice([3, 3, 9])
    r5 = res[q5]
    cls = {}
    for j in range(22): cls.setdefault(r5[j] % 5, []).append(j)
    r = [0] * 22
    mode = rnd.randrange(4)
    for c in cls.values():
        if mode == 0:      # every class of 5 in one class modulo 3
            v = rnd.randrange(q)
            for j in c: r[j] = v
        elif mode == 1:    # the classes of two split by 3, the large class in three classes
            for t, j in enumerate(c): r[j] = t % 3
        elif mode == 2:    # pairs equal modulo 3
            for t, j in enumerate(c): r[j] = (t // 2) % q
        else:
            for j in c: r[j] = rnd.randrange(q)
    res = dict(res); res[q] = r
    return res

if __name__ == "__main__":
    mode = sys.argv[1]; seed = int(sys.argv[2]); maxsec = float(sys.argv[3])
    rnd = random.Random(seed); t0 = time.time()
    here = "/home/agent3/lean/lift-check/even/round24b/"
    starts = read_multisets(here + "referee-u22b/forkB/bases.out") + read_multisets(here + "referee-u22a/t14-plain.out")
    starts += [([3500, 7777, 8503, 18375, 29029, 29876, 33250, 33385, 40250, 45254, 54901, 55125, 70000, 74140, 76153, 84875, 91875, 106750, 107877, 114895, 117755, 121625], 125125),
               ([5551, 67977, 71435, 95480, 129220, 130403, 168630, 173355, 187005, 192829, 200655, 201025, 238425, 268576, 271502, 274428, 275825, 277354, 313040, 313225, 350625, 388025], 425425)]
    print("starts:", len(starts))
    for A, n in starts:
        res = to_res(A, n)
        if mode == "three": res = add_three(res, rnd)
        A2, n2 = F.crt(res); s = check7(A2, n2)
        print("start on Z_%d: |N'| = %d, |Exc| = %d, list %s, pairs %s" % (n2, s["nprime"], s["exc"], s["list5"], sorted(s["pairs"].items())))
    while time.time() - t0 < maxsec:
        A, n = rnd.choice(starts)
        res = to_res(A, n)
        if mode == "three": res = add_three(res, rnd)
        A2, n2 = F.crt(res); s = check7(A2, n2); cur = s["exc"]
        for step in range(12):
            res2 = F.perturb(res, rnd, 1)
            A2, n2 = F.crt(res2); s2 = check7(A2, n2)
            if s2["list5"] == (14, 2, 2, 2, 2) and s2["exc"] >= cur:
                res, cur = res2, s2["exc"]
            if time.time() - t0 > maxsec: break
    print("MODE st7 %s seed %d: %.0f s; no assertion failed" % (mode, seed, time.time() - t0))
    for k in sorted(ST):
        print("  %s: %d" % (k, ST[k]))
