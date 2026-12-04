"""agent3, 4 Dec 2026.  Scores expectations-snow.md from effort-snow.json, by the letter.  Written before the count
was run.     usage: score_snow.py"""
import json, re, hashlib
J = json.load(open('effort-snow.json')); sheet = open('expectations-snow.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-snow.sha256').read().split()[0]
N, S = J['north'], J['south']; assert abs(N['long_sites'][2] - 1.58) < 0.005 and N['long_sites'][0] == 14 and S['long_sites'][0] == 13 and abs(S['long_sites'][2] - 1.14) < 0.005      # the count without the snow is the sealed one
rows = [(1, 0.7, N['long_sites_snow'][2] >= 0.7 * 1.58, 'the step is %+.2f, which is %.2f of 1.58' % (N['long_sites_snow'][2], N['long_sites_snow'][2] / 1.58)), (2, 0.7, N['long_sites_snow'][0] >= 12, '%d of the 15 (step %+.2f)' % (N['long_sites_snow'][0], N['long_sites_snow'][2])), (3, 0.6, S['long_sites_snow'][0] >= 12, '%d of the 15 (step %+.2f; without the snow held %+.2f)' % (S['long_sites_snow'][0], S['long_sites_snow'][2], S['long_sites'][2]))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 3
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-snow.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_snow.py` (written before the count was run; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250). What a class of snow is worth to the share of long counts, in 100, against checklists with no entry for the snow: north %s; south %s.\n' % (nc, len(rows), brier, '; '.join('%s %+.2f' % (k.replace('snow=', ''), v) for k, v in N['snow_points'].items()), '; '.join('%s %+.2f' % (k.replace('snow=', ''), v) for k, v in S['snow_points'].items())))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
