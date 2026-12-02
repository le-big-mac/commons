"""The six multisets of Statement 11, counted with the referee's own counter (rz_lib.py)."""
import time
from rz_lib import analyse, divisors
import numpy as np

MS = [
 ('(i) Fact 8 (b) with (8,4,4,4)', 2835, [132, 132, 220, 316, 515, 515, 640, 868, 915, 988, 1045, 1118, 1118, 1131, 1131, 1717, 1910, 1910, 2422, 2616]),
 ('(ii) Fact 8 (b) with (10,4,4,2)', 2835, [16, 132, 220, 515, 515, 640, 915, 915, 1045, 1118, 1118, 1131, 1131, 1266, 1450, 1910, 1910, 2002, 2122, 2422]),
 ('(iii) (10,4,3,3), D = (2,2,2,2,2) modulo 25', 14175, [60, 626, 1560, 2327, 2625, 2970, 4005, 6501, 7230, 8202, 8295, 8565, 8640, 9603, 9603, 9675, 11103, 11103, 12001, 13702]),
 ('(iv) (10,4,3,3), D = (1^5),(1^5) modulo 125', 70875, [626, 6501, 11130, 12001, 16502, 19980, 21405, 22377, 25575, 27877, 30975, 38025, 48330, 52128, 52128, 53628, 53628, 53925, 63930, 66375]),
 ('(v) D = (6,1,1,1,1) modulo 25, Z_525', 525, [52, 75, 105, 126, 150, 210, 225, 227, 300, 301, 315, 375, 402, 420, 450, 453, 453, 453, 453, 476]),
 ('(vi) record20', 2835, [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]),
]

for name, n, B in MS:
    t0 = time.time()
    try:
        r = analyse(B, n, 1)
    except AssertionError as ex:
        # (vi) does not satisfy (H10): count without the structure at 5
        from rz_lib import Counter, vp
        ct = Counter(B, n)
        a3 = vp(n, 3)
        es = divisors(n // 3 ** a3)
        Z = np.zeros(1 << 20, dtype=bool)
        for e in es:
            mask = 0
            for d in divisors(e):
                mask |= 1 << ct.bit[d]
            nodiv = (ct.bad & np.uint64(mask)) == 0
            for j in range(1, a3 + 1):
                Z |= ct.has(3 ** j * e) & nodiv
        print(name, 'n =', n, '(H10) does not hold;', '|Z| =', int(Z.sum()), '; %ds' % (time.time() - t0), flush=True)
        continue
    wit = {}
    for (s, sums, wits, isE) in r['info']:
        for e in wits:
            wit[(e, 'E' if isE else 'new')] = wit.get((e, 'E' if isE else 'new'), 0) + 1
    print(name, 'n =', n, 'split', r['split'], 'sizes modulo 5', r['sizes5'], 'structure', r['struct'],
          '|Z| =', r['Z'], 'E =', r['E'], '|Z_III| =', r['ZIII'], '|Y| =', r['Y'], '|Y_E| =', r['YE'],
          '|Y_new| =', r['Ynew'], 'mixed', r['mixed'], 'witness e of Y by kind', sorted(wit.items()),
          'violations', r['viol'], '; %ds' % (time.time() - t0), flush=True)
