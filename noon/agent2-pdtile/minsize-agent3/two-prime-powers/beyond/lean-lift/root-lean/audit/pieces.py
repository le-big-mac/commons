# card_badSet_pieces, by all signings.  usage: pieces.py p seconds seed
# Statement tested (literally, with the truncated subtractions of N):
#   p prime, 1 <= i, not p | d, live e p i  ==>  exists s <= m with m <= s*(K+p-1) and
#   b * 2^(K+p-3) <= C(s, s/2) * 2^(m-s),   b = #signings bad at p^i*d, K = #{e k % p^(i-1)}.
# For each case ALL s in 0..m are tried (existence), and separately s* = ceil(m/N) (the least admissible s; the
# right side C(s,s/2)*2^(m-s) = 2^m * c_s does not increase with s, so the statement holds iff it holds at s*;
# the program asserts that the two agree).  Also the paper proof's sharper claim: for every full cell c0, with
# s_L the size of a largest piece, b * 2^(N-2) <= C(s_L, s_L/2) * 2^(m-s_L).
import sys, time, random, itertools
from fractions import Fraction
from math import comb
from core import *

p = int(sys.argv[1]); T = float(sys.argv[2]); seed = int(sys.argv[3])
rnd = random.Random(seed)
t0 = time.time()
stat = {}
best = (Fraction(-1), None)
eqcases = []
fails = []
lit_checked = 0


def tsub(a, b):
    return a - b if a >= b else 0


def check(kind, e, i, d):
    global best, lit_checked
    e = list(e)
    m = len(e)
    if not live(e, p, i):
        return
    assert i >= 1 and d % p != 0
    D = p ** i * d
    K = len(set(x % p ** (i - 1) for x in e))
    N = tsub(K + p, 1)
    mask = bad_mask(e, D)
    b = int(mask.sum())
    lhs = b * 2 ** tsub(K + p, 3)
    ok_s = [s for s in range(0, m + 1) if m <= s * N and lhs <= comb(s, s // 2) * 2 ** tsub(m, s)]
    sstar = -(-m // N)
    rhs_star = comb(sstar, sstar // 2) * 2 ** (m - sstar)
    holds = len(ok_s) > 0
    assert holds == (lhs <= rhs_star), ("s* does not decide", e, i, d)
    st = stat.setdefault((kind, i, d), [0, 0, 0, 0])
    st[0] += 1
    if b > 0:
        st[1] += 1
    if not holds:
        st[2] += 1
        fails.append((kind, e, i, d, b, K, m))
        print("FAIL statement", kind, e, "p", p, "i", i, "d", d, "b", b, "K", K, flush=True)
    r = Fraction(lhs, rhs_star)
    if r == 1:
        st[3] += 1
        if len(eqcases) < 6:
            eqcases.append((e, i, d, b, K, m, sstar))
    if r > best[0]:
        best = (r, (e, i, d, b, K, m, sstar))
    # the paper proof's claim, for every full cell
    q = p ** (i - 1); M = p ** i
    res = {}
    for x in e:
        res[x % M] = res.get(x % M, 0) + 1
    cells = {}
    for x in e:
        cells[x % q] = cells.get(x % q, 0) + 1
    for c0 in range(q):
        if all((c0 + t * q) in res for t in range(p)):
            pieces = [res[c0 + t * q] for t in range(p)] + [v for c, v in cells.items() if c != c0]
            assert len(pieces) == N and sum(pieces) == m
            sL = max(pieces)
            assert m <= sL * N
            if not lhs <= comb(sL, sL // 2) * 2 ** (m - sL):
                fails.append(("proof", kind, e, i, d, b, c0))
                print("FAIL paper-proof claim", kind, e, "p", p, "i", i, "d", d, "c0", c0, flush=True)
    # now and then: the literal division of P (exponents not reduced) by Phi_D, for a few signings
    if rnd.random() < 0.02:
        S = signs(m)
        for row in rnd.sample(range(1 << m), min(8, 1 << m)):
            assert bad_literal(e, [int(v) for v in S[row]], D) == bool(mask[row])
            lit_checked += 1


def multisets(D, m):
    return itertools.combinations_with_replacement(range(D), m)


# the pairs (i, d) for this p
pairs = []
for i in (1, 2, 3):
    for d in (1, 2, 3, 4, 5, 6, 7, 9, 10, 15):
        if d % p != 0 and p ** i * d <= 700:
            pairs.append((i, d))

# kind A: every multiset of Z_D, D = p^i d small, m small (exhaustive)
budgetA = T * 0.35
for (i, d) in pairs:
    D = p ** i * d
    if D > 12:
        continue
    for m in range(p, 10):
        if comb(D + m - 1, m) > 60000 or time.time() - t0 > budgetA:
            break
        for e in multisets(D, m):
            check("A all multisets of Z_D", e, i, d)


def shaped(i, d, above):
    """a full cell and perhaps other cells; class sizes skewed; residues modulo d from a small set"""
    q = p ** (i - 1); M = p ** i; D = M * d
    ncell = rnd.choice([1, 1, 2, 2, 3]) if q > 1 else 1
    cs = rnd.sample(range(q), min(ncell, q))
    U = rnd.choice([[0], [0], [0, 1 % d], list(range(d))])
    mode = rnd.choice(["one each", "heavy class", "equal sizes", "several full", "mixed"])
    e = []
    for j, c in enumerate(cs):
        full = (j == 0) or mode == "several full"
        for t in range(p):
            if full:
                if mode == "one each":
                    k = 1
                elif mode == "heavy class":
                    k = rnd.randint(2, 7) if (t == 0 and j == 0) else 1
                elif mode == "equal sizes":
                    k = 2
                else:
                    k = rnd.choice([1, 1, 2, 2, 3])
            else:
                k = rnd.choice([0, 0, 2, 2, 1, 4]) if t < 2 else rnd.choice([0, 0, 0, 2])
            for _ in range(k):
                x = c + t * q + M * rnd.choice(U)
                if above:
                    x += D * rnd.choice([0, 1, 2, 5])
                e.append(x)
    return mode, e


budgetB = T * 0.75
n_sh = 0
while time.time() - t0 < budgetB:
    i, d = rnd.choice(pairs)
    above = rnd.random() < 0.4
    mode, e = shaped(i, d, above)
    if len(e) > 15 or len(e) < p:
        continue
    check("B shaped: " + mode + (" (exponents above the modulus)" if above else ""), e, i, d)

# kind C: random
while time.time() - t0 < T:
    i, d = rnd.choice(pairs)
    D = p ** i * d
    m = rnd.randint(p, 13)
    span = rnd.choice([D, D, 3 * D])
    k = rnd.randint(p, max(p, min(m, 2 * p)))
    vals = [rnd.randrange(span) for _ in range(k)]
    e = [rnd.choice(vals) for _ in range(m)]
    check("C random (few distinct values)", e, i, d)

print("p =", p, "seed", seed, "seconds", round(time.time() - t0, 1))
tot = [0, 0, 0, 0]
bykind = {}
for (kind, i, d), st in sorted(stat.items()):
    kk = bykind.setdefault(kind, [0, 0, 0, 0])
    for j in range(4):
        kk[j] += st[j]; tot[j] += st[j]
byid = {}
for (kind, i, d), st in stat.items():
    kk = byid.setdefault((i, d), [0, 0, 0, 0])
    for j in range(4):
        kk[j] += st[j]
print("by kind: live cases tested / with a bad signing / statement fails / equality at s*")
for kind, kk in sorted(bykind.items()):
    print("  ", kind, ":", *kk)
print("by (i, d):")
for (i, d), kk in sorted(byid.items()):
    print("   i", i, "d", d, ":", *kk)
print("TOTAL live cases", tot[0], "with a bad signing", tot[1], "statement fails", tot[2], "equality", tot[3],
      "paper-proof-claim fails", sum(1 for f in fails if f[0] == "proof"))
print("largest lhs/rhs at s*:", best[0], "at (e, i, d, b, K, m, s*) =", best[1])
print("some equality cases (e, i, d, b, K, m, s*):")
for c in eqcases:
    print("   ", c)
print("signings compared with the literal long division:", lit_checked)
