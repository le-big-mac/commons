# Referee: the assembled bound of Step B held against exact counts on every tree in which some class parts into parts
# not all even.  For each such tree: j0 = the first level with such a parting, S = the classes just above it, and for
# EVERY X in S that parts there into parts not all even (x = |X|, P = product of C0 over the other classes of S):
#     count (exact, by table)  <=  A(S) + P * B(x),   B(x) = 0 for x <= 4, G(x)/2 for x = 6, 8, 10, G(x) for x >= 12,
#     and  A(S) + P * D(x) <= D(m),
# A(S) = sum over the levels before j0 of (prod E0 - prod Z) * prod_O C0  (Step A's quantity).
# usage: stepb_check.py M H
import sys, math, re
from brute_trees import trees
from alltrees import table_of_tree, value_of_table
def c0(s): return math.comb(s, s // 2) if s % 2 == 0 else 0
def e0(a, b, c):
    t = 0
    for u in range(-min(a, b, c), min(a, b, c) + 1):
        if (a - u) % 2 or (b - u) % 2 or (c - u) % 2: continue
        t += math.comb(a, (a + u) // 2) * math.comb(b, (b + u) // 2) * math.comb(c, (c + u) // 2)
    return t
_size = {}
def size(t):
    if isinstance(t, int): return t
    k = id(t)
    return sum(size(s) for s in t)
M = int(sys.argv[1]); H = int(sys.argv[2])
D = {}; G = {}
for line in open("own_numbers-52.out"):
    if line.startswith("DNUM"):
        D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
    mm = re.match(r"GTABLE x=(\d+): G=(\d+) ", line)
    if mm: G[int(mm.group(1))] = int(mm.group(2))
def B(x):
    if x <= 4: return 0
    if x <= 10: return G[x] // 2
    return G[x]
n = mixed = tests = bad1 = bad2 = 0; tight = 0
for t in trees(M, H):
    n += 1
    level = [t]; A = 0; found = None
    for j in range(1, H + 1):
        infos = []
        for cl in level:
            subs = [size(s) for s in cl] + [0] * (3 - len(cl))
            infos.append((size(cl), subs))
        if any(any(v % 2 for v in subs) for (s, subs) in infos):
            found = infos; break
        pe0 = pz = 1
        for (s, subs) in infos:
            pe0 *= e0(*subs); pz *= c0(subs[0]) * c0(subs[1]) * c0(subs[2])
        A += pe0 - pz
        level = [s for cl in level for s in cl] if j < H else []
    if found is None: continue
    mixed += 1
    cnt = value_of_table(table_of_tree(t, H))
    for i, (x, subs) in enumerate(found):
        if not any(v % 2 for v in subs): continue
        P = 1
        for k, (s, _) in enumerate(found):
            if k != i: P *= c0(s)
        tests += 1
        if cnt > A + P * B(x): bad1 += 1; print("STEP B BOUND FAILS", t, cnt, A, P, x, flush=True)
        if cnt == A + P * B(x): tight += 1
        if A + P * D[x] > D[M]: bad2 += 1; print("LAST STEP FAILS", t, A, P, x, flush=True)
print(f"STEPB m={M} levels={H}: trees {n}, of them with a parting into parts not all even {mixed}; (tree, class X) cases {tests}; "
      f"count > A(S) + P*B(x) in {bad1}; A(S) + P*D(x) > D(m) in {bad2}; count = A(S) + P*B(x) in {tight}")
