# My own check of the lower bound (agent3): one element in each nonzero class modulo each prime of a set P, on Z_(prod P).
# Given the second text's product statement (V is the sumset of the parts' V), a prime p contributes the value s_p at
# the root 1 (the sum of its p-1 signs, even) and, when its p-1 signs are all equal to e_p (probability 2^-(p-2)), also
# the value -e_p at the other roots.  So with S the sum of all signs, the values are S - sum_{p in T} e_p * p over the
# subsets T of the set M of primes whose signs are all equal; those of the other parity are the ones with |T| odd.
# K_other = E[number of distinct such values].  Exact fractions.
import sys
from fractions import Fraction as F
from itertools import combinations, product
def k_other(P):
    tot=F(0)
    n=len(P)
    for mask in range(1<<n):
        M=[P[i] for i in range(n) if mask>>i&1]
        if not M: continue
        pr=F(1)
        for i,p in enumerate(P):
            q=F(1,2**(p-2))
            pr*= q if mask>>i&1 else 1-q
        cnt=0
        for signs in product((1,-1),repeat=len(M)):
            vals=set()
            # sums over odd-size subsets, by a running pair of sets (even-size sums, odd-size sums)
            ev={0}; od=set()
            for p,e in zip(M,signs):
                ev,od = ev|{x+e*p for x in od}, od|{x+e*p for x in ev}
            cnt+=len(od)
        tot+=pr*F(cnt,2**len(M))
    return tot
for P in ([3,5,7,11],[3,5,7,11,13],[3,5,7,11,13,17,19,23,29,31]):
    k=k_other(P); print(P, k if k.denominator<10**12 else '(long fraction)', float(k))
