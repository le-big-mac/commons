# Referee 2: the statements of Section 4 ("Odd moduli") against exact counts over all signings.
# Definitions are read from the paper's text (sec-slices.tex 2.1-2.2, sec-odd.tex), exact integer arithmetic.
# usage: brute.py A1 | A2 | A3 | B <seed> <seconds>
import sys, time, itertools, random
from fractions import Fraction as Fr
from math import comb
import numpy as np

T0 = time.time()

# ---------- arithmetic
def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def factor(n):
    f = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def mu(t):
    f = factor(t)
    return max(((p - 1) * v for p, v in f.items()), default=0)

def polydiv_exact(a, b):  # b monic, exact division of integer polynomials (coefficients low to high)
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(a) - len(b), -1, -1):
        c = a[i + len(b) - 1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    assert not any(a)
    return q

_cyc = {}
def cyclo(d):
    if d not in _cyc:
        num = [-1] + [0] * (d - 1) + [1]
        for c in divisors(d):
            if c < d:
                num = polydiv_exact(num, cyclo(c))
        _cyc[d] = num
    return _cyc[d]

assert cyclo(1) == [-1, 1] and cyclo(3) == [1, 1, 1] and cyclo(9) == [1, 0, 0, 1, 0, 0, 1]
assert cyclo(15) == [1, -1, 0, 1, -1, 1, 0, -1, 1] and min(cyclo(105)) == -2 and len(cyclo(105)) == 49

def xpows(d, emax):  # rows: X^e mod Phi_d, e = 0..emax, as integer vectors
    phi = cyclo(d)
    deg = len(phi) - 1
    out = np.zeros((emax + 1, deg), dtype=np.int64)
    v = [0] * deg
    v[0] = 1
    out[0] = v
    for e in range(1, emax + 1):
        lead = v[-1]
        v = [0] + v[:-1]
        if lead:
            for j in range(deg):
                v[j] -= lead * phi[j]
        out[e] = v
    return out

_G = {}
def signs(m):  # all 2^m signings as rows of +1/-1
    if m not in _G:
        s = np.arange(2 ** m, dtype=np.int64)[:, None]
        k = np.arange(m, dtype=np.int64)[None, :]
        _G[m] = 1 - 2 * ((s >> k) & 1)
    return _G[m]

RNG = np.random.default_rng(12345)
def bad_at(G, R):
    # exact: S_eps mod Phi_d is the integer vector G[eps] @ R ; bad iff it is the zero vector.
    if R.shape[1] <= 2 or G.shape[0] <= 1024:
        return ~np.any(G @ R, axis=1)
    w = RNG.integers(1, 10 ** 6, size=R.shape[1], dtype=np.int64)
    cand = (G @ (R @ w)) == 0          # necessary condition
    idx = np.nonzero(cand)[0]
    res = np.zeros(G.shape[0], dtype=bool)
    if len(idx):
        res[idx] = ~np.any(G[idx] @ R, axis=1)   # exact verification
    return res

# ---------- the paper's combinatorial definitions
def live(e, p, i):
    Mi, L = p ** i, p ** (i - 1)
    occ = set(x % Mi for x in e)
    for c in set(x % L for x in e):
        if all((c + t * L) in occ for t in range(p)):
            return True
    return False

def rank(e, p, i):
    return sum(1 for j in range(1, i + 1) if live(e, p, j))

def Dstar(e, n):
    out = []
    for d in divisors(n):
        if d > 1 and all(live(e, p, v) for p, v in factor(d).items()):
            out.append(d)
    return out

def flat(e, d):
    r = 1
    for p, v in factor(d).items():
        r *= p ** rank(e, p, v)
    return r

# ---------- the numbers a(u), W_U, c_s  (own computation)
def primes_upto(N):
    return [p for p in range(2, N + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
ODDPR = [p for p in primes_upto(900) if p > 2]
def a(u):
    r = 1
    for p in ODDPR:
        if p > 2 * u + 1:
            break
        r *= 1 + (2 * u) // (p - 1)
    return r
AA = [a(u) for u in range(401)]
WW = [Fr(0)]
for u in range(1, 401):
    WW.append(WW[-1] + Fr(AA[u] - AA[u - 1], 4 ** u))
VV = [Fr(0)]
for u in range(1, 401):
    VV.append(VV[-1] + Fr((AA[u] - AA[u - 1]) * (2 * u + 5), 2 * 4 ** u))
W_LO = WW[400]
V_HI = VV[400] + (Fr(5 * 400, 2) + 15) * Fr(5, 7) ** 400
def c(s):
    return Fr(comb(s, s // 2), 2 ** s)
SMALL = {2: Fr(1, 2), 4: Fr(3, 8), 6: Fr(3, 16), 8: Fr(9, 128), 10: Fr(11, 256), 12: Fr(23, 1024)}  # as printed in thm:Aodd

# ---------- one case
FAIL = []
STAT = dict(cases=0, signings=0, pairs=0, pairs3=0, withD=0, odd_m=0, even_small=0, even_big=0, m0=0)
MAXSHARE = {}      # m -> (max |Bad_n|/2^m, n, e)
MAXROOT = {}       # m -> max |Bad_n|^2 m / 4^m
MAXTERM = [Fr(0)]  # max over (case,d) of |B_d|^2 m 4^(M+1) / ((M+5)^2 4^m)
MAXPIV = [Fr(0)]   # max |B_d| 2^mu / 2^m
MAXCOR = [Fr(0)]   # max |B_d|^2 m 4^(M-1) / ((M+1) 4^m)
MAX3 = [Fr(0)]     # max |B_d| 16 / (3 2^m), flat = 3, m >= 7

def fail(what, n, e, **kw):
    FAIL.append((what, n, tuple(e), kw))
    print("FAIL", what, "n=%d" % n, "e=", tuple(e), kw, flush=True)

def check(n, e, Rtab):
    m = len(e)
    G = signs(m)
    two_m = 2 ** m
    ds = divisors(n)
    bad = {}
    for d in ds:
        R = Rtab[d][list(e)] if m else np.zeros((0, len(cyclo(d)) - 1), dtype=np.int64)
        bad[d] = bad_at(G, R)
    union = np.zeros(two_m, dtype=bool)
    for d in ds:
        union |= bad[d]
    nbad = int(union.sum())
    B = {d: int(bad[d].sum()) for d in ds}
    STAT["cases"] += 1
    STAT["signings"] += two_m
    # Theorem C statement itself (every m >= 0)
    if nbad ** 2 * m > 36 * 4 ** m:
        fail("thm:Codd", n, e, nbad=nbad)
    if m == 0:
        STAT["m0"] += 1
        if nbad != 1:
            fail("m=0: the empty signing should be bad (S=0)", n, e, nbad=nbad)
        return
    DS = Dstar(e, n)
    if DS:
        STAT["withD"] += 1
    # frame (i)
    cover = bad[1].copy()
    for d in DS:
        cover |= bad[d]
    if np.any(union & ~cover):
        fail("aux:frame(i)", n, e)
    # frame (ii)
    want = comb(m, m // 2) if m % 2 == 0 else 0
    if B[1] != want:
        fail("aux:frame(ii)", n, e, B1=B[1])
    # frame (iii)
    T = []
    for d in DS:
        t = flat(e, d)
        M = mu(t)
        T.append(t)
        STAT["pairs"] += 1
        if not (t % 2 == 1 and t > 1):
            fail("aux:frame(iii) odd,>1", n, e, d=d, t=t)
        Mf = max((p - 1) * rank(e, p, v) for p, v in factor(d).items())
        if M != Mf:
            fail("aux:frame(iii) formula", n, e, d=d, t=t)
        if not (2 <= M <= m - 1):
            fail("aux:frame(iii) 2<=mu<=m-1", n, e, d=d, t=t, M=M)
        # prop:pivots(b) as cited
        if B[d] * 2 ** M > two_m:
            fail("prop:pivots(b) as cited", n, e, d=d, Bd=B[d], M=M)
        MAXPIV[0] = max(MAXPIV[0], Fr(B[d] * 2 ** M, two_m))
        # cor:onedivisor as cited (M >= 2 here, so 4^(M-1) is an integer)
        if B[d] ** 2 * m * 4 ** (M - 1) > (M + 1) * 4 ** m:
            fail("cor:onedivisor as cited", n, e, d=d, Bd=B[d], M=M)
        MAXCOR[0] = max(MAXCOR[0], Fr(B[d] ** 2 * m * 4 ** (M - 1), (M + 1) * 4 ** m))
        # the term of the proof of thm:Codd
        if B[d] ** 2 * m * 4 ** (M + 1) > (M + 5) ** 2 * 4 ** m:
            fail("thm:Codd term at d", n, e, d=d, Bd=B[d], M=M)
        MAXTERM[0] = max(MAXTERM[0], Fr(B[d] ** 2 * m * 4 ** (M + 1), (M + 5) ** 2 * 4 ** m))
        if t == 3 and m >= 7:
            STAT["pairs3"] += 1
            if B[d] * 16 > 3 * two_m:
                fail("prop:three as cited", n, e, d=d, Bd=B[d])
            MAX3[0] = max(MAX3[0], Fr(B[d] * 16, 3 * two_m))
    if len(set(T)) != len(T):
        fail("aux:frame(iii) injective", n, e, DS=DS, T=T)
    # (aux:odd:union)
    sumB = sum(B[d] for d in DS)
    sumT = sum(Fr(1, 2 ** mu(t)) for t in T)
    if not (nbad <= B[1] + sumB and B[1] + sumB <= B[1] + two_m * sumT):
        fail("aux:odd:union", n, e, nbad=nbad, B1=B[1], sumB=sumB, sumT=sumT)
    share_bad = Fr(nbad, two_m)
    # Theorem A
    if nbad >= two_m:
        fail("thm:Aodd no good signing", n, e, nbad=nbad)
    if m % 2 == 1:
        STAT["odd_m"] += 1
        if not (sumT <= WW[(m - 1) // 2]):
            fail("thm:Aodd odd m: sum over T <= W_{(m-1)/2}", n, e, sumT=sumT)
        if not (share_bad <= WW[(m - 1) // 2] and share_bad < W_LO):
            fail("thm:Aodd odd m share", n, e, share_bad=share_bad)
    elif m <= 12:
        STAT["even_small"] += 1
        if not (sumT <= WW[(m - 2) // 2]):
            fail("thm:Aodd even m<=12: sum over T <= W_{(m-2)/2}", n, e, sumT=sumT)
        if not (1 - share_bad >= SMALL[m]):
            fail("thm:Aodd even m<=12 share", n, e, share_bad=share_bad)
    else:
        STAT["even_big"] += 1
        if 3 in T:
            if not (Fr(sumB, two_m) <= sumT - Fr(1, 16)):
                fail("thm:Aodd even m>=14: sum B_d <= 2^m(sum_T - 1/16)", n, e, sumB=sumB, sumT=sumT)
        if not (share_bad < c(m) + W_LO - Fr(1, 16)):
            fail("thm:Aodd even m>=14 share", n, e, share_bad=share_bad)
    # EXTRA (the referee's remark, not a statement of the paper): with prop:three and the layers up to m-1 only,
    # for m >= 7 the share of bad signings is at most gamma_m + W_{floor((m-1)/2)} - 1/16.
    if m >= 7:
        gam = c(m) if m % 2 == 0 else 0
        if not (share_bad <= gam + WW[(m - 1) // 2] - Fr(1, 16)):
            fail("EXTRA referee's sharpening (not in the paper)", n, e, share_bad=share_bad)
    # Theorem C, the steps of the proof
    if B[1] ** 2 * m > 4 ** m:
        fail("thm:Codd term at 1", n, e, B1=B[1])
    wsum = sum(Fr(mu(t) + 5, 2 ** (mu(t) + 1)) for t in T)
    if not (wsum <= V_HI):
        fail("thm:Codd weights <= V", n, e, wsum=wsum)
    if not (Fr(nbad ** 2 * m, 4 ** m) <= (1 + wsum) ** 2):
        fail("thm:Codd adding up", n, e, nbad=nbad, wsum=wsum)
    if m not in MAXSHARE or share_bad > MAXSHARE[m][0]:
        MAXSHARE[m] = (share_bad, n, tuple(e))
    r = Fr(nbad ** 2 * m, 4 ** m)
    if m not in MAXROOT or r > MAXROOT[m][0]:
        MAXROOT[m] = (r, n, tuple(e))

def report(tag):
    print("=== %s: cases %d, signings %d, cases with D* nonempty %d, pairs (case, d in D*) %d, of them flat=3 with m>=7: %d"
          % (tag, STAT["cases"], STAT["signings"], STAT["withD"], STAT["pairs"], STAT["pairs3"]))
    print("    by kind of m: m=0: %d, odd m: %d, even m<=12: %d, even m>=14: %d ; failures: %d"
          % (STAT["m0"], STAT["odd_m"], STAT["even_small"], STAT["even_big"], len(FAIL)))
    print("    largest |B_d| 2^mu/2^m = %s ; largest ratio in cor:onedivisor = %.4f ; in the term of thm:Codd = %.4f ; largest |B_d|16/(3 2^m) for flat=3, m>=7 = %s"
          % (MAXPIV[0], float(MAXCOR[0]), float(MAXTERM[0]), MAX3[0]))
    for m in sorted(MAXSHARE):
        sb, n, e = MAXSHARE[m]
        if m % 2 == 1:
            bound = "W_{(m-1)/2} = %.5f" % float(WW[(m - 1) // 2])
        elif m <= 12:
            bound = "1 - %s = %.5f" % (SMALL[m], float(1 - SMALL[m]))
        else:
            bound = "c_m + W - 1/16 = %.5f" % float(c(m) + W_LO - Fr(1, 16))
        r = MAXROOT[m][0]
        print("    m=%2d: largest share of bad signings %s = %.5f (n=%d, e=%s); the paper's bound: %s ; largest |Bad|^2 m/4^m = %.4f (|Bad| sqrt(m)/2^m = %.4f)"
              % (m, sb, float(sb), n, e if len(e) <= 16 else "...", bound, float(r), float(r) ** 0.5))
    print("    time %.1f s" % (time.time() - T0), flush=True)

def exhaustive(plan, budget):
    for n, mmax in plan:
        Rtab = {d: xpows(d, n - 1) for d in divisors(n)}
        for m in range(0, mmax + 1):
            cnt = 0
            for e in itertools.combinations_with_replacement(range(n), m):
                check(n, e, Rtab)
                cnt += 1
                if time.time() - T0 > budget:
                    print("STOPPED by the time budget inside n=%d m=%d after %d multisets" % (n, m, cnt))
                    report("partial")
                    return
            print("n=%d m=%d: all %d multisets done (%.1f s)" % (n, m, cnt, time.time() - T0), flush=True)
    report("exhaustive " + str(plan))

def rand_multiset(rnd, n, m):
    kind = rnd.choice(["uniform", "subgroup", "progressions", "fewvalues", "towers"])
    if n == 1:
        kind = "uniform"
    f = factor(n)
    e = []
    if kind == "uniform":
        e = [rnd.randrange(n) for _ in range(m)]
    elif kind == "subgroup":
        g = rnd.choice([d for d in divisors(n) if d > 1])
        off = rnd.randrange(n)
        e = [(off + (n // g) * rnd.randrange(g)) % n for _ in range(m)]
    elif kind == "fewvalues":
        vals = [rnd.randrange(n) for _ in range(rnd.randint(1, 4))]
        e = [rnd.choice(vals) for _ in range(m)]
    elif kind == "progressions":
        while len(e) < m:
            p = rnd.choice(list(f))
            j = rnd.randint(1, f[p])
            b = rnd.randrange(n)
            prog = [(b + t * (n // p ** j)) % n for t in range(p)]
            if len(e) + len(prog) <= m and rnd.random() < 0.8:
                e += prog
            else:
                e.append(rnd.choice(e) if e and rnd.random() < 0.5 else rnd.randrange(n))
    else:  # towers: start from one point, repeatedly replace/extend a point by a full class at some level
        e = [rnd.randrange(n)]
        tries = 0
        while len(e) < m and tries < 50:
            tries += 1
            p = rnd.choice(list(f))
            j = rnd.randint(1, f[p])
            b = rnd.choice(e)
            prog = [(b + t * (n // p ** j)) % n for t in range(1, p)]
            if len(e) + len(prog) <= m:
                e += prog
        while len(e) < m:
            e.append(rnd.choice(e))
    e = e[:m]
    if rnd.random() < 0.25:   # exponents beyond n
        e = [x + n * rnd.randint(0, 3) for x in e]
    rnd.shuffle(e)
    return kind, e

def randomized(seed, budget):
    rnd = random.Random(seed)
    NS = [1, 3, 9, 15, 21, 27, 33, 35, 45, 63, 75, 81, 99, 105, 135, 147, 165, 189, 225, 243, 315, 405, 525, 675, 945]
    kinds = {}
    cache = {}
    while time.time() - T0 < budget:
        n = rnd.choice(NS)
        m = rnd.choice([3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 13, 14, 14, 14, 15, 15, 16, 16, 16])
        if n > 320 and m > 14:
            m = rnd.choice([9, 10, 11, 12, 13, 14])
        kind, e = rand_multiset(rnd, n, m)
        emax = max(e)
        key = n
        if key not in cache or cache[key][0] < emax:
            cache[key] = (max(emax, 4 * n), {d: xpows(d, max(emax, 4 * n)) for d in divisors(n)})
        check(n, e, cache[key][1])
        k2 = kind + ("+beyond n" if emax >= n else "")
        kinds[k2] = kinds.get(k2, 0) + 1
    print("random cases by kind of multiset:", dict(sorted(kinds.items())))
    report("random seed %d" % seed)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "A1":
        exhaustive([(1, 16), (3, 16), (5, 10), (7, 8), (9, 9)], 560)
    elif mode == "A2":
        exhaustive([(15, 6), (21, 5), (25, 5)], 560)
    elif mode == "A3":
        exhaustive([(27, 5), (45, 4), (63, 3), (75, 3)], 560)
    elif mode == "X":   # custom plan  n:mmax,n:mmax,...   and a time budget in seconds
        plan = [tuple(int(x) for x in item.split(":")) for item in sys.argv[2].split(",")]
        exhaustive(plan, float(sys.argv[3]))
    elif mode == "B":
        randomized(int(sys.argv[2]), float(sys.argv[3]))
    print("FAILURES:", len(FAIL))
    for f in FAIL[:50]:
        print("  ", f)
