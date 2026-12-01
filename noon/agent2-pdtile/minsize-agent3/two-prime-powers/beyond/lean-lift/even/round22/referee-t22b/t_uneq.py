# Built multisets with UNEQUAL split levels on Z_945 (all elements 0 modulo 35), for the terms of the proofs at unequal
# levels; counted from the definition (all 4194304 signings) and by pairs; the expected numbers are the referee's.
from refcount import *
from rowlib import *
from math import comb
n = 945
def el(r27):
    return next(x for x in range(r27, n, 27) if x % 35 == 0)
def E(lst): return [el(x) for x in lst]
L = [
 ("(15,7): K (5,2) splits first, its five (3,1,1) at level 3; C (13,1,1) at level 3", E([0] * 13 + [9, 18]), E([1, 1, 1, 10, 19, 4, 4]), 6 * 2 * comb(13, 7)),
 ("(15,7): K (4,3) splits first, its three (1,1,1) at level 3; C (13,1,1) at level 3", E([0] * 13 + [9, 18]), E([1, 1, 1, 1, 4, 13, 22]), 6 * 2 * comb(13, 7)),
 ("(15,7): C (13,2) splits first, its thirteen (11,1,1) at level 3; K (5,1,1) at level 3", E([0] * 11 + [9, 18, 3, 3]), E([1] * 5 + [10, 19]), 10 * 2 * 2 * comb(11, 6)),
 ("(15,7): K (3,2,2) at level 2, its three (1,1,1) at level 3; C (13,1,1) at level 3", E([0] * 13 + [9, 18]), E([1, 10, 19, 4, 4, 7, 7]), 4 * 2 * comb(13, 7)),
 ("(17,5): K (3,2) splits first, its three (1,1,1) at level 3; C (15,1,1) at level 3", E([0] * 15 + [9, 18]), E([1, 10, 19, 4, 4]), 2 * 2 * comb(15, 8)),
 ("(17,5): C (15,2) splits first, its fifteen (13,1,1) at level 3; K (3,1,1) at level 3", E([0] * 13 + [9, 18, 3, 3]), E([1, 1, 1, 10, 19]), 3 * 2 * 2 * comb(13, 7)),
 ("(19,3): C (17,2) splits first, its seventeen (15,1,1) at level 3; T (1,1,1) at level 3", E([0] * 15 + [9, 18, 3, 3]), E([1, 10, 19]), 2 * 2 * comb(15, 8)),
]
LEM = {19: 114692, 17: 100960, 15: 97296}
nf = 0
for name, C, K, exp in L:
    f = full_count(C + K, n)
    cc, ck = Cls(C, n), Cls(K, n)
    pc = pairs_count(cc, ck, f["j0"])
    cname, txt, mine = case_number(cc, ck)
    ok = (f["III_out"] == pc == exp and f["lemT"] and f["R0"] and f["II_in_N"] and pc <= mine and pc <= txt <= LEM[len(C)] and f["sizes"] == (len(C), len(K)))
    nf += not ok
    print("%s: C %s at level %s, K %s at level %s; case '%s': |III \\ F_0| = %d from the definition, %d by pairs, expected %d; the text's case number %d, the referee's %d: %s" % (
        name, cc.sizes, cc.j, ck.sizes, ck.j, cname, f["III_out"], pc, exp, txt, mine, "holds" if ok else "FAILURE"))
print("failures:", nf)
