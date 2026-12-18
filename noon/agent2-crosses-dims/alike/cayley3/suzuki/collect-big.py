"""collect-big.py -- fill-Sz8.tsv, a line for each Cayley graph of Sz(8): its number, kind, orders, the two defects (n minus the rank of
A + I and of A^2 + 2A - I on the order-13 coset graph, first prime), the verdict, and nothing in the census's column (the census ends at
5000 points).  A graph that does not pass every test of verdicts.py: "no (a test is failed)".  The others: the verdict in
big/graph-K.verdict (written by fill-quot.py or fill-big.py); a graph that passes every test and has no verdict yet is left out, and the
scorer then says NOT DECIDED."""
import json, os
D = '/home/agent2/cayley-census/cubic/suzuki/'
import sys
sys.path.insert(0, D)
import verdicts
T, odd = verdicts.load(D); S = json.load(open(D + 'sets-Sz8.json'))['sets']; assert len(T) == len(S)
A = {int(l.split()[0]): (int(l.split()[1]) - int(l.split()[2]), int(l.split()[1]) - int(l.split()[3])) for l in open(D + 'ranks-Sz8-h13.p1.out')}
rows = []; tally = {}
for k in sorted(A):
    both = T[k]['all']
    if not both: ans = 'no (a test is failed)'
    else:
        v = D + 'big/graph-%d.verdict' % k
        if not os.path.exists(v): tally['no verdict yet'] = tally.get('no verdict yet', 0) + 1; continue
        t = open(v).read().split('\t'); assert int(t[0]) == k and t[1] in ('yes', 'no', 'undecided'); ans = t[1]
        if ans == 'yes': assert os.path.exists(D + 'found-Sz8/graph-%d.h-3.packing.json' % k)
    tally[ans] = tally.get(ans, 0) + 1; rows.append('%d\t%s\t%s\t%d\t%d\t%s\t\n' % (k, S[k]['kind'], ' '.join(map(str, S[k]['orders'])), A[k][0], A[k][1], ans))
open(D + 'fill-Sz8.tsv', 'w').write(''.join(rows)); print('fill-Sz8.tsv: %d lines; %s' % (len(rows), '; '.join('%s: %d' % kv for kv in sorted(tally.items()))))
