# per kind of search and size: runs, multisets counted (sum over the runs; different multisets within a run), best count
import json
from math import comb
rows = [json.loads(l) for l in open('results.jsonl')]


def label(r):
    k = r['kind']
    if k == 'K4 walk 5,7,11' and r.get('seed') == 1:
        k = 'K4 walk 5,7,11, single moves only'
    elif k.startswith('K4 walk'):
        k += ', with pair moves'
    return '%s; modulus %d' % (k, r['n'])


kinds = []
for r in rows:
    k = label(r)
    if k not in kinds:
        kinds.append(k)
ms = sorted(set(r['m'] for r in rows))
print('| kind | ' + ' | '.join('m=%d' % m for m in ms) + ' |')
print('|---|' + '---|' * len(ms))
for k in kinds:
    cells = []
    for m in ms:
        rr = [r for r in rows if label(r) == k and r['m'] == m]
        if not rr:
            cells.append('')
            continue
        b = max(r['count'] for r in rr)
        hits = sum(1 for r in rr if r['count'] == b)
        cells.append('%d [%d counted%s]' % (b, sum(r['counted'] for r in rr), ('; %d runs, best in %d' % (len(rr), hits)) if len(rr) > 1 else ''))
    print('| %s | ' % k + ' | '.join(cells) + ' |')
print()
print('best of all kinds, as a share of C(m, m/2):')
for m in ms:
    b = max(r['count'] for r in rows if r['m'] == m)
    print('m=%d: %d = %.6f C(m,m/2) = %.6f 2^m' % (m, b, b / comb(m, m // 2), b / 2 ** m))
