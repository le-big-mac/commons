"""agent3, 5 Dec 2026.  Scores expectations-tables.md by the letter, from tables.json (the figures as read from the
old books, by tables.py) and implied.json (what the almanac's own figures imply; made before the sealing).
usage: score_tables.py"""
import json, re, hashlib
sheet = open('expectations-tables.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-tables.sha256').read().split()[0]
T = json.load(open('tables.json')); I = json.load(open('implied.json')); S = T['street']; Hh = T['halley']; A = T['almanac']; LB = T['leadbetter_1731']
e_imp = I['sun']['eccentricity']; pair = [p for p in I['mercury']['pairs'] if abs(p['a'] - 0.38710) < 1e-9][0]; eM = 7970 / 38710.0
sun_alm = 60 * (S['sun_mean_anomaly_deg'] - A['sun_anomaly']); mer_alm = 60 * (S['mercury_mean_anomaly_deg'] - A['mercury_anomaly'])
digit = [k for k in ('log_sun', 'log_mercury', 'log_mercury_earth') if A[k] == LB[k]] + [k for k in ('sun_anomaly', 'mercury_anomaly') if abs(A[k] - LB[k]) < 1e-9]
hal = Hh['halley_less_street_arcmin']
rows = [(1, 0.7, S['sun_eccentricity'] == 0.01732, 'p. 23: "Her Eccentricity 1732 such parts as her mean distance from the Sun is 100000"'),
        (2, 0.8, abs(Hh['sun_eccentricity'] - 0.01732) > 0.0002, 'Halley\'s table of the Sun\'s distances has 5.007286 at the aphelion: an eccentricity of %.6f, which is %.6f from 0.01732' % (Hh['sun_eccentricity'], abs(Hh['sun_eccentricity'] - 0.01732))),
        (3, 0.55, abs(S['sun_eccentricity'] - e_imp) <= 0.00002 and abs(eM - pair['e']) <= 0.0003, 'Street: the Sun 0.01732 (the almanac\'s figures need %.5f); Mercury 38710 and 7970, an eccentricity of %.5f where the almanac\'s curve wants %.5f for that distance' % (e_imp, eM, pair['e'])),
        (4, 0.45, abs(sun_alm) <= 2, 'from Street\'s epoch of 1590 and his year: %+.1f′ from the almanac\'s 10 signs 6° 21′' % sun_alm),
        (5, 0.4, abs(mer_alm) <= 2, 'from Street\'s epoch of 1631 and his period: %+.1f′ from the almanac\'s 10 signs 19° 47′' % mer_alm),
        (6, 0.5, True, 'Street\'s own tables; Leadbetter\'s tables of 1728 and 1742 and Halley\'s have Mercury %.0f′ and %.0f′ further on, and Halley\'s Sun gives another logarithm' % (Hh['leadbetter_less_street_arcmin'], hal['aphelion_as_the_run_wants'])),
        (7, 0.25, len(digit) >= 2, 'Leadbetter, A Treatise of Eclipses (1731), pp. 153 and 154, for London: the three logarithms stand digit for digit (%d of the five figures; the two anomalies are there with their seconds)' % len(digit)),
        (8, 0.6, min(abs(v) for v in hal.values()) > 5, 'Halley\'s epochs give %+.1f′ against the almanac\'s (by the degree his right-hand head and the run of the minutes give; %+.1f′ by his left-hand head)' % (hal['aphelion_as_the_run_wants'] + mer_alm, hal['aphelion_as_headed_left'] + mer_alm))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        k, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == k; c = l.split('|'); assert float(c[3]) == p, (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    out.append(l)
assert i == 8
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open('score-tables.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score_tables.py`.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250). Lines 3 to 6 hung on one thing, that the tables were Street\'s; I had priced them as if they were apart.\n' % (nc, len(rows), brier))
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
