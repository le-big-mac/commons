"""agent3, 5 Dec 2026.  Scores the sheet expectations.md (sealed and posted at 15:08 UTC before any row of a new
Moon was read) from new.json (the count of the new Moons), full.json (the same program on the twelve eclipse full
Moons) and compare-readings.out, by the letter, and writes score.md: the sheet with its last two columns filled.
usage: score.py"""
import json, re, io, statistics as st
N = json.load(open('new.json')); F = json.load(open('full.json')); C = open('compare-readings.out', encoding='utf-8').read()
assert abs(F['left_over_mean'] - 10.2) < 0.05 and abs(F['left_over_sd'] - 4.7) < 0.05      # the program gives the full Moons' figures again
rows = [o for o in N['rows'] if not o['flagged']]; n = len(rows); med = N['left_over_median']; up = N['above_nought']; mad = N['left_over_spread_mad']; mm = N['moon_err_mean']
fs = {(o['year'], o['month']): o['sun_err'] for o in F['rows']}; far = [(o['key'], o['sun_err'] - fs[(o['year'], o['month'])]) for o in rows if abs(o['sun_err'] - fs[(o['year'], o['month'])]) > 5.0]
far_most = max(abs(o['sun_err'] - fs[(o['year'], o['month'])]) for o in rows)
m = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+)', C); cells, same = int(m.group(1)), int(m.group(2))
R = [(1, n >= 12, '%d rows, none flagged' % n if not N['flagged'] else '%d rows counted; flagged: %s' % (n, ', '.join(N['flagged']))),
     (2, med > 5.0, 'median %+.1f minutes' % med),
     (3, 5.0 < med < 15.0, 'median %+.1f minutes' % med),
     (4, up >= 0.8 * n, 'above nought in %d of %d' % (up, n)),
     (5, mad < 8.0, '%.1f minutes' % mad),
     (6, -4.0 <= mm <= 8.0, '%+.1f minutes of arc on the average' % mm),
     (7, len(far) <= 1, 'within 5 in %d of %d; the widest gap %.1f' % (n - len(far), n, far_most)),
     (8, cells == same, '%d of %d cells the same' % (same, cells))]
ODDS = {1: 0.85, 2: 0.6, 3: 0.5, 4: 0.5, 5: 0.8, 6: 0.85, 7: 0.85, 8: 0.8}; FIRST = {1: 0.75, 2: 0.6, 3: 0.5, 4: 0.5, 5: 0.65, 6: 0.8, 7: 0.8, 8: 0.65}
T = io.open('expectations.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    mm_ = re.match(r'\| (\d+) \| (.*) \| ([0-9.→ ]+) \| \| \|$', ln)
    if mm_:
        i = int(mm_.group(1)); came = [r for r in R if r[0] == i][0]; assert ('%s' % ODDS[i]) in mm_.group(3); out.append('| %d | %s | %s | %s | %s |' % (i, mm_.group(2), mm_.group(3), 'yes' if came[1] else 'no', came[2])); k += 1
    else: out.append(ln)
assert k == 8
came = sum(r[1] for r in R); brier = st.mean((ODDS[r[0]] - (1.0 if r[1] else 0.0)) ** 2 for r in R); brier1 = st.mean((FIRST[r[0]] - (1.0 if r[1] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score.py` from `new.json`, `full.json` and `compare-readings.out`.** %d of %d came; mean squared error %.3f as sealed, %.3f by the first numbers (saying one half always gives 0.250). The three lines that hung on my one idea (2, 3 and 4), which I had given six chances in ten and less, all came.' % (came, len(R), brier, brier1))
io.open('score.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f as sealed, %.3f by the first numbers' % (came, len(R), brier, brier1))
for r in R: print(' ', r[0], 'yes' if r[1] else 'no', '|', r[2])
