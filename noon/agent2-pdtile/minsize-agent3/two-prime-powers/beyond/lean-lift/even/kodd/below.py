"""From below: one element in each nonzero class modulo each odd prime up to pmax, on Z_L, L the product of the primes
(the product decoration of the 'singles' D_p = {1, ..., p-1} on Z_p).  Exact K_other and K_same, coincidences counted.
By Proposition P of the second text V_eps(D) is the sumset of the V(D_p); V(D_p) = {v_1} or {v_1, v_1 + p e_p}, the second
with probability f_p = 2^-(p-2) (all p-1 signs equal, to e_p).  So V = v_1 + { sum_{p in S} e_p p : S subset of F },
F the set of primes that 'fire'; the value has the parity of r iff #S is even (r = sum (p-1) is even).
The program runs over all F and all sign vectors e and counts DISTINCT sums over the odd and the even subsets."""
from fractions import Fraction as Fr
import itertools, sys
def primes_upto(n): return [p for p in range(3, n + 1) if all(p % q for q in range(2, int(p**0.5) + 1))]
def k_singles(ps):
    n = len(ps); to = Fr(0); ts = Fr(0); coinc = Fr(0)
    for mask in range(1 << n):
        F = [ps[i] for i in range(n) if mask >> i & 1]; m = len(F)
        pF = Fr(1)
        for i, p in enumerate(ps): pF *= Fr(1, 2**(p - 2)) if mask >> i & 1 else 1 - Fr(1, 2**(p - 2))
        co = cs = 0
        for e in itertools.product((1, -1), repeat=max(m - 1, 0)):      # e of the first firing prime = +1 (symmetry v -> -v)
            ee = (1,) + e if m else ()
            odd = set(); even = {0}; sums = [(0, 0)]
            for p, s in zip(F, ee):
                sums += [(x + s * p, k ^ 1) for x, k in sums]
            for x, k in sums: (odd if k else even).add(x)
            co += len(odd); cs += len(even)
        den = 2**max(m - 1, 0)
        to += pF * Fr(co, den); ts += pF * Fr(cs, den)
        coinc += pF * (2**m - Fr(co + cs, den))
    return ts, to, coinc
if __name__ == '__main__':
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 29
    ps = primes_upto(pmax)
    for n in range(1, len(ps) + 1):
        q = ps[:n]; s, o, c = k_singles(q)
        L = 1; r = 0
        for p in q: L *= p; r += p - 1
        po = Fr(1); pm = Fr(1)
        for p in q: po *= 1 + Fr(1, 2**(p - 2)); pm *= 1 - Fr(1, 2**(p - 2))
        print(f"primes 3..{q[-1]}: L = {L}, r = {r} elements: K_other = {o} = {float(o):.10f}, K_same = {float(s):.10f}; "
              f"expected coincidences {float(c):.3e}; without coincidences K_other would be {float((po - pm) / 2):.10f}")
