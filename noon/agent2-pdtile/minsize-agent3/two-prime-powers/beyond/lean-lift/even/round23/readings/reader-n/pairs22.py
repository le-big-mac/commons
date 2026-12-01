# point 5: the eleven pairs: structure in the 3-tree, classes modulo 5, 7, 11, and N' by my counter
import re
import numpy as np
import rncount as rc
SEC = "/home/agent3/pq2/rule-drafts/round-sec38/section-38.as-built.md.txt"
txt = open(SEC).read()
Ls = [[int(x) for x in m.group(1).split(",")] for m in re.finditer(r"\[([0-9, ]+)\]", txt)]
pairs = [l for l in Ls if len(l) == 11][0]
print("pairs", pairs, "distinct:", len(set(pairs)))
for q in (3, 9, 27, 81, 243):
    cl = {}
    for x in pairs:
        cl.setdefault(x % q, []).append(x)
    print(f"modulo {q}: classes of pair-positions (sizes in elements): {sorted((2 * len(v) for v in cl.values()), reverse=True)}")
# the 3-tree: where does each class part
def tree(xs, lev, path):
    if len(xs) == 1:
        return
    q = 3 ** lev
    cl = {}
    for x in xs:
        cl.setdefault(x % q, []).append(x)
    if len(cl) > 1:
        print(f"   class of {2 * len(xs)} elements {path} parts modulo {q} into {sorted((2 * len(v) for v in cl.values()), reverse=True)}")
    if lev < 5:
        for r, v in sorted(cl.items()):
            tree(v, lev + 1, path + [r])
    else:
        for r, v in sorted(cl.items()):
            if len(v) > 1:
                print(f"   NOT parted modulo 243: {v}")
tree(pairs, 1, [])
for p in (5, 7, 11):
    cl = {}
    for x in pairs:
        cl.setdefault(x % p, []).append(x)
    print(f"modulo {p}: sizes in elements {sorted((2 * len(v) for v in cl.values()), reverse=True)}")
P = sorted(pairs + pairs)
for n in (385, 93555, 8505, 35):
    B = [b % n for b in P]
    m = len(B)
    bad = np.zeros(1 << m, dtype=bool)
    for d in rc.divisors(n):
        if d % 3 == 0 or d == 1:
            continue
        s = rc.bad_at(B, d)
        bad[s] = True
    s0 = rc.bad_at(B, 1)
    nprime_all = int(bad.sum())
    bad[s0] = False
    print(f"on Z_{n}: signings bad at some divisor > 1 prime to 3: {nprime_all}; of them outside sum 0 (N'): {int(bad.sum())}; sum 0: {len(s0)}")
