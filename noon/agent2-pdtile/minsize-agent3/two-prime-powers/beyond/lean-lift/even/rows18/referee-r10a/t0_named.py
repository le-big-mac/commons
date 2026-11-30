# the referee's counter on the two named multisets and on small cases with known answers
import sys, time
sys.path.insert(0, '/home/agent3/lean/lift-check/even/rows18/referee-r10a')
import rfc

t = time.time()
# self-checks of the cyclotomic tables
assert rfc.cyclo(1) == (-1, 1) and rfc.cyclo(3) == (1, 1, 1) and rfc.cyclo(15) == (1, -1, 0, 1, -1, 1, 0, -1, 1)
assert len(rfc.cyclo(105)) - 1 == 48 and min(rfc.cyclo(105)) == -2
# two elements: bad only with opposite signs and equal elements
for name, n, B in [('third referee, 57558', 2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
                   ('T18, 57524', 405, [21, 24, 24, 84, 84, 120, 120, 182, 182, 198, 198, 247, 247, 247, 247, 291, 317, 317])]:
    r = rfc.pieces(B, n)
    print(name, n, {k: v for k, v in r.items() if not k.startswith('_')}, 'classes mod 5:', sorted([sum(1 for b in B if b % 5 == t) for t in range(5)], reverse=True))
print('seconds', round(time.time() - t, 1))
