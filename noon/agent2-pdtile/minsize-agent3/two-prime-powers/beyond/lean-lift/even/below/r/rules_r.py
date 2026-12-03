# Role R: the rules as formulas (integers only). Used by count_r.py (exact counts) and oddrows_r.py.
from math import comb

def M(r): return comb(r, r // 2)
def Z(r): return comb(r, r // 2) if r % 2 == 0 else 0

# the numbers of T24's "Given" (bounds for every multiset of r elements)
B = dict(zip(range(1, 25), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604,
                            65526, 219190, 248462, 836930, 947100, 3206110]))
NP = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
NUo = dict(zip(range(1, 24, 2), [0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278]))
OS_TEXTS = dict(zip(range(3, 21, 2), [0, 2, 8, 30, 124, 626, 4384, 15344, 57346]))

def NUt(r):   # bound for |N| of r elements
    return NUo[r] if r % 2 else Z(r) + NP[r]
def NPt(r):   # bound for |N'| of r elements (N' = N for odd r)
    return NUo[r] if r % 2 else NP[r]

def sp_parts(pXY, pXZ, pYZ, x, y, z):
    tX = pXY * pXZ // 2; tY = pXY * pYZ // 2; tZ = pXZ * pYZ // 2
    uX = min(tX, pXY * M(z), pXZ * M(y))
    uY = min(tY, pXY * M(z), pYZ * M(x))
    uZ = min(tZ, pXZ * M(y), pYZ * M(x))
    dl = min(pXY * 2 ** z, pXZ * 2 ** y, pYZ * 2 ** x)
    return tX, tY, tZ, uX, uY, uZ, dl

def sp_bound(pXY, pXZ, pYZ, x, y, z, useD=True):
    tX, tY, tZ, uX, uY, uZ, dl = sp_parts(pXY, pXZ, pYZ, x, y, z)
    r4 = min(tX + tY + tZ, uX + uY + uZ + min(tX, tY, tZ), tX + uY + uZ, tY + uX + uZ, tZ + uX + uY)
    return min(r4, uX + uY + uZ + dl) if useD else r4

def r6_bound(nuXY, nuXZ, pYZ, x, y, z):   # X: the class whose parity differs from that of Y and Z
    v1 = nuXY * min(nuXZ // 2, M(z) + pYZ // 2, 2 ** z)
    v2 = nuXZ * min(nuXY // 2, M(y) + pYZ // 2, 2 ** y)
    v3 = min(nuXY * M(z), nuXZ * M(y)) + pYZ * 2 ** x
    return min(v1, v2), v3

def r5_bound(nuA, nuC):
    return 2 * (nuA // 2) * (nuC // 2)

def e_sum(sizes, smin=0):
    # number of signings with three equal class sums s, |s| >= smin (s = 0 left out when the sizes are even)
    x, y, z = sizes; par = x % 2; tot = 0
    for s in range(-min(sizes), min(sizes) + 1):
        if (s - par) % 2 or s == 0 or abs(s) < smin: continue
        tot += comb(x, (x + s) // 2) * comb(y, (y + s) // 2) * comb(z, (z + s) // 2)
    return tot

def odd_row(sizes, b=B, nut=NUt, npt=NPt):
    # sizes: the first split of an odd number of elements, largest first. Returns (II, III, II_os, kind):
    # bounds for |II \ N| (two classes: 0), |III|, and for the signings of II with a sum other than +-3
    m = sum(sizes)
    if len(sizes) == 1 or (len(sizes) == 2 and sizes[1] == 1): return 0, 0, 0, 'N only'
    if len(sizes) == 2: return 0, b[sizes[0]] * b[sizes[1]], 0, 'two classes'
    x, y, z = sizes
    III = b[x] * b[y] * b[z] if z >= 2 else 0
    if x % 2 and y % 2 and z % 2:
        sp = sp_bound(npt(x + y), npt(x + z), npt(y + z), x, y, z)
        II = e_sum(sizes) + sp; IIo = e_sum(sizes, 3) + sp
        if z == 1:
            r5 = r5_bound(nut(x + 1), nut(y + 1))
            II = min(II, r5); IIo = min(IIo, r5 - e_sum(sizes))
            return II, III, IIo, 'three odd, a class of one'
        return II, III, IIo, 'three odd'
    if z == 1:
        r5 = r5_bound(nut(x + 1), nut(y + 1))
        return r5, 0, r5, 'two even and a class of one'
    od = [t for t in sizes if t % 2][0]; ev = [t for t in sizes if t % 2 == 0]
    v12, v3 = r6_bound(nut(od + ev[0]), nut(od + ev[1]), npt(ev[0] + ev[1]), od, ev[0], ev[1])
    II = min(v12, v3)
    return II, III, II, 'one odd, two even'

def splits(m):
    out = [(m,)]
    for c in range(1, m // 2 + 1): out.append((m - c, c))
    for z in range(1, m // 3 + 1):
        for y in range(z, (m - z) // 2 + 1): out.append((m - y - z, y, z))
    return out
