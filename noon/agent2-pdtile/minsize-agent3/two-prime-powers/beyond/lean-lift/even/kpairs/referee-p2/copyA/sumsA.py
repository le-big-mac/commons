# Referee copy A: the sums of Theorems 1 and 2 of p2/result.md, written from the definitions
# (root/one section 4: patterns, G, N, the count formula; kconst/one section 6: base weights;
#  p2/result.md: Lemma J, J', E7, the grouping of 2.6, the maximisation of 2.7).  Exact fractions.
from fractions import Fraction as F
from itertools import product, combinations
import sys

def primes_upto(n):
    return [p for p in range(3, n + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]

NMAX = 33
PR = [p for p in primes_upto(61) if p != 3]          # primes >= 5

def Gof(pat):   # pat: tuple of (p, j)
    return max(1 + (j - 1) * (p - 1) for p, j in pat)

def Nof(pat):
    return Gof(pat) + max(p for p, j in pat) - 1

# ---- enumeration of the patterns without 3 with N <= NMAX (plain list, no product formula)
def enum(nmax, primes):
    out = []
    for P in primes:
        gmax = nmax - P + 1
        if gmax < 1:
            continue
        smaller = [q for q in primes if q < P]
        opts = []
        for q in smaller:
            o = [0]
            j = 1
            while 1 + (j - 1) * (q - 1) <= gmax:
                o.append(j); j += 1
            opts.append(o)
        jP = []
        j = 1
        while 1 + (j - 1) * (P - 1) <= gmax:
            jP.append(j); j += 1
        for choice in product(*opts):
            base = tuple((q, j) for q, j in zip(smaller, choice) if j > 0)
            for j in jP:
                pat = base + ((P, j),)
                assert Nof(pat) <= nmax
                out.append(pat)
    return out

PATS = enum(NMAX, PR)
assert len(set(PATS)) == len(PATS)

# ---- count by the product formula of root/one section 4, for all patterns and for those without 3
def J(q, g):
    return 1 + (g - 1) // (q - 1) if g >= 1 else 0

def cnt_le(P, g, primes):      # patterns with largest prime P and G <= g
    if g < 1:
        return 0
    r = J(P, g)
    for q in primes:
        if q < P:
            r *= 1 + J(q, g)
    return r

def cnt(N, primes):
    s = 0
    for P in primes:
        g = N - P + 1
        s += cnt_le(P, g, primes) - cnt_le(P, g - 1, primes)
    return s

ALLPR = primes_upto(61)
# check the product formula against root/one's table (all patterns) and against my plain list (without 3)
tab = {3: 1, 5: 3, 7: 6, 9: 8, 11: 17, 13: 47, 15: 42, 17: 97, 19: 218, 21: 260}
for N, c in tab.items():
    assert cnt(N, ALLPR) == c, (N, cnt(N, ALLPR), c)
from collections import Counter
cN = Counter(Nof(p) for p in PATS)
for N in range(3, NMAX + 1):
    assert cnt(N, PR) == cN.get(N, 0), (N, cnt(N, PR), cN.get(N, 0))
assert sum(cnt(N, ALLPR) for N in range(3, 62)) > 0

tail_no3 = sum(F(cnt(N, PR), 2 ** (N - 2)) for N in range(NMAX + 2, 62, 2))
tail_all = sum(F(cnt(N, ALLPR), 2 ** (N - 2)) for N in range(NMAX + 2, 62, 2))
n_all_33 = sum(cnt(N, ALLPR) for N in range(3, NMAX + 1))
TAIL63 = F(55, 10 ** 6)       # root/one section 4: patterns with N >= 63

# ---- base weights (kconst/one section 6)
def omega(pat, e7=False):
    G = Gof(pat)
    if len(pat) == 1:
        p, j = pat[0]
        if (p, j) == (5, 1):
            return F(257, 32768)
        if e7 and (p, j) == (7, 1):
            return F(4097, 8388608)
        return F(1, 2 ** (G - 1) * 4 ** (p - 2))
    w = F(1, 2 ** (G - 1))
    for p, j in pat:
        w /= 2 ** (p - 2)
    return w

for pat in PATS:      # every base weight is at most 2^-(N-2)
    assert omega(pat) <= F(1, 2 ** (Nof(pat) - 2)), pat

pp = [p for p in PATS if len(p) == 1]
two = [p for p in PATS if len(p) == 2]
more = [p for p in PATS if len(p) >= 3]
print("patterns without 3, N <= 33:", len(PATS), " prime powers:", len(pp), " two primes:", len(two), " three or more:", len(more))
print("all patterns (with 3) N <= 33 by the product formula:", n_all_33)
base = sum(omega(p) for p in PATS)
print("base sum before tails:", base, float(base))
print("powers of 5:", float(sum(omega(p) for p in pp if p[0][0] == 5)), " number of ranks:", sum(1 for p in pp if p[0][0] == 5))
print("tail 35..61, patterns without 3:", float(tail_no3), "  all patterns:", float(tail_all))
print("base sum with tails (all-pattern tail, 5.5e-5):", float(base + tail_all + TAIL63), "  with the no-3 tail:", float(base + tail_no3 + TAIL63))
print("largest ranks per prime (N<=33):", {q: max(p[0][1] for p in pp if p[0][0] == q) for q in sorted({p[0][0] for p in pp})})

# ---- Lemma J, J'
H6 = F(4097, 8388608)
H7 = F(16385, 134217728)

def Walpha(p, q, k):
    eps = F(1, 2 ** (p - 2))
    return F(p - 1, 2 ** (p - 2) * 4 ** (q - 2) * 2 ** (k - 1)) * (1 + (eps if k >= 2 else 0) + F(k - 1) * (1 + eps) / 2)

def Wbeta(p, q, k):
    return F(1, 2 ** (k - 1) * 2 ** (p - 2) * 4 ** (q - 2)) if k >= 2 else F(0)

def Wprime(k):
    return F(1, 2) * (H6 * F(1, 2 ** (k - 1)) * (1 + (F(1, 8) if k >= 2 else 0)) + F(9, 8) * (k - 1) * H7 * F(2, 2 ** (k - 1)))

def Wbound(p, q, G, jprime=True, kspan=60):
    # what Lemma J gives for a d with k >= G cells: sup over k >= G of max(W_alpha or W'_alpha, W_beta)
    def one(k):
        wa = Wprime(k) if (jprime and (p, q) == (5, 7)) else Walpha(p, q, k)
        return max(wa, Wbeta(p, q, k))
    vals = [one(k) for k in range(G, G + kspan)]
    return max(vals), vals[0], one(G) == max(vals)

# monotony checks: W evaluated at k = G is the supremum over k >= G, and W_beta <= W (also for J')
bad = []
for pat in two:
    (p, j), (q, jq) = pat
    assert p < q
    for jp in (True, False):
        m, v0, ok = Wbound(p, q, Gof(pat), jp)
        if not ok:
            bad.append((pat, jp))
        for k in range(2, 80):
            wa = Wprime(k) if (jp and (p, q) == (5, 7)) else Walpha(p, q, k)
            if Wbeta(p, q, k) > wa:
                bad.append(("beta>alpha", pat, jp, k))
print("monotony / W_beta <= W failures:", bad)
print("W'_alpha(1..3):", Wprime(1), Wprime(2), Wprime(3), " W_alpha(5,7;1..3):", Walpha(5, 7, 1), Walpha(5, 7, 2), Walpha(5, 7, 3))

# ---- Theorem 1
def theorem1(jprime=True, e7=True, verbose=False):
    total = sum(omega(p) for p in more)
    rows = []
    for head in pp:
        (p, j) = head[0]
        att = [t for t in two if t[0] == (p, j)]
        silent = sum(omega(t) for t in att)
        loud = omega(head, e7=e7) + sum(min(omega(t), Wbound(p, t[1][0], Gof(t), jprime)[0]) for t in att)
        rows.append((max(silent, loud), (p, j), silent, loud, len(att)))
        total += max(silent, loud)
    # every two-prime pattern is in exactly one group
    assert sum(r[4] for r in rows) == len(two)
    if verbose:
        for r in sorted(rows, reverse=True)[:8]:
            print("   group", r[1], "attached:", r[4], " silent branch %.9f  loud branch %.9f" % (float(r[2]), float(r[3])), " silent larger!" if r[2] > r[3] else "")
        print("   groups where the silent branch is the larger:", [(r[1], float(r[2]), float(r[3])) for r in rows if r[2] > r[3]])
    return total, rows

for name, jp, e7 in (("J, J', E7", True, True), ("J, E7, no J'", False, True), ("J, J', pattern 7 at 1/1024", True, False), ("J alone", False, False)):
    t, rows = theorem1(jp, e7, verbose=(jp and e7))
    s = t + tail_all + TAIL63
    s2 = t + tail_no3 + TAIL63
    print("Theorem 1 [%s]: enumerated %.12f ; with all-pattern tail 35..61 and 5.5e-5: %.12f ; with the no-3 tail: %.12f" % (name, float(t), float(s), float(s2)))
    if jp and e7:
        print("   exact (all-pattern tail):", s)
        T1 = s; T1enum = t

# ---- Theorem 2
def kappa(q):
    return F(2, 4 ** (q - 1)) / (1 - F(1, 2 ** (q - 1)))

def prime_cost(q, c, jprime=True, e7=True, info=False):
    # max over the sets S of ranks of q (N <= 33) of  min(c, sum_{j in S} omega(q,j)) + sum_{j in S} loud two-prime + sum_{j not in S} silent two-prime
    heads = [h for h in pp if h[0][0] == q]
    data = []
    for h in heads:
        (p, j) = h[0]
        att = [t for t in two if t[0] == (p, j)]
        silent = sum(omega(t) for t in att)
        loudtwo = sum(min(omega(t), Wbound(p, t[1][0], Gof(t), jprime)[0]) for t in att)
        data.append((omega(h, e7=e7), silent, loudtwo))
    best = None
    n = len(data)
    for mask in range(1 << n):
        sw = sum(data[i][0] for i in range(n) if mask >> i & 1)
        rest = sum(data[i][2] if mask >> i & 1 else data[i][1] for i in range(n))
        val = (min(c, sw) if c is not None else sw) + rest
        if best is None or val > best[0]:
            best = (val, mask, sw, rest)
    if info:
        return best
    return best[0]

def theorem2(hyp, jprime=True, e7=True):
    total = sum(omega(p) for p in more)
    for q in sorted({h[0][0] for h in pp}):
        total += prime_cost(q, hyp.get(q), jprime, e7)
    return total + tail_all + TAIL63

chk = theorem2({})
print("Theorem 2 with no hypothesis (must equal Theorem 1):", float(chk), chk == T1)
k5, k7, k11, k13 = kappa(5), kappa(7), kappa(11), kappa(13)
print("kappa_5, 7, 11, 13:", k5, k7, k11, k13)
for c in (F(1, 120), F(84, 10000), F(85, 10000), F(86, 10000), F(88, 10000), F(888, 100000), F(89, 10000), F(90, 10000)):
    t = theorem2({5: c})
    b = prime_cost(5, c, info=True)
    print("H(5, %s = %.7f): sum %.12f ; sum - c5 = %.12f ; maximising S mask %s, sum of omega over S %.9f" % (c, float(c), float(t), float(t - c), bin(b[1]), float(b[2])))
# linearity: sum - c5 exactly constant on [1/120, 0.0088] ?
vals = set()
for i in range(0, 2001):
    c = F(1, 120) + (F(88, 10000) - F(1, 120)) * F(i, 2000)
    vals.add(theorem2({5: c}) - c)
print("distinct values of (sum - c5) on 2001 points of [1/120, 0.0088]:", len(vals), [float(v) for v in sorted(vals)][:5])
const = theorem2({5: F(1, 120)}) - F(1, 120)
print("the constant: %.12f" % float(const), " exact:", const)
# where does linearity stop?
lo, hi = F(88, 10000), F(90, 10000)
for _ in range(60):
    mid = (lo + hi) / 2
    if theorem2({5: mid}) - mid == const:
        lo = mid
    else:
        hi = mid
print("sum = c5 + constant holds up to c5 = %.12f" % float(lo))
# below 1/120?
lo2, hi2 = F(0), F(1, 120)
for _ in range(60):
    mid = (lo2 + hi2) / 2
    if theorem2({5: mid}) - mid == const:
        hi2 = mid
    else:
        lo2 = mid
print("... and down to c5 = %.12f" % float(hi2))
t57 = theorem2({5: k5, 7: k7})
tall = theorem2({5: k5, 7: k7, 11: k11, 13: k13})
print("H(5,k5),H(7,k7): %.12f ; and H(11,k11),H(13,k13): %.12f" % (float(t57), float(tall)))
print("   maximising S for 7:", prime_cost(7, k7, info=True)[1:3], " for 11:", prime_cost(11, k11, info=True)[1:3], " for 13:", prime_cost(13, k13, info=True)[1:3])

# ---- "Not proved, said plainly"
prod3 = (1 + k5) * (1 + k7) * (1 + k11)
print("(1+k5)(1+k7)(1+k11) =", prod3, float(prod3))
prodall = F(1)
for q in PR:
    prodall *= 1 + kappa(q)
print("prod over primes 5..61 of (1+kappa): %.12f" % float(prodall))
print("gap Theorem 1 - lower bound: %.8f" % float(1 + T1 - prod3), " (1.009809 - 1.0088354 = %.7f)" % (1.009809 - 1.0088354))
print("under H(q,kappa_q) q=5,7,11,13: 1 + sum - prod(1+kappa_q) = %.8f" % float(1 + tall - prodall))
print("  pattern {5,7}: W'_alpha(1) = %.9f" % float(Wprime(1)))
w257 = min(omega(((5, 2), (7, 1))), Wbound(5, 7, Gof(((5, 2), (7, 1))))[0])
w549 = min(omega(((5, 1), (7, 2))), Wbound(5, 7, Gof(((5, 1), (7, 2))))[0])
print("  pattern {25,7}: G =", Gof(((5, 2), (7, 1))), " omega %.9f  W %.9f  used %.9f" % (float(omega(((5, 2), (7, 1)))), float(Wbound(5, 7, 5)[0]), float(w257)))
print("  pattern {5,49}: G =", Gof(((5, 1), (7, 2))), " omega %.9f  W %.9f  used %.9f" % (float(omega(((5, 1), (7, 2)))), float(Wbound(5, 7, 7)[0]), float(w549)))
print("  three primes or more: %.9f" % float(sum(omega(p) for p in more)), "  exactly three primes: %.9f" % float(sum(omega(p) for p in more if len(p) == 3)))
print("  tails: %.9f (all-pattern) ; %.9f (no-3)" % (float(tail_all + TAIL63), float(tail_no3 + TAIL63)))
# largest two-prime contributions in the loud branch
lst = []
for t in two:
    (p, j), (q, jq) = t
    lst.append((float(min(omega(t), Wbound(p, q, Gof(t))[0])), t, float(omega(t))))
lst.sort(reverse=True)
print("  largest two-prime terms (loud branch):", [(t, "%.9f" % v, "%.9f" % o) for v, t, o in lst[:8]])
print("  all two-prime terms (loud): %.9f ; without the three largest: %.9f" % (sum(v for v, t, o in lst), sum(v for v, t, o in lst[3:])))
# how often min picks omega rather than W
print("  two-prime patterns where omega < W(G):", sum(1 for t in two if omega(t) < Wbound(t[0][0], t[1][0], Gof(t))[0]), "of", len(two))
