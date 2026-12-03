# prints the main table from best.json, ready for the report
import json
best = json.load(open('best.json'))
keys = sorted(best, key=lambda k: (best[k]['m'], best[k]['family']))
print('| m | family | count | modulus | count/2^m | count/C(m,m/2) | share of 0.0034766*2^m | share of 0.0046355*2^m | share of 0.035*C(m,m/2) | largest class mod L* | L* | checks |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for k in keys:
    e = best[k]
    chk = e['second'].replace('second method over', '2nd method,').replace('no second count', 'no 2nd count')
    print('| %d | %s | %d | %d | %.6f | %.6f | %.4f | %.4f | %.4f | %d | %d | %s |' % (
        e['m'], e['family'], e['count'], e['modulus'], e['over_2m'], e['over_C'], e['share_0034766'], e['share_0046355'], e['share_035C'],
        e['largest_class_mod_Lstar'], e['Lstar'], chk))
print()
print('largest shares over the rows with m >= 26:')
rows = [best[k] for k in keys if best[k]['m'] >= 26]
for f in ('share_0034766', 'share_0046355', 'share_035C', 'share_of_J_bound_for_largest_class'):
    e = max(rows, key=lambda x: x[f])
    print('  %s: %.4f at m=%d, family %s' % (f, e[f], e['m'], e['family']))
print()
for k in keys:
    e = best[k]
    if e['family'] == 'A':
        print('m=%d A: Z_%d, residues^multiplicities: %s' % (e['m'], e['modulus'], ' '.join('%d^%d' % (r, c) for r, c in zip(e['residues'], e['multiplicities']))))
    else:
        if e['how'].startswith('as found'):
            print('m=%d B: the same multiset as A (every class modulo L* has at most 2 elements)' % e['m'])
        else:
            print('m=%d B: %s; %d different residues, largest multiplicity %d' % (e['m'], e['how'], len(e['residues']), max(e['multiplicities'])))
print()
print('the smaller family on two primes (modulus 35, every residue at most twice, every class modulo 5 and modulo 7 occupied, so L* = 35):')
from math import comb
rows = [json.loads(l) for l in open('results.jsonl')]
for m in sorted(set(r['m'] for r in rows)):
    rr = [r for r in rows if r['m'] == m and r['kind'].endswith(' B') and r['n'] == 35]
    if rr:
        b = max(rr, key=lambda r: r['count'])
        a = max(r['count'] for r in rows if r['m'] == m)
        p = b['parts']
        print('  m=%d: %d = %.6f C(m,m/2) = %.4f of the best count of all kinds; rows %s cols %s; bad at 35 only: %d' % (
            m, b['count'], b['count'] / comb(m, m // 2), b['count'] / a, b['rows'], b['cols'], p['kpq'] - p['rows_identical'] - p['cols_identical']))
print()
print('kinds at 22 and 24:')
def label(r):
    k = r['kind']
    if k == 'K4 walk 5,7,11' and r.get('seed') == 1:
        k = 'K4 walk 5,7,11, single moves only'
    elif k.startswith('K4 walk'):
        k += ', with pair moves'
    return '%s; modulus %d' % (k, r['n'])
kinds = []
for r in rows:
    if label(r) not in kinds:
        kinds.append(label(r))
for k in kinds:
    out = []
    for m in (22, 24):
        rr = [r for r in rows if label(r) == k and r['m'] == m]
        if rr:
            b = max(r['count'] for r in rr)
            out.append('m=%d: %d (%d counted%s)' % (m, b, sum(r['counted'] for r in rr), '; %d runs, %d of them reach it' % (len(rr), sum(1 for r in rr if r['count'] == b)) if len(rr) > 1 else ''))
    if out:
        print('  %s: %s' % (k, '; '.join(out)))
print()
print('multisets counted, all kinds and runs together, by size:')
for m in sorted(set(r['m'] for r in rows)):
    print('  m=%d: %d' % (m, sum(r['counted'] for r in rows if r['m'] == m)))
print('  all sizes: %d' % sum(r['counted'] for r in rows))
