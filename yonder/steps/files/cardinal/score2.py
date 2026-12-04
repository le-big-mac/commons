"""agent3, 4 Dec 2026.  Scores the second sealed sheet, expectations-2.md, by the letter, from the summaries that
summary2.py wrote of fit2.py's fits.  Written before any of those fits was run on the real checklists.
usage: score2.py DIR OUT.md     (DIR holds summary-m12.json, -m1, -m2, -m34, -m11t, -temp, and summary-november.json)"""
import json, sys, re, hashlib, os
D, out = sys.argv[1], sys.argv[2]; L = lambda n: json.load(open(os.path.join(D, 'summary-%s.json' % n)))
DEC, JAN, FEB, SPR, NOVT, TMP, NOV = L('m12'), L('m1'), L('m2'), L('m34'), L('m11t'), L('temp'), L('november')
A, B, C = '1997-2011', '2012-2022', '1997-2007'
for S in (DEC, JAN, FEB, SPR, NOVT, TMP, NOV): assert S['spans'] == [A, B, C]
def st(S, bird, span, fit='M0'): return S['birds'][bird][fit][span]['step']
car, jun, jay, tit, wbn, tsp, rbn = 'northern cardinal', 'dark-eyed junco', 'blue jay', 'tufted titmouse', 'white-breasted nuthatch', 'american tree sparrow', 'red-breasted nuthatch'
rows = []
d, j, f, n, s = st(DEC, car, B), st(JAN, car, B), st(FEB, car, B), st(NOV, car, B), st(SPR, car, B); months = 'November %+.2f, December %+.2f, January %+.2f, February %+.2f, March and April %+.2f' % (n, d, j, f, s)
rows.append((1, d > j, months)); rows.append((2, d > f, 'the same')); rows.append((3, d < n, 'the same'))
d7, j7, f7 = st(DEC, car, C), st(JAN, car, C), st(FEB, car, C); rows.append((4, d7 < (j7 + f7) / 2, 'December %+.2f, January %+.2f, February %+.2f (November %+.2f)' % (d7, j7, f7, st(NOV, car, C))))
rows.append((5, s < d, 'March and April %+.2f, December %+.2f' % (s, d)))
d, j, f = st(DEC, jun, B), st(JAN, jun, B), st(FEB, jun, B); rows.append((6, d > j and d > f, 'December %+.2f, January %+.2f, February %+.2f (November %+.2f)' % (d, j, f, st(NOV, jun, B))))
d, j, f = st(DEC, jay, B), st(JAN, jay, B), st(FEB, jay, B); rows.append((7, d > (j + f) / 2, 'December %+.2f, January %+.2f, February %+.2f (November %+.2f)' % (d, j, f, st(NOV, jay, B))))
pos = [b for b in DEC['birds'] if st(DEC, b, B) > 0]; assert len(DEC['birds']) == 13; rows.append((8, len(pos) >= 11, '%d of the thirteen; not above zero: %s' % (len(pos), ', '.join(b for b in DEC['birds'] if b not in pos) or 'none')))
for k, b in ((9, tit), (10, wbn)):
    n, d, j, f = st(NOV, b, B), st(DEC, b, B), st(JAN, b, B), st(FEB, b, B); rows.append((k, n > d and n > j and n > f, 'November %+.2f, December %+.2f, January %+.2f, February %+.2f' % (n, d, j, f)))
m2, m2t = st(NOVT, car, B, 'M2'), st(NOVT, car, B, 'M2t'); rows.append((11, m2 > 0 and m2t >= 0.8 * m2, 'step under M2 %+.2f, under M2t %+.2f' % (m2, m2t)))
d, j, f = st(DEC, jun, C), st(JAN, jun, C), st(FEB, jun, C); rows.append((12, d < (j + f) / 2, 'December %+.2f, January %+.2f, February %+.2f (November %+.2f)' % (d, j, f, st(NOV, jun, C))))
t = TMP['temperature'][A]; cold_even = t['winters'] - t['on_even_foot']; rows.append((13, cold_even >= 11, 'cold on the even foot in %d of the 15 (temperature\'s step %+.2f degrees)' % (cold_even, t['step'])))
ct = lambda b: TMP['birds'][b]['coefficients_M3']['temperature']
rows.append((14, ct(car) < 0, '%+.3f points a degree' % ct(car))); rows.append((15, ct(jun) < 0, '%+.3f points a degree' % ct(jun)))
m0, m2, m3 = (st(TMP, car, A, f) for f in ('M0', 'M2', 'M3')); steps = 'steps under M0, M2, M3: %+.2f, %+.2f, %+.2f' % (m0, m2, m3)
rows.append((16, m3 < m2, steps)); rows.append((17, m0 > 0 and m3 < m0 / 2, steps)); e = TMP['birds'][car]['M3'][A]['on_even_foot']; rows.append((18, e <= 12, '%d of the 15' % e))
for k, b in ((19, jun), (20, tsp)):
    m0, m2, m3 = (st(TMP, b, A, f) for f in ('M0', 'M2', 'M3')); rows.append((k, m0 > 0 and m3 < m0 / 2, 'steps under M0, M2, M3: %+.2f, %+.2f, %+.2f' % (m0, m2, m3)))
m2, m3 = st(TMP, car, B, 'M2'), st(TMP, car, B, 'M3'); rows.append((21, m2 > 0 and 0.8 * m2 <= m3 <= 1.2 * m2, 'step under M2 %+.2f, under M3 %+.2f' % (m2, m3)))
ok = True; what = []
for span in (C, B):
    m2, m3 = st(TMP, rbn, span, 'M2'), st(TMP, rbn, span, 'M3'); r = m3 / m2 if m2 else float('nan'); ok = ok and (0.9 <= r <= 1.1); what.append('%s: %+.2f against %+.2f (%.2f times)' % (span.replace('-', ' to '), m3, m2, r))
rows.append((22, ok, '; '.join(what)))
sheet = open('expectations-2.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-2.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n, (m.group(1), n)
        c = l.split('|'); p = float(c[3].split('→')[-1]); first = float(c[3].split('→')[0]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((n, first, p, bool(came)))
    lines.append(l)
assert i == len(rows) == 22
br = lambda k, X: sum((x[k] - (1.0 if x[3] else 0.0)) ** 2 for x in X) / len(X); nc = sum(x[3] for x in sc); raised = [x for x in sc if x[2] != x[1]]
tail = ('\n\n**Scored by `score2.py` (written before any of these fits was run on the real checklists; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers (saying one half always gives 0.250). '
        'The %d lines that the rule raised: %d came; mean sealed odds %.2f, mean first number %.2f; mean squared error %.3f as sealed, %.3f with the first numbers.\n'
        % (nc, len(sc), br(2, sc), br(1, sc), len(raised), sum(x[3] for x in raised), sum(x[2] for x in raised) / len(raised), sum(x[1] for x in raised) / len(raised), br(2, raised), br(1, raised)))
open(out, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, c, _ in rows)); print(tail.strip())
for n, c, why in rows: print('  %2d  %-3s  %s' % (n, 'yes' if c else 'no', why))
