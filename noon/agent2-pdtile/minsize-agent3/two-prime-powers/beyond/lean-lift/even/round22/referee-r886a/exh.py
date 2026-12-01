# Referee's own: ALL classes of eight and of six on a small modulus (up to translation: 0 is an element),
# Lemmas L6 / L8 asserted for each; then ALL triples, by the distinct profiles of the classes:
# Lemma III886 and Remark L asserted for each triple of profiles.
import sys, itertools, time
from collections import Counter
from reftrip import profile, check_class, check_triple, new_stats, triple_count

n = int(sys.argv[1])
t0 = time.time()
stats = new_stats()
reps = {8: {}, 6: {}}
num = {8: 0, 6: 0}
for m in (8, 6):
    for rest in itertools.combinations_with_replacement(range(n), m - 1):
        el = [0] + list(rest)
        p = profile(el, n)
        check_class(p, stats)
        num[m] += 1
        key = (tuple(sorted(p.groups.items())), tuple(sorted(p.o.items())), tuple(sorted(p.z.items())))
        if key not in reps[m]:
            reps[m][key] = p
print("modulus", n, ": classes of eight with the element 0:", num[8], "; of six:", num[6],
      "; distinct profiles:", len(reps[8]), len(reps[6]), "; seconds %.0f" % (time.time() - t0), flush=True)
best = 0
arg = None
cnts = Counter()
P8 = list(reps[8].values())
P6 = list(reps[6].values())
ntr = 0
for i, a in enumerate(P8):
    for b in P8[i:]:
        for c in P6:
            if not (a.O or b.O or c.O):
                continue
            cnt, F, Gm, E = check_triple([a, b, c], stats, tag='exh')
            ntr += 1
            if cnt > best:
                best, arg = cnt, ([a.elems, b.elems, c.elems], E)
print("triples of distinct profiles counted (unordered in the two classes of eight; some O not empty):", ntr)
print("largest count:", best, "at", arg)
print("largest count by number of exponents:", dict(sorted(stats['maxE'].items())))
print("ALL ASSERTIONS HELD; seconds %.0f" % (time.time() - t0))
