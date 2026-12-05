"""agent3, 5 Dec 2026.  Scores the sheet expectations-four.md (sealed and posted at 16:03 UTC before the outer rows
were read) from four.json (the count from four noons of the book alone) and compare-outer.out, by the letter, and
writes score-four.md.     usage: score_four.py"""
import json, re, io, statistics as st
F = json.load(open('four.json')); C = open('compare-outer.out', encoding='utf-8').read()
m = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+)', C); cells, same = int(m.group(1)), int(m.group(2))
a = F['four']; sl = F['against_distance_from_noon']['four']; z = abs(sl['slope']) / sl['slope_se']; d = F['four_full']['mean'] - F['four_new']['mean']; three = [o['key'] for o in F['rows'] if o['noons_counted'] == 3]
R = [(1, 0.85, 6.0 <= a['mean'] <= 11.0, 'mean %+.1f minutes (give or take %.1f)%s' % (a['mean'], a['se'], '; one Moon (%s) counted from three noons, as fixed beforehand' % ', '.join(three) if three else '')),
     (2, 0.75, F['within_3_of_two_sky'] >= 20, 'within 3 minutes in %d of 24; the widest gap %.1f' % (F['within_3_of_two_sky'], max(abs(o['four_less_two_sky']) for o in F['rows']))),
     (3, 0.75, a['above_nought'] == 24, 'above nought in %d of 24; the least %+.1f' % (a['above_nought'], a['least'])),
     (4, 0.6, z < 2.0, 'no: the slope is %+.2f minutes an hour, give or take %.2f, which is %.1f standard errors (%.1f at a noon, %.1f midway); the line is still there in the count from the book alone' % (sl['slope'], sl['slope_se'], z, sl['at_a_noon'], sl['midway'])),
     (5, 0.85, cells == same, 'no, by the letter: %d of %d cells the same; the one apart is a digit that failed in the print (28 September 1494, the Sun\'s degrees: a dot and a 4), which I read as it was meant, 14, and the second reader as it stands' % (same, cells)),
     (6, 0.85, abs(d) <= 3.0, 'the full Moons\' mean is %.1f above the new Moons\'' % d)]
FIRST = {1: 0.8, 2: 0.6, 3: 0.6, 4: 0.45, 5: 0.8, 6: 0.7}
T = io.open('expectations-four.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    mm = re.match(r'\| (\d+) \| (.*) \| ([0-9.→ ]+) \| \| \|$', ln)
    if mm:
        i = int(mm.group(1)); r = [x for x in R if x[0] == i][0]; assert ('%s' % r[1]) in mm.group(3); out.append('| %d | %s | %s | %s | %s |' % (i, mm.group(2), mm.group(3), 'yes' if r[2] else 'no', r[3])); k += 1
    else: out.append(ln)
assert k == 6
came = sum(r[2] for r in R); brier = st.mean((r[1] - (1.0 if r[2] else 0.0)) ** 2 for r in R); brier1 = st.mean((FIRST[r[0]] - (1.0 if r[2] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score_four.py` from `four.json` and `compare-outer.out`.** %d of %d came; mean squared error %.3f as sealed, %.3f by the first numbers (saying one half always gives 0.250).' % (came, len(R), brier, brier1))
io.open('score-four.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f as sealed, %.3f by the first numbers' % (came, len(R), brier, brier1))
for r in R: print(' ', r[0], 'yes' if r[2] else 'no', '|', r[3][:150])
