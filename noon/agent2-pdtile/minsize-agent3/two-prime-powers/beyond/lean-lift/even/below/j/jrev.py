# Checks for the revision after the referees' reports (role J).  Exact, integers and fractions.
#  1. the even numbers 2*floor(0.0046355*2^(m-1)) beside the floors, m = 26..38; closure under negating all signs
#  2. referee jb's point 3: even m, all but at most 3 elements equal  ==>  every bad signing has sum 0
#  3. referee ja's example on Z_55; h0(32) against the constant; the number for the planner's S1
#  4. N24's printed multiset E385-0 (read from N24's text): its classes modulo 385, 5, 7, 11; N'_5 of its list; test 4
import re, sys, random
from math import comb
from fractions import Fraction as Fr
import numpy as np
from jlib import divisors, powvecs, prime_to_3_part, bad_by_divisor, M

A = Fr(9271, 10 ** 6)
KB = Fr(1182175, 10 ** 6)


def c(h):
    return Fr(M(h), 2 ** h)


def by_values(vals, mults, n):
    """(Nprime, nbad) by the tuples of the sums on the distinct elements (as jbig.count_by_values)"""
    rngs = [np.arange(-mu, mu + 1, 2, dtype=np.int64) for mu in mults]
    wts = [np.array([comb(mu, (mu + int(s)) // 2) for s in rg], dtype=np.int64) for mu, rg in zip(mults, rngs)]
    sums = np.stack([g.ravel() for g in np.meshgrid(*rngs, indexing='ij')], axis=1)
    W = np.ones(sums.shape[0], dtype=np.int64)
    for g in np.meshgrid(*wts, indexing='ij'):
        W = W * g.ravel()
    assert int(W.sum()) == 1 << sum(mults)
    L = prime_to_3_part(n)
    bad = {d: ~np.any(sums @ powvecs(d)[[v % d for v in vals]], axis=1) for d in divisors(n)}
    Nm = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(L):
        Nm |= bad[d]
    al = np.zeros(sums.shape[0], dtype=bool)
    for d in divisors(n):
        al |= bad[d]
    return int(W[Nm & ~bad[1]].sum()), int(W[al].sum())


print('1. the number for the table: floor(0.0046355*2^m) and the even number 2*floor(0.0046355*2^(m-1))')
print('m | floor | even number | floor - even | even/C(m,m/2) | floor/C(m,m/2)')
for m in range(26, 39, 2):
    f = (A / 2 * 2 ** m).__floor__()
    e = 2 * (A / 2 * 2 ** (m - 1)).__floor__()
    assert e % 2 == 0 and 0 <= f - e <= 1 and e == f - (f % 2)
    print('%d | %d | %d | %d | %.5f | %.5f' % (m, f, e, f - e, e / comb(m, m // 2), f / comb(m, m // 2)))
rng = random.Random(5)
nneg = 0
for _ in range(300):
    n = rng.choice([5, 7, 15, 25, 35, 45, 105])
    m = rng.choice([8, 9, 10, 11])
    B = [rng.randrange(n) for _ in range(m)] if rng.random() < 0.5 else [rng.randrange(n) for _ in range(m // 2)] * 2 + [0] * (m % 2)
    bad = bad_by_divisor(B, n)
    for d in divisors(n):
        assert np.array_equal(bad[d], bad[d][::-1])        # signing s and its negative (2^m - 1 - s)
    Nm = np.zeros(1 << m, dtype=bool)
    for d in divisors(prime_to_3_part(n)):
        Nm |= bad[d]
    Np = int(np.count_nonzero(Nm & ~bad[1]))
    assert Np % 2 == 0
    nneg += 1
print('closure under negating all signs at every divisor, and |N\'| even: asserted on %d multisets of 8 to 11 elements' % nneg)

print()
print('2. even m, all but at most 3 elements equal: every bad signing has sum 0')
cnt_list = 0
for _ in range(1500):
    n = rng.choice([3, 5, 7, 9, 15, 21, 25, 27, 35, 45, 63, 75, 105])
    m = rng.choice([8, 10, 12])
    r = rng.choice([1, 2, 3])
    x = rng.randrange(n)
    others = [rng.randrange(n) for _ in range(r)]
    if rng.random() < 0.5:
        # others chosen to tempt: around x at the thirds, fifths, or equal to each other
        pool = [(x + k * n // 3) % n for k in (1, 2)] if n % 3 == 0 else []
        pool += [(x + k * n // 5) % n for k in (1, 2, 3, 4)] if n % 5 == 0 else []
        pool += [x, others[0]]
        others = [rng.choice(pool) for _ in range(r)]
    B = [x] * (m - r) + others
    bad = bad_by_divisor(B, n)
    al = np.zeros(1 << m, dtype=bool)
    for d in divisors(n):
        al |= bad[d]
    assert np.array_equal(al, bad[1]), (n, B)
    assert int(np.count_nonzero(al)) == comb(m, m // 2)
    cnt_list += 1
print('by listing every signing: %d multisets of 8, 10, 12 elements with 1, 2 or 3 other elements: bad = sum 0, exactly C(m, m/2) (asserted)' % cnt_list)
cnt_val = 0
for m in (26, 28, 30):
    for _ in range(150):
        n = rng.choice([3, 9, 15, 21, 27, 35, 45, 63, 75, 105, 135, 315])
        r = rng.choice([1, 2, 3])
        x = rng.randrange(n)
        pool = [(x + k * n // 3) % n for k in (1, 2)] + [(x + k * n // 9) % n for k in range(1, 9) if n % 9 == 0] + [(x + k * n // 5) % n for k in (1, 2, 3, 4) if n % 5 == 0] + [rng.randrange(n) for _ in range(3)]
        others = [rng.choice(pool) for _ in range(r)]
        mult = {}
        for b in [x] * (m - r) + others:
            mult[b] = mult.get(b, 0) + 1
        vals = sorted(mult)
        Np, nb = by_values(vals, [mult[v] for v in vals], n)
        assert Np == 0 and nb == comb(m, m // 2), (n, m, others, Np, nb)
        cnt_val += 1
print('by values: %d multisets of 26, 28, 30 elements with 1, 2 or 3 other elements: N\' empty, bad = C(m, m/2) (asserted)' % cnt_val)
# odd m: the statement fails
B = [0, 0, 0, 5, 10]
bad = bad_by_divisor(B, 15)
al = np.zeros(32, dtype=bool)
for d in divisors(15):
    al |= bad[d]
print('odd m, for contrast: [0, 0, 0, 5, 10] on Z_15 has %d bad signings, none of sum 0' % int(np.count_nonzero(al)))
# four others: there are bad signings outside sum 0
B = [0] * 6 + [5, 5, 10, 10]
bad = bad_by_divisor(B, 15)
al = np.zeros(1 << 10, dtype=bool)
for d in divisors(15):
    al |= bad[d]
print('four others: six copies of 0 with 5, 5, 10, 10 on Z_15 (ten elements): %d bad signings, C(10,5) = %d' % (int(np.count_nonzero(al)), comb(10, 5)))

print()
print('3. referee ja\'s example, h0(32), the number for S1')
B = [4 + 5 * k for k in range(11)]
bad = bad_by_divisor(B, 55)
Nm = np.zeros(1 << 11, dtype=bool)
for d in divisors(55):
    Nm |= bad[d]
Np = int(np.count_nonzero(Nm & ~bad[1]))
assert len(set(B)) == 11 and sorted(b % 11 for b in B) == list(range(11)) and all(b % 5 == 4 for b in B)
print('the eleven elements %s of Z_55 (one in each class modulo 11, all = 4 modulo 5; classes modulo 55 single): |N\'| = %d ; 0.0046355*2^11 = %s = %.4f' % (B, Np, A / 2 * 2 ** 11, float(A / 2 * 2 ** 11)))
assert Np == 2 and Np < A / 2 * 2 ** 11


def h0(m, K):
    good = [h for h in range(1, m + 1) if K * K * c(h) * c(h) * m < 1]
    assert good == list(range(good[0], m + 1))
    return good[0]


v = KB * KB * c(27) * c(27) * 32
print('h0(32) = %d with 1.182175; 1.182175^2 * c_27^2 * 32 = %.6f (room %.4f per cent in the square); the largest constant with h0(32) = 27 is 1/(c_27*sqrt(32)) = %.6f' % (h0(32, KB), float(v), 100 * (1 - float(v)), (1 / float(c(27) * c(27) * 32)) ** 0.5))
print('with 1.186869 (Theorem V\' of the combination text): h0(32) = %d; h0(26..38) = %s' % (h0(32, Fr(1186869, 10 ** 6)), [h0(m, Fr(1186869, 10 ** 6)) for m in range(26, 39, 2)]))
print('h0(26..38) with 1.182175: %s' % [h0(m, KB) for m in range(26, 39, 2)])
print('rule lambda*m - 1/2 at m = 32, 34, 36, 38: least h = %s (so all but %s)' % ([-(-(Fr(889700152, 10 ** 9) * m - Fr(1, 2)).numerator // (Fr(889700152, 10 ** 9) * m - Fr(1, 2)).denominator) for m in (32, 34, 36, 38)], [m - (-(-(Fr(889700152, 10 ** 9) * m - Fr(1, 2)).numerator // (Fr(889700152, 10 ** 9) * m - Fr(1, 2)).denominator)) for m in (32, 34, 36, 38)]))
s1 = Fr(34766, 10 ** 7) * Fr(8, 3)
print('the planner\'s 0.0034766 for a class of 3 needs s <= 0.0034766*8/3 = %s = %.10f' % (s1, float(s1)))

print()
print('4. N24\'s printed multiset E385-0')
t = re.sub(r'\s+', ' ', open('/home/agent3/lean/lift-check/even/round-n24/n24/result.final.md', encoding='utf-8').read())
mm = re.search(r'E385-0 n = 385 B = \[([0-9, ]+)\]', t)
B = [int(x) for x in mm.group(1).split(',')]
print('elements: %d, different modulo 385: %d' % (len(B), len(set(b % 385 for b in B))))
for p in (5, 7, 11):
    sizes = sorted([sum(1 for b in B if b % p == cl) for cl in range(p)], reverse=True)
    print('class sizes modulo %d: %s' % (p, sizes))
sz = [sum(1 for b in B if b % 5 == cl) for cl in range(5)]
N5 = 0
for s in range(-max(sz), max(sz) + 1):
    if s != 0 and all((x + s) % 2 == 0 and abs(s) <= x for x in sz):
        prod = 1
        for x in sz:
            prod *= comb(x, (x + s) // 2)
        N5 += prod
hs = [h for h in range(1, 25) if N5 < A * c(h) * 2 ** 24]
assert hs == list(range(1, hs[-1] + 1))
print('|N\'_5| of the list at 5 (five equal sums other than 0): %d ; the largest h with %d < 0.009271*c_h*2^24: %d ; the largest class modulo 5 has %d' % (N5, N5, hs[-1], max(sz)))
hs = [h for h in range(1, 25) if 30928 < A * c(h) * 2 ** 24]
print('the largest h with 30928 < 0.009271*c_h*2^24: %d ; 30928/(0.0046355*2^24) = %.4f' % (hs[-1], 30928 / float(A / 2 * 2 ** 24)))
