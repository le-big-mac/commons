"""T18, after the referees' reports: exact counts (lib18.bad_at) of the multisets that the three reports name.
For each multiset of eighteen elements on Z_n: the number of bad signings; and with the split level j0 and the
classes modulo 3^j0: E = signings of II outside F0 with three equal class sums; S' = the other signings of II
outside F0; III outside F0; N' = bad at some divisor prime to 3, outside F0; and the union.
For the two multisets on Z_77 and Z_91: the signings outside sum 0 bad at 7, at the other prime, at their product."""
import numpy as np
import lib18
from collections import Counter
A = lib18.signs(18); SUM = A.sum(axis=1, dtype=np.int64); F0 = SUM == 0
def v3(d):
    v = 0
    while d % 3 == 0: d //= 3; v += 1
    return v
def parts(B, n):
    j0 = None; j = 1
    while n % 3 ** j == 0:
        cl = Counter(b % 3 ** j for b in B)
        if len(cl) > 1: j0 = j; break
        j += 1
    Nv = np.zeros(len(A), dtype=bool); II = Nv.copy(); III = Nv.copy(); LOW = Nv.copy()
    for d in lib18.divisors(n):
        b = lib18.bad_at(B, d, A); v = v3(d)
        if v == 0: Nv |= b
        elif j0 is None or v < j0: LOW |= b
        elif v == j0: II |= b
        else: III |= b
    c = lambda x: 2 * int(x.sum())
    out = dict(bad=c(Nv | II | III | LOW), N=c(Nv & ~F0), III=c(III & ~F0), union=c((Nv | II | III | LOW) & ~F0))
    if j0 is not None and len(cl) == 3:
        sums = [A[:, [k for k in range(18) if B[k] % 3 ** j0 == r]].sum(axis=1, dtype=np.int64) for r in cl]
        eq = (sums[0] == sums[1]) & (sums[1] == sums[2])
        out['E'] = c(II & ~F0 & eq); out['S'] = c(II & ~F0 & ~eq)
        out['IIIoutsideN'] = c(III & ~F0 & ~Nv); out['SoutsideN'] = c(II & ~F0 & ~eq & ~Nv)
    out['split'] = tuple(sorted(cl.values(), reverse=True)) if j0 else (18,)
    out['classes5'] = lib18.classes(B, 5); out['classes7'] = lib18.classes(B, 7)
    return out
for name, n, B in [
    ("the first report's multiset on Z_77", 77, [0, 0, 0, 0, 11, 11, 11, 11, 22, 22, 33, 33, 44, 44, 55, 55, 66, 66]),
    ("the first report's multiset on Z_91", 91, [0, 0, 0, 0, 13, 13, 13, 13, 26, 26, 39, 39, 52, 52, 65, 65, 78, 78])]:
    p = n // 7
    b = {d: lib18.bad_at(B, d, A) & ~F0 for d in (7, p, n)}
    print('%s %s: signings outside sum 0 bad at 7: %d, at %d: %d, at %d: %d, bad at %d and not at 7: %d; classes modulo %d: %s (11 or 13 occupied classes would be needed for a live level)' % (name, B, 2 * int(b[7].sum()), p, 2 * int(b[p].sum()), n, 2 * int(b[n].sum()), n, 2 * int((b[n] & ~b[7]).sum()), p, lib18.classes(B, p)), flush=True)
for name, n, B in [
    ("the second report's multiset under (10,2,2,2,2)", 105, [7, 14, 15, 28, 30, 35, 35, 45, 49, 56, 60, 70, 70, 75, 77, 90, 91, 98]),
    ("the second report's multiset with 57604 that is not nine pairs", 2835, [558, 558, 646, 646, 1032, 1355, 1355, 1463, 1463, 1555, 1555, 1599, 1924, 1924, 2037, 2381, 2381, 2604]),
    ("the best of lift14.py (the third report's change 3)", 2835, [7, 7, 77, 77, 291, 291, 381, 381, 894, 894, 1407, 1407, 1443, 1443, 1500, 1500, 2610, 2610]),
    ("the third report's deep lift on Z_8505", 8505, [7, 7, 77, 77, 171, 171, 3285, 3285, 3546, 3546, 4185, 4185, 5922, 5922, 6273, 6273, 7299, 7299]),
    ("the family's multiset with 57594", 2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
    ("the third report's best for (10,4,4)", 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
    ("the third report's best for (8,6,4)", 2835, [453, 453, 672, 672, 961, 961, 1350, 1350, 1509, 1509, 1951, 1951, 2171, 2171, 2306, 2306, 2401, 2401]),
    ("the third report's (6,6,6) with 57604 from a start that left its split", 2835, [191, 191, 408, 408, 574, 574, 614, 614, 1411, 1411, 1438, 1438, 2022, 2022, 2115, 2115, 2252, 2252])]:
    o = parts(B, n)
    print('%s, on Z_%d %s: %s' % (name, n, B, ', '.join('%s %s' % (k, str(v).replace(' ', '')) for k, v in o.items())), flush=True)
