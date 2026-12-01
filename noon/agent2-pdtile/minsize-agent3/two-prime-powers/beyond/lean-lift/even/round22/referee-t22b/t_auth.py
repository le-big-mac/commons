# The author's three built multisets (its named_l22.out) and the referee's four, counted FROM THE DEFINITION with the
# referee's counter: all 4194304 signings, every divisor.
import time
from refcount import *
from rowlib import *
T0 = time.time()
L = [
 ("author L193", 315, [36, 63, 63, 81, 90, 99, 126, 135, 153, 162, 180, 198, 204, 252, 270, 297, 297, 306, 309], [52, 157, 262], 49708),
 ("author L175", 315, [45, 63, 72, 81, 84, 90, 126, 135, 153, 162, 207, 225, 234, 252, 294, 306, 306], [52, 157, 262, 262, 262], 39426),
 ("author L157", 315, [0, 9, 39, 90, 117, 126, 171, 198, 216, 225, 249, 270, 288, 297, 306], [52, 157, 262, 262, 262, 262, 262], 35000),
 ("referee (15,7), main structures with N-with-N", 945, [136, 1, 271, 406, 190, 379, 631, 568, 541, 757, 676, 1, 316, 1, 811], [189, 891, 837, 405, 540, 738, 180], 37344),
 ("referee (17,5), main structures with N-with-N", 945, [1, 190, 136, 1, 271, 406, 631, 541, 379, 316, 568, 676, 757, 1, 811, 1, 1], [378, 567, 756, 630, 504], 42042),
]
for name, n, C, K, exp in L:
    f = full_count(C + K, n)
    cc, ck = Cls(C, n), Cls(K, n)
    pc = pairs_count(cc, ck, f["j0"])
    cname, txt, mine = case_number(cc, ck)
    ok = (f["III_out"] == exp == pc and f["lemT"] and f["R0"] and f["II_in_N"] and f["Np"] <= 8206 and f["III_out"] <= txt)
    print("%s, Z_%d, first split %s at level %s; C %s at level %s, K %s at level %s; case '%s' (number %d): |III \\ F_0| = %d from the definition, %d by pairs, expected %d: %s; of them in N'(B): %d, outside N(B): %d; N'(B) = %d; bad outside F_0 = %d; all bad = %d" % (
        name, n, f["sizes"], f["j0"], cc.sizes, cc.j, ck.sizes, ck.j, cname, txt, f["III_out"], pc, exp, "ALL EQUAL, assertions hold" if ok else "FAILURE",
        f["III_and_Np"], f["III_only"], f["Np"], f["bad_out"], f["bad"]), flush=True)
print("seconds", round(time.time() - T0, 1))
