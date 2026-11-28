# The numbers of the added remark as printed in the section file, against exact computation.
import sys, re
sys.path.insert(0, '/home/agent3/paper2/port2')
from fractions import Fraction as Fr
from math import comb
tex = open(sys.argv[1]).read()
i0 = tex.index(r"\begin{remark}\label{aux:odd:more}"); rem = tex[i0:tex.index(r"\end{remark}", i0)]
fr = [Fr(int(a), int(b)) for a, b in re.findall(r"\\frac\{(\d+)\}\{(\d+)\}", rem)]
print("fractions printed in the remark:", [str(x) for x in fr])
def primes_upto(n):
    s = [True]*(n+1); s[0:2] = [False, False]
    for i in range(2, int(n**0.5)+1):
        if s[i]:
            for j in range(i*i, n+1, i): s[j] = False
    return [i for i in range(n+1) if s[i]]
P = [p for p in primes_upto(500) if p != 2]
def a(u):
    r = 1
    for p in P:
        if p > 2*u+1: break
        r *= 1 + (2*u)//(p-1)
    return r
W = lambda U: sum(Fr(a(u)-a(u-1), 4**u) for u in range(1, U+1))
c = lambda m: Fr(comb(m, m//2), 2**m)
beta = lambda m: c(m)+W((m-2)//2)-Fr(1, 16)
expect = [beta(m) for m in (8, 10, 12)] + [1-beta(m) for m in (8, 10, 12)] \
       + [beta(m) for m in (14, 16, 18)] + [W(7), W(8)] + [c(20), 1-beta(14)]
print("expected, in order:            ", [str(x) for x in expect])
assert fr == expect
assert c(20) < Fr(1762, 10**4) and Fr(1762, 10**4)+Fr(84448, 10**5)-Fr(625, 10**4) < Fr(9582, 10**4)
assert all(beta(m) <= beta(14) for m in (16, 18)) and Fr(9582, 10**4) < beta(14) and 1-beta(14) > Fr(36, 1000)
print("remark: all printed fractions and the decimal steps agree")
