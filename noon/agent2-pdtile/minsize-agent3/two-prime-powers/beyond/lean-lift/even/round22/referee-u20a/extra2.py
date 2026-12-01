# referee: are the constants of Statement 4 (1), (2) met?  One full group of H20 at 5 with (4,4,4,2,2,2,2) at 7, on Z_35
# (random assignments); and the two other heavy lists of T20.
import random
from chk20 import analyse, crt, FAIL, H20
rnd = random.Random(5)
for sizes in H20 + [(10,4,2,2,2), (12,2,2,2,2)]:
    out = set()
    for _ in range(3):
        r5 = []; r7 = []
        for c, s in enumerate(sizes): r5 += [c] * s
        for c, s in enumerate((4,4,4,2,2,2,2)): r7 += [c] * s
        rnd.shuffle(r7)
        A = [crt([r5[i], r7[i]], [5, 7]) for i in range(20)]
        out.add(analyse(A, 35, "z35")[:2])
    print(sizes, "at 5 and (4,4,4,2,2,2,2) at 7 on Z_35, three assignments: (N', Exc) =", sorted(out))
print("failures:", FAIL[:5])
