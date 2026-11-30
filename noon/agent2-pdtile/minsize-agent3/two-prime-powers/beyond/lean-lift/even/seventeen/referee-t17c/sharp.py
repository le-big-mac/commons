"""Referee's arithmetic for part E of the report: rows that follow from the quoted lemmas as they stand."""
from math import comb
from rowtest import cols, SPLITS, nu, nup, b
row = {s: sum(cols(s)[:3]) for s in SPLITS if s != (15, 1, 1)}
print('largest rows of Lemma S17:', sorted(((v, s) for s, v in row.items()), reverse=True)[:6])
NH, NN = 4448, 3796           # Lemma B17: heavy at 5; not heavy at 5
def M(a, bb, c): return sum(comb(a, (a + t) // 2) * comb(bb, (bb + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
for v14, name in ((30, "Lemma N14: N' <= 30 if N_5 is empty"), (22, "Remark N14': N' <= 22 if N_5 is empty")):
    new = dict(row)
    h = NH + 3 * (3432 + v14); nh = NN + cols((13, 3, 1))[1]; new[(13, 3, 1)] = max(h, nh); print(name, ': (13,3,1): heavy at 5', h, ' not heavy', nh)
    for s in ((11, 3, 3), (9, 5, 3), (7, 7, 3)):
        a, bb, c = s; III = b[a] * b[bb] * b[c]
        II = M(a, bb, c)
        for (x, y, z) in ((a, bb, c), (a, c, bb), (bb, c, a)):
            II += (v14 if x + y == 14 else nup[x + y]) * 2 ** z
        h = NH + II + III; nh = NN + cols(s)[1] + III; new[s] = max(h, nh); print('   ', s, ': II', II, ' heavy at 5', h, ' not heavy', nh)
    print('    largest rows then:', sorted(((v, s) for s, v in new.items()), reverse=True)[:6])
print('(11,5,1): heavy at 5 with an element of S_5 outside the class of five:', NH + 10 * (924 + 6), '; with S_5 inside the class of five:', NH + 10 * 924, '; not heavy at 5:', NN + cols((11, 5, 1))[1])
