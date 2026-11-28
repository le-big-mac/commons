# number of decorations with exactly one element in each nonzero class modulo each prime (the generator of th5_run.py)
import sys, itertools
ps = [int(x) for x in sys.argv[1].split(",")]; n = len(ps)
def count(ax, j, unused):
    if ax < 0: return 1
    if j == ps[ax]: return count(ax - 1, 1, unused)
    if j not in unused[ax]: return count(ax, j + 1, unused)
    tot = 0
    opts = [[0] + sorted(unused[a]) for a in range(ax)]
    for choice in itertools.product(*opts):
        for a, c in enumerate(choice):
            if c: unused[a].discard(c)
        tot += count(ax, j + 1, unused)
        for a, c in enumerate(choice):
            if c: unused[a].add(c)
    return tot
print(ps, count(n - 1, 1, [set(range(1, p)) for p in ps]))
