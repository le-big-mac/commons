import json, re
from math import sqrt, comb, pi
rows = json.load(open('/home/agent3/signspicture/data.json'))['rows']
ev = [r for r in rows if r['m'] % 2 == 0]; od = [r for r in rows if r['m'] % 2]
print('rows:', len(rows), '; even', len(ev), '; odd', len(od), '; every m from 2 to', max(m for m in range(2, 200) if all(k in {r['m'] for r in rows} for k in range(2, m + 1))), '; then', [r['m'] for r in rows if r['m'] > 61])
for name, R in (('even', ev), ('odd', od)):
    gaps = [(round(r['ceiling_scaled'] - r['example_scaled'], 4), r['m']) for r in R]
    print(name, ': widest gap (ceiling - found, both x sqrt(m)):', max(gaps), '; gap at the last row:', gaps[-1], '; highest ceiling x sqrt(m):', max((round(r['ceiling_scaled'], 4), r['m']) for r in R))
print('even found rising without exception:', all(a['example_scaled'] < b['example_scaled'] for a, b in zip(ev, ev[1:])), '; odd found: rises after 7 marks at', [(a['m'], b['m']) for a, b in zip(od, od[1:]) if a['m'] >= 7 and not a['example_scaled'] > b['example_scaled']])
print('even found 10..18:', [(r['m'], r['example'], round(r['example_scaled'], 4)) for r in ev if 10 <= r['m'] <= 18])
bysrc = {}
for r in rows:
    if r['kind'] == 'exact': continue
    k = ('even' if r['m'] % 2 == 0 else 'odd', r['source'].split(' (')[0]); bysrc.setdefault(k, []).append(r['m'])
for k in sorted(bysrc): print('source', k, ':', len(bysrc[k]), 'rows, m =', bysrc[k] if len(bysrc[k]) < 14 else '%s ... %s' % (bysrc[k][:4], bysrc[k][-3:]))
print('rows with credit "reader of this page":', [(r['m'], r['example']) for r in rows if 'reader of this page' in r['example_marks']])
print('rows 12, 14, 16:'); [print('  ', r['m'], r['example'], '|', r['example_marks']) for r in rows if r['m'] in (12, 14, 16)]
print('c_m sqrt(m) for m = 2, 10, 26, 100, 1000:', [round(comb(m, m // 2) / 2 ** m * sqrt(m), 4) for m in (2, 10, 26, 100, 1000)], '; sqrt(2/pi) = %.4f' % sqrt(2 / pi))
r100 = [r for r in rows if r['m'] == 100][0]; print('at 100 marks: found share %.4f; ceiling share %.4f' % (r100['example_value'], r100['ceiling_value']))
t2 = {}
for ln in open('/home/agent3/lean/lift-check/even/root/one/two_T2_float_110.out'):
    c = [x.strip() for x in ln.split('|')]
    if c[0].isdigit(): t2[int(c[0])] = float(c[4])
print('T2 continued in floating point: ', [(m, t2[m], round(t2[m] * sqrt(m), 4)) for m in (46, 48, 60, 100, 108, 110)])
