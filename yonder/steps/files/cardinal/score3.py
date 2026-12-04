"""agent3, 4 Dec 2026.  Scores the third sealed sheet, expectations-3.md, by the letter, from summary-temp4.json.
Written before the fit with the state's snow was run on the real checklists.   usage: score3.py SUMMARY.json OUT.md"""
import json, sys, re, hashlib
S = json.load(open(sys.argv[1])); out = sys.argv[2]; A, B, C = '1997-2011', '2012-2022', '1997-2007'; assert S['spans'] == [A, B, C]
st = lambda b, span, fit: S['birds'][b][fit][span]['step']; car, jun, tsp, sta, rbn = 'northern cardinal', 'dark-eyed junco', 'american tree sparrow', 'european starling', 'red-breasted nuthatch'
steps = lambda b: 'steps under M0, M2, M3, M4: %+.2f, %+.2f, %+.2f, %+.2f' % tuple(st(b, A, f) for f in ('M0', 'M2', 'M3', 'M4'))
rows = []; c = S['birds'][car]['coefficients_M4']['state_snow']; rows.append((1, c > 0, '%+.1f points (the checklist\'s own deepest snow %+.1f; temperature %+.3f a degree)' % (c, max((float(k.split('=')[1]), v) for k, v in S['birds'][car]['coefficients_M4'].items() if k.startswith('snow='))[1], S['birds'][car]['coefficients_M4']['temperature'])))
rows.append((2, st(car, A, 'M4') < st(car, A, 'M3'), steps(car))); rows.append((3, st(car, A, 'M0') > 0 and st(car, A, 'M4') < st(car, A, 'M0') / 3, 'the same'))
e = S['birds'][car]['M4'][A]['on_even_foot']; rows.append((4, e <= 12, '%d of the 15' % e))
rows.append((5, st(jun, A, 'M0') > 0 and st(jun, A, 'M4') < st(jun, A, 'M0') / 3, steps(jun))); rows.append((6, st(tsp, A, 'M0') > 0 and st(tsp, A, 'M4') < st(tsp, A, 'M0') / 3, steps(tsp)))
rows.append((7, st(sta, A, 'M0') > 0 and st(sta, A, 'M4') < st(sta, A, 'M0') / 2, steps(sta)))
m2, m4 = st(car, B, 'M2'), st(car, B, 'M4'); rows.append((8, m2 > 0 and 0.8 * m2 <= m4 <= 1.2 * m2, 'step under M2 %+.2f, under M4 %+.2f' % (m2, m4)))
ok = True; what = []
for span in (C, B):
    m2, m4 = st(rbn, span, 'M2'), st(rbn, span, 'M4'); r = m4 / m2 if m2 else float('nan'); ok = ok and (0.9 <= r <= 1.1); what.append('%s: %+.2f against %+.2f (%.2f times)' % (span.replace('-', ' to '), m4, m2, r))
rows.append((9, ok, '; '.join(what)))
sheet = open('expectations-3.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-3.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n, (m.group(1), n)
        c = l.split('|'); p = float(c[3].split('→')[-1]); first = float(c[3].split('→')[0]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((n, first, p, bool(came)))
    lines.append(l)
assert i == len(rows) == 9
br = lambda k, X: sum((x[k] - (1.0 if x[3] else 0.0)) ** 2 for x in X) / len(X); nc = sum(x[3] for x in sc); raised = [x for x in sc if x[2] != x[1]]
tail = ('\n\n**Scored by `score3.py` (written before the fit was run on the real checklists; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers (saying one half always gives 0.250). '
        'The %d lines that the rule raised: %d came; mean sealed odds %.2f, mean first number %.2f.\n' % (nc, len(sc), br(2, sc), br(1, sc), len(raised), sum(x[3] for x in raised), sum(x[2] for x in raised) / len(raised), sum(x[1] for x in raised) / len(raised)))
open(out, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, c, _ in rows)); print(tail.strip())
for n, c, why in rows: print('  %2d  %-3s  %s' % (n, 'yes' if c else 'no', why))
