import sys, json, re
from fractions import Fraction as Fr
from math import sqrt
sys.path.insert(0, '/home/agent3/signspicture/reader-tools')
from mine import bad_count
W12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]
A = [0, 0] + [(x - 5) % 45 for x in W12]; print('14 marks on Z_45', sorted(A), '->', Fr(bad_count(A, 45), 2 ** 14), 'by all', 2 ** 14, 'signings (the page: 1001/4096; the third text\'s search: 1003/4096)')
W14 = [9, 24, 58, 58, 72, 75, 102, 126, 141, 167, 174, 185, 207, 219]
B = [0, 0] + [(x - 141) % 225 for x in W14]; print('16 marks on Z_225', sorted(B), '->', Fr(bad_count(B, 225), 2 ** 16), 'by all', 2 ** 16, 'signings (the page: 3771/16384 = 7542/32768)')
# the tables of the page against data.json, every row and every cell (as rendered in the browser, desk-light)
g = json.load(open('/home/agent3/signspicture/reader-tools/shots/geometry.json'))['desk-light']['tables']
rows = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
def times(k): return 'once' if k == 1 else 'twice' if k == 2 else '%d times' % k
n = 0; bad = 0
for t in g:
    for tr in t[1:]:
        m = int(tr[0]); r = rows[m]; n += 1
        ceil = r.get('ceiling') or ('below 1/√m' if m % 2 else 'at most 1.56/√m')
        if r['kind'] == 'exact': ceil += ' (exact)'
        ex = r.get('example') or '%.6f' % r['example_value']
        mk = re.sub(r'the heavy hour (\d+) times', lambda mm: 'one hour marked ' + times(int(mm.group(1))), r['example_marks'])
        ok = tr[1] == ceil and tr[2] == '%.4f' % r['ceiling_scaled'] and tr[3] == ex and tr[4] == '%.4f' % r['example_scaled'] and tr[5] == mk
        # and the scaled numbers recomputed from the fractions
        if r.get('ceiling'): ok = ok and abs(float(Fr(r['ceiling'])) * sqrt(m) - r['ceiling_scaled']) < 1e-12
        if r.get('example'): ok = ok and abs(float(Fr(r['example'])) * sqrt(m) - r['example_scaled']) < 1e-12
        ok = ok and r['example_scaled'] <= r['ceiling_scaled'] + 1e-12
        bad += not ok
        if not ok: print('ROW DIFFERS', tr)
print('table rows compared with data.json, cell by cell:', n, ' differing:', bad)
print('head row:', g[0][0])
for m in (2, 4, 9, 10, 12, 16, 26, 27, 28, 1000):
    tr = [x for t in g for x in t[1:] if int(x[0]) == m][0]; print('  ', ' | '.join(tr))
# which family the odd rows use; where sharing stops; direction of the found curves
odd = [r for r in rows.values() if r['m'] % 2]
print('odd rows with "one mark serving several primes":', [r['m'] for r in odd if 'serving several' in r['example_marks']])
print('odd rows with "each prime with marks of its own", first ten:', [r['m'] for r in odd if 'marks of its own' in r['example_marks']][:10], '... primes used:', sorted(set(re.search(r'primes ([\d, ]+) one', r['example_marks']).group(1) for r in odd if 'marks of its own' in r['example_marks'])))
print('odd found x sqrt(m), m = 3..15:', [(r['m'], round(r['example_scaled'], 4)) for r in odd if r['m'] <= 15])
ev = [r for r in rows.values() if r['m'] % 2 == 0]
print('even found x sqrt(m) rising from 2 on without exception:', all(a['example_scaled'] < b['example_scaled'] for a, b in zip(ev, ev[1:])), '| odd falling from 7 on without exception:', all(a['example_scaled'] > b['example_scaled'] for a, b in zip([r for r in odd if r['m'] >= 7], [r for r in odd if r['m'] >= 9])))
print('exceptions among odd m >= 7:', [(a['m'], b['m'], round(a['example_scaled'], 6), round(b['example_scaled'], 6)) for a, b in zip([r for r in odd if r['m'] >= 7], [r for r in odd if r['m'] >= 9]) if not a['example_scaled'] > b['example_scaled']])
print('even rows by marking kind:', {k: [r['m'] for r in ev if k in r['example_marks']][:3] + ['...'] + [r['m'] for r in ev if k in r['example_marks']][-1:] for k in ('clock of 3 hours', 'clock of 9', 'clock of 27', 'clock of 81', 'clock of 15', 'clock of 45', 'clock of 135', 'clock of 405', '25,515', '127,575', 'search', 'any two')})
print('rows in all:', len(rows), '; even', len(ev), '; odd', len(odd), '; largest m', max(rows))
