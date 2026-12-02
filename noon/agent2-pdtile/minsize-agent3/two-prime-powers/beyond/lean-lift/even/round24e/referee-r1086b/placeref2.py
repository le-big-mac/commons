# Referee: the table of Lemma S1086 (d) with the pieces SX <= 7280 and SY <= 6390 also for a union that lies in one
# class of B (the dichotomy of U16 / N14 applied to the union at its OWN level: the referee's remark, R1084's S1084+ one size up)
import placeref as pr
def bounds2(kX, kY, kZ):
    SX, SY, SZ, a, b = pr.bounds(kX, kY, kZ)
    if a == 'inclass': SX = max(96 * 70, 7280)
    if b == 'inclass': SY = max(22 * 252, 6390)
    return SX, SY, SZ, a, b
rowmax = 0; out = {}
for L, nb in zip(pr.LISTS, pr.N24B):
    best = (-1,)
    for kZ in pr.vecs(6, L):
        rest = tuple(u - v for u, v in zip(L, kZ))
        for kY in pr.vecs(8, rest):
            kX = tuple(u - v for u, v in zip(rest, kY))
            SX, SY, SZ, a, b = bounds2(kX, kY, kZ)
            if SX + SY + SZ > best[0]: best = (SX + SY + SZ, SX, SY, SZ, a, b, kX, kY, kZ)
    row = 393840 + 61472 + best[0] + nb; rowmax = max(rowmax, row)
    print(L, 'largest', best[0], '=', best[1], '+', best[2], '+', best[3], best[4], best[5], 'at', best[6:], 'row', row, 'spare', 501954 - row)
print('heavy: row at most', rowmax, 'spare', 501954 - rowmax)
print('every B: S\' <= 7280 + 6390 + 2312 =', 7280 + 6390 + 2312, '; not heavy:', 393840 + 61472 + 15982 + 17440, '; with 60176:', 393840 + 60176 + 15982 + 17440)
