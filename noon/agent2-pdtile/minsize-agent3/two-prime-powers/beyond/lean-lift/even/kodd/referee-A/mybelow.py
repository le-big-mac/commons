# Referee A: Proposition B again, from Proposition P of the second text and its one-prime lemma.
# D = product of the singles D_p = {1..p-1} on Z_p.  V(D_p) = {v_1} or {v_1, v_1 + p e_p} (prob f_p = 2^-(p-2), e_p = +-1).
# V(D) = sumset.  r even; a value is of the other parity iff it is v_1 + (sum over an ODD number of fired primes of e_p p).
from fractions import Fraction as Fr
import sys
def run(primes):
    tot=Fr(0); coinc=Fr(0); same=Fr(0)
    # depth first over primes: state = (set of sums over even subsets, set over odd subsets, n fired), weight
    def rec(i, even, odd, wt, nf):
        nonlocal tot, coinc, same
        if i==len(primes):
            tot+=wt*len(odd); same+=wt*len(even)
            if nf>0: coinc+=wt*(2**(nf-1)-len(odd))
            return
        p=primes[i]; fp=Fr(1,2**(p-2))
        rec(i+1, even, odd, wt*(1-fp), nf)
        for e in (1,-1):
            ne = even | frozenset(x+e*p for x in odd)
            no = odd | frozenset(x+e*p for x in even)
            rec(i+1, ne, no, wt*fp/2, nf+1)
    rec(0, frozenset([0]), frozenset(), Fr(1), 0)
    return tot, same, coinc
P=[3,5,7,11,13,17,19,23,29,31]
for k in (3,4,5,6,7,8,9,10):
    pr=P[:k]
    t,s,c=run(pr)
    L=1
    for p in pr: L*=p
    print(f"primes {pr[0]}..{pr[-1]}  elements {sum(p-1 for p in pr)}  L={L}  K_other = {t.numerator}/{t.denominator} = {float(t):.10f}   K_same = {float(s):.10f}  coincidences(other) = {float(c):.3e}")
    # closed form without coincidences
    a=Fr(1);b=Fr(1)
    for p in pr:
        a*=1+Fr(1,2**(p-2)); b*=1-Fr(1,2**(p-2))
    print("     no-coincidence formula (prod(1+f)-prod(1-f))/2 =", float((a-b)/2), " difference", float((a-b)/2-t))
