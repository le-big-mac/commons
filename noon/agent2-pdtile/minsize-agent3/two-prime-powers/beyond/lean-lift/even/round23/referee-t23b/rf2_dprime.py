# second look: Proposition D' by my own table program (rf_zq.py): for every set MM of pairs that meet,
# 938808 + sum over q of max over structures of (F(empty) + the largest values of the pairs outside MM, each placed alone)
# + 2 (X_13) + 2 (Z_23)
from itertools import combinations
from rf_zq import structures, fsize, SZ, PAIRS
res = {}
tops = {}
for q in (11, 13, 17, 19):
    rows = []
    for k, T, U in structures(q, 2):
        pieces = [('T', i) for i in range(len(T))] + [('U', i) for i in range(len(U))]
        size = {('T', i): s for i, s in enumerate(T)}
        size.update({('U', i): s for i, s in enumerate(U)})
        f0 = fsize(T, U, (), {})
        best = {}
        for P in PAIRS:
            b = 0
            for w0 in pieces:
                for w1 in pieces:
                    need = {}
                    need[w0] = need.get(w0, 0) + SZ[P[0]]
                    need[w1] = need.get(w1, 0) + SZ[P[1]]
                    if all(need[w] <= size[w] for w in need):
                        b = max(b, fsize(T, U, P, {P[0]: w0, P[1]: w1}))
            best[P] = b
        rows.append((f0, best, (k, T, U)))
    tops[q] = rows
out = {}
for r in (1, 2, 3):
    for MM in combinations(PAIRS, r):
        tot = 938808 + 2 + 2
        parts = []
        for q in (11, 13, 17, 19):
            v = max(f0 + sum(b for P, b in best.items() if P not in MM) for f0, best, st in tops[q])
            parts.append(v)
            tot += v
        out[MM] = tot
        print('pairs that meet: %s: %d  (11, 13, 17, 19: %s)' % (MM, tot, parts))
want = {((3, 5),): 943374, ((3, 7),): 943612, ((5, 7),): 943676, ((3, 5), (3, 7)): 943284, ((3, 5), (5, 7)): 943348, ((3, 7), (5, 7)): 943586, ((3, 5), (3, 7), (5, 7)): 943258}
assert out == want, out
assert 942240 + 3774 + 944 + 76 + 20 == 947054 and 942240 + 3774 + 2 + 76 + 20 == 946112
assert 512 + 3432 + (330 + 92 + 8 + 2) == 4376 and 933696 + 4376 == 938072 and 705432 + 55522 + (512 + 432) == 761898
assert 3 * 512 + 432 == 1968 and 933696 + 1968 == 935664 and 933696 + 944 == 934640 and 705432 + 228264 == 933696
assert 906814 + 8206 == 915020 and 906814 + 23504 == 930318 and 8206 <= 35426 <= 40284 and 23504 <= 35426
print('ASSERTED: the seven numbers of the proof of Proposition D-prime; the sums of E-prime, C22-prime, D23-prime and of the paragraph after Theorem 1')
