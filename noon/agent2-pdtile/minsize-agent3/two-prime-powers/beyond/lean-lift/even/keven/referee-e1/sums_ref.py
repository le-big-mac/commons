# Referee's recomputation of U_1* and of the numbers of Corollary B / Proposition C / the table of statement 8.
# Written from the definitions in root/one/result.md (patterns, G, N, count formula, tail) and kconst/one/result.md
# (base weights), and from Lemma 3 (ii) of the text under review.  Not from the author's code.
from fractions import Fraction as Fr
import sys
PR = [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
NMAX = 33

def patterns(nmax):
    # all patterns (tuples of (p, j)) with N = G + P - 1 <= nmax
    out = []
    def rec(i, cur):
        if i == len(PR) or PR[i] > nmax:
            if cur:
                G = max(1 + (j-1)*(p-1) for p, j in cur); P = max(p for p, j in cur)
                if G + P - 1 <= nmax: out.append((tuple(cur), G, P, G+P-1))
            return
        p = PR[i]
        rec(i+1, cur)
        j = 1
        while True:
            g = 1 + (j-1)*(p-1)
            # N >= g + max(P so far, p) - 1
            Pm = max([q for q, _ in cur] + [p])
            if g + Pm - 1 > nmax: break
            rec(i+1, cur + [(p, j)])
            j += 1
    rec(0, [])
    return out

def base_weight(pat, G):
    if len(pat) >= 2:
        w = Fr(1, 2**(G-1))
        for p, j in pat: w *= Fr(1, 2**(p-2))
        return w
    (p, j), = pat
    if p == 3 and j == 1: return Fr(17, 128)
    if p == 5 and j == 1: return Fr(257, 32768)
    return Fr(1, 2**(G-1)) * Fr(1, 4**(p-2))

def l3_weight(pat, G):
    # pattern with 3 at rank 1 and other primes: Lemma 3 (ii) with k >= G
    rest = [(p, j) for p, j in pat if p != 3]
    if len(rest) == 1:
        (q, j), = rest
        w = Fr(1, 2**(G-1)) * Fr(1, 4**(q-1))
        if q == 5: w = min(w, Fr(257, 131072))
        return w
    w = Fr(1, 2**(G-1)) * Fr(1, 4)
    for p, j in rest: w *= Fr(1, 2**(p-2))
    return w

def first_text_1b_weight(pat, G):
    # weights of shape (1b) in kconst/one section 6b: base; 9: 17/512; 3p (ranks 1,1; p>=5): 5*4^-(p-1)
    d = dict(pat)
    if pat == ((3, 2),): return Fr(17, 512)
    if len(pat) == 2 and d.get(3) == 1 and all(j == 1 for p, j in pat):
        p = [p for p, j in pat if p != 3][0]
        return Fr(5, 4**(p-1))
    return base_weight(pat, G)

pats = patterns(NMAX)
print("patterns with N <=", NMAX, ":", len(pats))
# count check against the product formula of root/one section 4
def J(q, g): return 1 + (g-1)//(q-1)
def cnt_le(P, g):
    # patterns with largest prime P and G <= g
    n = J(P, g)
    for q in PR:
        if q < P: n *= 1 + J(q, g)
    return n
def cnt(N):
    tot = 0
    for P in PR:
        g = N - P + 1
        if g < 1: continue
        tot += cnt_le(P, g) - (cnt_le(P, g-1) if g >= 2 else 0)
    return tot
from collections import Counter
cN = Counter(N for _, _, _, N in pats)
ok = all(cN[N] == cnt(N) for N in range(3, NMAX+1, 2))
print("count by N agrees with the product formula for every N <= 33:", ok, " first values:", [cN[N] for N in range(3, 23, 2)])
tail_mid = sum(Fr(cnt(N), 2**(N-2)) for N in range(35, 62, 2))
print("sum over 35 <= N <= 61 of cnt(N) 2^-(N-2) = %.4e" % float(tail_mid))
allow = tail_mid + Fr(55, 10**6)
print("allowance (that + 5.5e-5) = %.7e" % float(allow))

no3 = Fr(0); r1 = Fr(0); r1_first = Fr(0); r2 = Fr(0); r3 = Fr(0); pow3 = Fr(0)
n_no3 = n_r1 = 0
bad = 0
byprimes = {}
for pat, G, P, N in pats:
    d = dict(pat)
    if list(d) == [3]:
        pow3 += first_text_1b_weight(pat, G); continue
    w1b = first_text_1b_weight(pat, G)
    key = tuple(sorted(d))
    byprimes[key] = byprimes.get(key, 0) + w1b
    if 3 not in d:
        w = base_weight(pat, G); no3 += w; n_no3 += 1
        if w > Fr(1, 2**(N-2)): bad += 1
    elif d[3] == 1:
        w = l3_weight(pat, G); r1 += w; n_r1 += 1
        r1_first += w1b
        if w > base_weight(pat, G) or w > Fr(1, 2**(N-2)): bad += 1
    elif d[3] == 2: r2 += w1b
    else: r3 += w1b
print("patterns: 3 absent %d, 3 at rank 1 (not the pattern 3) %d; weights above base or above 2^-(N-2): %d" % (n_no3, n_r1, bad))
print("3 absent, base weights: %.9f" % float(no3))
print("3 at rank 1, Lemma 3 (ii): %.9f ; with the first text's (1b) weights: %.9f" % (float(r1), float(r1_first)))
print("first text (1b) weights: rank 2: %.9f, rank >= 3: %.9f, powers of 3 (N<=33): %.9f" % (float(r2), float(r3), float(pow3)))
print("not powers of 3, first text's (1b) weights, list: %.9f ; with allowance: %.9f" % (float(no3+r1_first+r2+r3), float(no3+r1_first+r2+r3+allow)))
for key in sorted(byprimes, key=lambda k: -byprimes[k])[:6]:
    print("   primes", key, "%.9f" % float(byprimes[key]))
p5 = sum(base_weight(pat, G) for pat, G, P, N in pats if [p for p, j in pat] == [5])
print("powers of 5: %.9f" % float(p5))
U = no3 + r1 + allow
print("U_1 = %.12f" % float(U), " exact:", U)
auth = Fr(39902865327162978427051055863697978602273137, 2177807148294006166165597487563316553318400000)
print("author's exact fraction = %.12f ; equal to mine: %s ; mine - author's = %.3e" % (float(auth), auth == U, float(U - auth)))
Ur = Fr(18323, 10**6)
def show(name, val, claimed):
    c = Fr(claimed)
    print("  %-52s = %.9f  claimed < %s : %s" % (name, float(val), claimed, "ok" if val < c else "NOT BELOW THE CLAIMED NUMBER (by %.2e)" % float(val - c)))
K = Fr(248953, 10**6); S1a = Fr(223051, 10**6); S0 = Fr(14671, 10**6); Kodd = Fr(660888, 10**6)
t = {(2,2): Fr(1,8), (2,4): Fr(1,8), (4,4): Fr(17,128)}
cc = {(2,2): Fr(1,4), (2,4): Fr(3,16), (4,4): Fr(9,64)}
for label, UU in (("with the exact U_1", U), ("with U_1* = 0.018323 as stated", Ur)):
    print(label)
    show("(2,2), Theorem K", 1 + t[2,2] + UU + cc[2,2]*K, "1.205561")
    show("(2,4), Theorem K", 1 + t[2,4] + UU + cc[2,4]*K, "1.190002")
    show("(4,4), Theorem K", 1 + t[4,4] + UU + cc[4,4]*K, "1.186145")
    show("(2,2), D' of shape (1a)", 1 + t[2,2] + UU + cc[2,2]*S1a, "1.199086")
    show("(2,2), D' of shape (0)", 1 + t[2,2] + UU + cc[2,2]*S0, "1.146991")
    show("(2,2), D' (1b) small, by the stated 1.205561", 1 + t[2,2] + UU + cc[2,2]*Fr(205561, 10**6), "1.194713")
    show("fixed point 1 + (4/3)(1/8 + U)", 1 + Fr(4,3)*(Fr(1,8) + UU), "1.191097")
    c2 = S0 + 1 + Fr(1,2)*K; c4 = S0 + 1 + Fr(3,8)*K; c3 = S0 + 1 + Fr(1,4)*Kodd
    show("Prop C n=2", c2, "1.139148"); show("Prop C n=4", c4, "1.108029"); show("Prop C n=3", c3, "1.179893")
    show("(2,2) over (1c) n=2, by the stated 1.139148", 1 + t[2,2] + UU + cc[2,2]*Fr(139148, 10**6), "1.178110")
    show("(2,2) over (1c) n=4, by the stated 1.108029", 1 + t[2,2] + UU + cc[2,2]*Fr(108029, 10**6), "1.170330")
    show("(2,2) over (1c) n=1, by 1.014671", 1 + t[2,2] + UU + cc[2,2]*S0, "1.146991")
    show("(2,2) over (1c) n=3, by the stated 1.179893", 1 + t[2,2] + UU + cc[2,2]*Fr(179893, 10**6), "1.188296")
    show("(2,2) over (1c) n=2, exact chain", 1 + t[2,2] + UU + cc[2,2]*(c2-1), "1.178110")
    show("(2,2) over (1c) n=4, exact chain", 1 + t[2,2] + UU + cc[2,2]*(c4-1), "1.170330")
    show("(2,2) over (1c) n=3, exact chain", 1 + t[2,2] + UU + cc[2,2]*(c3-1), "1.188296")
    show("(2,2), D' (1b) small, exact chain", 1 + t[2,2] + UU + cc[2,2]*(t[2,2] + UU + cc[2,2]*K), "1.194713")
    x = Fr(4,3)*(Fr(1,8)+UU)
    print("  fixed point checks: (4,4): %.6f < x*=%.6f ; (2,4): %.6f" % (float(t[4,4]+UU+cc[4,4]*x), float(x), float(t[2,4]+UU+cc[2,4]*x)))
print("first text's weights for 3 at rank 1 in place of Lemma 3: %.9f ; with 15 at 3/256: %.9f" % (
    float(1 + Fr(1,8) + no3 + r1_first + allow + Fr(1,4)*K), float(1 + Fr(1,8) + no3 + r1_first - Fr(2,256) + allow + Fr(1,4)*K)))
print("(L2): 1 + 4(1/5 - 1/8 - U) = %.6f" % float(1 + 4*(Fr(1,5) - Fr(1,8) - U)))
print("record: 90113/8388608 = %.6f ; (5,25,7) %.6f ; (15,21) %.6f" % (90113/8388608, (65536+3072+4097)/8388608, (16384+1024)/8388608))
