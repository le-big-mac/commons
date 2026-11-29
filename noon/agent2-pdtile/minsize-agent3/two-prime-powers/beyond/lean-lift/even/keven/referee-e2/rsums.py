# Referee's own sums, from the definitions in root/one (patterns, G, N) and kconst/one (weights).
from fractions import Fraction as F
from math import ceil
import sys
def primes_upto(n):
    return [p for p in range(3, n+1, 2) if all(p % q for q in range(3, int(p**0.5)+1, 2))]
NMAX = 33
PR = primes_upto(NMAX)
# enumerate patterns as dict prime->rank with N = G + P - 1 <= NMAX
pats = []
def rec(idx, cur):
    # cur: list of (p, j); primes increasing
    if cur:
        G = max(1 + (j-1)*(p-1) for p, j in cur); P = cur[-1][0]
        if G + P - 1 <= NMAX:
            pats.append(tuple(cur))
    for i in range(idx, len(PR)):
        p = PR[i]
        j = 1
        while True:
            Gp = 1 + (j-1)*(p-1)
            if Gp + p - 1 > NMAX: break
            # G so far with new p; P = p (largest so far). Later primes are larger, N only grows.
            G = max([Gp] + [1 + (jj-1)*(pp-1) for pp, jj in cur])
            if G + p - 1 <= NMAX:
                rec(i+1, cur + [(p, j)])
            j += 1
rec(0, [])
def GN(pat):
    G = max(1 + (j-1)*(p-1) for p, j in pat); P = max(p for p, j in pat)
    return G, G + P - 1
from collections import Counter
cnt = Counter(GN(p)[1] for p in pats)
print("patterns with N <= 33:", len(pats))
print("cnt(N):", [(N, cnt[N]) for N in sorted(cnt)][:12])
# product formula count for 35 <= N <= 61
def J(q, g): return 1 + (g-1)//(q-1)
def num_le(P, g, allpr):
    if g < 1: return 0
    r = J(P, g)
    for q in allpr:
        if q < P: r *= 1 + J(q, g)
    return r
PR2 = primes_upto(61)
def cntN(N):
    tot = 0
    for P in PR2:
        if P > N: break
        tot += num_le(P, N-P+1, PR2) - num_le(P, N-P, PR2)
    return tot
assert all(cntN(N) == cnt[N] for N in range(3, NMAX+1, 2)), "count formula disagrees with list"
mid = sum(F(cntN(N), 2**(N-2)) for N in range(35, 62, 2))
print("sum over 35<=N<=61 of cnt(N) 2^-(N-2) =", float(mid))
TAIL = F(55, 10**6)  # root/one section 4: N >= 63, below 5.5e-5
ALLOW = mid + TAIL
print("allowance (mid + tail) =", float(ALLOW))
def has3(pat): return any(p == 3 for p, j in pat)
def rank3(pat):
    for p, j in pat:
        if p == 3: return j
    return 0
def wC(pat, G=None):  # Lemma C weight 2^-(G-1) prod 2^-(p-2)
    if G is None: G = GN(pat)[0]
    w = F(1, 2**(G-1))
    for p, j in pat: w *= F(1, 2**(p-2))
    return w
def wbase(pat, G=None):  # first text's base weight
    if G is None: G0 = GN(pat)[0]
    else: G0 = G
    if len(pat) >= 2: return wC(pat, G0)
    p, j = pat[0]
    if p == 3 and j == 1: return F(17, 128)
    if p == 5 and j == 1: return F(257, 32768)
    return F(1, 2**(G0-1)) * F(1, 4**(p-2))
def w1c(pat):
    if not has3(pat): return wbase(pat)
    j3 = rank3(pat); G3 = 1 + 2*(j3-1)
    G = max(GN(pat)[0], G3+1)
    if len(pat) == 1:
        if j3 == 1: return F(1, 8)
        return F(1, 2**(G-1)) * F(1, 4)
    return wC(pat, G)
def up(x, k=6):
    return ceil(x * 10**k) / 10**k
s0 = sum(wbase(p) for p in pats if not has3(p))
s1a = sum(wbase(p) for p in pats if p != ((3,1),))
s1c = sum(w1c(p) for p in pats)
print("first text: (0) %.9f  (1a) %.9f  (1c) %.9f  (with allowance: %.9f %.9f %.9f)" % (float(s0), float(s1a), float(s1c), float(s0+ALLOW), float(s1a+ALLOW), float(s1c+ALLOW)))
L5 = sum(wC(p) for p in pats if not has3(p))
R1 = sum(wC(p) for p in pats if rank3(p) == 1 and len(p) >= 2)
pow3 = sum(w1c(p) for p in pats if len(p) == 1 and p[0][0] == 3)
S1cp = sum(w1c(p) for p in pats if not (len(p) == 1 and p[0][0] == 3))
print("Lambda5 list %.9f  +allow %.9f" % (float(L5), float(L5+ALLOW)))
print("R1 list %.9f (Lambda5/2 = %.9f) +allow %.9f" % (float(R1), float(L5/2), float(R1+ALLOW)))
print("powers of 3 in (1c), listed: %.12f ; 1/6 - that = %.3e" % (float(pow3), float(F(1,6)-pow3)))
print("Sigma'(1c) list %.9f +allow %.9f ; (quoted 0.248953 - 1/6 = %.9f)" % (float(S1cp), float(S1cp+ALLOW), 0.248953-1/6))
# all non-3-power patterns with Lemma C weight (the crude 0.797397 of section 7: 1/2 + ...)
crude = sum(wC(p) for p in pats if not (len(p) == 1 and p[0][0] == 3))
print("Lemma C over all patterns not powers of 3: %.9f +allow %.9f" % (float(crude), float(crude+ALLOW)))
# constants as the text takes them
sig0 = F(14671, 10**6); Kbar = F(1248953, 10**6); kodd = F(660888, 10**6)
L5u = F(up(L5+ALLOW)).limit_denominator(10**6); R1u = F(up(R1+ALLOW)).limit_denominator(10**6); S1cu = F(up(S1cp+ALLOW)).limit_denominator(10**6)
print("rounded up: Lambda5", float(L5u), "R1", float(R1u), "Sigma'(1c)", float(S1cu), "sigma0 from my sum", up(s0+ALLOW))
Sbar = F(1,2) + sig0
b7 = F(905, 4096)
k1 = L5u + Sbar
print("Sbar", float(Sbar), "kappa1", float(k1), "b7 %.9f" % float(b7))
rec = F(9876481, 8388608)
print("record %.9f" % float(rec))
def line(name, val1, val2=None):
    s = "%-34s %.6f (up %.6f)" % (name, float(1+val1), up(1+val1))
    if val2 is not None: s += "   [%.6f (up %.6f)]" % (float(1+val2), up(1+val2))
    s += "   margin to record %.6f" % float(rec - 1 - val1)
    print(s)
line("(b) n=1", sig0)
line("(b) n=2", sig0 + (Kbar-1)/2)
line("(b) n=4", sig0 + F(3,8)*(Kbar-1))
line("(b) n>=6 even", F(17,192) + S1cu)
line("(b) n=3", sig0 + Sbar/4)
line("(b) n=5", sig0 + k1/16 + 3*Sbar/16, sig0 + kodd/16 + 3*Sbar/16)
line("(b) n>=7 odd", sig0 + b7*k1, sig0 + b7*kodd)
line("OO single", sig0 + R1u)
line("OO (3,3)", sig0 + R1u + (Kbar - F(1,2))/16)
line("OO (3,5)", sig0 + R1u + 3*Kbar/64)
line("OO (5,5)", sig0 + R1u + 13*Kbar/256)
line("OO 3or5, >=7", sig0 + R1u + b7*Kbar/4)
line("OO both >=7", sig0 + R1u + b7*b7*Kbar)
line("mixed 1", sig0 + R1u)
line("mixed 3", sig0 + R1u + Sbar/8)
line("mixed 5", sig0 + R1u + (k1/16 + 3*Sbar/16)/2, sig0 + R1u + (kodd/16 + 3*Sbar/16)/2)
line("mixed >=7", sig0 + R1u + b7*k1/2, sig0 + R1u + b7*kodd/2)
# with unrounded constants (exact list + allowance, sigma0 from my own sum)
s0x = s0 + ALLOW; L5x = L5 + ALLOW; R1x = R1 + ALLOW
k1x = L5x + F(1,2) + s0x
print("binding line with unrounded constants: %.9f ; kappa1 unrounded %.9f" % (float(1 + s0x + R1x + b7*k1x/2), float(k1x)))
# tighter: tail allowance shared properly (R1 subfamily carries at most half of the allowance of patterns without 3)
print("binding line if the allowance of R1 is halved: %.9f" % float(1 + s0x + R1 + ALLOW/2 + b7*k1x/2))
# Lemma 7 six numbers
print("Lemma 7 numbers: k1/2 %.6f  Kbar/4 %.6f  L5+k1/4 %.6f  L5+Kbar/8 %.6f  Sbar %.6f  3/8+sig0+k1/16 %.6f" % (float(k1/2), float(Kbar/4), float(L5u+k1/4), float(L5u+Kbar/8), float(Sbar), float(F(3,8)+sig0+k1/16)))
# even n line: c_n/6 + 7 xi(n)/6
from math import comb
def c(n): return F(comb(n, n//2), 2**n)
for n, xi in [(2, F(0)), (4, F(0)), (6, F(1,32)), (8, F(1,32)), (10, F(19,512)), (12, F(9,256))]:
    print("n=%d c_n=%s xi=%s c_n/6+7xi/6 = %s = %.6f" % (n, c(n), xi, c(n)/6 + 7*xi/6, float(c(n)/6 + 7*xi/6)))
print("n>=10 general: c_10/6 + (7/6)(309/8192) = %.6f ; 17/192 = %.6f" % (float(c(10)/6 + F(7,6)*F(309,8192)), float(F(17,192))))
# b(m) odd from quarter/one table
bodd = {7: F(7,32), 9: F(55,256), 11: F(105,512), 13: F(831,4096), 15: F(905,4096), 17: F(14123,65536), 19: F(27631,131072), 21: F(108221,524288), 23: F(212387,1048576), 25: F(1670387,8388608)}
print("max of b over odd 7..25:", max(bodd.values()), float(max(bodd.values())), " 1/sqrt(27) = %.6f" % (27**-0.5))
print("threshold for b7 at which binding line reaches the record: %.6f" % float((rec - 1 - sig0 - R1u)*2/k1))
