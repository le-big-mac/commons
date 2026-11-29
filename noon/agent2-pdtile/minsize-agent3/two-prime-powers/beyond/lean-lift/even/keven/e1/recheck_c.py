"""The decorations at which the first run of test_c.py reported a failure of (i) (its generator let the layer leave
its class when 9 does not divide L): the same check with the layer taken as the elements prime to 3."""
import glob, ast
import numpy as np
from tools import *
seen = set(); two = 0; ok = 0; bad = 0; wrong_layer = 0
for f in sorted(glob.glob('test_c-6*.first-run-generator-bug.out')):
    for line in open(f):
        if not line.startswith('FAIL'): continue
        L = int(line.split()[2]); D = ast.literal_eval(line[line.index('['):line.rindex(']') + 1])
        if (L, tuple(D)) in seen: continue
        seen.add((L, tuple(D)))
        cl = {b % 3 for b in D if b % 3}
        if len(cl) != 1: two += 1; continue          # elements in both classes or in none: outside the proposition
        r = len(D); S = signs(r); ct = [i for i in range(r) if D[i] % 3]; c0 = [i for i in range(r) if D[i] % 3 == 0]
        T = [D[i] for i in ct]; E0 = [D[i] for i in c0]; good = True
        for d in divisors(L):
            ex, v = value(S, D, list(range(r)), d)
            if d % 3 == 0 and d % 9:
                m = d // 3; fl = flat(S, T, ct, m); e0, v0 = value(S, E0, c0, m)
                good &= np.array_equal(ex, fl & e0) and np.array_equal(v[ex], v0[ex])
            if d % 9 == 0:
                fl = flat(S, T, ct, d); e0, v0 = value(S, E0, c0, d)
                good &= np.array_equal(ex, fl & e0) and np.array_equal(v[ex], v0[ex])
        ok += good; bad += not good
print(f"{len(seen)} different decorations with a reported failure; elements prime to 3 in two classes or none: {two}; in one class: {ok + bad}, of which (i), (ii) hold with the right layer in {ok} and fail in {bad}")
