"""Role R888, revision.  Remark V (V6): the cases of referee r888a's O1 with the 96 and with Statement U (v) (80 unless large
or fives): a union has at most 136 (large), 96 (fives), 80 (neither) signings in N'; 11232 and 11712 are read from s888g.out.
The same assertions on every way with two fives as o1.py; N24 (b) without its Propositions T24, P24; N24 (c): 24868."""
import re, itertools
from s888 import comps, HEAVY, LARGE
D = '/home/agent3/lean/lift-check/even/round24e/r888/'
g = open(D + 's888g.out').read()
C1 = int(re.search(r'ASSERTED: \(G1\) at most (\d+) <= 13824', g).group(1)); C2 = int(re.search(r'\(G2\).*largest W: (\d+)', g).group(1))
assert (C1, C2) == (11232, 11712)
BASE = 396162 + 57248; GOAL = 501954
NB = dict(HEAVY); NB.update({(12, 4, 4, 2, 2): 28584, (14, 4, 2, 2, 2): 27904, (16, 2, 2, 2, 2): 27368, (12, 6, 2, 2, 2): 27126}); NOTHEAVY = 24868
FV, OT = 96, 80
none = 3 * OT * (OT // 2); one = 2 * min(FV * (OT // 2), OT * (FV // 2)) + OT * (OT // 2); two = FV * (FV // 2) + 2 * min(FV * (OT // 2), OT * (FV // 2)); three = 3 * FV * (FV // 2)
print('no union large, no fives: |S\'| <=', none, '; the row', BASE + none + 30928)
print('one fives, no union large: |S\'| <=', one, '; the row', BASE + one + 30928)
print('a large union: |S\'| <=', max(C1, C2), '; the row', BASE + max(C1, C2) + 30928)
assert (none, one, two, three) == (9600, 10880, 12288, 13824)
P5 = sorted(set(itertools.permutations((5, 5, 2, 2, 2)))); LP = {q for s in LARGE for q in itertools.permutations(s)}
ALL = list(comps(8, (8, 8, 8, 8, 8))); worst = {}
for k1 in ALL:
    part = [tuple(a - b for a, b in zip(s, k1)) for s in P5 if all(a >= b for a, b in zip(s, k1))]
    for k2 in part:
        for k3 in part:
            tot = tuple(a + b + c for a, b, c in zip(k1, k2, k3)); third = tuple(a + b for a, b in zip(k2, k3)); L = tuple(sorted(tot, reverse=True))
            heavy = all(x % 2 == 0 for x in tot); tl = third in LP; tf = third in P5
            if heavy and L == (6, 6, 4, 4, 4): assert tl
            if tf: assert not heavy
            if tl: case = 'two fives and the third union large'; S = C1; N = 30928
            elif tf: case = 'three fives'; S = three; N = NOTHEAVY
            else:
                case = 'two fives, the third neither, B ' + ('heavy' if heavy else 'not heavy'); S = two; N = NB[L] if heavy else NOTHEAVY
                if heavy: assert N <= 29056
            row = BASE + S + N
            if row > worst.get(case, (0,))[0]: worst[case] = (row, S, N, L)
for c in sorted(worst): print('   ', c, ': largest bound of the row', worst[c][0], '=', BASE, '+', worst[c][1], '+', worst[c][2], 'at the sizes', worst[c][3])
allmax = max([BASE + none + 30928, BASE + one + 30928, BASE + max(C1, C2) + 30928] + [v[0] for v in worst.values()])
print('the largest bound over all cases:', allmax, '; to spare', GOAL - allmax); assert allmax == 496050
print('o1b: every assertion passed')
