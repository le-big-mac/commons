# Referee, second look: nu(M0) of Theorem 5 (iii) of the text sb in exact arithmetic of my own:
# rational numbers, every root an integer square root with a lower and an upper value.  Written from the words of the
# proof of (iii) in result.as-at-second-look.md; the author's sbunix.py was not opened before this program had printed.
import sys
from fractions import Fraction as Fr
from math import isqrt
from collections import Counter
import rlib as L

SC = 10 ** 60


def sq_lo(r):
    r = Fr(r)
    return Fr(isqrt(r.numerator * r.denominator * SC * SC), r.denominator * SC)


def sq_up(r):
    r = Fr(r)
    n = r.numerator * r.denominator * SC * SC
    s = isqrt(n)
    if s * s < n:
        s += 1
    return Fr(s, r.denominator * SC)


def root4_lo(r):
    return sq_lo(sq_lo(r))


def root4_up(r):
    return sq_up(sq_up(r))


PR = [p for p in range(3, 400) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
PR5 = [p for p in PR if p >= 5]


def enum(maxN, primes):
    out = []
    primes = [p for p in primes if p <= maxN]

    def rec(i, cur, G, P):
        if i == len(primes):
            if cur:
                out.append(tuple(cur))
            return
        rec(i + 1, cur, G, P)
        p = primes[i]
        j = 1
        while True:
            Gp = 1 + (j - 1) * (p - 1)
            if max(G, Gp) + p - 1 > maxN:       # p is the largest prime so far (primes ascend)
                break
            cur.append((p, j))
            rec(i + 1, cur, max(G, Gp), p)
            cur.pop()
            j += 1
    rec(0, [], 1, 0)
    return [p for p in out if L.Nof(p) <= maxN]


def Jr(q, g):
    return 0 if g < 1 else 1 + (g - 1) // (q - 1)


def Fcount(P, g, primes):
    """patterns with largest prime P and G(d*) <= g, over the given primes"""
    if g < 1:
        return 0
    v = Jr(P, g)
    for q in primes:
        if q >= P:
            break
        v *= 1 + Jr(q, g)
    return v


def cnt(N, primes):
    return sum(Fcount(P, N - P + 1, primes) - Fcount(P, N - P, primes) for P in primes if P <= N)


# ---- the count of the patterns without 3: a list of my own for every N <= 41 against the product formula
pats41 = enum(41, PR5)
assert len(set(pats41)) == len(pats41)
by = Counter(L.Nof(p) for p in pats41)
for N in range(1, 42):
    assert by.get(N, 0) == cnt(N, PR5), (N, by.get(N, 0), cnt(N, PR5))
print('patterns without 3 with N(d*) <= 41 in my list: %d ; with N <= 33: %d ; for every N from 1 to 41 my list has the number of the product formula without 3 (asserted)' % (
    len(pats41), sum(1 for p in pats41 if L.Nof(p) <= 33)))
print('   by N (odd N from 5 to 41):', [by.get(N, 0) for N in range(5, 42, 2)])
# the same with the prime 3 (root/one's own count), list against formula, N <= 29
pats3 = enum(29, PR)
by3 = Counter(L.Nof(p) for p in pats3)
for N in range(1, 30):
    assert by3.get(N, 0) == cnt(N, PR), (N,)
print('   with the prime 3: my list for N <= 29 has %d patterns, equal to the formula with 3 for every N <= 29 (asserted)' % len(pats3))

pats33 = [p for p in pats41 if L.Nof(p) <= 33]
listed = set(L.LIST18)
assert listed <= set(pats33)
unl = [p for p in pats33 if p not in listed]


def expo(pat):
    """the base weight of an unlisted pattern is 2^(-e)"""
    w = L.base_weight(pat)
    assert w.numerator == 1 and w.denominator & (w.denominator - 1) == 0
    return w.denominator.bit_length() - 1


# part 2: unlisted patterns with N <= 33: w sqrt((log2(1/w) + 1) g/phi)
lo2 = up2 = Fr(0)
for p in unl:
    e = expo(p)
    rad = Fr((e + 1) * L.gof(p), L.phiof(p))
    lo2 += sq_lo(rad) / 2 ** e
    up2 += sq_up(rad) / 2 ** e
# part 3: 35 <= N <= 61: cnt(N) 2^-(N-2) sqrt(N) (N/3)^(1/4) = cnt(N) 2^-(N-2) (N^3/3)^(1/4)
lo3 = up3 = Fr(0)
plain = Fr(0)
lo3w = up3w = Fr(0)
plain3 = Fr(0)
for N in range(35, 62, 2):
    cN = cnt(N, PR5)
    lo3 += cN * root4_lo(Fr(N ** 3, 3)) / 2 ** (N - 2)
    up3 += cN * root4_up(Fr(N ** 3, 3)) / 2 ** (N - 2)
    plain += Fr(cN, 2 ** (N - 2))
    c3 = cnt(N, PR)
    plain3 += Fr(c3, 2 ** (N - 2))
    up3w += c3 * root4_up(Fr(N ** 3, 3)) / 2 ** (N - 2)
# part 4: N >= 63: first term T = 2 sqrt(63) 32 x^31 21^(1/4), quotient q = x (65/63)^(3/4) (33/32), x = 0.5783; T/(1 - q)
x = Fr(5783, 10000)
T_lo = 64 * x ** 31 * root4_lo(63 * 63 * 21)
T_up = 64 * x ** 31 * root4_up(63 * 63 * 21)
q_lo = x * Fr(33, 32) * root4_lo(Fr(65, 63) ** 3)
q_up = x * Fr(33, 32) * root4_up(Fr(65, 63) ** 3)
lo4, up4 = T_lo / (1 - q_lo), T_up / (1 - q_up)
# the quotient of consecutive terms does not increase with u: checked for u = 31..2000 by squares of squares
prev = None
for u in range(31, 2001):
    # (term(u+1)/term(u))^4 = x^4 ((2u+3)/(2u+1))^3 ((u+2)/(u+1))^4
    r4 = x ** 4 * Fr(2 * u + 3, 2 * u + 1) ** 3 * Fr(u + 2, u + 1) ** 4
    if prev is not None:
        assert r4 < prev
    prev = r4


def dec(v, n=18):
    return '%.*f' % (n, float(v)) if False else str(int(v * 10 ** n) / 1).split('.')[0].rjust(n + 1, '0')


def show(v, n=18):
    """v truncated to n decimals, as a string (exact, no floating point)"""
    k = (v.numerator * 10 ** n) // v.denominator
    s = str(k).rjust(n + 1, '0')
    return s[:-n] + '.' + s[-n:]


print('part 2, unlisted patterns with N <= 33 (%d): between %s and %s' % (len(unl), show(lo2), show(up2)))
print('part 3, 35 <= N <= 61 without 3 (%d patterns): between %s and %s ; plain weights %s' % (
    sum(cnt(N, PR5) for N in range(35, 62, 2)), show(lo3), show(up3), show(plain, 12)))
print('   with the prime 3 (%d patterns): plain weights %s ; the part at most %s ; quotient to the part without 3: %.3f' % (
    sum(cnt(N, PR) for N in range(35, 62, 2)), show(plain3, 12), show(up3w), float(up3w / up3)))
print('part 4, N >= 63: between %s and %s ; first term between %s and %s ; quotient between %s and %s' % (
    show(lo4), show(up4), show(T_lo), show(T_up), show(q_lo, 12), show(q_up, 12)))
print('   the quotient of consecutive terms falls with u for u = 31..2000 (asserted, rational)')
sys.stdout.flush()


def listed_sq(pat, M0):
    """the largest over (k, N) of the least of the three SQUARES (rational); returns (square, (k, N, which))"""
    G, P, g, ph, s = L.Gof(pat), L.Pof(pat), L.gof(pat), L.phiof(pat), L.sof(pat)
    w0 = Fr(1, 4 ** (pat[0][0] - 2)) if len(pat) == 1 else Fr(1, 2 ** s)
    best, arg = Fr(-1), None
    k = G
    while True:
        Wk = w0 / 2 ** (k - 1)
        assert L.omega(pat, k) <= Wk
        if best >= 0 and k * g * Wk * Wk < best:
            break          # every k' >= k: N omega^2 <= k' g W_k'^2 <= k g W_k^2 < best
        om2 = L.omega(pat, k) ** 2
        for N in range(k - 1 + P, k * g + 1):
            cls = L.ceildiv(N * ph, g)
            if best >= 0 and Fr(g, ph) * cls * Fr(4, 4 ** cls) < best:
                break      # every N' >= N: N' 4^(1-cls') <= (g/phi) cls' 4^(1-cls') <= (g/phi) cls 4^(1-cls) < best
            q1 = N * om2
            q2 = N * Fr(4, 4 ** cls)
            E = max(cls, k + s)
            den = Fr(ph * M0, g) - 2 * (E - 1)
            cand = [(q1, 'I'), (q2, "I'")]
            if den >= 1:
                cand.append((Fr(M0 + 1) / (den + Fr(1, 2)) / 4 ** (E - 1), 'II'))
            t, which = min(cand)
            if t > best:
                best, arg = t, (k, N, which)
        k += 1
    return best, arg


AUTH = {100: ('0.032800418789526', '0.032800418789527'), 400: ('0.032087186114398', '0.032087186114399'),
        2000: ('0.031933419497962', '0.031933419497963')}
STATED = {100: '0.032801', 400: '0.032088', 2000: '0.031934'}
for M0 in (100, 400, 2000):
    lo1 = up1 = Fr(0)
    rows = []
    for pat in L.LIST18:
        sq, arg = listed_sq(pat, M0)
        lo1 += sq_lo(sq)
        up1 += sq_up(sq)
        rows.append((pat, sq_up(sq), arg))
    lo, up = lo1 + lo2 + lo3 + lo4, up1 + up2 + up3 + up4
    assert up - lo < Fr(1, 10 ** 40)
    a, b = Fr(AUTH[M0][0]), Fr(AUTH[M0][1])
    inside = a < lo and up < b
    print('M0 = %d: listed patterns between %s and %s' % (M0, show(lo1), show(up1)))
    for pat, v, arg in rows:
        print('      %-28s below %s at (k, N, bound) = %s' % (pat, show(v, 12), arg))
    print('   nu(%d): between %s and %s (U - L < 1e-40)' % (M0, show(lo, 24), show(up, 24)))
    print('   in the author\'s interval %s < nu < %s: %s (asserted below)' % (AUTH[M0][0], AUTH[M0][1], inside))
    assert inside
    print('   nu(%d) < %s: %s ; < 0.03281: %s ; < 0.035: %s ; 0.03281 - nu > %s' % (
        M0, STATED[M0], up < Fr(STATED[M0]), up < Fr('0.03281'), up < Fr('0.035'), show(Fr('0.03281') - up, 12)))
    if M0 == 100:
        up_with3 = up - up3 + up3w
        print('   with the count WITH the prime 3 in part 3, nu(100) would be at most %s ; below 0.03281: %s' % (show(up_with3, 12), up_with3 < Fr('0.03281')))
    sys.stdout.flush()
