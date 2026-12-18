#!/usr/bin/env python3
"""A LOOK (after src/arc.py, which is left as it ran): the same three zenith distances with the months turned
round. For every day of September and October 1670 at each of the three places, what is left over (his distance +
refraction - (the star's apparent declination - today's latitude)); then
(a) the months AS PRINTED (Malvoisine in September, Amiens in October, Sourdon between them in time): the least
    spread of the three left-overs that any days allow;
(b) the months TURNED ROUND (Amiens in September, Malvoisine in October, Sourdon between them in time): the same;
    and the days for which the three agree within 2 seconds;
(c) his own remark (1 second and 1 and a half to be taken off the two differences, at 20 seconds a year) as days;
(d) the degree: his 57,060 beside today's, with each of the three things that enter put in toises."""
import os, sys, math, re
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src'); sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars, geo
AS = math.pi / 648000.0
a1 = open(H + 'stars/out/arc.out', encoding='utf-8').read()
def lat(name):
    m = re.search(r'%s\s+where he observed: (\d+) d (\d+)\' ([\d.]+)' % name, a1); return int(m.group(1)) + int(m.group(2)) / 60 + float(m.group(3)) / 3600
Z = {'Malvoisine': 9 + 59 / 60 + 5 / 3600, 'Sourdon': 8 + 47 / 60 + 8 / 3600, 'Amiens': 8 + 36 / 60 + 10 / 3600}; LAT = {k: lat(k) for k in Z}
S = stars.load_bsc(); st = stars.find(S, 'delta', 'Cas')[0]
DAYS = [(9, d) for d in range(1, 31)] + [(10, d) for d in range(1, 32)]
dec = {md: sum(stars.apparent(st, stars.jd_of(1670, md[0], md[1]) + 22 / 24.0, parts=True)[k] for k in ('mean_dec', 'nut', 'aber')) / AS for md in DAYS}
left = {(p, md): Z[p] * 3600 + 58.2 * math.tan(math.radians(Z[p])) - (dec[md] - LAT[p] * 3600) for p in Z for md in DAYS}
idx = {md: i for i, md in enumerate(DAYS)}; name = lambda md: '%d %s' % (md[1], 'September' if md[0] == 9 else 'October')
def best(first, last):
    """first observed in September, last in October, Sourdon on any day between them: the days with the least spread of the three left-overs"""
    out = []
    for a in DAYS[:30]:
        for b in DAYS[30:]:
            for s in DAYS[idx[a]:idx[b] + 1]:
                v = [left[(first, a)], left[('Sourdon', s)], left[(last, b)]]; out.append((max(v) - min(v), a, s, b, sum(v) / 3))
    return sorted(out)
print('(a) THE MONTHS AS PRINTED: Malvoisine on a day of September, then Sourdon, then Amiens on a day of October')
r = best('Malvoisine', 'Amiens'); sp, a, s, b, mean = r[0]
print('    the three left-overs never come nearer one another than %.1f seconds (Malvoisine %s, Sourdon %s, Amiens %s); with the mid-months and the turn of the month (15 September, 30 September, 15 October) they are %+.1f, %+.1f, %+.1f' % (sp, name(a), name(s), name(b), left[('Malvoisine', (9, 15))], left[('Sourdon', (9, 30))], left[('Amiens', (10, 15))]))
print('(b) THE MONTHS TURNED ROUND: Amiens on a day of September, then Sourdon, then Malvoisine on a day of October')
r = best('Amiens', 'Malvoisine'); sp, a, s, b, mean = r[0]
ok = [x for x in r if x[0] <= 2.0]
print('    least spread %.2f seconds (Amiens %s, Sourdon %s, Malvoisine %s; the three then stand at %+.1f)' % (sp, name(a), name(s), name(b), mean))
print('    within 2 seconds of one another on %d of the %d sets of days; in those, Malvoisine comes %d to %d days after Amiens (middle %d) and %d to %d after Sourdon (middle %d); the common left-over %+.1f to %+.1f' % (
    len(ok), len(r), min(idx[x[3]] - idx[x[1]] for x in ok), max(idx[x[3]] - idx[x[1]] for x in ok), sorted(idx[x[3]] - idx[x[1]] for x in ok)[len(ok) // 2],
    min(idx[x[3]] - idx[x[2]] for x in ok), max(idx[x[3]] - idx[x[2]] for x in ok), sorted(idx[x[3]] - idx[x[2]] for x in ok)[len(ok) // 2], min(x[4] for x in ok), max(x[4] for x in ok)))
print('    with the mid-months and the turn of the month (Amiens 15 September, Sourdon 30 September, Malvoisine 15 October): %+.1f, %+.1f, %+.1f' % (left[('Amiens', (9, 15))], left[('Sourdon', (9, 30))], left[('Malvoisine', (10, 15))]))
print('(c) HIS OWN REMARK: 1 second and 1 1/2 to be TAKEN OFF the two differences, at 20 seconds a year: Malvoisine %.0f days after Sourdon and %.0f after Amiens' % (365.25 / 20, 1.5 * 365.25 / 20))
print('    (a figure given to the half second stands for 0.75 to 1.25 and for 1.25 to 1.75: %.0f to %.0f days and %.0f to %.0f)' % (0.75 * 365.25 / 20, 1.25 * 365.25 / 20, 1.25 * 365.25 / 20, 1.75 * 365.25 / 20))
print('(d) THE DEGREE')
midlat = (LAT['Malvoisine'] + LAT['Amiens']) / 2; deg_m = geo.meridian(midlat + 0.5) - geo.meridian(midlat - 0.5)
m = re.search(r'Malvoisine to Amiens\s+his\s+([\d.]+); today\s+([\d.]+)', a1); his_arc, true_arc = float(m.group(1)), float(m.group(2))
print('    a degree of the meridian about latitude %.2f: %.1f m = %.1f toises of 1.949036 m; Picard: 57,060 of his toises' % (midlat, deg_m, deg_m / 1.949036))
for lab, toise in (('his toise by the dig of 1740 (1.94713 m)', 1.949036 * (5657 + 2 / 6 + 8 / 72) / 5663), ('his toise by Delambre\'s line (1.94691 m)', 1.949036 * 13107.2 / 13121.5)):
    true_his = deg_m / toise; dist_true = true_arc / 3600 * true_his
    print('    %s: the true degree is %.1f of HIS toises; his arc in the sky (%.0f seconds for today\'s %.1f) makes his figure %.1f toises too small; his line (78,850 for %.1f) makes it %.1f too large; together %+.1f: 57,060 against %.1f' % (
        lab, true_his, his_arc, true_arc, true_his * (1 - true_arc / his_arc), dist_true, (78850 / dist_true - 1) * true_his, 78850 / (his_arc / 3600) - true_his, true_his))
print('    as a bare number his 57,060 stands %+.1f from today\'s degree counted in the later toise (%.1f)' % (57060 - deg_m / 1.949036, deg_m / 1.949036))
