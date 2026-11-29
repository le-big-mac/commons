"""Tables added after the three referees' reports (role T15): Proposition 5's numbers for fifteen elements, the full lists that
tables15.out cuts, the rows of Remark S' (N = 1202; II struck for two classes; (11,3,1) with 2790), the rows for thirteen elements."""
from fractions import Fraction as Fr
from math import comb
import tables15 as T
from lib15 import partitions
ONES = lambda k: (1,) * k
# ---- Proposition 5 (third text) for fifteen elements, in signings of 32768
BBs = {4: Fr(3, 8), 6: Fr(11, 32), 8: Fr(39, 128), 10: Fr(73, 256)}
def lam(sizes, R):
    k = sum(1 for r in sizes if r == 1); v = Fr(1, 2 ** (k - 1))
    for r in sizes:
        if r >= 2: v *= BBs[r + 1]
    return v * (1 if R == 0 else 0 if R == 1 else Fr(1, 2)) * 32768
P5 = [(13, (3,) + ONES(12), 0), (13, ONES(13), 2), (11, (5,) + ONES(10), 0), (11, (3, 3) + ONES(9), 0), (11, (3,) + ONES(10), 2), (11, ONES(11), 4),
      (7, (9,) + ONES(6), 0), (7, (7, 3) + ONES(5), 0)]
# ---- rows of Remark S'
def rowr(split):
    N, II, III = T.row(split); s = [c for c in split if c > 0]
    if len(s) == 2: II = 0            # for two classes II lies in N
    if split == (11, 3, 1): II = 2790  # 3 * (924 + 6); if not heavy at 5: 1036 + 2796 = 3832
    return (1202, II, III)
ROWR = {s: sum(rowr(s)) for s in T.SPLITS if s != (13, 1, 1)}
ROWR[(13, 1, 1)] = 4654
# ---- thirteen elements: the proof of Lemma S with |N| <= 330 and II struck for two classes
def row13(split):
    s = [c for c in split if c > 0]; N = 330
    if len(s) == 1: return (N, 0, 0)
    if len(s) == 2: return (N, 0, T.BAD[s[0]] * T.BAD[s[1]])
    a, b, c = s
    if c == 1: return (N, 2 * (T.NU[a + 1] // 2) * (T.NU[b + 1] // 2), 0)
    III = T.BAD[a] * T.BAD[b] * T.BAD[c]
    if a % 2 and b % 2 and c % 2:
        M = sum(comb(a, (a + t) // 2) * comb(b, (b + t) // 2) * comb(c, (c + t) // 2) for t in range(-c, c + 1, 2))
        II = M + T.NUP[a + b] * 2 ** c + T.NUP[a + c] * 2 ** b + T.NUP[b + c] * 2 ** a
    else:
        odd = [x for x in s if x % 2][0]; ev = [x for x in s if x % 2 == 0]
        II = min(T.NU[ev[0] + odd] * 2 ** ev[1], T.NU[ev[1] + odd] * 2 ** ev[0])
    return (N, II, III)
SPLITS13 = [(13,)] + [(a, 13 - a) for a in range(12, 6, -1)] + [(a, b, 13 - a - b) for a in range(11, 4, -1) for b in range(a, 0, -1) if 0 < 13 - a - b <= b]
ROW13 = {s: sum(row13(s)) for s in SPLITS13 if s != (11, 1, 1)}
if __name__ == '__main__':
    print('Proposition 5 for fifteen elements (prime, sizes, R, signings of 32768):')
    for q, s, R in P5: print('  ', q, s, R, lam(s, R), ' this text:', {7: T.T7_15, 11: T.T11_15, 13: T.T13_15}[q][(s, R)])
    for name, tab in (('fourteen, level of 11', T.T11_14), ('fourteen, level of 13', T.T13_14), ('fifteen, level of 11', T.T11_15), ('fifteen, level of 13', T.T13_15)):
        print(name, '(all', len(tab), 'structures):', sorted(tab.items(), key=lambda kv: -kv[1]))
    print('fourteen, pure powers of 5, sum not 0: structures', len(T.T5_14), ', nonzero:', sorted([(k, v) for k, v in T.T5_14.items() if v], key=lambda kv: -kv[1]))
    print('fourteen, level of 7: structures', len(T.T7_14), ', nonzero:', sorted([(k, v) for k, v in T.T7_14.items() if v], key=lambda kv: -kv[1]))
    print('fifteen, level of 7: structures', len(T.T7_15), '; with the trivial 64 patterns in place of n(6) = 3 the entry of ((6,4,1^5); 0) would be', 2 * 64 * 1)
    print('constants: heavy at 5:', 924 + 252 + 20 + 6, ' not heavy at 5:', 756 + 254 + 20 + 6, ' second values:', 924 + 210 + 20 + 6, 924 + 252 + 18 + 6, 924 + 252 + 20 + 4)
    print("with 254: N at most", 96 + 254 + 20 + 6, ' count under (13,1,1) at most', 3432 + 96 + 32 + 254 + 20 + 20 + 2 + 6, ' without 254, not heavy at 5:', 3432 + 756 + 32 + 252 + 20 + 20 + 2 + 6)
    print('heavy at 5, not at 7:', 3432 + 924 + 210 + 20 + 20 + 6, ' heavy at both, not (vi):', 3432 + 924 + 252 + 20 + 6, ' base of the formula:', 3432 + 924 + 252)
    print("| 3-split | N | II | III | total | as returned |"); print('|---|---|---|---|---|---|')
    for s in T.SPLITS:
        if s == (13, 1, 1): print('| (13,1,1) | main case | | | 4654 | 4654 |'); continue
        N, II, III = rowr(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|', T.ROW[s], '|')
    best = max((v, s) for s, v in ROWR.items() if s != (13, 1, 1)); print("largest row of Remark S' other than (13,1,1):", best)
    print('thirteen elements:'); print('| 3-split | N | II | III | total |'); print('|---|---|---|---|---|')
    for s in SPLITS13:
        if s == (11, 1, 1): print('| (11,1,1) | main case of T13 | | | 1260 |'); continue
        N, II, III = row13(s); print('|', str(s).replace(' ', '').replace(',)', ')'), '|', N, '|', II, '|', III, '|', N + II + III, '|')
    print('thirteen: largest row other than (11,1,1):', max((v, s) for s, v in ROW13.items()), '; number of splits:', len(SPLITS13))
