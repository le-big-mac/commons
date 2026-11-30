"""R866: the whole row on moduli with a deep 3-tree: multisets of twenty elements with 3-split (8,6,6), built from a
3-tree for each class and a structure of 5 and of 7; exact pieces (pieces.py, from the bad sets by divisor).
Asserted: E = 27232; |III \\ F_0| <= 4544; |S'| + |N'(B)| <= 2652; bad signings outside F_0 <= 34428.
usage: test_row.py SEED SECONDS"""
import sys, time, random
from collections import Counter
import pieces
seed, secs = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed)
T8 = [[0, 0, 0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 1, 1], [0, 0, 3, 3, 6, 6, 1, 1], [0, 0, 0, 0, 3, 3, 1, 1], [0, 3, 6, 1, 4, 7, 2, 2], [0, 0, 0, 0, 0, 0, 1, 2],
      [0, 0, 0, 3, 6, 1, 4, 7], [0, 0, 3, 3, 1, 1, 2, 2], [0, 0, 9, 9, 1, 1, 2, 2], [0, 0, 0, 0, 0, 0, 0, 0]]
T6 = [[0, 0, 1, 1, 2, 2], [0, 0, 0, 0, 1, 2], [0, 3, 6, 1, 4, 7], [0, 0, 0, 0, 1, 1], [0, 0, 0, 0, 0, 0], [0, 0, 3, 3, 6, 6]]
S5 = [[0] * 4 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 4, [0] * 6 + [1] * 4 + [2] * 4 + [3] * 4 + [4] * 2, [0] * 6 + [1] * 6 + [2] * 4 + [3] * 2 + [4] * 2,
      [0] * 8 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2, [0] * 12 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2, [0] * 10 + [1] * 4 + [2] * 2 + [3] * 2 + [4] * 2]
S7 = [[0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2 + [5] * 2 + [6] * 2, [0] * 6 + [1] * 4 + [2] * 2 + [3] * 2 + [4] * 2 + [5] * 2 + [6] * 2, [0] * 20]
def crt(res, mods, n):
    b = 0
    for a, mi in zip(res, mods):
        M = n // mi; b += a * M * pow(M, -1, mi)
    return b % n
st = Counter(); mx = Counter(); t0 = time.time(); nB = 0; bestB = None
while time.time() - t0 < secs:
    a3 = rng.choice([4, 4, 5, 3]); m = rng.choice([35, 35, 5, 7, 1]); n = 3 ** a3 * m
    cls = []
    for r, T in ((0, T8), (1, T6), (2, T6)):
        sh = rng.choice(T); k = rng.randrange(0, a3 - 2) if a3 > 2 else 0; c = rng.randrange(3 ** (a3 - 1))
        cls.append([(r + 3 * ((x * 3 ** k + c) % 3 ** (a3 - 1))) % 3 ** a3 for x in sh])
    t3 = cls[0] + cls[1] + cls[2]
    pairs = rng.random() < 0.7
    order = list(range(10)) if pairs else list(range(20)); rng.shuffle(order)
    s5 = rng.choice(S5) if rng.random() < 0.85 else [rng.randrange(5) for _ in range(20)]
    s7 = rng.choice(S7) if rng.random() < 0.85 else [rng.randrange(7) for _ in range(20)]
    if pairs:   # the elements 2q, 2q+1 of t3 are kept equal where the tree has them equal: give both the same classes modulo 5 and 7
        x5 = [0] * 20; x7 = [0] * 20; o7 = list(range(10)); rng.shuffle(o7)
        for q in range(10): x5[2 * q] = x5[2 * q + 1] = s5[2 * order[q]]; x7[2 * q] = x7[2 * q + 1] = s7[2 * o7[q]]
    else:
        x5 = [s5[order[q]] for q in range(20)]; o7 = list(range(20)); rng.shuffle(o7); x7 = [s7[o7[q]] for q in range(20)]
    B = []
    for q in range(20):
        res, mods = [t3[q]], [3 ** a3]
        if m % 5 == 0: res.append(x5[q]); mods.append(5)
        if m % 7 == 0: res.append(x7[q]); mods.append(7)
        B.append(crt(res, mods, n))
    r = pieces.pieces(B, n); nB += 1
    assert r['classes'] == (8, 6, 6) and r['E'] == 27232
    assert r['III'] <= 4544, ('III above 4544', B, n, r)
    assert r['Sp'] + r['Np'] <= 2652, ('the trade fails', B, n, r)
    assert r['outside'] <= 34428, ('the row fails', B, n, r)
    for k in ('III', 'Sp', 'Np', 'outside', 'total'): mx[k] = max(mx[k], r[k])
    mx['Sp + Np'] = max(mx['Sp + Np'], r['Sp'] + r['Np']); st['III = 4544'] += r['III'] == 4544
    if r['total'] == mx['total']: bestB = (r['total'], n, sorted(B), {k: r[k] for k in ('E', 'Sp', 'III', 'Np')})
print('seed %d, %.0f seconds: multisets %d; every assertion held' % (seed, time.time() - t0, nB))
print('   largest values met:', sorted(mx.items())); print('   multisets with III = 4544: %d' % st['III = 4544'])
print('   a multiset with the largest count: %d on Z_%d: %s %s' % bestB)
