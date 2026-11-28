# Referee: every constant of the text again, from the text's definitions, in exact fractions where it matters.
import itertools, math
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
getcontext().prec = 50
PI = Decimal("3.14159265358979323846264338327950288419716939937510")


def is_prime(n):
    return n >= 2 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def Pn(n, s):
    if (n + s) % 2 or abs(s) > n:
        return Fr(0)
    return Fr(math.comb(n, (n + s) // 2), 2 ** n)


def dec(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)


print("== sqrt(pi/2), sqrt(2/pi)")
s_pi2 = (PI / 2).sqrt(); s_2pi = (2 / PI).sqrt()
print("sqrt(pi/2) =", s_pi2, " sqrt(2/pi) =", s_2pi)

print("== 1. 17/128 (one-prime lemma, p = 3)")
best = Fr(0); arg = None
for a in range(2, 62, 2):
    for b in range(a, 62, 2):
        v = sum(Pn(a, u) * Pn(b, u) for u in range(-a, a + 1) if u != 0)
        if v > best:
            best = v; arg = (a, b)
print("max over even 2 <= a <= b <= 60 of sum_(u != 0) P_a(u)P_b(u) =", best, "at", arg)
print("P_32(2) =", Pn(32, 2), float(Pn(32, 2)), "< 17/128:", Pn(32, 2) < Fr(17, 128))
print("P_n(2) non-increasing for even n >= 2 up to 400:", all(Pn(n + 2, 2) <= Pn(n, 2) for n in range(2, 400, 2)),
      "; P_n(u) <= P_n(2) for even u != 0, n <= 80:", all(Pn(n, u) <= Pn(n, 2) for n in range(2, 82, 2) for u in range(2, n + 1, 2)))
# p >= 5 : sup of sum_(u != 0) prod_x P_(n_x)(u) over even class sizes, small search
for p in (5, 7):
    bestp = Fr(0); argp = None
    for ns in itertools.combinations_with_replacement(range(2, 14, 2), p - 1):
        v = sum(math.prod(Pn(n, u) for n in ns) for u in range(-12, 13) if u != 0)
        if v > bestp:
            bestp = v; argp = ns
    print("p =", p, ": largest new same-parity share over even class sizes <= 12:", bestp, float(bestp), "at", argp, "; e_p =", Fr(1, 4 ** (p - 2)))

print("== 2. Theorem B: the sum")
primes = [p for p in range(3, 4000) if is_prime(p)]
e = lambda p: Fr(17, 128) if p == 3 else Fr(1, 4 ** (p - 2))
f = lambda p: Fr(1, 2 ** (p - 2))
RB = 200
se = sum(e(p) for p in primes if p < RB) + Fr(4, 3) * Fr(1, 4 ** (RB - 2))      # tail: sum over odd p >= RB of 4^-(p-2) <= (16/15) 4^-(RB-2)
sf = sum(f(p) for p in primes if p < RB) + Fr(4, 3) * Fr(1, 2 ** (RB - 2))
comp = Fr(0)
pl = [p for p in primes if p < RB]
for i, q in enumerate(pl):
    for r in pl[i + 1:]:
        comp += Fr(2 ** i, 2 ** (q + r - 4))        # i = number of odd primes below q
# tail r >= RB (odd): sum_q 2^(pi'(q)-q+2) <= 1 (pi'(q) <= (q-3)/2), times sum_(odd r >= RB) 2^-(r-2) <= (4/3) 2^-(RB-2)
comp_tail = Fr(4, 3) * Fr(1, 2 ** (RB - 2))
print("sum_p e_p <=", float(se), " sum_p f_p <=", float(sf), " composite d <=", float(comp + comp_tail))
tb_same = 1 + se + comp + comp_tail
tb_other = sf + comp + comp_tail
print("Theorem B: K_same <=", dec(tb_same), " < 1.23754:", tb_same < Fr(123754, 100000), " < sqrt(pi/2):", dec(tb_same) < s_pi2)
print("Theorem B: K_other <=", dec(tb_other), " < 0.74685:", tb_other < Fr(74685, 100000))
print("composite terms: d=15", Fr(1, 16), " d=21", Fr(1, 64), " d=35, 105:", Fr(1, 256), "each; all other composite d:", float(comp + comp_tail - Fr(1, 16) - Fr(1, 64) - Fr(2, 256)))
print("Z_15:", 1 + e(3) + e(5) + Fr(1, 16), " Z_105:", 1 + e(3) + e(5) + e(7) + Fr(1, 16) + Fr(1, 64) + Fr(2, 256))
print("Corollary B': sqrt(2/pi)*1.23754 =", s_2pi * Decimal("1.23754"), " (text: < 0.98741);  sqrt(2/pi)*(the sum) =", s_2pi * dec(tb_same))
print("              sqrt(2/pi)*0.74685 =", s_2pi * Decimal("0.74685"), " (text: < 0.5960)")
print("Theorem F:    sqrt(2/pi)*1.47092 =", s_2pi * Decimal("1.47092"), " (text: < 1.17363)")

print("== 3. Theorem A")
kap = lambda p, a=None: Fr(2, 4 ** (p - 1)) * ((1 - Fr(1, 2 ** ((p - 1) * a))) if a else 1) / (1 - Fr(1, 2 ** (p - 1)))
lim = math.prod(1 + kap(p) for p in (3, 5, 7, 11))
print("prod over 3,5,7,11 of (1+kappa_p) =", lim, float(lim), " equals 11621040299/9873653760:", lim == Fr(11621040299, 9873653760))
z = (1 + kap(3, 4)) * (1 + kap(5, 1)) * (1 + kap(7, 1))
print("depth 4,1,1 for 3,5,7:", z, float(z), " equals 157799637/134217728:", z == Fr(157799637, 134217728))
for PS in ((3, 5, 7, 11), (3, 5, 7, 11, 13), (3, 5, 7, 11, 17)):
    zero = [(T, sg) for k in range(1, len(PS) + 1) for T in itertools.combinations(PS, k) for sg in itertools.product((1, -1), repeat=k)
            if sum(a * b for a, b in zip(T, sg)) == 0]
    n = sum(2 ** k * math.comb(len(PS), k) for k in range(1, len(PS) + 1))
    print("primes", PS, ":", n, "signed sums of nonempty subsets, vanishing:", len(zero), zero[:2])
allp = 1.0
for p in primes[:60]:
    allp *= 1 + float(kap(p))
print("prod over all odd primes of (1+kappa_p) (float):", allp, "; minus the four-prime value:", allp - float(lim))
sing = lambda PS: (math.prod(1 + f(p) for p in PS) - math.prod(1 - f(p) for p in PS)) / 2
print("singles 3,5,7,11: K_other =", sing((3, 5, 7, 11)), float(sing((3, 5, 7, 11))), " equals 86549/131072:", sing((3, 5, 7, 11)) == Fr(86549, 131072))
print("fours for 3 and 5:", Fr(145, 128) * Fr(33025, 32768), " equals 4788625/4194304:", Fr(145, 128) * Fr(33025, 32768) == Fr(4788625, 4194304))

print("== 4. Theorem C")
eC = lambda p, j: Fr(17, 128) if (p, j) == (3, 1) else Fr(1, 2 ** ((j + 1) * (p - 1) - 2))
fC = lambda p, j: Fr(1, 2 ** (j * (p - 1) - 1))
cut = {3: 7, 5: 3, 7: 2, 11: 1, 13: 1}
tailp = {p: fC(p, cut[p] + 1) / (1 - Fr(1, 2 ** (p - 1))) for p in cut}   # exact sum of f(p,j), j > cut
opts = {}
for p in cut:
    opts[p] = []
    for J in itertools.product("so", repeat=cut[p]):
        s = 1 + sum(eC(p, j + 1) for j in range(cut[p]) if J[j] == "s") + tailp[p]
        o = sum(fC(p, j + 1) for j in range(cut[p]) if J[j] == "o") + tailp[p]
        opts[p].append((float(s), float(o), "".join(J), s, o))
bestS = (0, None); bestO = (0, None); nchoices = 0
for ch in itertools.product(*[opts[p] for p in cut]):
    nchoices += 1
    S, O = 1.0, 0.0
    for (s, o, _, _, _) in ch:
        S, O = S * s + O * o, S * o + O * s
    if S > bestS[0]:
        bestS = (S, ch)
    if O > bestO[0]:
        bestO = (O, ch)
def exact(ch):
    S, O = Fr(1), Fr(0)
    for (_, _, _, s, o) in ch:
        S, O = S * s + O * o, S * o + O * s
    return S, O
S_ex, _ = exact(bestS[1]); _, O_ex = exact(bestO[1])
# primes >= 17: s_p + o_p <= 1 + sum_j f(p,j) = 1 + 2^-(p-2)/(1-2^-(p-1)); product over p >= 17 bounded through exp
tail17 = sum(float(fC(p, 1) / (1 - Fr(1, 2 ** (p - 1)))) for p in primes if 17 <= p < 200) + 2.0 ** -190
fac = math.exp(tail17)
print(nchoices, "choices; largest bound for K_same", float(S_ex), "at", [c[2] for c in bestS[1]], "; for K_other", float(O_ex), "at", [c[2] for c in bestO[1]])
print("second largest S check: all-same value", float(exact([o[0] for o in [sorted(opts[p], key=lambda t: -t[0]) for p in cut]])[0]))
print("factor for the primes >= 17: <=", fac, " (text uses 1/(1-2^-13) =", 1 / (1 - 2.0 ** -13), ")")
print("Theorem C: K_same <", float(S_ex) / (1 - 2.0 ** -13), "(text 1.23788);  K_other <", max(float(S_ex), float(O_ex)) * 0 + float(O_ex) / (1 - 2.0 ** -13), "(text 0.83746)")
print("   note for K_other: the step for p >= 17 bounds by max(S,O)*(s_p+o_p); max(S,O) at the K_other maximiser:", exact(bestO[1])[0].__float__(), exact(bestO[1])[1].__float__())
print("   all same, no tails: prod_p (1 + sum_j e(p,j)) for p <= 13:", float(math.prod(1 + sum(eC(p, j) for j in range(1, 40)) for p in (3, 5, 7, 11, 13))))

print("== 5. patterns (first text's N(d*) = G + P - 1), plain list for small N, formula beyond")
def J(q, g):
    return 1 + (g - 1) // (q - 1)
NMAX = 61
def count_by_formula(prs):
    # dictionary N -> (number of patterns on the primes prs with N(d*) = N, number of prime powers among them)
    out = {}
    for i, P in enumerate(prs):
        if P > NMAX:
            break
        prev = 0
        for g in range(1, NMAX - P + 2):
            a = J(P, g) * math.prod(1 + J(q, g) for q in prs[:i])
            N = g + P - 1
            out[N] = out.get(N, 0) + a - prev
            prev = a
    return out
def plain_list(prs, nmax):
    # all patterns with N <= nmax, as tuples ((p, j), ...)
    res = []
    def rec(i, cur):
        if i == len(prs):
            if cur:
                G = max(1 + (j - 1) * (p - 1) for p, j in cur); Pm = max(p for p, j in cur)
                if G + Pm - 1 <= nmax:
                    res.append((tuple(cur), G + Pm - 1))
            return
        p = prs[i]
        rec(i + 1, cur)
        j = 1
        while 1 + (j - 1) * (p - 1) + p - 1 <= nmax:
            rec(i + 1, cur + [(p, j)])
            j += 1
    rec(0, [])
    return res
pr61 = [p for p in primes if p <= NMAX]
cf = count_by_formula(pr61)
pl23 = plain_list([p for p in primes if p <= 23], 23)
cnt_plain = {}
for pat, N in pl23:
    cnt_plain[N] = cnt_plain.get(N, 0) + 1
print("cnt(N), N = 3..23 by formula:", [cf[N] for N in range(3, 24, 2)])
print("cnt(N), N = 3..23 by plain list:", [cnt_plain[N] for N in range(3, 24, 2)], " (first text's table to 21: 1 3 6 8 17 47 42 97 218 260)")
w = lambda N: Fr(1, 2 ** (N - 2))
Sigma1 = sum(cf[N] * w(N) for N in cf)
# prime powers p^j: N = j(p-1)+1
pp_plain = sum(w(j * (p - 1) + 1) for p in pr61 for j in range(1, 40) if j * (p - 1) + 1 <= NMAX)
pp_even = sum(eC(p, j) for p in pr61 for j in range(1, 40) if j * (p - 1) + 1 <= NMAX)
two_plus = Sigma1 - pp_plain
print("Sigma_1 (N <= 61) =", float(Sigma1), " prime powers without parity", float(pp_plain), " with parity (e(p,j), 17/128):", float(pp_even),
      " two primes or more:", float(two_plus), " Sigma_even (N <= 61) =", float(pp_even + two_plus))
# without the prime 3
pr5 = [p for p in pr61 if p >= 5]
cf5 = count_by_formula(pr5)
S5 = sum(cf5[N] * w(N) for N in cf5)
pp5 = sum(w(j * (p - 1) + 1) for p in pr5 for j in range(1, 40) if j * (p - 1) + 1 <= NMAX)
pp5e = sum(eC(p, j) for p in pr5 for j in range(1, 40) if j * (p - 1) + 1 <= NMAX)
two5 = S5 - pp5
print("without 3: prime powers with parity", float(pp5e), " two primes or more", float(two5), " Proposition D: K_same <", float(1 + pp5e + two5 + Fr(55, 10 ** 6)))
# plain-list cross-check of the two-primes-or-more sum without 3, for N <= 31
pl5 = plain_list([p for p in primes if 5 <= p <= 31], 31)
chk = sum(w(N) for pat, N in pl5 if len(pat) >= 2)
chk_formula = sum(cf5[N] * w(N) for N in cf5 if N <= 31) - sum(w(j * (p - 1) + 1) for p in pr5 for j in range(1, 40) if j * (p - 1) + 1 <= 31)
print("   cross-check (N <= 31, without 3, two primes or more): plain list", float(chk), " formula", float(chk_formula), " equal:", chk == chk_formula, " patterns listed:", len(pl5))
t3p = sum(Fr(1, 2 ** (p - 1)) for p in pr5)
t3pj = sum(Fr(1, 2 ** (j * (p - 1) - 1)) for p in pr5 for j in range(2, 40) if j * (p - 1) + 1 <= NMAX)
E_no3 = 1 + pp5e + two5 + t3p + t3pj + two5 + Fr(55, 10 ** 6)
print("Theorem E: 3p:", float(t3p), " 3p^j:", float(t3pj), " total without the pattern 3:", float(E_no3), " with it:", float(E_no3 + Fr(17, 128)))
# all ranks 1, two primes or more
r1 = sum((2 ** i - 1) * w(P) for i, P in enumerate(pr61))
F_tot = 1 + pp_even + two_plus - r1 / 2 + Fr(55, 10 ** 6)
print("Theorem F: all ranks 1, two primes or more:", float(r1), " K_same <", float(F_tot))
# plain-list cross-check of 'all ranks 1' and of the class of patterns 3*m
pl_all = plain_list([p for p in primes if p <= 23], 23)
a = sum(w(N) for pat, N in pl_all if len(pat) >= 2 and all(j == 1 for p, j in pat))
b = sum((2 ** i - 1) * w(P) for i, P in enumerate(pr61) if P <= 23)
print("   cross-check (N <= 23): all ranks 1 by plain list", float(a), " by formula", float(b), " equal:", a == b)
with3 = sum(w(N) for pat, N in pl_all if len(pat) >= 2 and (3, 1) in pat)
without3 = sum(w(N) for pat, N in pl_all if 3 not in [p for p, j in pat])
print("   cross-check (N <= 23): sum over patterns 3^1*m (m nonempty, no 3) =", float(with3), " sum over patterns m without 3 =", float(without3), " equal:", with3 == without3)
