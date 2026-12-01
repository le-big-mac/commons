# Referee: (1) the record by least divisor; (2) the author's two built multisets for the II columns of (R5), (R6);
# (3) a complete scan: X = 27 * (T16's best sixteen), Y = four equal elements, Z = two equal elements, all residues of Y and Z modulo 5 and 7
#     (Y = 1, Z = 2 modulo 729), first split (16,4,2) on Z_25515.
import sys, time
import numpy as np
from cnt import *
import t_rows
from t_rows import check, RECORD, crt, FAILS, STAT
from climb import outcount, X16, F0
mode = sys.argv[1]
if mode == 'least':
    n, B = RECORD
    seen = None; least = {}
    for d in divisors(n):
        M = bad_matrix(B, d)
        new = M if seen is None else (M & ~seen)
        c = int(new.sum())
        if c: least[d] = c
        seen = M if seen is None else (seen | M)
    print('the record by least divisor:', least, 'sum', sum(least.values()))
    check([0]*16 + [6, 12, 3, 9] + [10] + [5], 15, 'author V1 (R5)')
    check([6, 12] + [10]*15 + [13, 4] + [5, 8, 14], 15, 'author V2 (R6)')
elif mode == 'scan16':
    n = 25515; X = [27*x for x in X16]; t0 = time.time(); res = []
    for y5 in range(5):
        for z5 in range(5):
            for y7 in range(7):
                for z7 in range(7):
                    if (y5, z5) not in ((2, 3), (3, 2)) and (y7, z7) not in ((1, 2), (1, 0), (0, 1)): continue
                    y = crt([(729, 1), (5, y5), (7, y7)]); z = crt([(729, 2), (5, z5), (7, z7)])
                    B = X + [y]*4 + [z]*2
                    res.append((outcount(B, n), y5, z5, y7, z7, B))
    res.sort(key=lambda t: -t[0])
    print('scan16:', len(res), 'multisets in %.0f seconds; the five largest counts outside F_0 with (y mod 5, z mod 5, y mod 7, z mod 7):' % (time.time() - t0), [t[:5] for t in res[:5]])
    hist = {}
    for t in res: hist[t[0]] = hist.get(t[0], 0) + 1
    print('counts met, with the number of multisets:', sorted(hist.items(), reverse=True)[:12])
    for t in res[:2]: check(t[5], n, 'scan16 best')
    for t in res: assert t[0] <= 131166
elif mode == 'exact3':
    # the rows (22), (21,1), (19,2,1): the record reduced modulo 385 (prime to 3) and lifted to Z_1155 with chosen residues modulo 3
    n0, B0 = RECORD; R = [b % 385 for b in B0]
    r = pieces(R + [], 385); print('record modulo 385 on Z_385: split', r['split'], 'outside F_0', r['out'], "N'", r['NP'], 'II', r['IIall'], 'III', r['III'])
    assert r['split'] == (22,) and r['out'] == r['NP'] == 8206
    for sizes in ((21, 1), (19, 2, 1), (20, 1, 1), (20, 2), (18, 3, 1)):
        cls = [c for c, k in enumerate(sizes) for _ in range(k)]
        for rot in (0, 7):
            cc = cls[rot:] + cls[:rot]
            B = [crt([(3, c), (385, x)]) for c, x in zip(cc, R)]
            rr = check(B, 1155, 'lift of the record modulo 385, classes modulo 3 of sizes %s, rotation %d' % (sizes, rot), want=sizes)
            assert rr['NP'] == 8206
            if sizes in ((21, 1), (19, 2, 1)): assert rr['out'] == 8206 and rr['IIall'] == 0 and rr['III'] == 0
elif mode == 'l193':
    # the row (19,3): three times T19's best nineteen (65526 bad signings on Z_4849845) with a coset of order 3 in another class modulo 3
    B19 = [2152150, 4304300, 636636, 3435432, 1384383, 4183179, 2335620, 1458030, 76560, 3230010, 4430925, 1474830, 3053655, 3246810, 700245, 2550765, 2121480, 4708065, 3015375]
    n = 3*4849845; t0 = time.time()
    B = [3*x for x in B19] + [1, 1 + n//3, 1 + 2*(n//3)]
    check(B, n, 'three times the best nineteen with a coset of order 3 (%d divisors)' % len(divisors(n)), want=(19, 3))
    print('seconds %.0f' % (time.time() - t0))
print('FAILURES:', len(FAILS))
