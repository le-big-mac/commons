# Referee z20a: the number 30 of Proposition 5 for the first split (12,6,2) is met (the text says II is met only for (8,6,6) and (10,6,4)).
# Built on Z_105: the class of twelve as six pairs of classes modulo 7, the class of six and the class of two in the seventh class modulo 7;
# classes modulo 5 of sizes (6,6,4,4) (H holds with i = 1).  Expected before the run: |Y_E| = 30, |Z(C)| = 23760 + 30.
import numpy as np
import zdef, parts
from gen import crt
rng = np.random.default_rng(11)
r3 = [0] * 12 + [1] * 6 + [2] * 2
r7 = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6] + [0] * 6 + [0] * 2
r5 = [0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 2, 3] + [0, 0, 1, 1, 2, 3] + [0, 1]
C = [crt([a, b, c], [3, 5, 7]) for a, b, c in zip(r3, r5, r7)]
P = zdef.zparts(C, 105, rng, floatcheck=True); res = parts.parts3(C, 105, P)
print("%s on Z_105; classes modulo 5: %s; modulo 7: %s; |Z(C)| = %d; %s" % (sorted(C), sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True),
      sorted([sum(1 for b in C if b % 7 == c) for c in range(7)], reverse=True), int(P['Z'].sum()), parts.line3(res)))
assert len(res['YE']) == 30 and int(P['Z'].sum()) == 23760 + 30 + len(res['Y5'])

# A signing of the kind E of EIGHTEEN elements with sum +-6 (R16a's Fact E18+ (ii), the kind 13^c 7^j: one full group (6,1^12) at 13) inside
# Y_E of a first split (16,2,2) under (H): on Z_1365 = Z_(3*5*7*13).  The twelve single elements are 0 modulo 7, the six are 1..6 modulo 7;
# P = one of the six and one single element, P' congruent to P modulo 91.  Expected before the run: |Y_E| = 2, class sums +-(6, 0, 0).
sing = [(s, 0) for s in range(1, 13)]; six = [(0, t) for t in range(1, 7)]
els = [(0,) + x for x in six[:5] + sing[:11]] + [(1,) + six[5], (1,) + sing[11]] + [(2,) + six[5], (2,) + sing[11]]
r5 = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3]
C = [crt([a, r, b, c], [3, 5, 13, 7]) for (a, b, c), r in zip(els, r5)]
P = zdef.zparts(C, 1365, rng, floatcheck=True); res = parts.parts3(C, 1365, P)
print("%s on Z_1365; classes modulo 5: %s; %s; Y: %s" % (sorted(C), sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True), parts.line3(res),
      [(sums, sorted(kinds.items())) for c, sums, kinds in res['info']]))
assert len(res['YE']) == 2

# The first split (8,8,4) under (H): a multiset of my run full20-gen-3 with |Z(C)| = 31216 = 26656 + 4512 + 48, counted again with the floating control.
C = [10693, 5023, 7858, 1621, 13456, 7786, 9253, 5851, 12617, 12617, 11942, 5516, 9563, 2192, 3890, 3890, 4050, 11988, 2916, 4050]
line, P = zdef.report("(8,8,4) under (H), from my run", C, 14175, rng, floatcheck=True); res = parts.parts3(C, 14175, P)
print(line); print("   classes modulo 5: %s; %s" % (sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True), parts.line3(res)))
assert int(P['Z'].sum()) == 31216
