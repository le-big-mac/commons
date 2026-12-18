#!/usr/bin/env python3
"""A LOOK (my replay of figures first made by my checker, report 93; src/arc.py and arc2.py are left as they ran).
(1) His own remark as a forecast with nothing left free: 1 second and 1 1/2 seconds at his 20 seconds a year are
    18.3 and 27.4 days; the star's rise over those days about the turn of the month, less the refraction he left
    out, is what his two differences should be out by: too large if Malvoisine came last, too small if first.
(2) The same for Sourdon to Amiens alone (9.1 days), a difference with no Malvoisine in it.
(3) His two results for the degree as printed, with his two corrections taken off, and with them put on.
(4) What each of his three errors does to the degree, under each of the two ways of taking his toise."""
import os, sys, math, re
os.environ.setdefault('OMP_NUM_THREADS', '1'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '1'); os.environ.setdefault('MKL_NUM_THREADS', '1')
H = os.path.expanduser('~/picard/'); sys.path.insert(0, H + 'src'); sys.path.insert(0, os.path.expanduser('~/maskelyne/src'))
import stars, geo
AS = math.pi / 648000.0
a1 = open(H + 'stars/out/arc.out', encoding='utf-8').read()
found = {k: (float(a), float(b)) for k, a, b in re.findall(r'(Malvoisine to Sourdon|Malvoisine to Amiens|Sourdon\s+to Amiens)\s+his\s+([\d.]+); today\s+([\d.]+)', a1)}
found = {re.sub(r'\s+', ' ', k): v for k, v in found.items()}
S = stars.load_bsc(); st = stars.find(S, 'delta', 'Cas')[0]
def dec(jd): return sum(stars.apparent(st, jd, parts=True)[k] for k in ('mean_dec', 'nut', 'aber')) / AS
t0 = stars.jd_of(1670, 9, 30) + 22 / 24.0                      # about the turn of the month
rate = (dec(t0 + 15) - dec(t0 - 15)) / 30.0
R = lambda zd: 58.2 * math.tan(math.radians(zd)); Z = {'Malvoisine': 9 + 59 / 60 + 5 / 3600, 'Sourdon': 8 + 47 / 60 + 8 / 3600, 'Amiens': 8 + 36 / 60 + 10 / 3600}
print('the star about the turn of the month: %.3f seconds a day' % rate)
print('(1) and (2) HIS REMARK AS A FORECAST (his differences less today\'s, seconds)')
for lab, a, b, secs in (('Malvoisine to Sourdon', 'Malvoisine', 'Sourdon', 1.0), ('Malvoisine to Amiens', 'Malvoisine', 'Amiens', 1.5), ('Sourdon to Amiens', 'Sourdon', 'Amiens', 0.5)):
    days = secs / 20.0 * 365.25; rise = rate * days; refr = R(Z[a]) - R(Z[b]); his, tod = found[lab]
    print('    %-22s %4.1f days by his remark; the star rises %.1f; refraction left out %.1f: if the southern place came LAST %+5.1f, if FIRST %+5.1f; found %+5.1f' % (lab, days, rise, refr, rise - refr, -rise - refr, his - tod))
print('(3) HIS TWO DEGREES (toises)')
d1, d2 = 68430.5, 78850.0; a1s, a2s = 4317.0, 4975.0
for lab, c1, c2 in (('as printed', 0.0, 0.0), ('with 1 and 1 1/2 seconds taken off', -1.0, -1.5), ('with 1 and 1 1/2 seconds put on', 1.0, 1.5)):
    g1 = d1 / (a1s + c1) * 3600; g2 = d2 / (a2s + c2) * 3600; print('    %-38s %.1f and %.1f: %.1f apart' % (lab, g1, g2, abs(g1 - g2)))
print('(4) THE DEGREE: what each of the three does')
lat = 49.20; deg_m = geo.meridian(lat + 0.5) - geo.meridian(lat - 0.5); true_arc = found['Malvoisine to Amiens'][1]
for lab, ratio in (('his toise by the dig of 1740', (5657 + 2 / 6 + 8 / 72) / 5663), ('his toise by Delambre\'s line', 13107.2 / 13121.5)):
    later = deg_m / 1.949036; his_t = later / ratio; dist_true = true_arc / 3600 * his_t
    print('    %-30s the toise puts %+.1f on the degree, his line %+.1f, together %+.1f; his arc takes off %.1f; so %+.1f against a degree of %.1f later toises' % (lab, his_t - later, (78850 / dist_true - 1) * his_t, his_t - later + (78850 / dist_true - 1) * his_t, his_t * (1 - true_arc / 4975.0), 78850 / 4975.0 * 3600 - later, later))
