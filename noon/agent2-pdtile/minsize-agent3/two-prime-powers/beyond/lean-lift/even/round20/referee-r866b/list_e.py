# Referee's own (unrefereed): the lists again with Claim K of my report (a signing of T_X cannot have one part in P and the
# other constant): |T_X| <= FF + 2 when both unions are large; under (4,4,4,4,4) also |T_Y| <= FF(k_Y; k_X, k_Z), |T_Z| alike.
import itertools
from list_c import p, FF, FC, A_LIST, N5, NBH, NB, triples, canon
from list_c2 import max_restr

T = triples()
cls = {}
for kX, kY, kZ, a, a2 in T:
    cls.setdefault(canon(kX, kY, kZ), (kX, kY, kZ, a, a2))
rows = []
for key, (kX, kY, kZ, a, a2) in sorted(cls.items()):
    sa = tuple(sorted(a, reverse=True)); sa2 = tuple(sorted(a2, reverse=True))
    nXY = N5[sa] + 2; nXZ = N5[sa2] + 2
    ff = FF(kX, kY, kZ)
    new = ff + 2 + min(4 * nXY, 8 * max_restr(kY, kX)) + min(4 * nXZ, 8 * max_restr(kZ, kX))
    s = tuple(sorted((x + y + z for x, y, z in zip(kX, kY, kZ)), reverse=True))
    rows.append((new, s, ff, (kX, kY, kZ)))
print('both large, 133 classes: largest bound FF + 2 + min(4 n_XY, 8 b_Y) + min(4 n_XZ, 8 b_Z):', max(r[0] for r in rows))
bys = {}
for r in rows:
    if r[0] > bys.get(r[1], (0,))[0]:
        bys[r[1]] = r
print('s | bound | FF | bound + 2178 | bound + NB(s) | triple')
for s, r in sorted(bys.items(), key=lambda kv: -kv[1][0]):
    print('  ', s, r[0], r[2], r[0] + 2178, r[0] + NB(s), r[3])
print('largest bound + 2178:', max(r[0] for r in rows) + 2178, ' largest bound + NB(s):', max(r[0] + NB(r[1]) for r in rows),
      ' largest bound + NB(s) over s other than (4,4,4,4,4):', max(r[0] + NB(r[1]) for r in rows if r[1] != (4, 4, 4, 4, 4)))
# (4,4,4,4,4): all triples of vectors
best = []
for kX in itertools.product(range(5), repeat=5):
    if sum(kX) != 8:
        continue
    for kY in itertools.product(*[range(5 - x) for x in kX]):
        if sum(kY) != 6:
            continue
        kZ = tuple(4 - x - y for x, y in zip(kX, kY))
        fx, fy, fz = FF(kX, kY, kZ), FF(kY, kX, kZ), FF(kZ, kX, kY)
        best.append((fx + 2 + fy + fz, fx, fy, fz, kX, kY, kZ))
best.sort(reverse=True)
vals = sorted(set(b[0] for b in best), reverse=True)
print('(4,4,4,4,4), all', len(best), 'triples: largest FF_X + 2 + FF_Y + FF_Z:', best[0][0], 'at', best[0][1:], '; the values:', vals[:6])
top = set(tuple(sorted(zip(b[4], b[5], b[6]))) for b in best if b[0] == best[0][0])
print('classes of triples (up to the order of the five classes) with the largest value:', len(top))
