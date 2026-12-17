"""cubic/beyond/three-free-parts.py HUBS KIND OF : adds up the parts of three-free.py HUBS run KIND PART OF (PART = 0 .. OF-1): the
tallies three-free-HUBS.kind-KIND.part-PART-of-OF.tsv are summed row by row into three-free-HUBS.kind-KIND.tsv, and the files
of found skeletons are joined into three-free-HUBS.kind-KIND.free.jsonl.  Every part must have ended (its print-out
three-free-HUBS.kind-KIND.part-PART-of-OF.out must hold the line "done")."""
import collections, sys
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS_ARG, KIND, OF = sys.argv[1], sys.argv[2], int(sys.argv[3]); stem = 'three-free-%s.kind-%s' % (HUBS_ARG, KIND)
tally = collections.Counter(); free = []; nsk = 0
for p in range(OF):
    name = '%s.part-%d-of-%d' % (stem, p, OF); out = open(B + name + '.out', encoding='utf-8').read(); assert '\ndone (' in out, 'part %d has not ended' % p
    for l in list(open(B + name + '.tsv', encoding='utf-8'))[1:]:
        r = l.rstrip('\n').split('\t'); assert len(r) == 5 and r[0] == KIND; tally[tuple(r[:4])] += int(r[4]); nsk += int(r[4])
    free += [l for l in open(B + name + '.free.jsonl', encoding='utf-8') if l.strip()]
with open(B + stem + '.tsv', 'w', encoding='utf-8') as f:
    f.write('kind\tP\tthree\thow\tskeletons\n')
    for key, c in sorted(tally.items(), key=lambda x: (x[0][0], x[0][2], int(x[0][1]) if x[0][1] != '-' else 0)): f.write('\t'.join(key) + '\t%d\n' % c)
open(B + stem + '.free.jsonl', 'w', encoding='utf-8').write(''.join(free))
fr = sorted((key[1], c) for key, c in tally.items() if key[2] == '3 does not divide')
print('%s hub cosets, kind %s, %d parts added up: %d skeletons; 3 does not divide the order of the group on the cosets for: %s' % (HUBS_ARG, KIND, OF, nsk, fr if fr else 'NONE'))
