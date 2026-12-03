# Referee's nu(M0): the uniform bound of Theorem 5 (iii), from the words of its proof.  Floating point (the weights exact).
import sys
from math import sqrt, log2, log, ceil
from fractions import Fraction as Fr
import rlib as L

PR = [p for p in range(5, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))]

def enum(maxN):
    out = []
    primes = [p for p in PR if p <= maxN]
    def rec(i, cur):
        if i == len(primes):
            if cur and L.Nof(tuple(cur)) <= maxN:
                out.append(tuple(cur))
            return
        rec(i + 1, cur)
        p = primes[i]
        j = 1
        while 1 + (j - 1) * (p - 1) + 5 - 1 <= maxN:
            cur.append((p, j))
            if 1 + (j - 1) * (p - 1) + max(q for q, _ in cur) - 1 <= maxN:
                rec(i + 1, cur)
            cur.pop()
            j += 1
    rec(0, [])
    return out

pats = enum(33)
assert len(set(pats)) == len(pats)
print('patterns without 3 with N(d*) <= 33:', len(pats))
bw = sum(L.base_weight(p) for p in pats)
print('sum of their base weights omega(d*, G(d*)) (5 at 257/32768, 7 at 1/1024): %.7f = %s' % (float(bw), bw))
print('   the same with 7 at 4097/8388608: %.7f' % float(sum(L.base_weight(p, True) for p in pats)))
listed = set(L.LIST18)
assert listed <= set(pats)
unl = [p for p in pats if p not in listed]
print('unlisted among them:', len(unl), ' sum of their base weights: %.9f' % float(sum(L.base_weight(p) for p in unl)),
      ' half of it: %.9f ; rho = %.9f' % (float(sum(L.base_weight(p) for p in unl)) / 2, float(L.RHO)))
big = sorted(unl, key=lambda p: -L.base_weight(p))[:6]
print('   the largest unlisted base weights:', [(p, float(L.base_weight(p))) for p in big])
print('   the smallest listed base weight: %.3e' % float(min(L.base_weight(p) for p in listed)))

def a(p, G):
    return 0 if G < 1 else 1 + (G - 1) // (p - 1)
def f(G, P):
    if G < 1:
        return 0
    v = a(P, G)
    for p in PR:
        if p >= P:
            break
        v *= 1 + a(p, G)
    return v
def cnt(N):
    return sum(f(N - P + 1, P) - f(N - P - 1, P) for P in PR if P <= N)
from collections import Counter
byN = Counter(L.Nof(p) for p in pats)
for N in range(5, 34, 2):
    assert cnt(N) == byN.get(N, 0), (N, cnt(N), byN.get(N, 0))
assert all(N % 2 == 1 for N in byN)
print('my count formula agrees with my list for every N <= 33; total', sum(cnt(N) for N in range(5, 34, 2)))
plain = sum(cnt(N) * 2.0 ** (-(N - 2)) for N in range(35, 62, 2))
print('patterns with 35 <= N <= 61: %d ; their plain weights 2^-(N-2) add up to %.4e' % (sum(cnt(N) for N in range(35, 62, 2)), plain))
x = 0.5783
worst = 0
for N in range(63, 400, 2):
    u = (N - 1) // 2
    lhs = cnt(N) * sqrt(N) * 2.0 ** (-(N - 2))
    rhs = 2 * sqrt(2 * u + 1) * (u + 1) * x ** u
    worst = max(worst, lhs / rhs)
    assert lhs <= rhs, N
print('root/one tail bound cnt(N) sqrt(N) 2^-(N-2) <= 2 sqrt(2u+1)(u+1) x^u with my count (patterns without 3), odd N from 63 to 399: holds; largest quotient %.3e' % worst)
plain_tail = sum(cnt(N) * 2.0 ** (-(N - 2)) for N in range(63, 400, 2))
print('   plain weights for 63 <= N <= 399 add up to %.3e ; so all base weights without 3 are about %.7f + what lies beyond 399; 0.014671 is the given' % (plain_tail, float(bw) + plain + plain_tail))

def u_listed(pat, M0):
    G, P, g, ph, s = L.Gof(pat), L.Pof(pat), L.gof(pat), L.phiof(pat), L.sof(pat)
    best, arg = -1.0, None
    k = G
    while True:
        if best >= 0 and sqrt(k * g) * float(L.omega(pat, k)) < best:
            break
        N = k - 1 + P
        while N <= k * g:
            cls = -((-N * ph) // g)
            b1 = sqrt(N) * float(L.omega(pat, k))
            b2 = sqrt(N) * 2.0 ** (1 - cls)
            E = max(cls, k + s)
            den = ph * M0 / g - 2 * (E - 1)
            b3 = 2.0 ** (-(E - 1)) * sqrt((M0 + 1) / (den + 0.5)) if den >= 1 else float('inf')
            t = min(b1, b2, b3)
            if t > best:
                best, arg = t, (k, N, 'I' if t == b1 else ('II' if t == b2 else 'III'))
            # later N: at most sqrt(N') 2^(1 - N' phi/g), which decreases beyond g/(2 phi ln 2)
            if N > g / (2 * ph * log(2)) and sqrt(N + 1) * 2.0 ** (1 - (N + 1) * ph / g) < best:
                break
            N += 1
        k += 1
    return best, arg

def other(pat):
    w = float(L.base_weight(pat))
    g, ph = L.gof(pat), L.phiof(pat)
    return w * sqrt((log2(1 / w) + 1) * g / ph)

part2 = sum(other(p) for p in unl)
part3 = sum(cnt(N) * 2.0 ** (-(N - 2)) * sqrt(N) * (N / 3) ** 0.25 for N in range(35, 62, 2))
terms = [2 * sqrt(2 * u + 1) * (u + 1) * x ** u * ((2 * u + 1) / 3) ** 0.25 for u in range(31, 1000)]
qmax = max(terms[i + 1] / terms[i] for i in range(len(terms) - 1))
part4 = sum(terms) + terms[-1] * qmax / (1 - qmax)
part4geo = terms[0] / (1 - qmax)
print('unlisted patterns with N <= 33 (%d): %.6f' % (len(unl), part2))
print('patterns with 35 <= N <= 61: %.6f' % part3)
print('patterns with N >= 63: summed %.6f ; by first term %.4e and largest quotient %.5f : %.6f' % (part4, terms[0], qmax, part4geo))
for M0 in [int(v) for v in sys.argv[1:]]:
    tot = 0.0
    print('listed patterns, M0 = %d:' % M0)
    for pat in L.LIST18:
        v, arg = u_listed(pat, M0)
        tot += v
        print('   %-28s %.6f  %s' % (pat, v, arg))
    nu = tot + part2 + part3 + part4geo
    print('M0 = %d: sum over the listed patterns %.6f ; nu = %.9f (with the summed tail: %.9f)' % (M0, tot, nu, tot + part2 + part3 + part4))
