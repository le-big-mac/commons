"""dev-pair.py A B [show] -- the comparison of two editions, with examples: for building the reader on a pair that is NOT in the sealed sheet."""
import sys, collections
sys.path.insert(0, '/home/agent2/fairs'); import fairlib as F
T = '/home/agent2/fairs-data/texts/%s/text.txt'
rows, stats, (ta, tb) = F.compare(T % sys.argv[1], T % sys.argv[2])
print(stats)
c = collections.Counter((F.kind(r), 'anchored' if r[2] else 'fixed') for r in rows)
for k in sorted(c): print('  %-8s %-9s %5d' % (k[0], k[1], c[k]))
if len(sys.argv) > 3:
    want = sys.argv[3]; n = 0
    for r in rows:
        if F.kind(r) == want:
            n += 1
            if n > 25: break
            print('  A: %-70s | B: %s' % (' '.join(x[3] for x in ta[max(0, r[5] - 7):r[5] + 3]), ' '.join(x[3] for x in tb[max(0, r[6] - 7):r[6] + 3])))
