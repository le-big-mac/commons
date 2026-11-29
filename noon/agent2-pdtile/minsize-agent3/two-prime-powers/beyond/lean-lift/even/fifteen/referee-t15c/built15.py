"""Referee's built multisets for single rows of Lemma S (N, II, III counted from the definition, against the row)."""
import sys, json
from collections import Counter
from refcount import Eng, analyse, split3
from rows26 import ROWS
eng = Eng(15, 7)
def crt(rs, ms):
    n = 1
    for m in ms: n *= m
    x = 0
    for r, m in zip(rs, ms): Mq = n // m; x += r * Mq * pow(Mq, -1, m)
    return x % n
def report(name, B, n):
    sp, N, II, III, tot, ok, bv = analyse(eng, B, n); row = ROWS.get(sp)
    print(name, '| modulus', n, '| split', sp, '| N', N, 'II', II, 'III', III, 'total', tot, '| row', row[:4] if row else 'main case', '| within the row:', (row is None) or (N <= row[0] and II <= row[1] and III <= row[2] and tot <= row[3]), '| Lemma T first case', ok)
    print('    multiset:', B); print('    by divisor:', {d: 2 * int(v.sum()) for d, v in bv.items() if v.any()})
# D1: (9,5,1); C_9 + u has (2,2,2,2,2) modulo 5, C_5 + u lie in one class modulo 5
B = [crt((0, r), (3, 5)) for r in (0, 1, 1, 2, 2, 3, 3, 4, 4)] + [crt((1, 0), (3, 5))] * 5 + [crt((2, 0), (3, 5))]
report('D1 (9,5,1), built for II = 2540', B, 15)
# D1b: the same with 7: the nine of C_9 one class modulo 7, the six others six further classes: heavy at 7
B = [crt((0, r, 0), (3, 5, 7)) for r in (0, 1, 1, 2, 2, 3, 3, 4, 4)] + [crt((1, 0, k), (3, 5, 7)) for k in (1, 2, 3, 4, 5)] + [crt((2, 0, 6), (3, 5, 7))]
report('D1b (9,5,1), II = 2540 and heavy at 7', B, 105)
# D2: (11,3,1); C_11 + u has (4,2,2,2,2) modulo 5 (u in the class of four), C_3 + u in one class modulo 5
B = [crt((0, r), (3, 5)) for r in (0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4)] + [crt((1, 0), (3, 5))] * 3 + [crt((2, 0), (3, 5))]
report('D2 (11,3,1), built for II = 2796, u in the class of four', B, 15)
B = [crt((0, r), (3, 5)) for r in (0, 0, 0, 0, 1, 2, 2, 3, 3, 4, 4)] + [crt((1, 1), (3, 5))] * 3 + [crt((2, 1), (3, 5))]
report('D2b (11,3,1), built for II = 2796, u in a class of two', B, 15)
# D3: (13,2); C_13 = the multiset with 1260 of T13's brief, moved into one class modulo 3 with (11,1,1) modulo 9;
#     the two others equal to each other, in the large class of 5, 7, 11 and in the class of one element modulo 13
T13 = [0, 11935, 8855, 13146, 12432, 11718, 11004, 6000, 10005, 14010, 3000, 7005, 11010]
big = {p: Counter(x % p for x in T13).most_common(1)[0][0] for p in (5, 7, 11)}
for variant in ('pair congruent modulo 9', 'pair apart modulo 9'):
    C = [crt((3 * (x % 3), x % 5, x % 7, x % 11, x % 13), (9, 5, 7, 11, 13)) for x in T13]
    for which13 in (T13[0] % 13,):
        u1 = crt((1, big[5], big[7], big[11], which13), (9, 5, 7, 11, 13)); u2 = u1 if variant.startswith('pair congruent') else crt((4, big[5], big[7], big[11], which13), (9, 5, 7, 11, 13))
        report('D3 (13,2), everything aligned, ' + variant, C + [u1, u2], 45045)
# D4: the residues prime to 3 of the brief's multiset (N = 1202), 3-splits (15), (14,1), (12,2,1), (7,7,1)
BRIEF = [12090, 6930, 8010, 12015, 9156, 8442, 9730, 1008, 8250, 4914, 8160, 9240, 10010, 14805, 12375]
for name, cls in (('(15)', [0] * 15), ('(14,1)', [0] * 14 + [1]), ('(12,2,1)', [0] * 12 + [1, 1, 2]), ('(7,7,1)', [0] * 7 + [1] * 7 + [2]), ('(7,7,1) other order', [0, 1] * 7 + [2])):
    B = [crt((c, x % 5005), (3, 5005)) for c, x in zip(cls, BRIEF)]
    report('D4 ' + name + ' with the residues prime to 3 of the multiset with 4654', B, 15015)
# D5: (11,3,1) from the multiset with 4654: residues prime to 3 kept; C_3 = three of the five elements that lie in the
#     large class of 5 AND in the large class of 7, u = a fourth of them, the eleven others one class modulo 3
c5 = Counter(x % 5 for x in BRIEF).most_common(1)[0][0]; c7 = Counter(x % 7 for x in BRIEF).most_common(1)[0][0]
both = [i for i, x in enumerate(BRIEF) if x % 5 == c5 and x % 7 == c7]; print('elements in both large classes:', both)
from itertools import combinations
seen = Counter()
for four in combinations(both, 4):
    for u in four:
        cls = [0] * 15
        for i in four: cls[i] = 1
        cls[u] = 2
        B = [crt((c, x % 5005), (3, 5005)) for c, x in zip(cls, BRIEF)]
        sp, N, II, III, tot, ok, bv = analyse(eng, B, 15015); seen[(sp, N, II, III, tot)] += 1; last = B
for k, v in seen.items(): print('D5 (11,3,1) from the multiset with 4654: (split, N, II, III, total) =', k, 'in', v, 'of the choices')
report('D5, one of them', last, 15015)
