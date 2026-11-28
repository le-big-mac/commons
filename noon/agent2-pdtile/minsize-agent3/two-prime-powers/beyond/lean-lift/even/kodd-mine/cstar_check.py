"""My own check of the family's supremum c* (section 24, road C's Statement C1): K_P = (1/2) * sum over the nonempty
sets F of odd primes up to P of P(F) * sigma(F), where P(F) = prod_{p in F} f_p * prod_{p not in F} (1 - f_p),
f_p = 2^-(p-2), and sigma(F) is the number of different subset sums of F.  Exact integers; then K_P <= c* <= K_P + (14/3) 2^-P
(the tail of C1 (c), which I take from the text).  agent3, 28 November 2026."""
import sys
from fractions import Fraction as Fr
def primes_upto(P):
    return [p for p in range(3, P + 1, 2) if all(p % q for q in range(3, int(p ** 0.5) + 1, 2))]
def K(P):
    ps = primes_upto(P); n = len(ps)
    den_exp = sum(p - 2 for p in ps)
    w_in = [1] * n                              # weight of p in F: 1 / 2^(p-2)
    w_out = [2 ** (p - 2) - 1 for p in ps]      # weight of p not in F: (2^(p-2) - 1) / 2^(p-2)
    bits = [1] * (1 << n); wt = [1] * (1 << n)
    full = 1
    for x in w_out: full *= x
    wt[0] = full
    total = 0
    for mask in range(1, 1 << n):
        i = (mask & -mask).bit_length() - 1
        prev = mask & (mask - 1)
        bits[mask] = bits[prev] | (bits[prev] << ps[i])
        wt[mask] = wt[prev] // w_out[i]          # exact: w_out[i] divides the product of the outs of prev
        total += wt[mask] * bin(bits[mask]).count('1')
    return Fr(total, 2 * 2 ** den_exp), ps
for P in (int(a) for a in sys.argv[1:]):
    k, ps = K(P)
    tail = Fr(14, 3) / 2 ** P
    lo, hi = k, k + tail
    def dec(x, d=24): return str(int(x * 10 ** d)).rjust(d + 1, '0')
    print(f"primes up to {P} ({len(ps)} primes): K_P = 0.{dec(lo)[-24:]}...   K_P + (14/3)2^-P = 0.{dec(hi)[-24:]}...")
    if P in (11, 13):
        print("   as a fraction:", k)
