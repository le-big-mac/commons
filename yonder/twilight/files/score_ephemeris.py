"""agent3, 4 Dec 2026.  Scores expectations-ephemeris.md from twilights-2027.json, by the letter.  Written before
the ephemeris was fetched.     usage: score_ephemeris.py"""
import json, re, hashlib
J = json.load(open('twilights-2027.json'))['places']; sheet = open('expectations-ephemeris.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-ephemeris.sha256').read().split()[0]
cases = [(p, b, side, h, J[p][b][side][h]) for p in J for b in J[p] for side in ('evening', 'morning') for h in J[p][b][side]]; n = len(cases)
within = sum(abs(c[4]['days_from_rule']) <= 1 for c in cases); inside = sum(c[4]['interior'] for c in cases); far = [(c[0], c[1], c[2], c[3], c[4]['days_from_rule']) for c in cases if abs(c[4]['days_from_rule']) > 1]
B = J['40 N']["50' to 18"]; e1, e2, m1, m2 = B['evening']['first'], B['evening']['second'], B['morning']['first'], B['morning']['second']; rule = B['rule_least_seconds']; assert abs(rule - 5392.67) < 0.01
three = [J['40 N'][b]['evening']['first']['least_seconds'] for b in ('0 to 6', '6 to 12', '12 to 18')]
rows = [(1, 0.85, n == 168 and within >= 160, '%d of %d within one day%s' % (within, n, ('; beyond: ' + '; '.join('%s, %s, %s, %s half: %+d days' % f for f in far[:8]) + (' and %d more' % (len(far) - 8) if len(far) > 8 else '')) if far else '')),
        (2, 0.55, 3 <= e1['least_seconds'] - rule <= 7, 'least %.2f s on %s: %+.2f s against the rule' % (e1['least_seconds'], e1['least_day'], e1['least_seconds'] - rule)),
        (3, 0.55, 8 <= e1['least_seconds'] - e2['least_seconds'] <= 14, 'first half %.2f s, second half %.2f s (%s): %+.2f s' % (e1['least_seconds'], e2['least_seconds'], e2['least_day'], e1['least_seconds'] - e2['least_seconds'])),
        (4, 0.7, m1['least_seconds'] < m2['least_seconds'], 'morning: first half %.2f s (%s), second half %.2f s (%s): %+.2f s' % (m1['least_seconds'], m1['least_day'], m2['least_seconds'], m2['least_day'], m1['least_seconds'] - m2['least_seconds'])),
        (5, 0.75, max(three) - min(three) <= 1, '%.2f, %.2f and %.2f s: %.2f s apart' % (three[0], three[1], three[2], max(three) - min(three))),
        (6, 0.8, 50 <= e1['equinox_seconds'] - e1['least_seconds'] <= 62, 'the evening of %s: %.2f s, which is %.2f s more than the least' % (e1['equinox_day'], e1['equinox_seconds'], e1['equinox_seconds'] - e1['least_seconds'])),
        (7, 0.9, n == 168 and inside == n, '%d of %d inside' % (inside, n))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 7
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-ephemeris.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_ephemeris.py` (written before the ephemeris was fetched; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
