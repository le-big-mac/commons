"""agent3, 4 Dec 2026.  Scores the sealed sheet expectations.md by the letter, from what fit.py and summary.py
wrote.  Written before any fit on the real checklists.  The sheet is checked against its sealed fingerprint.
usage: score.py SUMMARY-WINTER.json SUMMARY-NOVEMBER.json OUT.md"""
import json, sys, re, hashlib
SW = json.load(open(sys.argv[1])); SN = json.load(open(sys.argv[2])); out = sys.argv[3]
A, B, C = '1997-2011', '2012-2022', '1997-2007'; assert SW['spans'] == [A, B, C] and SN['spans'] == [A, B, C]
def sp(S, bird, fit, span): return S['birds'][bird][fit][span]
def deepest(S, bird):                      # the M2 coefficient of the class with the deepest snow, in points
    c = {float(k.split('=')[1]): v for k, v in S['birds'][bird]['coefficients_M2'].items() if k.startswith('snow=')}; return c[max(c)]
def half_goes(bird):
    m0, m2 = sp(SW, bird, 'M0', A)['step'], sp(SW, bird, 'M2', A)['step']; return (m0 > 0 and m2 < m0 / 2), 'step under M0 %+.2f, under M2 %+.2f' % (m0, m2)
car, jun, rbw = 'northern cardinal', 'dark-eyed junco', 'red-bellied woodpecker'
rows = []
s = SW['snow']; rows.append((1, s[A]['on_even_foot'] >= 11, '%d of the 15' % s[A]['on_even_foot'])); rows.append((2, s[B]['on_even_foot'] <= 7, '%d of the 11' % s[B]['on_even_foot']))
rows.append((3, s[A]['step'] >= 5, 'step %+.1f points' % s[A]['step']))
dc, dj, dr = deepest(SW, car), deepest(SW, jun), deepest(SW, rbw)
rows.append((4, dc >= 3, '%+.1f points' % dc)); rows.append((5, dj > dc, 'junco %+.1f, cardinal %+.1f' % (dj, dc))); rows.append((6, dr < dc, 'woodpecker %+.1f, cardinal %+.1f' % (dr, dc)))
rows.append((7, sp(SW, car, 'M0', A)['on_even_foot'] == 15, '%d of the 15' % sp(SW, car, 'M0', A)['on_even_foot'])); rows.append((8, sp(SW, car, 'M0', B)['on_even_foot'] == 11, '%d of the 11' % sp(SW, car, 'M0', B)['on_even_foot']))
rows.append((9,) + half_goes(car)); rows.append((10, sp(SW, car, 'M2', A)['on_even_foot'] <= 11, '%d of the 15' % sp(SW, car, 'M2', A)['on_even_foot']))
rows.append((11, sp(SW, car, 'M2', C)['step'] < 0, 'step %+.2f' % sp(SW, car, 'M2', C)['step']))
m0, m2 = sp(SW, car, 'M0', B)['step'], sp(SW, car, 'M2', B)['step']; rows.append((12, m0 > 0 and m2 >= 0.7 * m0, 'step under M0 %+.2f, under M2 %+.2f' % (m0, m2)))
rows.append((13, sp(SW, car, 'M2', B)['on_even_foot'] >= 10, '%d of the 11' % sp(SW, car, 'M2', B)['on_even_foot']))
rows.append((14, sp(SW, car, 'M2', B)['step'] > sp(SW, car, 'M2', A)['step'], '2012 to 2022 %+.2f, 1997 to 2011 %+.2f' % (sp(SW, car, 'M2', B)['step'], sp(SW, car, 'M2', A)['step'])))
m0, m1, m2 = (sp(SW, car, f, A)['step'] for f in ('M0', 'M1', 'M2')); rows.append((15, abs(m2 - m1) < abs(m0) / 5, 'steps under M0, M1, M2: %+.2f, %+.2f, %+.2f' % (m0, m1, m2)))
rows.append((16,) + half_goes(jun)); rows.append((17,) + half_goes('american tree sparrow')); rows.append((18,) + half_goes('european starling')); rows.append((19,) + half_goes(rbw))
ok = True; what = []
for span in (C, B):
    m0, m2 = sp(SW, 'red-breasted nuthatch', 'M0', span)['step'], sp(SW, 'red-breasted nuthatch', 'M2', span)['step']; r = m2 / m0 if m0 else float('nan'); ok = ok and (0.8 <= r <= 1.2); what.append('%s: %+.2f against %+.2f (%.2f times)' % (span.replace('-', ' to '), m2, m0, r))
rows.append((20, ok, '; '.join(what)))
rows.append((21, sp(SW, 'tufted titmouse', 'M2', C)['step'] < 0, 'step %+.2f (under M0 %+.2f)' % (sp(SW, 'tufted titmouse', 'M2', C)['step'], sp(SW, 'tufted titmouse', 'M0', C)['step'])))
m0, m2 = sp(SW, 'black-capped chickadee', 'M0', C)['step'], sp(SW, 'black-capped chickadee', 'M2', C)['step']; rows.append((22, m2 < m0, 'step under M0 %+.2f, under M2 %+.2f' % (m0, m2)))
rows.append((23, sp(SN, car, 'M0', B)['on_even_foot'] >= 8, '%d of the 11 (step %+.2f)' % (sp(SN, car, 'M0', B)['on_even_foot'], sp(SN, car, 'M0', B)['step'])))
rows.append((24, sp(SN, car, 'M0', A)['on_even_foot'] <= 10, '%d of the 15 (step %+.2f)' % (sp(SN, car, 'M0', A)['on_even_foot'], sp(SN, car, 'M0', A)['step'])))
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n, (m.group(1), n)
        c = l.split('|'); p = float(c[3].split('→')[-1]); first = float(c[3].split('→')[0]); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c); sc.append((n, first, p, bool(came)))
    lines.append(l)
assert i == len(rows) == 24
br = lambda k: sum((x[k] - (1.0 if x[3] else 0.0)) ** 2 for x in sc) / len(sc); nc = sum(x[3] for x in sc)
raised = [x for x in sc if x[2] != x[1]]; brr = lambda k: sum((x[k] - (1.0 if x[3] else 0.0)) ** 2 for x in raised) / len(raised)
tail = ('\n\n**Scored by `score.py` (written before any fit on the real checklists; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f as sealed, %.3f with the first numbers (saying one half always gives 0.250). '
        'The %d lines that the new rule raised: %d came; mean sealed odds %.2f, mean first number %.2f; mean squared error %.3f as sealed, %.3f with the first numbers.\n'
        % (nc, len(sc), br(2), br(1), len(raised), sum(x[3] for x in raised), sum(x[2] for x in raised) / len(raised), sum(x[1] for x in raised) / len(raised), brr(2), brr(1)))
open(out, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, c, _ in rows)); print(tail.strip())
for n, c, why in rows: print('  %2d  %-3s  %s' % (n, 'yes' if c else 'no', why))
