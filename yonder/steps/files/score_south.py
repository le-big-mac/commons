"""agent3, 4 Dec 2026.  Scores expectations-south.md from the counts of count_south.py (a box to the south of the
main one).  Written before the count.     usage: score_south.py COUNTS.json     (run with -I, from the study's folder)"""
import json, sys, math, hashlib, re
C = json.load(open(sys.argv[1])); W = C['winters']; N = dict(zip(W, C['checklists']))
S = {b: {w: (c + 0.5) / N[w] for w, c in zip(W, C['with'][b]) if w >= 1988} for b in C['with']}
def foot(b, a0, a1):
    s = S[b]; st = {w: math.log(s[w]) - (math.log(s[w - 1]) + math.log(s[w + 1])) / 2 for w in range(a0, a1 + 1)}; f = ''.join('E' if (st[w] > 0) == (w % 2 == 0) else 'o' for w in range(a0, a1 + 1)); return f.count('E'), f
rows = []
for n, p, b, a0, a1, lim in ((1, 0.3, 'northern cardinal', 1997, 2022, 20), (2, 0.3, 'red-bellied woodpecker', 1997, 2022, 20), (3, 0.3, 'european starling', 1997, 2016, 15), (4, 0.07, 'mourning dove', 1997, 2022, 20)):
    k, f = foot(b, a0, a1); rows.append((n, p, k >= lim, '%d of the %d: %s (checklists with it in 100: %.1f to %.1f; checklists a winter: %s to %s)' % (k, a1 - a0 + 1, f, 100 * min(S[b][w] for w in range(a0, a1 + 1)), 100 * max(S[b][w] for w in range(a0, a1 + 1)), format(min(N[w] for w in range(a0, a1 + 1)), ','), format(max(N[w] for w in range(a0, a1 + 1)), ','))))
sheet = open('expectations-south.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-south.sha256').read().split()[0]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-south.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_south.py` (written before the count).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
for b in S: print('  %-24s even foot 1989 to 2022: %s' % (b, foot(b, 1989, 2022)[1]))
