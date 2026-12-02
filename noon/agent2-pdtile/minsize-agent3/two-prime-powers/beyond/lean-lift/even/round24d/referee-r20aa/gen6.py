# Referee r20aa: the record's residues modulo 243, 7, 11 with the classes modulo 5 dealt for case (delta=) over the two
# classes of six, and the second digits of 5 set as in my family D (classes of five of A as (1^5) at level 2,
# q = p_1, q' = p_2 modulo 25, each class of four in one class modulo 25).
import random, sys
import importlib.util
spec = importlib.util.spec_from_file_location('g3', 'gen3lib.py')
g3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(g3)
rng = random.Random(int(sys.argv[1]))
n = 467775
C = [x for x in g3.REC if x % 3 == 0]; P = [x for x in g3.REC if x % 3 == 1]; Pp = [x for x in g3.REC if x % 3 == 2]
els = C + P + Pp
for t in range(int(sys.argv[2])):
    r5 = g3.deal5('delta=66', rng)       # P = (c1, c2), P' = (c2, c1)
    seen = {}
    dig = [0] * 24
    six = [c for c in set(r5) if r5.count(c) == 6]
    for k in range(20):
        if r5[k] in six:
            dig[k] = seen.get(r5[k], 0); seen[r5[k]] = dig[k] + 1
    for k in (20, 21):
        dig[k] = 4
    for k in (22, 23):
        dig[k] = 4
    B = [g3.crt([x % 243, r5[k] + 5 * dig[k], x % 7, x % 11], [243, 25, 7, 11]) for k, x in enumerate(els)]
    g3.out('RD%d record dealt for case delta= over the sixes, second digits of 5 built for the kind k > i' % t, n, B)
