# cb_436.py -- the shape (4,3^6) of a level of 7 for twenty-two elements: a design of mine on Z_35.
# Classes modulo 7: U (four elements) and six classes of three.  Modulo 5: the eighteen elements of the classes of three
# in ONE class r0, the four elements of U in the four other classes.  Then for t = +-1: U with four signs -t and every
# class of three with sum t has seven equal slices t*x^r0 at a fifth root x: 2*3^6 = 1458 signings bad at 35, of sum 2t.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cb_lib import *

n = 35
r0 = 2
D = []
for t in range(4):                       # U: class 0 modulo 7
    D.append(crt_build(n, {7: 0, 5: (r0 + 1 + t) % 5}))
for c in range(1, 7):
    for _ in range(3):
        D.append(crt_build(n, {7: c, 5: r0}))
C = Count(D, n)
F0 = C.bad(1)
by = {}
N = C.zeros.copy()
for d in divisors(n):
    if d == 1:
        continue
    x = C.bad(d) & ~F0
    new = x & ~N
    by[d] = (cnt(C.bad(d)), cnt(x), cnt(new))
    N |= x
print("D on Z_35:", D)
print("classes modulo 7:", sizes_of(level_groups(D, 7, 1)), " modulo 5:", sizes_of(level_groups(D, 5, 1)))
print("by divisor (bad, bad outside sum 0, of these not at a smaller divisor > 1):", by)
print("|N'(D)| =", cnt(N), "; signings outside sum 0 bad at 7 or 35 (the level of 7):", cnt((C.bad(7) | C.bad(35)) & ~F0),
      "; any sum:", cnt(C.bad(7) | C.bad(35)))
assert cnt((C.bad(7) | C.bad(35)) & ~F0) == 1458
print("the text's number for this shape (Lemma N22c (7), (N7)): 4380; N22's Lemma C22 (7): 1458")
