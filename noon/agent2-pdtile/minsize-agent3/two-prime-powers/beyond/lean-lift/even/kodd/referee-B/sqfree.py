"""What the text's proof gives for squarefree moduli in shape (S11) (rbound.py: all ranks 1, no h_p), beside Proposition B's family."""
from fractions import Fraction as Fr
from rbound import rbound
from below2 import k_other
ps = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
for n in (2, 3, 4, 5, 6, 8, 10):
    L = 1
    for p in ps[:n]: L *= p
    b = rbound('S11', L)
    k = k_other(ps[:n])
    print(f"primes {ps[:n]}: the proof gives {float(b):.10f}, the family has {float(k):.10f}, difference {float(b - k):.3e}{' (equal)' if b == k else ''}", flush=True)
# all primes: 1/2 + prod_{p >= 5}(1 + f_p) - 1 - (1/2) e_2, upper bound with the primes up to 199 and a tail
def primes(lo, hi): return [p for p in range(lo, hi + 1) if p % 2 and all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
P = primes(5, 199)
pr = Fr(1)
for p in P: pr *= 1 + Fr(1, 2 ** (p - 2))
pr_up = pr * (1 + 2 * Fr(4, 3) / 2 ** 199)
e2_lo = sum(Fr(1, 2 ** (p - 2)) * Fr(1, 2 ** (q - 2)) for i, p in enumerate(P) for q in P[i + 1:])
print("all squarefree moduli, shape (S11): 1/2 + prod_{p>=5}(1+f_p) - 1 - (1/2) sum_{p<q} f_p f_q <", float(Fr(1, 2) + pr_up - 1 - e2_lo / 2))
