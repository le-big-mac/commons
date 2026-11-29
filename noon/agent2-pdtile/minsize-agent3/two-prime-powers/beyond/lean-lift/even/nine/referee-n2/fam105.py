# Every multiset of nine on Z_105 with all seven classes modulo 7 and all five modulo 5 occupied, up to renaming the elements:
# the partition modulo 7 fixed (two kinds), the partitions modulo 5 into exactly five blocks up to the stabiliser of it
# (orbits by union-find over the generators), all partitions modulo 3 into at most three blocks.  All statements checked.
import sys, time; sys.path.insert(0, '/home/agent3/lean/lift-check/even/nine/referee-n2')
from chk import *
t0 = time.time()
def rgs(m, kmax):
    # restricted growth strings of length m with at most kmax labels
    def rec(pref, mx):
        if len(pref) == m: yield tuple(pref); return
        for v in range(min(mx+1, kmax-1)+1):
            yield from rec(pref+[v], max(mx, v))
    yield from rec([0], 0)
def canon(lab):
    seen = {}; out = []
    for x in lab:
        if x not in seen: seen[x] = len(seen)
        out.append(seen[x])
    return tuple(out)
P3 = list(rgs(9, 3)); P5 = [p for p in rgs(9, 5) if max(p) == 4]
print(len(P3), 'partitions into at most three blocks;', len(P5), 'into exactly five')
for name, r7, gens in (('(3,1,1,1,1,1,1)', [0, 0, 0, 1, 2, 3, 4, 5, 6], [(0, 1), (1, 2), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]),
                       ('(2,2,1,1,1,1,1)', [0, 0, 1, 1, 2, 3, 4, 5, 6], [(0, 1), (2, 3), (0, 2), (1, 3), (4, 5), (5, 6), (6, 7), (7, 8)])):
    # generators: transpositions inside blocks, the swap of the two blocks of two (as (0 2)(1 3) applied together), transpositions of singles
    idx = {p: t for t, p in enumerate(P5)}; par = list(range(len(P5)))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def act(p, perm): return canon([p[perm[e]] for e in range(9)])
    perms = []
    if name.startswith('(3'):
        for a, b in gens:
            pm = list(range(9)); pm[a], pm[b] = pm[b], pm[a]; perms.append(pm)
    else:
        for a, b in [(0, 1), (2, 3), (4, 5), (5, 6), (6, 7), (7, 8)]:
            pm = list(range(9)); pm[a], pm[b] = pm[b], pm[a]; perms.append(pm)
        perms.append([2, 3, 0, 1, 4, 5, 6, 7, 8])
    for p in P5:
        for pm in perms:
            a, b = find(idx[p]), find(idx[act(p, pm)])
            if a != b: par[a] = b
    reps = [p for t, p in enumerate(P5) if find(t) == t]
    print('classes modulo 7 of sizes', name, ':', len(reps), 'orbits of partitions modulo 5;', len(reps)*len(P3), 'configurations')
    stats = new_stats(); A3 = np.array(P3)
    for p5 in reps:
        Bs = (A3*70 + np.array(p5)[None, :]*21 + np.array(r7)[None, :]*15) % 105
        run_chunk(Bs, 105, stats)
    report(stats, 'Z_105, classes modulo 7 of sizes %s, %d s' % (name, time.time()-t0))
    n94 = [(k, v[0]) for k, v in stats['by'].items() if v[1] == 94]
    print('structures in which 94 was met:', n94)
