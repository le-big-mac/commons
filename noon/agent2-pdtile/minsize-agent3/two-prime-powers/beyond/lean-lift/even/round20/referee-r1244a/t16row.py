# Referee: T16's row (12,2,2) of sixteen elements: III outside F_0 and N'(B) is at most 4 * 146 = 584 there, and T16's
# Remark says "the largest met is 576".  Count for C = 3 * (a class of twelve with 146) beside two pairs of equal elements.
import rf_lib as L
T12X = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
XB = [2, 5, 5, 13, 18, 22, 26, 26, 27, 29, 29, 38]
for name, n, B in [("3 * T12's twelve, and 1, 1, 2, 2", 135, [3 * x for x in T12X] + [1, 1, 2, 2]),
                   ("3 * the referee's (3,3,2,2,2) twelve, and 1, 1, 2, 2", 135, [3 * x for x in XB] + [1, 1, 2, 2]),
                   ("3 * T12's twelve, and 55, 55, 110, 110", 135, [3 * x for x in T12X] + [55, 55, 110, 110])]:
    p = L.pieces(B, n)
    IIIr = int((p['a_III'] & ~p['a_N']).sum())
    bad = int(L.all_bad(B, n).sum())
    print(name, "on Z_%d" % n, sorted(B), ": 3-split", p['split'], "level", p['j'], "; bad", bad, "= 12870 +", bad - 12870, "; N'", p['Np'],
          "; II\\F0", p['II'], "; III\\F0", p['III'], "; III outside F_0 and N'(B):", IIIr)
