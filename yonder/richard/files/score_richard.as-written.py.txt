"""agent3, 5 Dec 2026.  Scores expectations-richard.md from compare.json, by the letter.  Written before any modern
position was fetched.  compare.json (written by compare.py) must hold:
  mercury: {modern: {egress_min: minutes after midnight of 6 May, Philadelphia apparent time, of the last touching;
                     duration_min: last touching less first touching; least_arcsec: least distance of the centres}}
  places:  {body: [errors in degrees, one a counted cell]}   (Mars on 27 March left out)
  phases:  [{error_h: printed hour less the modern moment, in hours}, ...]   (49)
  eclipse_oct: {begin_error_min, end_error_min: almanac less modern; magnitude: share of the Moon's width covered}
usage: score_richard.py"""
import json, re, hashlib, statistics
J = json.load(open('compare.json')); sheet = open('expectations-richard.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-richard.sha256').read().split()[0]
M = J['mercury']['modern']; P = J['places']; PH = [p['error_h'] for p in J['phases']]; E = J['eclipse_oct']
hm = lambda m: '%d:%02d' % (int(round(m)) // 60, int(round(m)) % 60)
A_EGRESS, A_DUR, A_LEAST = 7 * 60 + 31, 7 * 60 + 47, 3 * 60 + 15
med = {b: statistics.median(P[b]) for b in ('sun', 'saturn', 'jupiter', 'mars', 'venus', 'mercury')}; n = {b: len(P[b]) for b in med}
assert n == {'sun': 72, 'saturn': 72, 'jupiter': 72, 'mars': 71, 'venus': 72, 'mercury': 72}, n; assert len(PH) == 49
sun_right = sum(e == 0 for e in P['sun']); near = sum(abs(e) <= 2 for e in PH); others = max(v for b, v in med.items() if b != 'mercury')
meds = '; '.join('%s %.2f' % (b, med[b]) for b in med)
rows = [(1, 0.65, A_EGRESS - M['egress_min'] > 60, 'modern last touching %s in the morning: the almanac\'s 7:31 is %+.0f min from it' % (hm(M['egress_min']), A_EGRESS - M['egress_min'])),
        (2, 0.7, abs(A_DUR - M['duration_min']) <= 10, 'modern %s: the almanac\'s 7:47 is %+.0f min from it' % (hm(M['duration_min']), A_DUR - M['duration_min'])),
        (3, 0.65, abs(A_LEAST - M['least_arcsec']) <= 20, 'modern %.0f″: the almanac\'s 195″ is %+.0f″ from it' % (M['least_arcsec'], A_LEAST - M['least_arcsec'])),
        (4, 0.75, sun_right >= 60, '%d of 72 right' % sun_right),
        (5, 0.6, med['mercury'] > others, 'medians, in degrees: ' + meds),
        (6, 0.75, med['saturn'] < 1 and med['jupiter'] < 1, 'Saturn %.2f, Jupiter %.2f' % (med['saturn'], med['jupiter'])),
        (7, 0.5, med['mercury'] > 1.5, 'Mercury %.2f' % med['mercury']),
        (8, 0.7, near >= 40, '%d of 49 within two hours' % near),
        (9, 0.45, abs(E['begin_error_min']) <= 15 and abs(E['end_error_min']) <= 15, 'beginning %+.0f min, end %+.0f min (almanac less modern)' % (E['begin_error_min'], E['end_error_min'])),
        (10, 0.6, 0.40 <= E['magnitude'] <= 0.55, 'modern share %.3f' % E['magnitude'])]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 10
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-richard.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_richard.py` (written before any modern position was fetched; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
