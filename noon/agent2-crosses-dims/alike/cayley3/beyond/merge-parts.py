"""cubic/beyond/merge-parts.py HUBS OF : adds up the tables fast-order-HUBS.part-P-of-OF.tsv (P = 0 .. OF-1; every part must be there and
its print-out must end with its last line) into fast-order-HUBS.tsv; a kind of result counts as built if a part built it."""
import sys, os
B = '/home/agent2/cayley-census/cubic/beyond/'; HUBS, OF = sys.argv[1], int(sys.argv[2]); tally = {}; built = set(); head = None
for p in range(OF):
    f = B + 'fast-order-%s.part-%d-of-%d.tsv' % (HUBS, p, OF); assert os.path.exists(f), 'missing: ' + f
    out = open(B + 'fast-order-%s.part-%d-of-%d.out' % (HUBS, p, OF), encoding='utf-8').read(); assert 'with no multiple of 336, the smallest' in out, 'a part did not end: %d' % p
    L = open(f, encoding='utf-8').read().split('\n'); head = L[0]
    for l in L[1:]:
        if l.strip():
            kind, k, P, n, cnt, b = l.split('\t'); key = (kind, int(k), int(P), int(n)); tally[key] = tally.get(key, 0) + int(cnt)
            if b == 'yes': built.add(key)
with open(B + 'fast-order-%s.tsv' % HUBS, 'w', encoding='utf-8') as f:
    f.write(head + '\n')
    for key, cnt in sorted(tally.items(), key=lambda x: (x[0][3], x[0][0], x[0][2])): f.write('%s\t%d\t%d\t%d\t%d\t%s\n' % (key[0], key[1], key[2], key[3], cnt, 'yes' if key in built else 'no'))
ns = sorted({key[3] for key in tally}); print('%s hub cosets, %d parts added up: %d data, %d kinds of result; the smallest orders: %s; with no multiple of 336: %s' % (HUBS, OF, sum(tally.values()), len(tally), ns[:8], [n for n in ns if n % 336][:6]))
