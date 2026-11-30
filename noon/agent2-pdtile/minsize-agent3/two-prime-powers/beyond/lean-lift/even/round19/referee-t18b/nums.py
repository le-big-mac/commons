# The numbers of Lemma 666's proof, of Lemma E666 and of Theorem M, recomputed.
import itertools
from math import comb
# Theorem M: |E|
E = sum(comb(6, (6 + s) // 2) ** 3 for s in (-6, -4, -2, 2, 4, 6))
print('|E| =', E, '; 7184 + 1248 + 552 =', 7184 + 1248 + 552, '; with sum 0 (', comb(18, 9), '):', comb(18, 9) + 7184 + 1248 + 552)
assert E == 7184 and comb(18, 9) == 48620 and 48620 + 8984 == 57604
# Lemma 666: the bound of the proof, from Lemma K6's entries alone, over ALL assignments of 3-splits and levels.
# type: (|O| max, |Z>=| max, kind) with kind 'exact' (bad only at v = j), 'above' (only v > j), None (O empty)
TYPES = {'(2,2,2)': (2, 8, 'exact'), '(4,1,1)': (2, 0, 'exact'), '(3,3)': (2, 2, 'above'), '(4,2)': (0, 12, None),
         '(5,1)': (0, 0, None), '(3,2,1)': (0, 0, None), '(6)': (0, 0, None)}


def bound(types, levels):
    tot = 0
    for r in (1, 2, 3):
        for S in itertools.combinations(range(3), r):
            if any(TYPES[types[t]][0] == 0 for t in S):
                continue
            # is there a v with v = j_t (exact), v > j_t (above) for all t in S ?
            ex = {levels[t] for t in S if TYPES[types[t]][2] == 'exact'}
            ab = [levels[t] for t in S if TYPES[types[t]][2] == 'above']
            if len(ex) > 1:
                continue
            if ex and any(a >= list(ex)[0] for a in ab):
                continue
            jstar = max(levels[t] for t in S)
            term = 1
            for t in range(3):
                if t in S:
                    term *= TYPES[types[t]][0]
                elif types[t] != '(6)' and levels[t] <= jstar:
                    term *= min(20, TYPES[types[t]][1])
                else:
                    term *= 20
            tot += term
    return tot


def proofbound(types, levels):
    """as the proof counts: z_t <= 8 for a class with O nonempty (2 for (3,3)), 20 for the others"""
    saved = dict(TYPES)
    TYPES['(4,1,1)'] = (2, 8, 'exact')
    for k in ('(4,2)', '(5,1)', '(3,2,1)', '(6)'):
        TYPES[k] = (0, 20, None)
    try:
        return bound(types, levels)
    finally:
        TYPES.clear()
        TYPES.update(saved)


U3 = ['(2,2,2)', '(4,1,1)', '(3,3)']
EXACT = ['(2,2,2)', '(4,1,1)']
cases = {
    '|U| = 1': [((a, '(4,2)', '(4,2)'), lv) for a in U3 for lv in itertools.product((1, 2, 3), repeat=3)],
    '|U| = 2': [((a, b, '(4,2)'), lv) for a in U3 for b in U3 for lv in itertools.product((1, 2, 3), repeat=3)],
    '|U| = 3, j1<j2<j3, K1 and K2 exact': [((a, b, c), (1, 2, 3)) for a in EXACT for b in EXACT for c in U3],
    '|U| = 3, j1<j2<j3, K1 of 3-split (3,3)': [(('(3,3)', b, c), (1, 2, 3)) for b in U3 for c in U3],
    '|U| = 3, j1<j2<j3, K1 exact, K2 (3,3)': [((a, '(3,3)', c), (1, 2, 3)) for a in EXACT for c in U3],
    '|U| = 3, j1 = j2': [((a, b, c), lv) for a in U3 for b in U3 for c in U3 for lv in ((1, 1, 1), (1, 1, 2))],
    '|U| = 3, j1 < j2 = j3': [((a, b, c), (1, 2, 2)) for a in U3 for b in U3 for c in U3],
}
allmax = 0
for name, lst in cases.items():
    pb = max(proofbound(t, lv) for t, lv in lst)
    kb = max(bound(t, lv) for t, lv in lst)
    arg = sorted({t for t, lv in lst if bound(t, lv) == kb})
    print('  ', name, ': as the proof counts', pb, '; with the entries of Lemma K6', kb, 'at' if kb == 1248 else '', arg if kb == 1248 else '')
    allmax = max(allmax, pb)
print('largest over the cases:', allmax)
assert allmax == 1248
# every assignment of 3-splits and levels (levels 1..3, ties allowed), with the entries of Lemma K6
full = max(bound(t, lv) for t in itertools.product(TYPES, repeat=3) for lv in itertools.product((1, 2, 3), repeat=3))
print('largest over all assignments of 3-splits and levels, with the entries of Lemma K6:', full)
assert full == 1248
# Lemma E666
print('(1): 3*8*8/2 =', 3 * 64 // 2, '; one n_c zero: 8*8/2 =', 32, '; (8,6,6):', (48 + 48 + 36) // 2, '; (8,8,6):', (64 + 48 + 48) // 2, '; (6,6,6):', 3 * 36 // 2)
sums = [8 + 544, 32 + 512, 66 + 482, 66 + 480, 66 + 484, 96 + 288, 96 + 168 + 254 + 26 + 8]
print('(7): sums', sums)
assert sums == [552, 544, 548, 546, 550, 384, 552]
print('the referee\'s sharpening of the last case: max(80 + 456, 96 + 288) =', max(80 + 456, 96 + 288))
