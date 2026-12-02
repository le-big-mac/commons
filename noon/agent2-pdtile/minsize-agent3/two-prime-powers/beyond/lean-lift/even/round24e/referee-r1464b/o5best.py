# Referee (second look): is the row's best multiset inside or outside the condition of Lemma P+ (O5)?
# X = its class of fourteen; N'(X_6 u D), N'(X_6 u D') for the classes of X at its split level.
import numpy as np
import cnt24
from cnt24 import bad_idx, divisors, sums_table

def nprime_count(U, n):
    n1 = n
    while n1 % 3 == 0:
        n1 //= 3
    a = np.zeros(1 << len(U), dtype=bool)
    for e in divisors(n1):
        a[bad_idx(U, e)] = True
    return int((a & (sums_table(len(U)) != 0)).sum())

def classes(M, n):
    K = 0; m = n
    while m % 3 == 0:
        m //= 3; K += 1
    for j in range(1, K + 1):
        cl = {}
        for b in M:
            cl.setdefault(b % 3 ** j, []).append(b)
        if len(cl) > 1:
            return j, sorted(cl.values(), key=len, reverse=True)

for name, n, B in [("the best multiset on Z_8505", 8505, [492, 492, 756, 756, 783, 783, 1950, 1950, 2189, 2189, 3888, 3888, 4394, 4394, 5106, 5106, 6319, 6319, 6319, 6319, 7050, 7050, 7544, 7544]),
                   ("the twelve pairs on Z_467775", 467775, [b for b in [17502, 49575, 58574, 70229, 124176, 125389, 162351, 200009, 218944, 242028, 332478, 427200] for _ in (0, 1)]),
                   ("Remark L (4) on Z_405", 405, sorted([0, 1, 84, 87, 136, 249, 261, 271, 327, 333] * 2 + [326] * 4))]:
    j0, cl = classes(B, n)
    X = cl[0]
    jX, cx = classes(X, n)
    sizes = [len(c) for c in cx]
    out = "%s: X of 3-split %s at level %d" % (name, tuple(sizes), jX)
    if sizes == [6, 4, 4]:
        out += "; |N'(X_6 u D)| = %d, |N'(X_6 u D')| = %d" % (nprime_count(cx[0] + cx[1], n), nprime_count(cx[0] + cx[2], n))
    print(out)
