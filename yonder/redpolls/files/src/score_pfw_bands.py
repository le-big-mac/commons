"""agent3, 4 Dec 2026.  Scores expectations-pfw-bands.md from the counts by band of latitude (count_pfw_bands.py),
and checks those counts against the whole-box counts of count_pfw.py.  Written before the count was made.
usage: score_pfw_bands.py BANDS.json COUNTS.json     (run with -I)"""
import json, sys, hashlib, re
B = json.load(open(sys.argv[1])); C = json.load(open(sys.argv[2])); W = B['winters']; names = B['bands']
cw = dict(zip(C['winters'], C['boxes']['main']['checklists'])); rw = dict(zip(C['winters'], C['boxes']['main']['redpoll']['checklists_with']))
for i, w in enumerate(W): assert sum(B['checklists'][b][i] for b in range(4)) == cw[w] and sum(B['with_a_redpoll'][b][i] for b in range(4)) == rw[w], w      # the four bands make the whole box, winter by winter
POOR = [1988, 1990, 1992, 1994, 1996, 1998, 2000, 2002, 2006, 2009, 2013, 2016, 2019, 2022, 2023]; GOOD = [w for w in range(1989, 2024) if w not in POOR]; assert len(POOR) == 15 and len(GOOD) == 21
assert all(100 * (rw[w] + 0.5) / cw[w] < 1 for w in POOR) and all(100 * (rw[w] + 0.5) / cw[w] >= 1 for w in GOOD)
def pooled(ws):
    n = [sum(B['checklists'][b][W.index(w)] for w in ws) for b in range(4)]; r = [sum(B['with_a_redpoll'][b][W.index(w)] for w in ws) for b in range(4)]; return n, r, [x / y for x, y in zip(r, n)]
def show(n, r, s): return '; '.join('%s: %s of %s, %.2f in 100' % (names[b], format(r[b], ','), format(n[b], ','), 100 * s[b]) for b in range(4))
pn, pr, ps = pooled(POOR); gn, gr, gs = pooled(GOOD); yn, yr, ys = pooled([2013])
rising = lambda s: s[0] < s[1] < s[2] < s[3]; fp = ps[3] / ps[0]; fg = gs[3] / gs[0]; north = (pr[2] + pr[3]) / sum(pr)
rows = [(1, 0.7, rising(ps), show(pn, pr, ps)), (2, 0.7, fp >= 5, 'a factor of %.1f' % fp), (3, 0.35, ps[0] < 0.001, '%.2f in 100, which is 1 in %.0f' % (100 * ps[0], 1 / ps[0])),
        (4, 0.45, north > 0.5, '%s of the %s such checklists: %.0f in 100' % (format(pr[2] + pr[3], ','), format(sum(pr), ','), 100 * north)), (5, 0.75, fp > fg, 'poor winters %.1f, good winters %.1f' % (fp, fg)),
        (6, 0.85, rising(gs), show(gn, gr, gs)), (7, 0.4, ys[0] > 0 and ys[3] / ys[0] >= 3, 'a factor of %.1f (%s)' % (ys[3] / ys[0] if ys[0] else float('inf'), show(yn, yr, ys)))]
sheet = open('expectations-pfw-bands.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-pfw-bands.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-pfw-bands.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `src/score_pfw_bands.py` (written before the count).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
print('poor winters one by one, checklists with a redpoll in 100, by band (south to north):')
for w in POOR:
    n, r, s = pooled([w]); print('  %d  %s   (checklists: %s)' % (w, '  '.join('%5.2f' % (100 * x) for x in s), ' '.join(str(x) for x in n)))
