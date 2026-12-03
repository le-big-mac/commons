"""The line of section 51 tried from the definition on small moduli: for every multiset B of m elements of Z_n that
contains 0 (a shift changes no count), count by all signings the bad ones on Z_n (signed sum of zeta^b zero at some
n-th root of unity zeta) and the bad ones of B' = B mod n' on Z_(n') (n' the odd part); test bad <= 2*bad',
bad^2*m < 4*4^m and bad^2*m*10^12 < 1994712^2*4^m (integers).  Sums are formed in floating point and called zero below
1e-9; for these n (phi(n) <= 8) and m <= 8 a nonzero sum has absolute value at least 8^-7 > 4e-7 (its norm is a
nonzero integer and every conjugate is at most 8), so the test of zero is safe."""
import itertools, sys, time
import numpy as np
t0 = time.time()
def run(n, m):
    k = 0; n1 = n
    while n1 % 2 == 0: n1 //= 2; k += 1
    step = 2 ** k
    S = np.array(list(itertools.product((1.0, -1.0), repeat=m)))
    W = np.exp(2j * np.pi * np.outer(np.arange(n), np.arange(n)) / n)      # W[b, j] = zeta^(b*j)
    cnt = 0; fail_u = 0; fail_2 = 0; fail_c = 0; eq = 0; worst = (0, None); worst_odd = 0
    for rest in itertools.combinations_with_replacement(range(n), m - 1):
        B = (0,) + rest
        Z = np.abs(S @ W[list(B), :]) < 1e-9
        bad = int(Z.any(axis=1).sum()); bad1 = int(Z[:, ::step].any(axis=1).sum())
        cnt += 1
        if bad > 2 * bad1: fail_u += 1
        if bad == 2 * bad1 and bad1 > 0: eq += 1
        if not bad * bad * m < 4 * 4 ** m: fail_2 += 1
        if not bad * bad * m * 10 ** 12 < 1994712 ** 2 * 4 ** m: fail_c += 1
        if bad > worst[0]: worst = (bad, B)
        worst_odd = max(worst_odd, bad1)
    return cnt, fail_u, fail_2, fail_c, eq, worst, worst_odd
tot = 0; F = [0, 0, 0]
plan = [(n, m) for n in (1, 2, 3, 4, 5, 6, 8, 9, 10, 12) for m in range(1, 9)] + [(n, m) for n in (14, 15, 16, 18, 20, 24, 30) for m in range(1, 7)]
for n, m in plan:
    c, fu, f2, fc, eq, worst, wo = run(n, m)
    tot += c; F[0] += fu; F[1] += f2; F[2] += fc
    print('n=%d m=%d multisets %d | bad > 2*bad\': %d | not below 2/sqrt(m): %d | not below 1.994712/sqrt(m): %d | equality with bad\' > 0: %d | most bad %d of %d (%.4f/sqrt(m)) at %s | most bad\' %d' % (n, m, c, fu, f2, fc, eq, worst[0], 2 ** m, worst[0] / 2 ** m * m ** 0.5, worst[1], wo))
    sys.stdout.flush()
print('TOTAL multisets', tot, '| failures of bad <= 2*bad\':', F[0], '| of "below 2/sqrt(m)":', F[1], '| of "below 1.994712/sqrt(m)":', F[2], '| seconds %.0f' % (time.time() - t0))
