# Referee's recomputation of the constants of Lemma S1084, Lemma S1084+, Theorem R1084 and Remark L.
from math import comb
import itertools

def M(r):
    return comb(r, r // 2)

assert 2 ** 22 == 4194304 and comb(22, 11) == 705432 and 836930 - 705432 == 131498
print('C(22,11) =', comb(22, 11), '; 836930 - 705432 =', 836930 - 705432)

# |E| by the formula of (R4) and by enumeration of the sums
E = sum(comb(10, (10 + s) // 2) * comb(8, (8 + s) // 2) * comb(4, (4 + s) // 2) for s in (-4, -2, 2, 4))
E2 = 0
for a in range(11):
    for b in range(9):
        for c in range(5):
            if 2 * a - 10 == 2 * b - 8 == 2 * c - 4 != 0:
                E2 += comb(10, a) * comb(8, b) * comb(4, c)
assert E == E2 == 100800
print('|E| =', E, '=', '2 * (210*56*4 + 120*28*1) =', 2 * (210 * 56 * 4 + 120 * 28))

# T20's (R4) and Remark R4' as they stand, for the sizes (10, 8, 4); NP from T20's "Given"
NP = {2: 0, 4: 0, 6: 0, 8: 0, 10: 2, 12: 8, 14: 34, 16: 136, 18: 544}
sz = {'X': 10, 'Y': 8, 'Z': 4}
t, u = {}, {}
for C in 'XYZ':
    A, B = [c for c in 'XYZ' if c != C]
    t[C] = NP[sz[C] + sz[A]] * NP[sz[C] + sz[B]] // 2
    u[C] = min(t[C], NP[sz[C] + sz[A]] * M(sz[B]), NP[sz[C] + sz[B]] * M(sz[A]))
    print(f'   class {C}: t = {t[C]}; u = min({t[C]}, {NP[sz[C] + sz[A]]}*{M(sz[B])} = {NP[sz[C] + sz[A]] * M(sz[B])}, '
          f'{NP[sz[C] + sz[B]]}*{M(sz[A])} = {NP[sz[C] + sz[B]] * M(sz[A])}) = {u[C]}')
r4 = min(t['X'] + t['Y'] + t['Z'], u['X'] + u['Y'] + u['Z'] + min(t.values()))
r4p = {C: t[C] + sum(u[c] for c in 'XYZ' if c != C) for C in 'XYZ'}
print('(R4) as it stands:', r4, '; Remark R4\' by the class C whose t is taken:', r4p, '; its minimum', min(r4p.values()))
assert min(r4p.values()) == 4532 and r4p['Z'] == 136 + 2380 + 2016 and (t['Z'], u['X'], u['Y']) == (136, 2380, 2016)

# Lemma S1084
assert 34 * 4 == 136 and 34 * comb(8, 4) == 2380 and 8 * comb(10, 6) == 1680 and 6 * comb(10, 5) == 1512
assert 136 + 2380 + 1680 == 4196 and 8 * 252 == 2016 and 136 + 2380 + 2016 == 4532
# the step: sigma(Y) - sigma(Z) = +-10 with |sigma(Y)| <= 8, |sigma(Z)| <= 4, both even
sol = [(a, b) for a in range(-8, 9, 2) for b in range(-4, 5, 2) if abs(a - b) == 10]
print('sigma(Y) - sigma(Z) = +-10:', sol, '; sigma(Z) = 0 among them:', any(b == 0 for a, b in sol),
      '; the largest C(10, (10 + sigma(Z))/2):', max(comb(10, (10 + b) // 2) for a, b in sol))
# every even nonzero multiple of 5 of absolute value at most 12
assert [s for s in range(-12, 13, 2) if s % 5 == 0 and s != 0] == [-10, 10]

# Lemma S1084+: the weights, by enumeration of the signings (not by the formula)
def w(tau):
    return comb(8, (8 + tau) // 2)
assert (w(0), w(2), w(4)) == (70, 56, 28)
def weight(classes, Zset):
    # classes: list of lists of positions (a full group, all of A); signings with five equal sums 2u, u = +1 only
    n = sum(len(c) for c in classes)
    tot = 0
    cnt = 0
    choices = []
    for c in classes:
        k = (len(c) - 2) // 2          # number of signs -u in the class
        choices.append([set(x) for x in itertools.combinations(c, k)])
    for pick in itertools.product(*choices):
        minus = set().union(*pick)
        tau = -sum((-1 if z in minus else 1) for z in Zset)
        tot += w(tau)
        cnt += 1
    return cnt, tot
cl = [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9], [10, 11], [12, 13]]
tab = {}
for p in range(5):
    for q in range(5 - p):
        rest = 4 - p - q
        Zs = cl[0][:p] + cl[1][:q] + [8, 9, 10, 11, 12, 13][:rest]
        cnt, wt = weight(cl, Zs)
        assert cnt == 16 and wt == 448 + 112 * (p + q) - 14 * p * q, (p, q, wt)
        tab[(p, q)] = wt
print('(4,4,2,2,2), each u, by (p, q):', tab, '; largest', max(tab.values()), 'at', [k for k, v in tab.items() if v == max(tab.values())])
cl6 = [[0, 1, 2, 3, 4, 5], [6, 7], [8, 9], [10, 11], [12, 13]]
tab6 = []
for p in range(5):
    Zs = cl6[0][:p] + [6, 7, 8, 9][:4 - p]
    cnt, wt = weight(cl6, Zs)
    assert cnt == 15
    tab6.append(wt)
print('(6,2,2,2,2), each u, by p = 0..4:', tab6)
assert tab6 == [420, 560, 686, 798, 896] and max(tab.values()) == 896
assert 30 * 70 == 2100 and 56 + 2 * 896 == 1848 and 56 + 20 * 70 == 1456 and 22 * 70 == 1540
assert 136 + 2100 + 1680 == 3916 and 136 + 1848 + 1680 == 3664
# what R1064's Lemma B+ would give here (N_7c and N_7x exclude each other): N_5 empty: max(2*28, 26*70) + 2*70
print('with N_7c and N_7x excluding each other (R1064\'s Lemma B+): N_5 empty:', max(2 * 28, 26 * 70) + 2 * 70,
      '; then |S\'| <=', 136 + max(max(2 * 28, 26 * 70) + 2 * 70, 1848, 1456) + 1680)

# the theorem and its variants
row = 100800 + 17952 + 4196 + 8206
print('the row:', row, '=', 131498, '-', 131498 - row, '; in all', 705432 + row)
assert row == 131154 and 131498 - row == 344 and 705432 + row == 836586
v1 = 100800 + 17952 + 4532 + 8206
assert v1 == 131490 and 131498 - v1 == 8
assert 100800 + 17592 + 4196 + 8206 == 130794
assert 100800 + 17952 + 3916 + 8206 == 130874 and 131498 - 130874 == 624
assert 100800 + 17952 + 3664 + 8206 == 130622
assert 100800 + 4532 + 21024 + 8206 == 134562 and 6 * 3504 == 21024 and 6 * 2992 == 17952 and 6 * 2932 == 17592
assert (252 + 40) * (70 + 8) * 6 - 252 * 70 * 6 == 30816
assert 131498 - 100800 - 17952 - 4196 == 8550
print('(V1)', v1, '(8 below); (V2) 130794; (V4) 130874 and 130622; closed while N\' <= 8550; by the Rules with P108: 134562; (R2): 30816')
# Remark L
assert 100800 + 17592 + 1800 + 6848 == 127040 and 705432 + 127040 == 832472 and 832472 + 2 == 832474
assert 100800 + 17592 + 288 + 8204 == 126884 and 705432 + 126884 == 832316
assert 1800 + 6848 == 8648 and 288 + 8206 == 8494 and 288 + 8204 == 8492 and 4196 + 8206 == 12402 and 3664 + 8206 == 11870
assert 836586 - 832474 == 4112
print('Remark L: the sums hold; 836586 - 832474 =', 836586 - 832474, '; like with like: 8648 against 8492 on Z_8505, 8650 against 8494 on Z_93555')
print('all assertions of arith.py hold')
