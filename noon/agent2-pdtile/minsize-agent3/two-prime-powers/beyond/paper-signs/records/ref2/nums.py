# Referee 2: recomputation of every number of Section 4 ("Odd moduli"), exact arithmetic.
# Definitions are taken from the text of sec-odd.tex / sec-slices.tex, not from the writers' programs.
from fractions import Fraction as Fr
from math import comb, isqrt
import sys

def primes_upto(N):
    s = bytearray([1]) * (N + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(N) + 1):
        if s[i]:
            s[i * i :: i] = bytearray(len(s[i * i :: i]))
    return [i for i in range(N + 1) if s[i]]

UMAX = 400
PR = primes_upto(2 * UMAX + 10)
ODDPR = [p for p in PR if p > 2]

def a(u):
    r = 1
    for p in ODDPR:
        if p > 2 * u + 1:
            break
        r *= 1 + (2 * u) // (p - 1)
    return r

A = [a(u) for u in range(UMAX + 1)]

# ---- the table of the paper for u <= 40 (typed from the PDF/tex by the referee's parser below)
import re
tex = open("/home/agent3/paper2/sec-odd.tex").read()
m = re.search(r"\\begin\{array\}.*?\\hline(.*?)\\end\{array\}", tex, re.S)
rows = [r.strip() for r in m.group(1).split("\\\\") if r.strip()]
table = {}
for r in rows:
    cells = [c.strip() for c in r.split("&")]
    for i in range(0, len(cells) - 1, 2):
        if cells[i] != "" and cells[i + 1] != "":
            table[int(cells[i])] = int(cells[i + 1])
print("table entries read:", len(table), "u range", min(table), max(table))
bad = [(u, table[u], A[u]) for u in sorted(table) if table[u] != A[u]]
print("table mismatches:", bad)
assert sorted(table) == list(range(41))

# examples in the text
print("a(0),a(1),a(2),a(6):", A[0], A[1], A[2], A[6], " 7*4*3*2*2 =", 7 * 4 * 3 * 2 * 2, "3*2 =", 6)
print("monotone a(u-1)<=a(u) for u<=%d:" % UMAX, all(A[u - 1] <= A[u] for u in range(1, UMAX + 1)))
print("strict increase everywhere?", all(A[u - 1] < A[u] for u in range(1, UMAX + 1)))

# ---- (a) by direct enumeration of odd t (not of exponent families): u <= 5
def mu_table(N):
    # mu(t) = max over p | t of (p-1) v_p(t)
    spf = list(range(N + 1))
    for i in range(2, isqrt(N) + 1):
        if spf[i] == i:
            for j in range(i * i, N + 1, i):
                if spf[j] == j:
                    spf[j] = i
    mu = [0] * (N + 1)
    for t in range(2, N + 1):
        p = spf[t]
        v = 0
        s = t
        while s % p == 0:
            s //= p
            v += 1
        mu[t] = max((p - 1) * v, mu[s])
    return mu

N = 3_000_000
MU = mu_table(N)
for u in range(0, 6):
    bound = 1
    for p in ODDPR:
        if p > 2 * u + 1:
            break
        bound *= p ** ((2 * u) // (p - 1))
    cnt = sum(1 for t in range(1, N + 1, 2) if MU[t] <= 2 * u)
    print("u=%d: largest odd t with mu<=2u is %d (<= N=%d: %s); direct count of odd t<=N with mu(t)<=2u: %d; a(u)=%d; equal: %s"
          % (u, bound, N, bound <= N, cnt, A[u], cnt == A[u]))
# parity of mu on odd t, mu>=2 for odd t>1
print("mu(t) even for all odd t<=N:", all(MU[t] % 2 == 0 for t in range(1, N + 1, 2)),
      "; mu(t)>=2 for odd t>1:", all(MU[t] >= 2 for t in range(3, N + 1, 2)))

# ---- (b) a(u)^2 <= 8^u ; a(u) <= 2^floor(3u/2) for u<=19 ; equality cases
print("a(u) <= 2^floor(3u/2) for u<=19:", all(A[u] <= 2 ** ((3 * u) // 2) for u in range(20)))
print("  equality at u:", [u for u in range(20) if A[u] == 2 ** ((3 * u) // 2)])
print("  a(u) <= 2^floor(3u/2) fails first at u =", next((u for u in range(UMAX + 1) if A[u] > 2 ** ((3 * u) // 2)), None))
print("a(u)^2 <= 8^u for u<=%d:" % UMAX, all(A[u] ** 2 <= 8 ** u for u in range(UMAX + 1)))
print("  equality a(u)^2 = 8^u at u:", [u for u in range(UMAX + 1) if A[u] ** 2 == 8 ** u])
print("  max of a(u)^2/8^u over u>=1: at u =", max(range(1, UMAX + 1), key=lambda u: Fr(A[u] ** 2, 8 ** u)))
print("a(u) <= (20/7)^u, i.e. a(u)*7^u <= 20^u, u<=%d:" % UMAX, all(A[u] * 7 ** u <= 20 ** u for u in range(UMAX + 1)))
print("8 = 392/49 < 400/49:", Fr(392, 49) == 8, Fr(400, 49) == Fr(20, 7) ** 2)
# halving inequality, exhaustive small range
ok = all(1 + u // k <= 2 * (1 + (u // 2) // k) for u in range(0, 600) for k in range(1, 700))
print("halving 1+floor(u/k) <= 2(1+floor(floor(u/2)/k)) for 0<=u<600, 1<=k<700:", ok)
# prime count
def piodd(y):  # number of odd primes <= y (y integer)
    return sum(1 for p in ODDPR if p <= y)
print("pi'(y) <= 1 + y/3 for integers 1<=y<=%d:" % (2 * UMAX + 1), all(3 * piodd(y) <= 3 + y for y in range(1, 2 * UMAX + 2)))
ch = [u for u in range(0, UMAX + 1) if not (Fr(2 * piodd(2 * u + 1)) <= Fr(4 * u + 8, 3))]
print("2pi'(2u+1) <= (4u+8)/3 fails at u:", ch)
ch = [u for u in range(0, UMAX + 1) if not (Fr(4 * u + 8, 3) <= Fr(3 * u, 2))]
print("(4u+8)/3 <= 3u/2 fails at u:", ch)
ch = [u for u in range(0, UMAX + 1) if not (Fr(3 * u, 2) <= 3 * (u - u // 2))]
print("3u/2 <= 3(u - floor(u/2)) fails at u:", ch)
ch = [u for u in range(0, UMAX + 1) if not (2 * piodd(2 * u + 1) <= 3 * (u - u // 2))]
print("2pi'(2u+1) <= 3(u-floor(u/2)) itself fails at u:", ch)
ch = [u for u in range(1, UMAX + 1) if not (A[u] <= 2 ** piodd(2 * u + 1) * A[u // 2])]
print("a(u) <= 2^pi'(2u+1) a(floor(u/2)) fails at u:", ch)

# ---- W_U and V_U
def W(U):
    return sum(Fr(A[u] - A[u - 1], 4 ** u) for u in range(1, U + 1))
def V(U):
    return sum(Fr((A[u] - A[u - 1]) * (2 * u + 5), 2 * 4 ** u) for u in range(1, U + 1))
print("W_0..W_6:", [str(W(U)) for U in range(7)])
print(" paper:   0, 1/4, 1/2, 21/32, 91/128, 385/512, 209/256 ->",
      [W(U) for U in range(7)] == [Fr(0), Fr(1, 4), Fr(1, 2), Fr(21, 32), Fr(91, 128), Fr(385, 512), Fr(209, 256)])
W19, W40, V19, V40 = W(19), W(40), V(19), V(40)
print("W_19 =", W19, "= 453367813/536870912:", W19 == Fr(453367813, 536870912), float(W19))
print("W_40 =", W40, "; paper 124622334198743067115/2^67:", W40 == Fr(124622334198743067115, 2 ** 67))
print("V_19 =", V19, "= 4713118955/1073741824:", V19 == Fr(4713118955, 1073741824))
print("V_40 =", V40, "; paper 1295604056087978066375/2^68:", V40 == Fr(1295604056087978066375, 2 ** 68))

def dec(x, nd=14):
    # exact truncated decimal expansion of a nonnegative Fraction
    n = x.numerator * 10 ** nd // x.denominator
    s = str(n).rjust(nd + 1, "0")
    return s[:-nd] + "." + s[-nd:]
print("decimals (truncated): W_19", dec(W19), " W_40", dec(W40), " V_19", dec(V19), " V_40", dec(V40))
t19 = Fr(5, 2) * Fr(5, 7) ** 19
print("(5/2)(5/7)^19 =", t19, "; paper 95367431640625/22797790370746286:", t19 == Fr(95367431640625, 22797790370746286), dec(t19))
print(" 5^20 =", 5 ** 20, " 2*7^19 =", 2 * 7 ** 19)
print(" W_19 + tail =", dec(W19 + t19), " < 0.84865:", W19 + t19 < Fr(84865, 100000), "; 0.84865 < 1747/2048:", Fr(84865, 100000) < Fr(1747, 2048), " 1747/2048 =", dec(Fr(1747, 2048)))
print(" 1 + 1/16 - 429/2048 =", 1 + Fr(1, 16) - Fr(429, 2048), " ; W_19 + tail < that:", W19 + t19 < 1 + Fr(1, 16) - Fr(429, 2048))
t40 = Fr(5, 2) * Fr(5, 7) ** 40
print("(5/2)(5/7)^40 =", dec(t40, 12), " < 3.6e-6:", t40 < Fr(36, 10 ** 7))
print(" W_40 > 0.844473:", W40 > Fr(844473, 10 ** 6), "; W_40 + tail =", dec(W40 + t40), " < 0.844478:", W40 + t40 < Fr(844478, 10 ** 6),
      "; 0.844473+0.0000036 =", Fr(844473, 10 ** 6) + Fr(36, 10 ** 7), "(this sum is NOT what bounds W; W_40 + tail is)")
print(" 0.84447 < W_40:", Fr(84447, 10 ** 5) < W40, "; W_40+tail < 0.84448:", W40 + t40 < Fr(84448, 10 ** 5))
F = lambda u: (Fr(5 * u, 2) + 15) * Fr(5, 7) ** u
print("F(u-1)-F(u) == (2u+5)/2 (5/7)^u for 1<=u<=200:", all(F(u - 1) - F(u) == Fr(2 * u + 5, 2) * Fr(5, 7) ** u for u in range(1, 201)))
print("F(19) =", F(19), " == (125/2)(5/7)^19:", F(19) == Fr(125, 2) * Fr(5, 7) ** 19, "; paper 2384185791015625/22797790370746286:",
      F(19) == Fr(2384185791015625, 22797790370746286), dec(F(19)))
print(" V_19 + F(19) =", dec(V19 + F(19)), " < 4.4941:", V19 + F(19) < Fr(44941, 10 ** 4), " < 5:", V19 + F(19) < 5)
print("F(40) = 115 (5/7)^40:", F(40) == 115 * Fr(5, 7) ** 40, dec(F(40), 12), " < 0.000165:", F(40) < Fr(165, 10 ** 6))
print(" V_40 > 4.389677:", V40 > Fr(4389677, 10 ** 6), "; V_40 + F(40) =", dec(V40 + F(40)), " < 4.389843:", V40 + F(40) < Fr(4389843, 10 ** 6))
print(" 4.38967 < V_40:", Fr(438967, 10 ** 5) < V40, "; V_40 + F(40) < 4.38985:", V40 + F(40) < Fr(438985, 10 ** 5))

# ---- larger cut-offs: enclosures of W and V
for U in (19, 40, 60, 80, 100, 150, 200, 300, 400):
    wl, wu = W(U), W(U) + Fr(5, 2) * Fr(5, 7) ** U
    vl, vu = V(U), V(U) + F(U)
    print("U=%3d: W in [%s, %s]   V in [%s, %s]" % (U, dec(wl, 22), dec(wu, 22), dec(vl, 22), dec(vu, 22)))
# term-wise: (a(u)-a(u-1))/4^u <= (5/7)^u
print("(a(u)-a(u-1))/4^u <= (5/7)^u for 1<=u<=%d:" % UMAX, all(Fr(A[u] - A[u - 1], 4 ** u) <= Fr(5, 7) ** u for u in range(1, UMAX + 1)))

# ---- central binomials
c = lambda s: Fr(comb(s, s // 2), 2 ** s)
print("c_{2k+2} = (2k+1)/(2k+2) c_{2k}, k<=300:", all(c(2 * k + 2) == Fr(2 * k + 1, 2 * k + 2) * c(2 * k) for k in range(301)))
print("c_14 =", c(14), "= 3432/16384:", comb(14, 7), 2 ** 14, c(14) == Fr(429, 2048))
print("c_{2k} <= 429/2048 for 7<=k<=300:", all(c(2 * k) <= Fr(429, 2048) for k in range(7, 301)), "; c_12 =", c(12), "> 429/2048:", c(12) > Fr(429, 2048))
print("C(2k,k)^2 (2k+1) <= 16^k, k<=300:", all(comb(2 * k, k) ** 2 * (2 * k + 1) <= 16 ** k for k in range(301)))
print("C(s,floor(s/2))^2 (s+1) <= 4^s, s<=600:", all(comb(s, s // 2) ** 2 * (s + 1) <= 4 ** s for s in range(601)))

# ---- Theorem A numbers
print("c_m, m=2..12:", [str(c(mm)) for mm in range(2, 13, 2)])
sums = [c(mm) + W((mm - 2) // 2) for mm in range(2, 13, 2)]
print("c_m + W_{(m-2)/2}, m=2..12:", [str(x) for x in sums], " ; paper 1/2,5/8,13/16,119/128,245/256,1001/1024:",
      sums == [Fr(1, 2), Fr(5, 8), Fr(13, 16), Fr(119, 128), Fr(245, 256), Fr(1001, 1024)])
print("shares 1 - that:", [str(1 - x) for x in sums], " ; paper 1/2,3/8,3/16,9/128,11/256,23/1024:",
      [1 - x for x in sums] == [Fr(1, 2), Fr(3, 8), Fr(3, 16), Fr(9, 128), Fr(11, 256), Fr(23, 1024)])
print("c_14 + W_6 =", c(14) + W(6), " = 2101/2048:", c(14) + W(6) == Fr(2101, 2048))
print("c_m + W_{(m-2)/2} for even m = 14..40 (plain union bound):", [(mm, float(c(mm) + W((mm - 2) // 2))) for mm in range(14, 41, 2)])
print("429/2048 - 1/16 =", Fr(429, 2048) - Fr(1, 16), "; 1747+301 =", 1747 + 301, "; 17/16 - 429/2048 =", Fr(17, 16) - Fr(429, 2048))
WL, WU = W(400), W(400) + Fr(5, 2) * Fr(5, 7) ** 400
print("1 - W in (", dec(1 - WU, 12), ",", dec(1 - WL, 12), ") > 0.155:", 1 - WU > Fr(155, 1000))
print("1747/2048 - W in (", dec(Fr(1747, 2048) - WU, 12), ",", dec(Fr(1747, 2048) - WL, 12), ") > 0.0085:", Fr(1747, 2048) - WU > Fr(85, 10000))
print("0.85302 < 1747/2048:", Fr(85302, 10 ** 5) < Fr(1747, 2048), "; 0.85302-0.84448 =", Fr(85302, 10 ** 5) - Fr(84448, 10 ** 5))
# would the m>=14 argument work for smaller even m?  c_m + W - 1/16 < 1 ?
print("c_m + W - 1/16 (upper enclosure) for even m=2..20:", [(mm, dec(c(mm) + WU - Fr(1, 16), 6), c(mm) + WL - Fr(1, 16) < 1) for mm in range(2, 21, 2)])
# sharper: even m>=14 with layer bound: c_m + W_{(m-2)/2} - 1/16
print("c_m + W_{(m-2)/2} - 1/16 for even m=14..30:", [(mm, dec(c(mm) + W((mm - 2) // 2) - Fr(1, 16), 6)) for mm in range(14, 31, 2)])

# ---- Theorem C numbers
print("(M+5)^2 - 16(M+1) == (M-3)^2 for 0<=M<=1000:", all((M + 5) ** 2 - 16 * (M + 1) == (M - 3) ** 2 for M in range(1001)))
VU = V(400) + F(400)
print("1 + V < 6:", 1 + VU < 6, " (1+V)^2 in (", dec((1 + V(400)) ** 2, 8), ",", dec((1 + VU) ** 2, 8), ")")
# weights of V are the terms (mu+5)/2^(mu+1): check that 16(M+1)/4^(M+1) <= ((M+5)/2^(M+1))^2
print("16(M+1)/4^(M+1) <= (M+5)^2/4^(M+1), M<=1000:", all(16 * (M + 1) <= (M + 5) ** 2 for M in range(1001)))
# remark: trivial for m <= 36
print("4^m*m <= 36*4^m iff m<=36: largest m with m<=36 ->", max(mm for mm in range(100) if mm <= 36))
