# Role R, Statement 4: the Rules for an even number of elements, as formulas (integers only).
from rules_r import *

OS_T24 = dict(zip(range(3, 22, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346, 248462])); OS_T24[1] = 0   # T24's "Given"

def Oo(r, b=B):          # O(r): outside F_0 for even r, all bad signings for odd r
    return b[r] - Z(r)
def PP(a, c, b=B, os=OS_T24):
    # (R3): floor of O(a)O(c) - (O(a) - os(a))(O(c) - os(c))/2, for os <= O
    oa, oc = min(os[a], b[a]), min(os[c], b[c])
    return b[a] * b[c] - ((b[a] - oa) * (b[c] - oc) + 1) // 2

def even_row(sizes, b=B, os=OS_T24, nut=NUt, npt=NPt, with6pp=False, withD=False):
    # the first split of an even number of elements, largest first.
    # returns (E, II other, III outside F_0, kind); the row's number is NP(m) + E + II other + III
    if len(sizes) == 1 or (len(sizes) == 2 and sizes[1] == 1): return 0, 0, 0, '(R1)'
    if len(sizes) == 2:
        a, c = sizes
        if a % 2 == 0: return 0, 0, b[a] * b[c] - Z(a) * Z(c), '(R1), (R2)'
        return 0, 0, PP(a, c, b, os), '(R1), (R3)'
    x, y, z = sizes
    if z == 1: return 0, r5_bound(nut(x + 1), nut(y + 1)), 0, '(R5)'
    if x % 2 == 0 and y % 2 == 0 and z % 2 == 0:
        sp = sp_bound(npt(x + y), npt(x + z), npt(y + z), x, y, z, useD=withD)
        return e_sum(sizes), sp, b[x] * b[y] * b[z] - Z(x) * Z(y) * Z(z), '(R4), (R4\'), (R2)'
    ev = [t for t in sizes if t % 2 == 0][0]; od = [t for t in sizes if t % 2]
    v12, v3 = r6_bound(nut(ev + od[0]), nut(ev + od[1]), npt(od[0] + od[1]), ev, od[0], od[1])
    II = min(v12, v3) if with6pp else v12
    III = Z(ev) * PP(od[0], od[1], b, os) + Oo(ev, b) * b[od[0]] * b[od[1]]
    return 0, II, III, '(R6)'
