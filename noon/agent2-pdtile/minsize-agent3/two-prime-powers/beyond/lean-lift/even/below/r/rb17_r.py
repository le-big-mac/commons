# Role R: the referee rb's kind of multiset of seventeen elements on Z_105 with a signing of D in three odd classes
# (a coset of order 7 in one class modulo 3 and a coset of order 5 in each of the two others), built here from its
# description and counted by count_r.py (every signing, every divisor); and its variants with cancelling pairs.
import numpy as np
import count_r as C
from rules_r import *
X = [15 * k for k in range(7)]; Y = [1 + 21 * k for k in range(5)]; Z = [2 + 21 * k for k in range(5)]
cases = [('(7,5,5): cosets 15k; 1 + 21k; 2 + 21k', 105, X + Y + Z),
         ('(7,5,5), the cosets shifted: 3 + 15k; 22 + 21k; 44 + 21k', 105, [(3 + 15 * k) % 105 for k in range(7)] + [(22 + 21 * k) % 105 for k in range(5)] + [(44 + 21 * k) % 105 for k in range(5)]),
         ('(9,5,5): the first with two equal elements 0, 0 more in the class of seven', 105, X + [0, 0] + Y + Z),
         ('(7,7,5): the first with 1, 1 more in a class of five', 105, X + Y + [1, 1] + Z)]
for name, n, el in cases:
    C.ACC.clear(); C.VIOL.clear()
    C.run_case(n, el, name)
    a = C.ACC['rule D (table), three odd classes']; b = C.ACC['rule D (own), three odd classes']
    s = C.ACC["S' against (R4), (R4') with rule D (table), three odd classes"]; o = C.ACC['os: three odd classes']
    print(f"{name}: {len(el)} elements; signings of D: {a[2][0]}; delta with the numbers of T24's \"Given\": {a[2][1]}; with the multiset's own numbers: {b[2][1]};"
          f" S' {s[2][0]} of {s[2][1]}; bad signings with a sum other than +-3: {o[2][0]} of {o[2][1]}; violations of any check: {len(C.VIOL)}")
