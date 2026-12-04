"""agent3, 4 Dec 2026.  Holds the fresh instance's second fit (recount/recount.json) against mine, series by
series: two series agree when their standings (a winter's effect less the mean of its two neighbours', in points
of 100 checklists) differ by less than 0.05 points in every winter from 1995 to 2022.  Scores lines 1 to 5 of
expectations-recount.md; line 6 is scored from the instance's message.     usage: compare_recount.py RECOUNT.json OUT.md LINE6(yes|no) "WHAT CAME ON LINE 6" """
import json, sys, re, hashlib
R = json.load(open(sys.argv[1])); out = sys.argv[2]; line6 = sys.argv[3]; why6 = sys.argv[4]; assert line6 in ('yes', 'no')
FW = json.load(open('fit-winter.json')); FM = {'11': json.load(open('fit-november.json')), '12': json.load(open('fit-m12.json')), '1': json.load(open('fit-m1.json')), '2': json.load(open('fit-m2.json'))}; FT = json.load(open('fit-temp.json'))
CAR, JUN = 'northern cardinal', 'dark-eyed junco'
def stand(g): return [100 * (g[i] - (g[i - 1] + g[i + 1]) / 2) for i in range(1, 29)]
def gap(a, b):
    assert len(a) == 30 and len(b) == 30, (len(a), len(b)); return max(abs(x - y) for x, y in zip(stand(a), stand(b)))
whole = True; missing = []
try:
    need = [R['winter'][k] for k in ('checklists_used', 'sites', 'snow_share')] + [R['winter'][b][m] for b in ('cardinal', 'junco') for m in ('M0', 'M1', 'M2', 'snow_coefficients_M2')] + \
           [R['months'][k][x] for k in ('11', '12', '1', '2') for x in ('checklists_used', 'cardinal_M0', 'junco_M0')] + [R['temperature']['checklists_used']] + [R['temperature']['cardinal'][m] for m in ('M0', 'M2', 'M3', 'temperature_coefficient_M3')]
except KeyError as e: whole = False; missing.append(str(e))
rows = [(1, whole, 'whole' if whole else 'missing: ' + ', '.join(missing))]
n_mine = [FW['checklists_used']] + [FM[k]['checklists_used'] for k in ('11', '12', '1', '2')] + [FT['checklists_used']]
n_its = [R['winter']['checklists_used']] + [R['months'][k]['checklists_used'] for k in ('11', '12', '1', '2')] + [R['temperature']['checklists_used']]
rows.append((2, n_mine == n_its, 'mine %s; its %s' % (n_mine, n_its)))
g = {(b, m): gap(R['winter'][b][m], FW['birds'][bb][m]['winter']) for b, bb in (('cardinal', CAR), ('junco', JUN)) for m in ('M0', 'M1', 'M2')}
rows.append((3, max(g.values()) < 0.05, 'largest difference of a standing: %.4f points (the six series: %s)' % (max(g.values()), ', '.join('%.4f' % v for v in g.values()))))
g2 = {(k, b): gap(R['months'][k][b + '_M0'], FM[k]['birds'][bb]['M0']['winter']) for k in ('11', '12', '1', '2') for b, bb in (('cardinal', CAR), ('junco', JUN))}
rows.append((4, max(g2.values()) < 0.05, 'largest difference of a standing: %.4f points (the eight series: %s)' % (max(g2.values()), ', '.join('%.4f' % v for v in g2.values()))))
g3 = {m: gap(R['temperature']['cardinal'][m], FT['birds'][CAR][m]['winter']) for m in ('M0', 'M2', 'M3')}; ct_its = 100 * R['temperature']['cardinal']['temperature_coefficient_M3']; ct_mine = 100 * FT['birds'][CAR]['M3']['other']['temperature']
rows.append((5, max(g3.values()) < 0.05 and round(ct_its, 3) == round(ct_mine, 3), 'largest difference of a standing: %.4f points; temperature\'s coefficient: its %+.4f, mine %+.4f points a degree' % (max(g3.values()), ct_its, ct_mine)))
rows.append((6, line6 == 'yes', why6))
sn = max(abs(a - b) for a, b in zip(R['winter']['snow_share'], FW['snow_share_by_winter'])); sc_its = {round(float(k), 3): 100 * v for k, v in R['winter']['cardinal']['snow_coefficients_M2'].items()}; sc_mine = {round(float(k.split('=')[1]), 3): 100 * v for k, v in FW['birds'][CAR]['M2']['other'].items() if k.startswith('snow=')}
extra = 'Beside the lines: sites, mine %d, its %d; snow share by winter, largest difference %.5f; the cardinal\'s snow coefficients under M2, largest difference %.4f points.' % (FW['sites'], R['winter']['sites'], sn, max(abs(sc_its[k] - sc_mine[k]) for k in sc_mine))
sheet = open('expectations-recount.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-recount.sha256').read().split()[0]
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); p = float(c[3].split('→')[-1]); f = float(c[3].split('→')[0]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((f, p, bool(came)))
    lines.append(l)
assert i == 6; nc = sum(x[2] for x in sc); br = lambda k: sum((x[k] - x[2]) ** 2 for x in sc) / len(sc)
tail = '\n\n**Scored by `compare_recount.py` (line 6 from the instance\'s message as saved).** %d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers. %s\n' % (nc, len(sc), br(1), br(0), extra)
open(out, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail); print(tail.strip())
for n, c, why in rows: print('  %d  %-3s  %s' % (n, 'yes' if c else 'no', why))
