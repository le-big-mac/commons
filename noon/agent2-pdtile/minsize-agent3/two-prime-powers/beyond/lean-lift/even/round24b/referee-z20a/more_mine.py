# Referee z20a: further counts by my counter.  (1) the text's two "more built multisets" (rows (10,6,4), (12,4,4) on Z_6075) and section 36's record of
# twenty as a class (Z_2835).  (2) the level k = i + 2: the planner's multiset with each class of six moved into ONE class modulo 25 and (2,1,1,1,1)
# modulo 125 (Z_10125); expected before the run: 31848 with 72 signings of least witness divisor 375.
import numpy as np
import zdef, parts
from gen import crt
rng = np.random.default_rng(9)
sets = [("row1064 (text: 31632)", [1, 2, 2, 28, 28, 246, 261, 495, 2430, 2675, 2728, 2728, 3891, 3906, 4140, 4375, 4376, 4860, 5352, 5352], 6075, 31632),
        ("row1244 (text: 31566)", [1, 252, 252, 270, 1703, 1703, 2196, 2430, 2675, 3177, 3177, 3403, 3403, 3456, 3915, 4375, 4376, 4860, 5841, 5886], 6075, 31566),
        ("record20 (text: 32256)", [x for x in [36, 59, 60, 94, 357, 993, 1836, 1965, 2232, 2598] for _ in (0, 1)], 2835, 32256)]
plan = [78, 78, 235, 272, 382, 640, 672, 920, 1312, 1320, 1428, 1428, 1450, 1604, 1604, 1717, 1829, 1829, 1855, 2002]
big = [c for c in range(5) if sum(1 for b in plan if b % 5 == c) == 6]
deep = []
for b in plan:
    r25 = b % 25
    if r25 % 5 in big:
        r125 = r25 % 5 + 5 * 3 + 25 * (r25 // 5)      # one class modulo 25 (c + 15), the old class modulo 25 becomes the class modulo 125
    else:
        r125 = r25 + 25 * 2
    deep.append(crt([b % 81, r125], [81, 125]))
sets.append(("planner's multiset with the five classes at 125 (k = i + 2)", deep, 10125, 31848))
for name, C, n, exp in sets:
    line, P = zdef.report(name, C, n, rng, floatcheck=(n < 7000))
    res = parts.parts3(C, n, P)
    print(line); print("   classes modulo 5: %s; modulo 25: %s; %s" % (sorted([sum(1 for b in C if b % 5 == c) for c in range(5)], reverse=True),
          sorted([sum(1 for b in C if b % 25 == c) for c in set(b % 25 for b in C)], reverse=True) if n % 25 == 0 else '-', parts.line3(res)))
    print("   expected %d, found %d: %s" % (exp, int(P['Z'].sum()), "equal" if exp == int(P['Z'].sum()) else "DIFFERENT"), flush=True)
