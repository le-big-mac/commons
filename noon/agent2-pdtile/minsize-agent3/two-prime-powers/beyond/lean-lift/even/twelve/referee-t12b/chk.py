# Referee: a second path for single multisets. Bad at d decided by evaluating the signed sum at exp(2 pi i / d)
# in floating point (tolerance 1e-9; the sums are algebraic integers of small height, so a zero is far from non-zero
# values at these sizes); compared with the exact engine of rt.py.
import sys
import numpy as np
from rt import analyse, split3, vp


def count(B, n):
    m = len(B)
    k = np.arange(2 ** m)
    S = np.ones((2 ** m, m))
    for i in range(m):
        S[:, i] = 1 - 2 * ((k >> i) & 1)
    sums = S.sum(axis=1)
    j0, sp = split3(B, n)
    bad = np.zeros(2 ** m, dtype=bool)
    II = bad.copy(); III = bad.copy(); N = bad.copy()
    for d in range(1, n + 1):
        if n % d:
            continue
        z = np.exp(2j * np.pi * (np.array(B) % d) / d)
        v = np.abs(S @ z) < 1e-9
        bad |= v
        a = vp(d, 3)
        if a == 0: N |= v
        elif j0 is not None and a == j0: II |= v
        elif j0 is not None and a > j0: III |= v
    nz = sums != 0
    return sp, int((II & nz).sum()), int((III & nz).sum()), int((N & nz).sum()), int((bad & nz).sum())


cases = [
    (45, [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]),
    (315, [12, 55, 77, 109, 117, 137, 193, 207, 207, 222, 242, 256]),
    (405, [0, 18, 27, 33, 36, 81, 99, 108, 114, 135, 198, 297]),
    (135, [0, 11, 11, 24, 25, 29, 70, 102, 102, 105, 108, 128]),
    (135, [11, 21, 48, 57, 65, 66, 84, 89, 93, 95, 116, 122]),
    (315, [72, 81, 91, 106, 161, 180, 191, 234, 261, 288, 301, 311]),
    (15, [1, 4, 5, 5, 7, 8, 9, 11, 12, 12, 12, 13]),
    (525, [9, 40, 42, 78, 147, 215, 297, 342, 447, 447, 462, 501]),
    (1575, [141, 315, 354, 370, 391, 513, 711, 1053, 1107, 1134, 1366, 1512]),
    (45, [5, 5, 5, 8, 11, 14, 24, 30, 32, 33, 36, 42]),
]
for a in sys.argv[1:]:
    n, rest = a.split(":")
    cases.append((int(n), [int(x) for x in rest.split(",")]))
ok = 0
for n, B in cases:
    a = analyse(B, n)
    b = count(B, n)
    ok += a == b
    print(n, B, "exact engine:", a, "| floating evaluation:", b, "| equal" if a == b else "| DIFFERENT")
print("equal:", ok, "of", len(cases))
