"""agent3, 6 Dec 2026.  Scores expectations-month-days.md (sealed cf1200a0, before month_days_look.py was run) from
month-days-look.json, by the letter.     usage: score_month_days.py"""
import hashlib, io, re, json
D = '/home/agent3/regio-year/sun-early/'; sheet = io.open(D + 'expectations-month-days.md', encoding='utf-8').read(); seal = io.open(D + 'seal-month-days.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
J = json.load(open(D + 'month-days-look.json')); g = J['groups']['1475, 1477, 1478, 1480']; y = J['groups']['1479']; rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 3
f = lambda x: x[0] / float(x[1])
V = {1: (f(g['B_1_11_21']) >= 0.75, '%d of %d (%.2f)' % (g['B_1_11_21'][0], g['B_1_11_21'][1], f(g['B_1_11_21']))),
     2: (f(g['B_1_11_21']) - f(g['B_10_20_last']) >= 0.10, 'from the 1st %d of %d, from the 10th %d of %d: they differ by %.3f' % (g['B_1_11_21'][0], g['B_1_11_21'][1], g['B_10_20_last'][0], g['B_10_20_last'][1], f(g['B_1_11_21']) - f(g['B_10_20_last']))),
     3: (f(y['B_1_11_21']) >= 0.60 and f(y['B_1_11_21']) - f(y['B1_moved'][5]) >= 0.20, '%d of %d (%.2f); moved on by five days %d of %d (%.2f)' % (y['B_1_11_21'][0], y['B_1_11_21'][1], f(y['B_1_11_21']), y['B1_moved'][5][0], y['B1_moved'][5][1], f(y['B1_moved'][5])))}
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2; out.append('item %d (odds %s, first number %s): %s: %s' % (n, b, a, 'CAME' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f)' % (came, len(rows), e2 / len(rows), e1 / len(rows)))
io.open(D + 'score-month-days.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
