# How the best count of each size splits among the divisors (as N24 splits 30928), by exact recounts on the reduced
# moduli: bad at 5; more at 25; more at 125; bad at 7; bad only at a product 5^j * 7; new at 11; new at 13.
# Also, for the two-prime tables started from the cross: the signings bad at 35 and neither at 5 nor at 7.
import json
from math import comb
import nlib

rows = [json.loads(l) for l in open('results.jsonl')]
ms = sorted(set(r['m'] for r in rows))
print('| m | count | bad at 5 | more at 25 | more at 125 | bad at 7 | only at a product 5^j*7 | new at 11 | new at 13 | lists: tower at 5; at 7; at 11; at 13 |')
print('|---|---|---|---|---|---|---|---|---|---|')
for m in ms:
    r = max([x for x in rows if x['m'] == m], key=lambda x: x['count'])
    n = r['n']
    res, mult = r['res'], r['mult']

    def red(n0):
        d = {}
        for b, c in zip(res, mult):
            d[b % n0] = d.get(b % n0, 0) + c
        rs = sorted(d)
        return rs, [d[x] for x in rs]

    f = nlib.prime_factors(n)
    k5 = f.get(5, 0)
    c5 = [nlib.count(5 ** j, *red(5 ** j)) for j in range(1, k5 + 1)]
    at5 = c5[0] if c5 else 0
    at25 = c5[1] - c5[0] if k5 >= 2 else 0
    at125 = c5[2] - c5[1] if k5 >= 3 else 0
    at7 = nlib.count(7, *red(7)) if 7 in f else 0
    n57 = 5 ** k5 * (7 if 7 in f else 1)
    c57 = nlib.count(n57, *red(n57))
    comp = c57 - (c5[-1] if c5 else 0) - at7
    cur = n57
    new = {}
    for p in (11, 13):
        if p in f:
            v = nlib.count(cur * p, *red(cur * p))
            new[p] = v - (nlib.count(cur, *red(cur)) if cur != n57 else c57)
            cur *= p
    total = c57 + sum(new.values())
    assert total == r['count'], (m, total, r['count'])
    assert cur == n
    lists = []
    for q in [5 ** j for j in range(1, k5 + 1)] + [p for p in (7, 11, 13) if p in f]:
        sz = {}
        for b, c in zip(res, mult):
            sz[b % q] = sz.get(b % q, 0) + c
        lists.append('%d: %s' % (q, sorted(sz.values(), reverse=True)))
    print('| %d | %d | %d | %d | %d | %d | %d | %d | %d | %s |' % (m, r['count'], at5, at25, at125, at7, comp, new.get(11, 0), new.get(13, 0), '; '.join(lists)))
print()
print('two-prime tables started from the cross (modulus 35): count, of them bad at 35 and neither at 5 nor at 7')
for r in rows:
    if r['kind'].startswith('K3c'):
        p = r['parts']
        print('m=%d: %d, of them %d' % (r['m'], r['count'], p['kpq'] - p['rows_identical'] - p['cols_identical']))
