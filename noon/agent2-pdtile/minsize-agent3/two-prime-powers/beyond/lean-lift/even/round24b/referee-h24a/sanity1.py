# sanity: my counter on the author's four built multisets (Z_1925), and a floating-point cross-check on one divisor
import time, numpy as np, cmath
from refcount import bad_sets, union, divisors, bad_at, _S, _SUM
cases = [
 (17440, [90, 170, 210, 250, 421, 430, 435, 440, 455, 695, 850, 910, 940, 955, 970, 1000, 1045, 1315, 1555, 1635, 1671, 1725, 1855, 1905]),
 (16456, [130, 155, 215, 275, 335, 430, 465, 535, 565, 835, 875, 890, 1050, 1050, 1245, 1261, 1355, 1485, 1511, 1790, 1875, 1890, 1895, 1900]),
 (16392, [165, 190, 270, 300, 560, 565, 580, 585, 615, 635, 665, 741, 830, 845, 920, 925, 1080, 1190, 1255, 1260, 1415, 1615, 1716, 1795]),
 (11016, [0, 45, 310, 510, 561, 615, 645, 655, 836, 861, 920, 930, 1036, 1086, 1236, 1285, 1455, 1540, 1611, 1780, 1825, 1845, 1860, 1886]),
]
n = 1925
for want, B in cases:
    t = time.time()
    bs = bad_sets(B, n)
    N = union(*[bs[d][0] for d in bs])
    A = union(*[bs[d][0] for d in bs if d % 5])
    print(want, len(N), len(A), {d: (len(bs[d][0]), bs[d][1]) for d in bs}, round(time.time() - t, 2), 's')
    assert len(N) == want
# floating cross-check at each divisor for the first multiset: count pairs with |s1 + s2| < 1e-7, sum != 0
want, B = cases[0]
for d in [5, 25, 7, 11, 35, 77, 175, 275, 385, 1925]:
    z = cmath.exp(2j * cmath.pi / d)
    w1 = np.array([z ** (b % d) for b in B[:12]]); w2 = np.array([z ** (b % d) for b in B[12:]])
    s1 = _S @ w1; s2 = _S @ w2
    cnt = 0; tot = 0
    for a in range(0, 4096, 256):
        M = np.abs(s1[a:a+256, None] + s2[None, :]) < 1e-7
        tot += int(M.sum())
        cnt += int((M & ((_SUM[a:a+256, None] + _SUM[None, :]) != 0)).sum())
    mine, mtot = bad_at(B, d, want_total=True)
    print('d', d, 'float', cnt, tot, 'exact', len(mine), mtot)
    assert cnt == len(mine) and tot == mtot
print('sanity ok')
