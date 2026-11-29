"""A test of the main theorem that leaves out no configuration of its family: EVERY multiset of nine elements on Z_105
whose classes modulo 7 fill all seven residues and whose classes modulo 5 fill all five (both primes live), up to
renaming the elements; every count from the definition (all 512 signings, all eight divisors of 105).
usage: exh105.py k   (k = 0: classes modulo 7 of sizes (3,1,1,1,1,1,1);  k = 1: sizes (2,2,1,1,1,1,1))
How the list is made: the partition modulo 7 is fixed (one representative for each of the two kinds of sizes); the
partitions of the nine elements into exactly five blocks (modulo 5) are taken one from each orbit of the group of the
permutations that keep the partition modulo 7 (orbits found as connected components under generators of that group);
the partition modulo 3 runs through ALL partitions into at most three blocks (no reduction).
Asserted: at most 96 bad signings; exactly 96 if and only if critical; otherwise at most 94."""
import sys, time
from lib import *

k = int(sys.argv[1]); m = 9; t0 = time.time()
def set_partitions(m, maxblocks):
    def rec(prefix, used):
        if len(prefix) == m: yield tuple(prefix); return
        for x in range(min(used + 1, maxblocks)):
            yield from rec(prefix + [x], max(used, x + 1))
    yield from rec([], 0)
P3 = list(set_partitions(m, 3)); P5 = [p for p in set_partitions(m, 5) if max(p) == 4]
r7 = [(0, 0, 0, 1, 2, 3, 4, 5, 6), (0, 0, 1, 1, 2, 3, 4, 5, 6)][k]
if k == 0: gens = [(0, 1), (1, 2), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]          # transpositions keeping r7
else: gens = [(0, 1), (2, 3), (4, 5), (5, 6), (6, 7), (7, 8), 'swap pairs']
def act(g, p):
    q = list(p)
    if g == 'swap pairs': q[0], q[1], q[2], q[3] = p[2], p[3], p[0], p[1]
    else: q[g[0]], q[g[1]] = p[g[1]], p[g[0]]
    return canon(q)
for g in gens: assert act(g, r7) == canon(r7)                                       # the generators keep the partition modulo 7
seen = set(); reps = []
for p in P5:
    if p in seen: continue
    reps.append(p); stack = [p]; seen.add(p)
    while stack:
        x = stack.pop()
        for g in gens:
            y = act(g, x)
            if y not in seen: seen.add(y); stack.append(y)
assert len(seen) == len(P5)
print('k = %d: partitions modulo 3 (at most three blocks): %d; partitions into exactly five blocks: %d, orbits: %d' % (k, len(P3), len(P5), len(reps)))
divs = divisors(105); hist = {}; n94 = {}; nconf = 0; ncrit = 0
def sizes(p):
    cnt = {}
    for x in p: cnt[x] = cnt.get(x, 0) + 1
    return tuple(sorted(cnt.values(), reverse=True))
s7 = sizes(r7)
v3 = [bad_at(list(p), 3) for p in P3]; v7 = bad_at(list(r7), 7)
v21 = [bad_at([crt((p[e], r7[e]), (3, 7))[0] for e in range(m)], 21) for p in P3]
for r5 in reps:
    s5 = sizes(r5); v5 = bad_at(list(r5), 5); v35 = bad_at([crt((r5[e], r7[e]), (5, 7))[0] for e in range(m)], 35)
    base = v5 | v7 | v35
    for i3, p in enumerate(P3):
        B = [crt((p[e], r5[e], r7[e]), (3, 5, 7))[0] for e in range(m)]
        Bad = base | v3[i3] | v21[i3] | bad_at(B, 15) | bad_at(B, 105); cnt = int(Bad.sum()); nconf += 1
        s3 = sizes(p)
        crit = s3 == (7, 1, 1) and s5 == (5, 1, 1, 1, 1) and s7 == (3, 1, 1, 1, 1, 1, 1)
        if crit: assert cnt == 96, (B, cnt); ncrit += 1
        else:
            assert cnt <= 94, (B, cnt)
            if cnt == 94: n94[(s3, s5, s7)] = n94.get((s3, s5, s7), 0) + 1
        hist[cnt] = hist.get(cnt, 0) + 1
        if nconf % 997 == 1:                       # now and then: the same count through bad_all (nothing precomputed)
            assert int(union(bad_all(B, 105).values(), m).sum()) == cnt
print('configurations gone through:', nconf, '; critical:', ncrit, '(each exactly 96); every other at most 94')
print('sizes (mod 3, mod 5, mod 7) of the configurations with exactly 94 (number of configurations):')
for key, v in sorted(n94.items()): print('   ', key, v)
print('numbers of bad signings (number: configurations):', sorted(hist.items()))
print('no assertion failed; seconds: %.0f' % (time.time() - t0))
