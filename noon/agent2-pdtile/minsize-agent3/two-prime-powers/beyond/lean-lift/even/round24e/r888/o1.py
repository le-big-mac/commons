"""Role R888, revision.  Referee r888a's O1 (the row without the 96): the cases, and all ways with two unions that are one
full group (5,5,2,2,2) at one level ("fives").  Without Remark N16' and without Lemma C16 a union of sixteen has at most
136 signings in N' (large), 118 (fives), 102 (neither); half of them with a given part.
Asserted on every way k with k_1 + k_2 and k_1 + k_3 orders of (5,5,2,2,2):
  if the five sizes of B are even (B heavy): two of them are at least 6, so the list is not (8,4,4,4,4) or (10,4,4,4,2);
  if the list is (6,6,4,4,4): the way is (4,4,0,0,0), (1,1,2,2,2), (1,1,2,2,2) on the classes of six first, and the third union is large;
  if the third union is fives too: the sizes of B are (6,6,6,3,3) (not heavy);
  the row's bound of the way's case is at most 501954.
The numbers of N24 (b) are taken WITHOUT its Propositions T24 and P24 for the four lists with a class of twelve or more
(28584, 27904, 27368, 27126); N24 (c): 24868 for B not heavy.  15104 and 14352 are read from s888g-118.out."""
import re, itertools
from s888 import comps, HEAVY, LARGE
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
g = open(D + 's888g-118.out').read()
C1 = int(re.search(r'ASSERTED: \(G1\) at most (\d+) <= 20886', g).group(1)); C2 = int(re.search(r'\(G2\).*largest W: (\d+)', g).group(1))
assert (C1, C2) == (15104, 14352)
BASE = 396162 + 57248; GOAL = 501954
NB = dict(HEAVY); NB.update({(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}); NOTHEAVY = 24868
LG, FV, OT = 136, 118, 102
print('no union large, no fives: |S\'| <=', 3 * OT * (OT // 2), '; the row', BASE + 3 * OT * (OT // 2) + 30928)
one = 2 * min(FV * (OT // 2), OT * (FV // 2)) + OT * (OT // 2)
print('one fives, no union large: |S\'| <=', one, '; the row', BASE + one + 30928, '; to spare', GOAL - (BASE + one + 30928))
print('exactly one union large (table (G1) with 118):', C1, '; the row', BASE + C1 + 30928, '; two or three large (table (G2) with 118):', C2, '; the row', BASE + C2 + 30928)
assert 3 * OT * (OT // 2) == 15606 and one == 17238 and BASE + one + 30928 == 501576
P5 = sorted(set(itertools.permutations((5, 5, 2, 2, 2)))); LP = {q for s in LARGE for q in itertools.permutations(s)}
ALL = list(comps(8, (8, 8, 8, 8, 8))); n = 0; cases = {}; worst = {}
two = FV * (FV // 2) + 2 * min(FV * (OT // 2), OT * (FV // 2)); three = 3 * FV * (FV // 2)
for k1 in ALL:
    part = [tuple(a - b for a, b in zip(s, k1)) for s in P5 if all(a >= b for a, b in zip(s, k1))]
    for k2 in part:
        for k3 in part:
            n += 1; tot = tuple(a + b + c for a, b, c in zip(k1, k2, k3)); third = tuple(a + b for a, b in zip(k2, k3)); L = tuple(sorted(tot, reverse=True))
            heavy = all(x % 2 == 0 for x in tot); tl = third in LP; tf = third in P5
            if heavy:
                assert sum(1 for x in tot if x >= 6) >= 2 and L not in ((8, 4, 4, 4, 4), (10, 4, 4, 4, 2)) and L in NB
                if L == (6, 6, 4, 4, 4):
                    assert tl and all((a, b, c) == ((4, 1, 1) if t == 6 else (0, 2, 2)) for a, b, c, t in zip(k1, k2, k3, tot)), (k1, k2, k3)
            if tf: assert L == (6, 6, 6, 3, 3) and not heavy
            if tl: case = 'two fives and the third union large'; S = C1; N = 30928
            elif tf: case = 'three fives'; S = three; N = NOTHEAVY
            else:
                case = 'two fives, the third neither large nor fives, B ' + ('heavy' if heavy else 'not heavy'); S = two
                N = NB[L] if heavy else NOTHEAVY
                if heavy: assert N <= 29056
            row = BASE + S + N; assert row <= GOAL, (k1, k2, k3, row)
            cases[case] = cases.get(case, 0) + 1
            if row > worst.get(case, (0,))[0]: worst[case] = (row, S, N, L)
print('ways k with two fives at one level (ordered classes):', n)
for c in sorted(cases): print('   ', c, ':', cases[c], 'ways; largest bound of the row', worst[c][0], '=', BASE, '+', worst[c][1], '+', worst[c][2], 'at the sizes', worst[c][3])
allmax = max([BASE + one + 30928, BASE + 3 * OT * (OT // 2) + 30928, BASE + C1 + 30928, BASE + C2 + 30928] + [v[0] for v in worst.values()])
print('the largest bound over all cases:', allmax, '; to spare', GOAL - allmax); assert allmax == 501576
print('o1: every assertion passed')
