# Referee: Step A held against exact counts on every tree all of whose classes are even.
# The trees of m elements with only even classes are the trees of m/2 "pairs" (brute_trees.trees over the half sizes).
# For each tree:   count (exact, by table)  <=  A = sum over levels of (prod E0 - prod Z) * prod_O C0
#                                           <=  the one-at-a-time sum of the tree with its partings drawn apart
#                                           <=  D(m).
# usage: stepa_check.py HALF H        (m = 2 * HALF elements, H levels)
import sys, math
from brute_trees import trees
from alltrees import table_of_tree, value_of_table
def c0(s): return math.comb(s, s // 2) if s % 2 == 0 else 0
def e0(a, b, c):
    t = 0
    for u in range(-min(a, b, c), min(a, b, c) + 1):
        if (a - u) % 2 or (b - u) % 2 or (c - u) % 2: continue
        t += math.comb(a, (a + u) // 2) * math.comb(b, (b + u) // 2) * math.comb(c, (c + u) // 2)
    return t
def double(t):
    return 2 * t if isinstance(t, int) else tuple(double(s) for s in t)
def size(t):
    return t if isinstance(t, int) else sum(size(s) for s in t)
HALF = int(sys.argv[1]); H = int(sys.argv[2]); m = 2 * HALF
D = {}
for line in open("own_numbers-40.out"):
    if line.startswith("DNUM"):
        D[int(line.split("m=")[1].split(":")[0])] = int(line.split("even parts, two or three ")[1].split(";")[0])
n = bad1 = bad2 = bad3 = several = 0; eq_all = 0; best = 0; best_several = 0
for th in trees(HALF, H):
    t = double(th)
    cnt = value_of_table(table_of_tree(t, H))
    level = [t]; A = 0; drawn = 0; sev = False
    for j in range(1, H + 1):
        parting = []; others = 1; nxt = []
        for cl in level:
            subs = [size(s) for s in cl] + [0] * (3 - len(cl))
            if len(cl) > 1: parting.append((size(cl), subs))
            else: others *= c0(size(cl))
            nxt += list(cl) if j < H else []
        pe0 = pz = 1
        for (s, subs) in parting:
            pe0 *= e0(*subs); pz *= c0(subs[0]) * c0(subs[1]) * c0(subs[2])
        A += (pe0 - pz) * others
        if len(parting) >= 2: sev = True
        for i, (s, subs) in enumerate(parting):
            term = e0(*subs) - c0(subs[0]) * c0(subs[1]) * c0(subs[2])
            for (s2, subs2) in parting[:i]: term *= c0(subs2[0]) * c0(subs2[1]) * c0(subs2[2])
            for (s2, subs2) in parting[i + 1:]: term *= c0(s2)
            drawn += term * others
        level = nxt
    n += 1; several += sev
    if cnt > A: bad1 += 1
    if A > drawn: bad2 += 1
    if drawn > D[m]: bad3 += 1
    if cnt > best: best = cnt
    if sev and cnt > best_several: best_several = cnt
print(f"STEPA m={m} levels={H}: every tree with only even classes, {n} of them ({several} with two or more classes parting at some level); count > A in {bad1}; A > drawn-apart sum in {bad2}; "
      f"drawn-apart sum > D(m) in {bad3}; largest count {best}, D(m) = {D[m]}; largest count among the trees with classes parting together {best_several}")
