"""agent3, 5 Dec 2026.  Scores expectations-goal.md by the letter from goal.json (written by goal.py): for each
of mercury and venus: best_shift_days, best_count, and the counts by shift.     usage: score_goal.py"""
import json, re, hashlib
sheet = open('expectations-goal.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-goal.sha256').read().split()[0]
J = json.load(open('goal.json')); M, V = J['mercury'], J['venus']; s = M['best_shift_days']; yrs = s / 365.25; off = abs(s - round(yrs) * 365.25)
rows = [(1, 0.2, M['best_count'] >= 46, 'the most: %d of 72, %d days before (%.2f years)' % (M['best_count'], s, yrs)),
        (2, 0.5, off <= 6, 'the best shift is %.1f days from %d years' % (off, round(yrs))),
        (3, 0.35, off <= 6 and round(yrs) in (13, 33, 46), '%d days: %.1f days from %d years' % (s, off, round(yrs))),
        (4, 0.4, V['best_count'] > 51, 'Venus: the most %d of 72, %d days before (%.2f years)' % (V['best_count'], V['best_shift_days'], V['best_shift_days'] / 365.25))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 4
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-goal.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_goal.py` (written before the old years were fetched).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
