"""cubic/beyond/merge-parts2.py HUBS OF [EXPECTED-DATA] : adds up the parts of the twelve-coset search into fast-order-HUBS.tsv.  For a part
that ended (its print-out has its last line) its table is taken; for a part that was cut at its bound, its saved tally
(fast-order-HUBS.part-P-of-OF.partial.tsv, whose first line names the last skeleton treated, L) and the table of the run that
finished it (fast-order-HUBS.part-P-of-OF.rest-after-L.tsv, whose print-out must have its last line).  A kind of result counts
as built if a part built it.  With EXPECTED-DATA the sum of the data must be that number (from count-data.py)."""
import os, re, sys
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS, OF = sys.argv[1], int(sys.argv[2]); tally = {}; built = set(); how = []
def add(f, skip_first=False):
    for l in open(f, encoding='utf-8').read().split('\n')[1:]:
        if l.strip():
            kind, k, P, n, cnt, b = l.split('\t'); key = (kind, int(k), int(P), int(n)); tally[key] = tally.get(key, 0) + int(cnt)
            if b == 'yes': built.add(key)
for p in range(OF):
    tag = 'fast-order-%s.part-%d-of-%d' % (HUBS, p, OF); out = open(B + tag + '.out', encoding='utf-8').read()
    if 'with no multiple of 336, the smallest' in out: add(B + tag + '.tsv'); how.append('part %d whole' % p)
    else:
        head = open(B + tag + '.partial.tsv', encoding='utf-8').readline(); L = int(re.search(r'skeleton number (\d+)', head).group(1)); rest = tag + '.rest-after-%d' % L
        assert os.path.exists(B + rest + '.tsv') and 'with no multiple of 336, the smallest' in open(B + rest + '.out', encoding='utf-8').read(), 'part %d was cut after skeleton %d and its rest is not there or did not end' % (p, L)
        add(B + tag + '.partial.tsv'); add(B + rest + '.tsv'); how.append('part %d: its saved tally up to skeleton %d and the rest by a second run' % (p, L))
total = sum(tally.values())
if len(sys.argv) > 3: assert total == int(sys.argv[3]), 'THE SUM OF THE DATA IS %d, NOT %s' % (total, sys.argv[3])
with open(B + 'fast-order-%s.tsv' % HUBS, 'w', encoding='utf-8') as f:
    f.write('kind\tk\tP\tn\tdata\tbuilt\n')
    for key, cnt in sorted(tally.items(), key=lambda x: (x[0][3], x[0][0], x[0][2])): f.write('%s\t%d\t%d\t%d\t%d\t%s\n' % (key[0], key[1], key[2], key[3], cnt, 'yes' if key in built else 'no'))
ns = sorted({key[3] for key in tally}); print('; '.join(how)); print('%s hub cosets, %d parts added up: %d data%s, %d kinds of result; the smallest orders: %s; with no multiple of 336: %s' % (HUBS, OF, total, ' (as counted beforehand)' if len(sys.argv) > 3 else '', len(tally), ns[:8], [n for n in ns if n % 336][:6]))
