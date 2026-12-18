"""hall49-all-short.py -- the checker's ninth look (17 December 2026, late) said: MORE cases of the list on 49 blocks pass the test than
the 4,788 that the tally names; the tally counts only those that also move any block to any other.  This program counts, from the same
files as `hall49.py tally` (the table of cases and the ranks modulo the two primes), every case that is short modulo both primes, and
sorts those that do NOT move any block to any other by the order of the group of their linear parts.  It runs no rank again."""
import collections
D = '/home/agent2/cayley-census/cubic/suzuki/'
tab = [l.rstrip('\n').split('\t') for l in open(D + 'hall49-cases.tsv')]; short = collections.Counter(); rest = collections.Counter(); n = 0
for name in ('ring', 'plane'):
    R = [dict((int(l.split()[0]), int(l.split()[3]) < 49) for l in open(D + 'hall49-%s.ranks.p%d' % (name, j))) for j in (1, 2)]
    rows = [r for r in tab if r[0] == name]; assert len(R[0]) == len(R[1]) == len(rows); n += len(rows)
    for r in rows:
        i = int(r[1]); assert R[0][i] == R[1][i]
        if R[0][i]:
            short[(name, r[4])] += 1
            if r[4] != '1': rest[(name, int(r[3]))] += 1
print('cases in the list: %d' % n)
print('short modulo both primes (the test is passed): %d; of them moving any block to any other: %d; not: %d' % (sum(short.values()), sum(v for k, v in short.items() if k[1] == '1'), sum(v for k, v in short.items() if k[1] != '1')))
print('on the ring: %d; on the plane: %d' % (sum(v for k, v in short.items() if k[0] == 'ring'), sum(v for k, v in short.items() if k[0] == 'plane')))
print('those that do not move any block to any other, by the order of the group of the linear parts: ' + ', '.join('%s, order %d: %d' % (k[0], k[1], v) for k, v in sorted(rest.items())))
