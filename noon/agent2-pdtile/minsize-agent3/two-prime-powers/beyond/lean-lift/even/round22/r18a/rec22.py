"""R18a: the record of twenty-two elements and the record of twenty, by lib22.pieces (exact)."""
import sys, time
import lib22
t0 = time.time()
pairs = [19483, 38207, 44540, 60401, 65930, 67814, 70931, 73805, 82098, 91979, 93047]
B = sorted(pairs + pairs)
r = lib22.pieces(B, 93555)
print(lib22.line(r)); print({k: v for k, v in r.items() if k != 'B'})
assert r['total'] == 836930 and r['T'] == 87516 and r['S'] == 2048 and r['W'] == 33728 and r['Np'] == 8206 and r['cover_ok'] and r['disjoint']
assert r['XW'] == 8432 and r['Z'] == 8432
B20 = [36, 36, 59, 59, 60, 60, 94, 94, 357, 357, 993, 993, 1836, 1836, 1965, 1965, 2232, 2232, 2598, 2598]
r = lib22.pieces(B20, 2835)
print(lib22.line(r))
assert r['total'] == 219190 and r['T'] == 22880 and r['S'] == 544 and r['W'] == 8832 and r['Np'] == 2178
print('ok %.1f s' % (time.time() - t0))
