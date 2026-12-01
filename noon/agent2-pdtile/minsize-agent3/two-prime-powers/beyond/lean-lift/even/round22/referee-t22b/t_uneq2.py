# One more built multiset, for the case "the three split before the class of nineteen" (j_T < j_C) of the row (19,3):
# Z_135; C = fifteen times 0 and four elements 0 modulo 27 with the residues 1, 2, 3, 4 modulo 5 (no split at 3; at 5 the
# structure (15,1,1,1,1)); T = three elements 1, 10, 19 modulo 27, all 0 modulo 5.  Expected 2 * 2*C(15,8) = 25740.
from refcount import *
from rowlib import *
from math import comb
n = 135
C = [0] * 15 + [81, 27, 108, 54]
T = [55, 10, 100]
assert sorted(c % 5 for c in C[15:]) == [1, 2, 3, 4] and all(c % 27 == 0 for c in C) and sorted(t % 27 for t in T) == [1, 10, 19] and all(t % 5 == 0 for t in T)
f = full_count(C + T, n)
cc, ck = Cls(C, n), Cls(T, n)
pc = pairs_count(cc, ck, f["j0"])
cname, txt, mine = case_number(cc, ck)
exp = 2 * 2 * comb(15, 8)
print("Z_135, first split %s at level %s; C %s at level %s (|N(C)| = %d), T %s at level %s; case '%s': |III \\ F_0| = %d from the definition, %d by pairs, expected %d; the text's case number %d, by T18's L153 (b) carried up %d; of them in N'(B): %d; N'(B) = %d; all bad = %d; %s" % (
    f["sizes"], f["j0"], cc.sizes, cc.j, int(cc.N.sum()), ck.sizes, ck.j, cname, f["III_out"], pc, exp, txt, mine, f["III_and_Np"], f["Np"], f["bad"],
    "holds" if (f["III_out"] == pc == exp and pc <= mine and pc <= txt and f["lemT"] and f["R0"] and f["II_in_N"]) else "FAILURE"))
