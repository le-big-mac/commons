# nums3.py -- numbers of the changed sentences, formed again from the definitions (patterns, tail sums,
# Direct(5, j, 26)) and from the record np-star.tsv (quotients, lists).  Nothing of the author's is imported.
import csv, sys, itertools
from fractions import Fraction as F
from math import comb, sqrt
D = '/home/agent3/lean/lift-check/even/below/sa/'

# ---------- A. the record np-star.tsv
rows = list(csv.reader(open(D + 'np-star.tsv', encoding='utf-8'), delimiter='\t'))
H = rows[0]; R = rows[1:]
print('A. columns:', len(H), 'rows:', len(R))
col = {h: i for i, h in enumerate(H)}
def I(r, name): return int(r[col[name]])
ms = [int(r[0]) for r in R]
assert ms == list(range(10, 201, 2))
star = {int(r[0]): I(r, 'NP*(m)') for r in R}
circ = {int(r[0]): I(r, 'NP° (without Lemma J, J′)') for r in R}
noA6 = {int(r[0]): I(r, 'without Lemma A6: NP*') for r in R}
none = {int(r[0]): I(r, 'without Lemma A6 and without Lemma J, J′') for r in R}
sumx = {int(r[0]): I(r, 'NP* with X_5 as a sum of maxima') for r in R}
pps = {int(r[0]): float(r[col['prime power terms: share of U(m)']]) for r in R}
tailc = {int(r[0]): r[col['tail']] for r in R}
def below(v, m):
    return F(v) < F(34766, 10**7) * 2**m and F(v) < F(35, 1000) * comb(m, m // 2)
big = [m for m in ms if m >= 26]
print('   all five rows even at every m:', all(x[m] % 2 == 0 for x in (star, circ, noA6, none, sumx) for m in ms))
for name, x in (('NP*', star), ('without A6', noA6), ('NP°', circ), ('without both', none), ('X_5 as sum of maxima', sumx)):
    print('   %-22s not below both numbers of (S1) at even m in 26..200: %s' % (name, [m for m in big if not below(x[m], m)]))
q = [(F(circ[m], star[m]), m) for m in big]
print('   NP°/NP*, 26..200: least %.5f at %d, largest %.5f at %d' % (float(min(q)[0]), min(q)[1], float(max(q)[0]), max(q)[1]))
q = [(F(sumx[m], star[m]), m) for m in ms]
print('   sum-of-maxima reading over NP*: largest %.7f at %d; equal at %s..%s; larger at %d sizes, first %d; smaller at %d' % (
    float(max(q)[0]), max(q)[1], min(m for m in ms if sumx[m] == star[m]), max(m for m in ms if sumx[m] == star[m]),
    sum(1 for m in ms if sumx[m] > star[m]), min(m for m in ms if sumx[m] > star[m]), sum(1 for m in ms if sumx[m] < star[m])))
print('   equal sizes are exactly 10..26:', [m for m in ms if sumx[m] == star[m]] == list(range(10, 27, 2)))
print('   sum-of-maxima at 28, 40:', sumx[28], sumx[40])
print('   prime power column (file), 26..200: least %.4f at %d, largest %.4f at %d' % (min((pps[m], m) for m in big) + max((pps[m], m) for m in big)))
print('   NP°(26) = %d = %.4f of 0.0034766*2^26; NP°(28) = %d' % (circ[26], float(F(circ[26]) / (F(34766, 10**7) * 2**26)), circ[28]))
print("   J's even number at 26: 2*floor(0.0046355*2^25) =", 2 * ((F(46355, 10**7) * 2**25).__floor__()), '; floor(0.0046355*2^26) =', (F(46355, 10**7) * 2**26).__floor__())
print('   NP*(26) over the smaller number of (S1): %.6f' % float(F(star[26]) / min(F(34766, 10**7) * 2**26, F(35, 1000) * comb(26, 13))))
print('   tail column first nonzero at m =', min(m for m in ms if float(tailc[m]) > 0))
t38 = F(287, 10**7) * 2**38
lo, hi = F(star[38]) - t38, F(star[38] + 2) - t38
print('   NP*(38) = %d; 0.0000287*2^38 = %.4f; NP*(38) without the tail lies in {%d, %d}; text: 443999070; difference %d = %.3f per cent' % (
    star[38], float(t38), 2 * (lo / 2).__floor__(), 2 * ((hi / 2).__floor__()), star[38] - 443999070, 100 * (star[38] - 443999070) / star[38]))
for m in (40, 200):
    U = F(star[m], 2**m)
    print('   m = %d: tail 0.0000287 over NP*/2^m: %.3f per cent; with the tail replaced by half of 2.2377e-7: fall %.3f per cent' % (m, 100 * float(F(287, 10**7) / U), 100 * float((F(287, 10**7) - F(22377, 2 * 10**11)) / U)))
print('   6624/145308 = %.2f, 6246.6/145308 = %.2f per cent; 14816 - 8192 = %d; 14816 + 2318.6 = %.1f; 17134.6 - 10888.0 = %.1f; 8192 + 2318.6 = %.1f' % (
    100 * 6624 / 145308, 100 * 6246.6 / 145308, 14816 - 8192, 14816 + 2318.6, 17134.6 - 10888.0, 8192 + 2318.6))

# ---------- B. the patterns without 3
def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p**0.5) + 1))]
PR = [p for p in primes_upto(320) if p >= 5]
def nj(p, g):            # number of ranks j >= 1 with 1 + (j-1)(p-1) <= g
    return 1 + (g - 1) // (p - 1) if g >= 1 else 0
def upto(P, g):          # patterns with largest prime P and G <= g
    if g < 1: return 0
    v = nj(P, g)
    for p in PR:
        if p >= P: break
        v *= 1 + nj(p, g)
    return v
def cnt(N):
    return sum(upto(P, N - P + 1) - upto(P, N - P) for P in PR if P <= N)
# a plain list for N <= 41: recursive over primes
def plain(Nmax):
    out = []
    def rec(i, cur):
        if cur:
            G = max(1 + (j - 1) * (p - 1) for p, j in cur); P = max(p for p, j in cur)
            if G + P - 1 <= Nmax: out.append(tuple(cur))
        for k in range(i, len(PR)):
            p = PR[k]
            if p > Nmax: break
            j = 1
            while 1 + (j - 1) * (p - 1) + p - 1 <= Nmax:
                G = max([1 + (jj - 1) * (pp - 1) for pp, jj in cur] + [1 + (j - 1) * (p - 1)])
                if G + p - 1 <= Nmax:          # p is the largest so far
                    rec(k + 1, cur + [(p, j)])
                j += 1
    rec(0, [])
    return out
pl = plain(41)
def Gof(x): return max(1 + (j - 1) * (p - 1) for p, j in x)
def Pof(x): return max(p for p, j in x)
def Nof(x): return Gof(x) + Pof(x) - 1
byN = {}
for x in pl: byN[Nof(x)] = byN.get(Nof(x), 0) + 1
print('B. plain list of patterns without 3, N <= 41:', len(pl), '; N <= 33:', sum(1 for x in pl if Nof(x) <= 33), '; by N 35..41:', {N: byN[N] for N in (35, 37, 39, 41)})
print('   product formula equals the plain list at every N <= 41:', all(cnt(N) == byN.get(N, 0) for N in range(1, 42)))
tl = [x for x in pl if Nof(x) > 33]
least = {}
for x in tl: least.setdefault(2 * (Gof(x) - 1) + Pof(x), []).append(x)
ks = sorted(least)
print('   least sizes 2(G-1)+P among 33 < N <= 41:', [(k, len(least[k])) for k in ks[:4]])
k = ks[0]
print('   at %d: all with G = 1 and P = 37: %s; with one prime: %d; least Emin(1)+1 among the others: %d' % (k, all(Gof(x) == 1 and Pof(x) == 37 for x in least[k]), sum(1 for x in least[k] if len(x) == 1), min(sum(p - 2 for p, j in x) + 1 for x in least[k] if len(x) > 1)))
print('   at %d: N values %s, (P, G) %s' % (ks[1], sorted(set(Nof(x) for x in least[ks[1]])), sorted(set((Pof(x), Gof(x)) for x in least[ks[1]]))))
# any pattern with N > 41 and 2(G-1)+P <= 40 ?  2(G-1)+P = (G-1) + N >= N, so none: N > 41 gives at least 43 (N odd)
a = sum(F(cnt(N), 2**(N - 2)) for N in range(35, 62, 2))
b = sum(F(cnt(N), 2**(N - 2)) for N in range(63, 302, 2))
u = 151
t = lambda u: 2 * sqrt(2 * u + 1) * (u + 1) * 0.5783**u
print('   tail sums without 3: 35..61: %.5e; 63..301: %.4e; first term of the bound at N = 303: %.3e; /(1-0.607): %.3e; quotient of terms at u = 151: %.4f; at u = 31: %.4f' % (float(a), float(b), t(u), t(u) / (1 - 0.607), t(152) / t(151), t(32) / t(31)))
print('   the three: %.4e; half: %.4e' % (float(a) + float(b) + t(u) / (1 - 0.607), (float(a) + float(b) + t(u) / (1 - 0.607)) / 2))

# ---------- C. Direct(5, 1, 26) and Direct(5, 2, 26) from the words of the definition
p = 5; M = 26
def cc(n, u):
    return comb(n, (n + u) // 2) if (n + u) % 2 == 0 and abs(u) <= n else 0
def comps(Rr, parts):      # nonincreasing compositions into positive parts
    def rec(rem, k, mx):
        if k == 1:
            if 1 <= rem <= mx: yield (rem,)
            return
        for a in range(min(mx, rem - (k - 1)), 0, -1):
            if a * k < rem: break
            for rest in rec(rem - a, k - 1, a): yield (a,) + rest
    return rec(Rr, parts, Rr)
X = [0] * (M + 1); A = [0] * (M + 1)
for Rr in range(0, M + 1):
    best = 0; bu = {}
    if Rr >= p:
        for c in comps(Rr, p):
            s = 0
            for u in range(-Rr, Rr + 1):
                v = 1
                for n in c: v *= cc(n, u)
                if v > bu.get(u, 0): bu[u] = v
                if u != 0: s += v
            best = max(best, s)
    X[Rr] = best
    A[Rr] = max(comb(Rr, Rr // 2) if Rr % 2 == 0 else 0, sum(bu.values()))
NEG = -1
def tables(M):
    # Pi_k(n): k cells, even R_c >= 2; V_k(n); Pio_k(n): k cells R_c >= 2, at least two odd (state: number of odd cells capped at 2)
    Pi = {(0, 0): 1}; V = {}; Po = {(0, 0, 0): 1}
    K = M // 2
    for k in range(1, K + 1):
        for n in range(0, M + 1):
            b = NEG
            for Rr in range(2, n + 1, 2):
                if (k - 1, n - Rr) in Pi: b = max(b, A[Rr] * Pi[(k - 1, n - Rr)])
            if b != NEG: Pi[(k, n)] = b
            for o in range(3):
                b = NEG
                for Rr in range(2, n + 1):
                    od = Rr % 2
                    for o0 in range(3):
                        if min(2, o0 + od) == o and (k - 1, n - Rr, o0) in Po:
                            b = max(b, A[Rr] * Po[(k - 1, n - Rr, o0)])
                if b != NEG: Po[(k, n, o)] = b
            if n % 2 == 0:
                if k == 1:
                    V[(1, n)] = X[n]
                else:
                    b = NEG
                    for Rr in range(2, n + 1, 2):
                        if (k - 1, n - Rr) in V and (k - 1, n - Rr) in Pi:
                            b = max(b, X[Rr] * Pi[(k - 1, n - Rr)] + A[Rr] * V[(k - 1, n - Rr)])
                    if b != NEG: V[(k, n)] = b
    return Pi, V, Po
Pi, V, Po = tables(M)
for j in (1, 2, 3):
    G = 1 + (j - 1) * (p - 1)
    best = max([max(V.get((k, M), 0), Po.get((k, M, 2), 0)) for k in range(G, M // 2 + 1)] + [0])
    print('C. 2^26 * Direct(5, %d, 26) = %d  (V: %d, with two odd cells: %d)' % (j, best, max([V.get((k, M), 0) for k in range(G, M // 2 + 1)] + [0]), max([Po.get((k, M, 2), 0) for k in range(G, M // 2 + 1)] + [0])))
print('   X_5(26) =', X[26], '; share of 2^26*U(26) ~ NP*(26):', round(100 * X[26] / 145308, 2))
