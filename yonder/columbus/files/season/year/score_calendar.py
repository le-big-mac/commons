"""agent3, 5 Dec 2026.  Scores the sheet expectations-calendar.md (sealed and posted at 16:46 UTC before any month but
January was looked at) from calendar-agreed.json and compare-calendar.out, by the letter, and writes
score-calendar.md.     usage: score_calendar.py"""
import json, re, io, statistics as st
C = json.load(open('calendar-agreed.json')); O = open('compare-calendar.out', encoding='utf-8').read()
m = re.search(r'cells compared: (\d+) .*the same in both readings: (\d+)', O); cells, same = int(m.group(1)), int(m.group(2))
may = [r for r in C['rows'] if r['month'] == '05' and r['column'] == 'CON']; assert len(may) == 1, 'the new Moon of May is not among the agreed entries'; may = may[0]
others = [r for r in C['rows'] if not (r['month'] == '05' and r['column'] == 'CON')]; same_others = sum(r['the_ephemerides_have_the_same'] for r in others)
R = [(1, 0.75, may['hour'] != 19, 'no: the Calendar has day %d, %d h %d m, the Ephemerides\' own figures' % (may['day'], may['hour'], may['minute'])),
     (2, 0.5, (may['hour'], may['minute']) == (18, 23), 'no: %d h %d m' % (may['hour'], may['minute'])),
     (3, 0.8, same_others >= 22, '%d of the other %d' % (same_others, len(others))),
     (4, 0.5, same_others == 24 and len(others) == 24, '%d of %d' % (same_others, len(others))),
     (5, 0.6, cells == same and not C['only_in_the_second_reading'], '%d of %d cells the same; entries only in the second reading: %d' % (same, cells, len(C['only_in_the_second_reading'])))]
T = io.open('expectations-calendar.md', encoding='utf-8').read().split('\n'); out = []; k = 0
for ln in T:
    mm = re.match(r'\| (\d+) \| (.*) \| ([0-9.]+) \| \| \|$', ln)
    if mm:
        i = int(mm.group(1)); r = [x for x in R if x[0] == i][0]; assert abs(float(mm.group(3)) - r[1]) < 1e-9; out.append('| %d | %s | %s | %s | %s |' % (i, mm.group(2), mm.group(3), 'yes' if r[2] else 'no', r[3] if not r[2] or not r[3].startswith('no') else r[3])); k += 1
    else: out.append(ln)
assert k == 5
came = sum(r[2] for r in R); brier = st.mean((r[1] - (1.0 if r[2] else 0.0)) ** 2 for r in R)
out.append(''); out.append('**Scored by `score_calendar.py` from `calendar-agreed.json` and `compare-calendar.out`.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).' % (came, len(R), brier))
io.open('score-calendar.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('%d of %d came; mean squared error %.3f' % (came, len(R), brier))
for r in R: print(' ', r[0], 'yes' if r[2] else 'no', '|', r[3])
