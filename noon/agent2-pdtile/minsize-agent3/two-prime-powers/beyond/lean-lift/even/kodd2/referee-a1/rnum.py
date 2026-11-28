# Referee: the numbers of Lemma 2, Lemma 3, Theorem A again, in exact fractions.
from fractions import Fraction as F
import math


def primes(n):
    s = [True] * (n + 1)
    out = []
    for i in range(2, n + 1):
        if s[i]:
            out.append(i)
            for j in range(i * i, n + 1, i):
                s[j] = False
    return out


def cn(n):
    return F(math.comb(n, n // 2), 2 ** n)


ok = True
print('137/240 = 1/2 + 1/15 + 1/240:', F(1, 2) + F(1, 15) + F(1, 240) == F(137, 240))
print('473/960 = 27/64 + 1/15 + 1/240:', F(27, 64) + F(1, 15) + F(1, 240) == F(473, 960), ' 473/960 < 137/240:', F(473, 960) < F(137, 240))
print('137/240 =', float(F(137, 240)), ' 473/960 =', float(F(473, 960)), ' 2/15 =', float(F(2, 15)))
print('c_1..c_9:', [str(cn(n)) for n in range(1, 10)])
print('c_n does not increase, n <= 400:', all(cn(n + 1) <= cn(n) for n in range(1, 400)))
worst = {}
for p in primes(400)[2:]:
    f = F(1, 2 ** (p - 2))
    q = F(1, 2 ** (p - 1) - 1)
    h = f * f * q / 2
    checks = {
        'q_p <= 1/15': q <= F(1, 15),
        'h_p <= f_p/240': h <= f / 240,
        '(1/2) f^2 (1+q) = q f': f * f * (1 + q) / 2 == q * f,
        'L2 ii: q f + (1/2) f^2 (1+q) = 2 q f <= (2/15) f': q * f + f * f * (1 + q) / 2 == 2 * q * f <= F(2, 15) * f,
        'L2 iii: (1/2 + q) f + h <= (137/240) f': (F(1, 2) + q) * f + h <= F(137, 240) * f,
        '(3/8)^(p-2) = (3/4)^(p-2) f <= (27/64) f': F(3, 8) ** (p - 2) == F(3, 4) ** (p - 2) * f <= F(27, 64) * f,
        'L3: (3/8)^(p-2) + q f + h <= (473/960) f': F(3, 8) ** (p - 2) + q * f + h <= F(473, 960) * f,
        'TA: 2 * 2^-(p-1) = f': 2 * F(1, 2 ** (p - 1)) == f,
        'TA: (3/8) * 2^-(p-3) = (3/4) f': F(3, 8) * F(1, 2 ** (p - 3)) == F(3, 4) * f,
        'TA: 137/240 < 3/4 < 1': F(137, 240) < F(3, 4) < 1,
    }
    for k, v in checks.items():
        if not v:
            ok = False
            print('FAILS at p =', p, k)
    for k, v in (('L2 ii', 2 * q), ('L2 iii', F(1, 2) + q + h / f), ('L3 new case', F(3, 4) ** (p - 2) + q + h / f)):
        if k not in worst or v > worst[k][0]:
            worst[k] = (v, p)
print('all inequalities for the primes 5..397:', ok)
print('largest ratios to f_p and where:', {k: (str(v), p) for k, (v, p) in worst.items()})
# for every p >= 5: q_p, h_p/f_p = f_p q_p / 2 and (3/4)^(p-2) decrease with p, so p = 5 is the worst case of each line.
# what would happen at p = 3 (not claimed):
f, q = F(1, 2), F(1, 3)
h = f * f * q / 2
print('p = 3 (NOT claimed): 2 q f =', 2 * q * f, ' (1/2+q) f + h =', (F(1, 2) + q) * f + h, ' (3/8) + q f + h =', F(3, 8) + q * f + h, ' against f_3 =', f)

# A_5, the product, corr_S with rigorous tails; primes up to N exactly.
N = 397
ps = primes(N)[2:]
S1 = sum(F(1, 2 ** (p - 2)) for p in ps)
S2 = sum(F(1, 4 ** (p - 2)) for p in ps)
tail = F(4, 3) * F(1, 2 ** N)  # sum over odd n >= N + 2 of 2^-(n-2) = 2^-N (1 + 1/4 + ...) ; N odd
assert N % 2 == 1
A5_lo, A5_hi = S1, S1 + tail
prod_lo = F(1)
for p in ps:
    prod_lo *= 1 + F(1, 2 ** (p - 2))
prod_hi = prod_lo * (1 + 2 * tail)  # prod(1+x_i) <= exp(sum x_i) <= 1 + 2 sum for sum <= 1
corr_lo = (S1 * S1 - S2) / 4  # (1/2) sum_{p<q} f_p f_q over the primes <= N only: a lower bound
corr_hi = ((S1 + tail) ** 2 - S2) / 4
print('A_5 in (%.15f, %.15f)' % (float(A5_lo), float(A5_hi)))
print('prod (1+f_p) in (%.15f, %.15f)' % (float(prod_lo), float(prod_hi)))
print('corr_S in (%.15f, %.15f)' % (float(corr_lo), float(corr_hi)))
C0 = F(4731338758, 10 ** 12)  # the author's upper bound for C_0 (anum.out); NOT recomputed here
tot = F(1, 2) + A5_hi + C0 - corr_lo
print('1/2 + A_5 + C_0 - corr_S <= %.12f  (with the author\'s C_0 < 0.004731338758, not recomputed); < 0.661314: %s; < 0.6613139760: %s' % (float(tot), tot < F(661314, 10 ** 6), tot < F(6613139760, 10 ** 10)))
print('SQ = 1/2 + prod - 1 - corr_S in (%.14f, %.14f)' % (float(F(1, 2) + prod_lo - 1 - corr_hi), float(F(1, 2) + prod_hi - 1 - corr_lo)))
