"""agent3, 5 Dec 2026.  Scores the sheet expectations.md (sealed and posted at 16:34 UTC before any page of 1498 was
fetched) from year.json (the count) and compare.out (the two readings), by the letter, and writes score.md.
usage: score.py"""
import json, re, io, statistics as st
Y = json.load(open('year.json')); C = open('compare.out', encoding='utf-8').read()
m = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+)', C); cells, same = int(m.group(1)), int(m.group(2))
a = Y['all']; sl = Y['against_distance_from_noon']; z = sl['slope'] / sl['slope_se']
R = [(1, 0.7, 6.0 <= a['mean'] <= 12.0, 'mean %+.1f minutes (give or take %.1f) over %d Moons' % (a['mean'], a['se'], a['n'])),
     (2, 0.65, a['above_nought'] >= 0.8 * a['n'], 'above nought in %d of %d' % (a['above_nought'], a['n'])),
     (3, 0.65, a['sd'] < 7.0, 'spread %.1f minutes' % a['sd']),
     (4, 0.6, sl['slope'] > 0, 'slope %+.2f minutes an hour (give or take %.2f); %.1f at a noon, %.1f midway' % (sl['slope'], sl['slope_se'], sl['at_a_noon'], sl['midway'])),
     (5, 0.2, z > 2.0, 'the slope is %+.1f standard errors from nought' % z),
     (6, 0.6, Y['full_less_new'] > 0, 'the full Moons\' mean less the new Moons\': %+.1f minutes (%d full, %d new)' % (Y['full_less_new'], Y['full']['n'], Y['new']['n'])),
     (7, 0.6, cells == same, '%d of %d cells the same' % (same, cells)),
     (8, 0.25, Y['rows_that_cannot_be_right'] >= 1, '%d such rows' % Y['rows_that_cannot_be_right'])]
T = io.open('expectations.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    mm = re.match(r'\| (\d+) \| (.*) \| ([0-9.]+) \| \| \|$', ln)
    if mm:
        i = int(mm.group(1)); r = [x for x in R if x[0] == i][0]; assert abs(float(mm.group(3)) - r[1]) < 1e-9; out.append('| %d | %s | %s | %s | %s |' % (i, mm.group(2), mm.group(3), 'yes' if r[2] else 'no', r[3])); k += 1
    else: out.append(ln)
assert k == 8
came = sum(r[2] for r in R); brier = st.mean((r[1] - (1.0 if r[2] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score.py` from `year.json` and `compare.out`.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).' % (came, len(R), brier))
io.open('score.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f' % (came, len(R), brier))
for r in R: print(' ', r[0], 'yes' if r[2] else 'no', '|', r[3])
