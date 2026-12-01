"""R18a, after the reports: namedB.py with the checker chk22b.py and the assertion of Remark W22' (the pairs here are pairs of equal elements).
Multisets of twenty-two elements built on a NAMED class of eighteen (the best known multisets of eighteen
elements with first split (14,2,2), (10,4,4), (8,6,4), (6,6,6), from R14a/T18, R10, R8 and this folder): B = 3*C together
with a pair p, p in the class 1 modulo 3 and a pair q, q in the class 2 modulo 3, the residues of p and q modulo the
part m of the modulus prime to 3 running through a grid (all classes modulo 5, three classes modulo 7; a sample if the
grid is large).  Every B is counted exactly and held against every assertion of chk22.check.
usage: namedB.py NAME SECONDS [MAXCOUNT]"""
import sys, time, random
import lib22
import chk22b as chk22

NAMED = {
 'c1422': (2835, [244, 244, 252, 252, 651, 651, 1215, 1215, 1647, 1647, 1755, 1755, 1784, 1784, 2598, 2598, 2691, 2691]),
 'c1044': (2835, [66, 66, 443, 443, 928, 928, 1170, 1170, 1272, 1272, 1560, 1560, 1738, 1738, 2184, 2184, 2468, 2468]),
 'c864': (4725, [235, 235, 955, 955, 1595, 1595, 1675, 1675, 1701, 1701, 2703, 2703, 3354, 3354, 3402, 3402, 3890, 3890]),
 'c666': (2835, [648, 648, 489, 489, 2112, 2112, 1297, 1297, 820, 820, 424, 424, 1298, 1298, 596, 596, 380, 380]),
 'c8468': (1215, [71, 137, 176, 218, 260, 260, 320, 320, 368, 464, 557, 662, 704, 785, 785, 854, 866, 1193]),
 'c8330': (8505, [5103, 5103, 981, 981, 5364, 5364, 5106, 5106, 5352, 5352, 4618, 4618, 244, 244, 7292, 7292, 8021, 8021]),
 'c1044b': (525, [85, 85, 102, 102, 140, 140, 276, 276, 279, 279, 280, 280, 450, 450, 453, 453, 470, 470]),
}
name, budget = sys.argv[1], float(sys.argv[2])
maxcount = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
n, C = NAMED[name]
m = n
while m % 3 == 0: m //= 3
N = 3 * n
rng = random.Random(7)


def lift(res3, resm):
    """the element of Z_N that is res3 modulo 3^k (3^k = N/m) and resm modulo m"""
    M3 = N // m
    return (res3 * m * pow(m, -1, M3) + resm * M3 * pow(M3, -1, m)) % N


M3 = N // m
# residues modulo m to try for p and q: one residue modulo m for each class modulo 5 (or 25) crossed with three classes modulo 7
c7 = {}
for c in C: c7[(3 * c) % 7] = c7.get((3 * c) % 7, 0) + 1
big7 = max(c7, key=lambda r: c7[r]); small7 = min(c7, key=lambda r: c7[r]); empty7 = [r for r in range(7) if r not in c7]
r7s = [big7, small7] + empty7[:1]
p5 = 25 if m % 25 == 0 else 5
r5s = sorted({(3 * c) % p5 for c in C} | set(range(5)))
grid = []
for a in r5s:
    for b in r7s:
        x = [r for r in range(m) if r % p5 == a and r % 7 == b]
        if x: grid.append(x[0])
if m % 7: grid = list(range(m))        # a modulus without 7: every residue modulo m
pairs = [(a, b) for i, a in enumerate(grid) for b in grid[i:]]
rng.shuffle(pairs)
t0 = time.time(); done = 0; mx = {}; best = 0
for (a, b) in pairs[:maxcount]:
    if time.time() - t0 > budget: break
    p = lift(1, a); q = lift(2, b)
    B = [(3 * c) % N for c in C] + [p, p, q, q]
    j0, parts = lib22.split3(B)
    assert [len(x) for x in parts] == [18, 2, 2]
    r, tags = chk22.check(B, N, mx)
    # Remark W22' (pairs of equal elements): the signings counted in X_W are Bad(C) minus (F_0(C) u N'(C)) = Z(C) minus N'(C)
    assert r['XW'] == r['Zminus'] == r['Z'] - r['ZinNpC'] and r['W'] == 4 * r['XW'], r
    done += 1
    if r['out0'] > 131498: print('RECORD BEATEN', B, N)
    if r['out0'] >= best or done <= 2:
        best = max(best, r['out0'])
        print('%s %s splitC=%s c5=%s p,q mod %d: %d,%d' % (tags[0], lib22.line(r), r['splitC'], lib22.classes(B, 5), m, a, b), flush=True)
print('done %d multisets in %.0f s (grid of %d pairs); no assertion failed' % (done, time.time() - t0, len(pairs)))
for k in sorted(mx, key=str): print('   max', k, mx[k])
