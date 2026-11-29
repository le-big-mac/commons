# What the third text's bookkeeping (its bounds.py: Proposition 3, Proposition 5, Theorem 6, Remark 6.1) gives for
# twelve elements and beyond when the exact values for 3 to 11 elements are put in as its numbers BB(r).
import sys
sys.path.insert(0, '/home/agent3/lean/lift-check/even/quarter/three')
from fractions import Fraction as F
import bounds
from bounds import c, E3, BB
EXACT = {3: F(1, 4), 4: F(3, 8), 5: F(1, 4), 6: F(11, 32), 7: F(7, 32), 8: F(39, 128), 9: F(3, 16), 10: F(73, 256), 11: F(43, 256)}
M = 21
bounds.build3(M)
def run(exact, label):
    BB.clear(); BB.update({1: F(0), 2: F(1, 2)}); bounds.PSIARG.clear()
    out = {}
    for m in range(3, M + 1):
        if m in exact: BB[m] = exact[m]; continue
        primes = bounds.primes_from5(m)
        if m <= 12: tot = c(m) + E3[m] + sum(bounds.psi(q, m) for q in primes)                  # Remark 6.1: one level of each prime
        else: tot = c(m) + E3[m] + sum(((m - 1) // (q - 1)) * bounds.psi(q, m) for q in primes)  # Theorem 6's count of levels
        BB[m] = tot; out[m] = tot
    print(label + ':', ', '.join('%d: %s = %.6f' % (m, v, float(v)) for m, v in out.items()))
    return out
a = run({k: v for k, v in EXACT.items() if k <= 8}, 'with the exact values up to 8')
b = run(EXACT, 'with the exact values up to 11')
print('twelve: %s -> %s (the third text has 615/2048 = %.6f); found 539/2048 = %.6f' % (a[12], b[12], 615 / 2048, 539 / 2048))
print('psi terms at 12 with the exact values:', [(q, str(bounds.psi(q, 12)), bounds.PSIARG[(q, 12)]) for q in bounds.primes_from5(12)], 'c + E3 =', c(12) + E3[12])
