# Referee: all 144 moves of one element's residue modulo 7 from the best multiset on Z_8505 (the text's part 3 (6), d2), by my counter
import sys, time
from cnt_ref import analyse
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms):
        M = n // m; x += r * M * pow(M, -1, m)
    return x % n
best = [x for x in [978, 3165, 3189, 3402, 3648, 5112, 5850, 8319] for _ in (0, 1)] + [3646]*4 + [8021]*4
seen = {}; nm = 0; t0 = time.time()
for e in range(24):
    for r in range(7):
        if r == best[e] % 7: continue
        B = list(best); B[e] = crt([best[e] % 243, best[e] % 5, r], [243, 5, 7])
        res = analyse(B, 8505); nm += 1
        key = (res['out'], res['E'], res['SpN'], res['IIIo'], res['Np'], res['cover_ok'])
        seen[key] = seen.get(key, 0) + 1
print('moves counted: %d; (outside sum 0, E, S\' outside N\', III outside N\', N\', cover) with the number of moves: %s; seconds %.0f' % (nm, sorted(seen.items()), time.time() - t0))
