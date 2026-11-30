# Referee (main copy): my W_5 for every vector p held against every pair "(p): value" of the author's hw.out (a data file,
# read as text; path given as argument).
import sys, re, itertools
import numpy as np
WT = {0: 6, 2: 4, -2: 4, 4: 1, -4: 1}
text = open(sys.argv[1]).read().splitlines()
for sizes in ((4, 4, 4, 2, 2), (6, 4, 2, 2, 2), (8, 2, 2, 2, 2)):
    cls = []; s = 0
    for r in sizes:
        cls.append(list(range(s, s + r))); s += r
    S = []
    for g in range(1 << 16):
        sg = [1 - 2 * ((g >> t) & 1) for t in range(16)]
        sums = {sum(sg[t] for t in cl) for cl in cls}
        if len(sums) == 1 and 0 not in sums: S.append(sg)
    S = np.array(S)
    mine = {}
    for Y in itertools.combinations(range(16), 4):
        tau = -S[:, list(Y)].sum(1)
        W = sum(WT[int(t)] for t in tau)
        p = tuple(sum(1 for y in Y if y in cl) for cl in cls)
        # classes of equal size exchanged: sort the entries within each block of equal sizes, largest first
        key = []
        for size in sorted(set(sizes), reverse=True):
            key += sorted((p[t] for t in range(5) if sizes[t] == size), reverse=True)
        mine.setdefault(tuple(key), set()).add(W)
    line = [l for l in text if l.startswith("sizes " + str(sizes))][0]
    pairs = re.findall(r"\((\d), (\d), (\d), (\d), (\d)\): (\d+)", line.split("exchanged):")[1])
    theirs = {tuple(int(x) for x in q[:5]): int(q[5]) for q in pairs}
    diff = [(k, sorted(mine.get(k, [])), v) for k, v in theirs.items() if mine.get(k) != {v}]
    missing = [k for k in mine if k not in theirs]
    print("sizes", sizes, ": |N_5| =", len(S), "; vectors up to exchange: mine", len(mine), ", the author's line", len(theirs),
          "; values that differ:", diff, "; vectors of mine not in the author's line:", missing, "; largest:", max(max(v) for v in mine.values()))
