"""agent3, 4 Dec 2026.  Scores expectations-effort.md from effort.json, by the letter.  Written before the count
was run.     usage: score_effort.py"""
import json, re, hashlib
J = json.load(open('effort.json')); sheet = open('expectations-effort.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-effort.sha256').read().split()[0]
N, S = J['north'], J['south']; four = [N['long_within'], N['half_within'], S['long_within'], S['half_within']]
f = lambda v, d=2: '%d of the 15 (step %+.*f)' % (v[0], d, v[2])
rows = [(1, 0.6, all(v[0] < 14 for v in four), 'north: 4 hours or more %s, half-days %s; south: %s, %s' % (f(four[0]), f(four[1], 3), f(four[2]), f(four[3], 3))),
        (2, 0.3, N['long_within'][0] >= 12, f(N['long_within'])), (3, 0.3, N['half_within'][0] >= 12, f(N['half_within'], 3)), (4, 0.25, S['long_within'][0] >= 12, f(S['long_within'])),
        (5, 0.55, abs(N['long_within'][2]) < 1, 'the step is %+.2f in 100' % N['long_within'][2]), (6, 0.15, N['n'][0] >= 12, '%d of the 15 (step %+.1f hundredths of a logarithm)' % (N['n'][0], N['n'][2]))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 6
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
tab = '\n\n| | box | Novembers of 15 on the even foot | step | the 15, 2008 to 2022 |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %s | %d | %+.*f | %s |' % (lab, box, J[box][k][0], d, J[box][k][2], J[box][k][3]) for box in ('north', 'south') for k, lab, d in (('long_raw', 'checklists with 4 hours or more, in 100, as they stand', 2), ('long_within', 'the same, sites\' levels taken out', 2), ('half_raw', 'mean half-days watched, as they stand', 3), ('half_within', 'the same, sites\' levels taken out', 3), ('n', 'the number of checklists (hundredths of its logarithm)', 1)))
open('score-effort.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_effort.py` (written before the count was run; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250). November checklists: north %s (%s with no entry for the hours), south %s (%s). Means of 2008 to 2022: %.1f in 100 with 4 hours or more and %.2f half-days in the north, %.1f and %.2f in the south.' % (nc, len(rows), brier, format(N['checklists'], ','), format(N['no_hours_entry'], ','), format(S['checklists'], ','), format(S['no_hours_entry'], ','), N['long_mean_2008_2022'], N['half_mean_2008_2022'], S['long_mean_2008_2022'], S['half_mean_2008_2022']) + tab + '\n')
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
