# Second look: systems (modulus 4849845) with |Z_11| = 1014 and |Z_13| = 278, that is S_3, S_5, S_7 inside T_11 and
# inside T_13, S_3 disjoint from S_5 and from S_7, S_5 and S_7 sharing 4 elements (S_5 inside S_7; D = S_7 \ S_5 has
# two elements) or 3 (D has three).  Each through chk.check_one (every statement of the first look asserted), then:
# count <= 247554; and the signing "-t exactly on S_7" is looked up in the exact sets at 165 = 3*5*11 and 273 = 3*7*13.
import random, sys
from math import prod
import numpy as np
import cnt, chk

sg = cnt.Signs(21)
PR = (3, 5, 7, 11, 13, 17, 19)
N = prod(PR)
rnd = random.Random(int(sys.argv[1]))
trials = int(sys.argv[2])


def crt(res):
    x = 0
    for r, m in zip(res, PR):
        M = N // m
        x += r * M * pow(M, -1, m)
    return x % N


def multiset(S3, S5, S7, T11, T13, T17, T19):
    A = {3: S3, 5: S5, 7: S7}
    for q, T in ((11, T11), (13, T13), (17, T17), (19, T19)):
        assert len(T) == 22 - q and len(set(T)) == len(T)
        A[q] = [b for b in range(21) if b not in T]
    cols = [[1 + A[p].index(b) if b in A[p] else 0 for b in range(21)] for p in PR]
    return [crt([c[b] for c in cols]) for b in range(21)]


def row_of(minus):
    """index (first sign +) of the signing with - exactly on `minus`, or of its negative"""
    eps = [(-1 if b in minus else 1) for b in range(21)]
    if eps[0] == -1:
        eps = [-e for e in eps]
    return sum(((1 - eps[j]) // 2) << (j - 1) for j in range(1, 21))


best = {4: 0, 3: 0}
seen = {4: 0, 3: 0}
unions = {4: set(), 3: set()}
in_both = {4: 0, 3: 0}
first = {}
for trial in range(trials):
    share = 4 if trial % 2 == 0 else 3
    idx = list(range(21))
    rnd.shuffle(idx)
    S3 = idx[0:2]
    S5 = idx[2:6]
    S7 = S5[:share] + idx[6:12 - share]
    core = list(dict.fromkeys(S3 + S5 + S7))          # 8 elements (share 4) or 9 (share 3)
    others = [b for b in range(21) if b not in core]
    rnd.shuffle(others)
    T11 = core + others[:11 - len(core)]
    o13 = [b for b in range(21) if b not in core]
    rnd.shuffle(o13)
    if rnd.random() < 0.7:                            # mostly: the further element of T_13 outside T_11
        o13 = [b for b in o13 if b not in T11] + [b for b in o13 if b in T11]
    T13 = core + o13[:9 - len(core)]
    T17 = rnd.sample(range(21), 5)
    T19 = rnd.sample(range(21), 3)
    B = multiset(S3, S5, S7, T11, T13, T17, T19)
    r = chk.check_one(sg, B, N)
    assert r["zsize"][11] == 1014 and r["zsize"][13] == 278, (r["zsize"], S3, S5, S7, T11, T13)
    c = r["count"]
    assert c <= 247554, ("more than 247554 with 1014 and 278", c, B)
    seen[share] += 1
    # the union of Z_11 and Z_13: from the count, when Z_17, Z_19 and W are disjoint from it and from each other the
    # union is count - 246246 - 20 - 6; here only an upper bound of the common signings is reported
    if c > best[share]:
        best[share] = c
        first[share] = (S3, S5, S7, T11, T13, T17, T19, B)
    # is "-t exactly on S_7" bad at 165 and at 273?
    row = row_of(set(S7))
    W, Z, rest, per, later11 = __import__("desc").exact_sets(sg, B, N)
    a = row in set(per.get(165, np.zeros(0, dtype=np.int64)).tolist())
    b = row in set(per.get(273, np.zeros(0, dtype=np.int64)).tolist())
    if share == 4:
        assert a and b, ("the signing with - exactly on S_7 is not bad at 165 and 273", B)
    in_both[share] += (a and b)
for share in (4, 3):
    print(f"S_5 and S_7 share {share} (D has {6 - share} elements): {seen[share]} systems with |Z_11| = 1014 and |Z_13| = 278 "
          f"(ASSERTED), each count <= 247554 (ASSERTED); the largest count met: {best[share]}; the signing with - exactly on "
          f"S_7 bad at 165 and at 273 in {in_both[share]} of them" + (" (ASSERTED in every one)" if share == 4 else ""))
    if share in first:
        S3, S5, S7, T11, T13, T17, T19, B = first[share]
        print(f"   the first with the largest count: S_3, S_5, S_7, T_11, T_13, T_17, T_19 = {(S3, S5, S7, T11, T13, T17, T19)}; "
              f"the multiset {B}")
