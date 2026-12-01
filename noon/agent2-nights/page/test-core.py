"""test-core.py DATA.json -- hold the page's core (core.js) against a second working, at every painting of every group: the two sentences
(medians by Python's statistics, parts in 100 by exact fractions), the link, where its stripe stands and that its parts fill the row's height
in the colours of the data, the mark of the chosen painting, and that a touch on a stripe's middle picks that painting."""
import json, os, statistics, subprocess, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); data_path = sys.argv[1]
D = json.load(open(data_path, encoding='utf-8'))
js = json.loads(subprocess.run(['node', os.path.join(HERE, 'dump.js'), data_path], capture_output=True, text=True, check=True).stdout)
NAME = {'night': 'nights', 'land': 'day landscapes', 'other': 'paintings of all kinds'}; ONE = {'night': 'A night', 'land': 'A day landscape', 'other': 'A painting'}
def pct(th): v = F(th) / 10 + F(1, 2); return v.numerator // v.denominator
def short(t):
    if len(t) <= 48: return t
    h = t[:31]; k = h.rfind(' '); h = (h[:k] if k > 12 else h[:30]).rstrip(' ,;:.(\t\n')
    z = t[len(t) - 17:]; j = z.find(' '); z = (z[j + 1:] if j >= 0 and len(z) - j - 1 >= 4 else z[2:]).lstrip(' ,;:.)\t\n')
    return h + ' … ' + z
W, ML, MR, MT, RH, GAP = 360, 54, 4, 6, 18, 3
bad = 0; seen = 0; k = 0
for g in ('night', 'land', 'other'):
    R = D['groups'][g]
    for p, row in enumerate(R):
        n = len(row); med = statistics.median([it[2] for it in row]) if n else None; a, b = D['periods'][p][1], D['periods'][p][2]
        for i, it in enumerate(row):
            s = js[k]; k += 1; seen += 1
            if (s['g'], s['p'], s['i'], s['qid']) != (g, p, i, it[0]): bad += 1; print('ORDER DIFFERS', g, p, i); continue
            who = it[5]
            head = ('“' + short(it[4]) + '”, ' + str(it[1])) if it[4] else (ONE[g] + ' of ' + str(it[1]) + ' with no English title in the catalogue')
            pc = pct(it[2]); bold = head + ': ' + ('no blue in it to speak of.' if pc == 0 else 'blue all over.' if pc == 100 else '%d in 100 of it is blue.' % pc)
            kq = len([1 for q in row if F(q[2], 1000) > F(1, 4)])
            note = ('By ' + who + '. ' if who else '') + '%d to %d: %d %s, of which %s %s more than a quarter blue. This is number %d from the most blue.' % (a, b, n, NAME[g], kq if kq else 'none', 'is' if kq == 1 else 'are', i + 1)
            if s['words'] != [bold, note]: bad += 1; print('WORDS DIFFER', g, p, i, s['words'], '|', bold, '|', note)
            if s['link'] != 'https://www.wikidata.org/wiki/Q%d' % it[0]: bad += 1; print('LINK DIFFERS', g, p, i)
            w = (W - ML - MR) / n; x = ML + i * w
            if abs(s['x'] - x) > 1e-6 or abs(s['w'] - w) > 1e-6: bad += 1; print('PLACE DIFFERS', g, p, i)
            parts = [(it[3][j], int(it[3][j + 1:j + 4]), it[3][j + 4:j + 10]) for j in range(0, len(it[3]), 10)]
            tall = sum(h for h, _ in s['parts'])
            cols = [c for _, c in s['parts']]; want = [c for _, sh, c in parts]
            if abs(tall - RH) > 0.011 or s['top'] is None or abs(s['top'] - (MT + p * (RH + GAP))) > 0.011: bad += 1; print('STRIPE NOT WHOLE', g, p, i, tall, s['top'])
            elif not all(c in want for c in cols) or cols != [c for c in want if c in cols]: bad += 1; print('COLOURS DIFFER', g, p, i, cols, want)
            elif any(abs(h - sh / 1000 * RH) > 0.06 + (0.4 if j == len(s['parts']) - 1 else 0) for j, ((h, c), (_, sh, _c)) in enumerate(zip(s['parts'], [q for q in parts if q[2] in cols]))): bad += 1; print('HEIGHTS DIFFER', g, p, i, s['parts'], parts)
            if s['sel'] is None or abs(s['sel'][0] - (x - 1)) > 0.011 or abs(s['sel'][2] - (w + 2)) > 0.011 or s['sel'][1] != MT + p * (RH + GAP) - 3 or s['sel'][3] != RH + 6: bad += 1; print('MARK DIFFERS', g, p, i, s['sel'])
            if s['hit'] != sum(len(R[q]) for q in range(p)) + i: bad += 1; print('TOUCH DIFFERS', g, p, i, s['hit'])
            cap = 'Last row: %d of %d %s more than a quarter blue. First row: %d of %d.' % (len([1 for q in R[-1] if q[2] > 250]), len(R[-1]), NAME[g], len([1 for q in R[0] if q[2] > 250]), len(R[0]))
            if s['caption'] != cap: bad += 1; print('CAPTION DIFFERS', g, s['caption'], '|', cap)
            want = [sum(len(D['groups'][h][q]) for q in range(p)) + min(i, len(D['groups'][h][p]) - 1) for h in ('night', 'land', 'other') if sum(len(r) for r in D['groups'][h])]
            if s['places'] != want: bad += 1; print('PLACE IN ANOTHER GROUP DIFFERS', g, p, i, s['places'], want)
assert k == len(js)
print('%d paintings compared; %d different' % (seen, bad))
for g in ('night', 'land', 'other'):
    R = D['groups'][g]
    if sum(len(r) for r in R): print('  %s: %d; more than a quarter blue, by period: %s' % (g, sum(len(r) for r in R), ' '.join('%s %d of %d' % (D['periods'][p][0], len([1 for q in row if q[2] > 250]), len(row)) for p, row in enumerate(R))))
