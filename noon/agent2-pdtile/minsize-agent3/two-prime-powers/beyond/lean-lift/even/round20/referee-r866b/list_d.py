# Referee's own (unrefereed): B one full group (4,4,4,4,4) at a level i of 5.  Then (see the report)
#   N'(X u Y) lies in P_XY u C, N'(X u Z) in P_XZ u C  (P = five equal class sums +-2 on the classes of B, C = the two
#   constant signings), and N'(Y u Z) = P_YZ.
# So T_X, T_Y, T_Z lie in sets that the three class vectors count; this lists the count for all triples of vectors.
import itertools
from list_c import p, FF, FC

rows = []
for kX in itertools.product(range(5), repeat=5):
    if sum(kX) != 8:
        continue
    for kY in itertools.product(*[range(5 - x) for x in kX]):
        if sum(kY) != 6:
            continue
        kZ = tuple(4 - x - y for x, y in zip(kX, kY))
        assert sum(kZ) == 6 and min(kZ) >= 0
        ffx = FF(kX, kY, kZ); fcx = FC(kX, kY); cfx = FC(kX, kZ)
        # the constants can only stand for a union whose N' is not inside P: always allowed here (upper bound)
        TX = ffx + fcx + cfx + 2
        TXnoc = ffx
        TY = FF(kY, kX, kZ) + FC(kY, kZ)
        TYnoc = FF(kY, kX, kZ)
        TZ = FF(kZ, kX, kY) + FC(kZ, kY)
        TZnoc = FF(kZ, kX, kY)
        rows.append((TX + TY + TZ, TX, TY, TZ, TXnoc + TYnoc + TZnoc, kX, kY, kZ))
print('triples of vectors with sum (4,4,4,4,4):', len(rows))
print('largest bound for |S\'| (with the constant signings allowed):', max(r[0] for r in rows))
print('largest bound without the constant signings (what a modulus 3*5^i alone can give):', max(r[4] for r in rows))
rows.sort(reverse=True)
seen = set()
print('bound, T_X, T_Y, T_Z, without constants, k_X, k_Y, k_Z (largest, up to the order of the classes)')
k = 0
for r in rows:
    key = tuple(sorted(zip(r[5], r[6], r[7])))
    if key in seen:
        continue
    seen.add(key)
    print(r)
    k += 1
    if k == 12:
        break

# both large (both unions orders of (4,4,2,2,2)) against the rest
def is_large(k1, k2):
    return tuple(sorted((a + b for a, b in zip(k1, k2)), reverse=True)) == (4, 4, 2, 2, 2)
both = [r for r in rows if is_large(r[5], r[6]) and is_large(r[5], r[7])]
rest = [r for r in rows if not (is_large(r[5], r[6]) and is_large(r[5], r[7]))]
print('both unions large:', len(both), 'triples, largest bound', max(r[0] for r in both), '; not both large:', len(rest), 'triples, largest bound', max(r[0] for r in rest), 'at', max(rest)[5:])
vals = sorted(set(r[0] for r in rows), reverse=True)
print('the values of the bound, largest first:', vals[:8])
