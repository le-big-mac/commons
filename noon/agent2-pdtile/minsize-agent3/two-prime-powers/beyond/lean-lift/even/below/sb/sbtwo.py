# A test of Lemma 4 (b) for k = 2 at the sizes where Theorem 5 (ii) uses it: the exact largest share of signings that are bad
# at d = 5^i and not at d/5, over ALL lists of class sizes of two cells (at most five classes each, at least one cell full),
# by the formula  P = A1*A2 - B1*B2,  A = sum_u prod_y P_{n_y}(u) (a full cell; for a cell that is not full A = B),
# B = prod_y P_{n_y}(0).   Floating point.   usage: sbtwo.py M1 M2
import sys
from math import comb
import numpy as np
from sbfive import fill_tables, new_k, old_k

M1, M2 = int(sys.argv[1]), int(sys.argv[2])
fill_tables(M2)


def P(n, u):
    if (n + u) % 2 or abs(u) > n:
        return 0.0
    return comb(n, (n + u) // 2) / 2.0 ** n


def parts(total, k, mx):
    if total == 0:
        yield ()
        return
    if k == 0:
        return
    for a in range(min(mx, total), 0, -1):
        for rest in parts(total - a, k - 1, a):
            yield (a,) + rest


AB = {}
for t in range(1, M2):
    As, Bs, full, lists = [], [], [], []
    for pt in parts(t, 5, t):
        b = 1.0
        for n in pt:
            b *= P(n, 0)
        if len(pt) == 5:
            a = 0.0
            for u in range(-pt[-1], pt[-1] + 1):
                pr = 1.0
                for n in pt:
                    pr *= P(n, u)
                a += pr
        else:
            a = b
        As.append(a); Bs.append(b); full.append(len(pt) == 5); lists.append(pt)
    AB[t] = (np.array(As), np.array(Bs), np.array(full), lists)

for m in range(M1, M2 + 1, 2):
    best, arg = 0.0, None
    for t in range(1, m // 2 + 1):
        A1, B1, f1, l1 = AB[t]
        A2, B2, f2, l2 = AB[m - t]
        V = np.outer(A1, A2) - np.outer(B1, B2)
        V[~(f1[:, None] | f2[None, :])] = 0.0          # pattern 5 needs a full cell
        i, j = np.unravel_index(np.argmax(V), V.shape)
        if V[i, j] > best:
            best, arg = float(V[i, j]), (l1[i], l2[j])
    nk = new_k(m, 2)
    bound = float(min(old_k(m, 2), nk[0]))
    assert best <= bound * (1 + 1e-9), (m, best, bound)
    print("m = %3d: exact largest share with two cells %.7f at %s; the bound used %.7f (Lemma 4 (b): %.7f); quotient %.4f"
          % (m, best, arg, bound, float(nk[0]), best / bound), flush=True)
