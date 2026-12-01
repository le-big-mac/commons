# the table method of general_trees.py against the exact counter, on random multisets on Z_{3^J} with ANY tree
# (several classes parting at a level, odd classes): signings outside "sum 0" bad at some power of 3.
import sys, random
import cyc_count as cc
from general_trees import leaf, combine, value, freeze
def table(elems, depth, J):
    L = J - depth
    if L == 0:
        return leaf(len(elems), 0)
    q = 3 ** depth
    subs = [[b for b in elems if (b // q) % 3 == dg] for dg in range(3)]
    tabs = [table(s, depth + 1, J) if s else {(0, (1 << (L - 1)) - 1): 1} for s in subs]
    return combine(tabs[0], tabs[1], tabs[2], L)
rng = random.Random(int(sys.argv[1])); bad = 0; n = int(sys.argv[2]); two = 0; oddc = 0
for it in range(n):
    J = rng.randint(1, 4); m = rng.randint(2, 14)
    # residues with a bias to few digits, so that classes part at several places
    pool = [rng.randrange(3 ** J) for _ in range(rng.randint(2, 6))]
    elems = [rng.choice(pool) for _ in range(m)]
    residues, mu = cc.from_elements(elems, 3 ** J)
    first, *_ = cc.count(3 ** J, residues, mu, verbose=False)
    exact = sum(v for d, v in first.items() if d > 1)
    tv = value(freeze(table(elems, 0, J)))
    for j in range(1, J + 1):
        cl = {}
        for b in elems: cl.setdefault(b % 3 ** (j - 1), set()).add(b % 3 ** j)
        if sum(1 for c in cl.values() if len(c) > 1) >= 2: two += 1; break
    if exact != tv:
        bad += 1; print("MISMATCH", elems, J, exact, tv)
print(f"TABLEVSCOUNT seed {sys.argv[1]}: multisets {n}, of them with two or more classes parting at one level {two}; mismatches {bad}")
