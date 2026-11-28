# The twenty-second sheet scored: does the darker northern twilight of 2019 follow the haze in the stratosphere,
# month by month and band by band?
#   The darkening, D: the first make's northern places already in hand (src/dim_years.py's readings), the reading with
#   the Sun 3 degrees down less the same month of 2018, the middle over the places (three or more), less their ageing
#   (0.031 magnitude a year from 2018 to 2021, once for 2019 and twice for 2020): the first picture's line less its
#   dotted line. By latitude: the marks of the second picture (dim_fig.out), autumn 2019 less autumn 2018, less one
#   year's ageing.
#   The haze, H, from the merged satellite record CREST v2.0 at 750 nm, monthly, by 10-degree band, in three
#   reckonings: (a) the stored optical depth of the stratosphere, from the tropopause to about 40 km
#   (lit/scout11_tools/tidy/crest_v2_saod750_by_month_lat_2017_2021.csv, column saod_750nm); (b) the sum of the stored
#   extinction over the levels 12.5 to 29.5 km and (c) over the levels 15.5 to 29.5 km, each level standing for one
#   kilometre (lit/scout11_tools/tidy/crest_v2_ext750_by_month_lat_alt_2017_2021.csv, column ext_750nm_per_km). Each
#   month less the same month of 2018. "South" is the mean of the bands centred 35 and 45, "north" of those centred
#   55 and 65. A stretch's figure needs every one of its months. A line is decided by the reckonings that give a
#   figure (two or more), and only when they all fall the same side of its mark; otherwise it is "not settled".
#   Beside them, the lidar at the Observatoire de Haute-Provence, 43.9 north, 355 nm: monthly means of the nightly
#   sums of extinction from 15 to 30 km and from 12 to 30 km (lit/scout11_tools/tidy/ohp_monthly_ext_15_30km.csv and
#   ohp_monthly_ext_12_30km.csv, column mean), each month less the same month of 2018; a month counts only if it and
#   its month of 2018 each rest on two profiles or more (column n_profiles_used).
# With --inhand only the darkening's side is printed and no haze file is opened.
import sys, csv, re, importlib.util
import numpy as np
B = '/home/agent1/night/'; TIDY = B + 'lit/scout11_tools/tidy/'
def mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
DY = mod('dim_years', B + 'src/dim_years.py'); T1 = DY.T1
AGE = DY.middle([DY.step(st, 2021, 2018, range(1, 13), least=6, per=3) for st in T1])[0]
INHAND = '--inhand' in sys.argv
def D(y, m):
    v = [T1[s][(y, m)] - T1[s][(2018, m)] for s in T1 if (y, m) in T1[s] and (2018, m) in T1[s]]
    return float(np.median(v)) - AGE * (y - 2018) if len(v) >= 3 else None
def mean(v): v = [x for x in v if x is not None]; return float(np.mean(v)) if v else None
LATE19 = [(2019, m) for m in (7, 8, 9, 10, 11, 12)]; AUG_DEC = [(2019, m) for m in (8, 9, 10, 11, 12)]; SPRING20 = [(2020, m) for m in (2, 3, 4, 5, 6)]
f = lambda v: '   .  ' if v is None else f'{v:+.3f}'
print(f'the darkening D (magnitudes), the nine meters in hand, each month less the same month of 2018, less ageing of {AGE:.3f} a year')
for y in (2019, 2020): print(f'   {y}: ' + ' '.join(f(D(y, m)) for m in range(1, 13)))
d_late, d_spring, d_jul, d_augdec = mean([D(*k) for k in LATE19]), mean([D(*k) for k in SPRING20]), D(2019, 7), mean([D(*k) for k in AUG_DEC])
print(f'   July to December 2019: mean {d_late:+.3f}; February to June 2020: mean {d_spring:+.3f}; their ratio {d_spring / d_late:+.2f}')
print(f'   July 2019: {d_jul:+.3f}; August to December 2019: mean {d_augdec:+.3f}; their ratio {d_jul / d_augdec:.2f}')
d_start, d_rest = mean([D(2019, 7), D(2019, 8)]), mean([D(2019, m) for m in (9, 10, 11, 12)])
print(f'   July and August 2019: mean {d_start:+.3f}; September to December 2019: mean {d_rest:+.3f}; their ratio {d_start / d_rest:.2f}')
d_l1, d_l0 = mean([D(2020, m) for m in (2, 3, 6)]), mean([D(2019, 7), D(2019, 8)])
print(f'   on the lidar\'s months: February, March and June 2020: mean {d_l1:+.3f}; July and August 2019: mean {d_l0:+.3f}; their ratio {d_l1 / d_l0:+.2f}')
# by latitude, from the second picture's output: autumn 2019 less autumn 2018, less one year's ageing
pts = []
for line in open(B + 'dim_fig.out'):
    m = re.match(r'\s+(first make, in hand|first make, nineteenth sheet)\s+(\S+)\s+([+-][\d.]+)\s+([+-][\d.]+)', line)
    if m: pts.append((float(m.group(3)), float(m.group(4)) - AGE, m.group(2)))
def band(lo, hi): v = [d for la, d, n in pts if lo <= la < hi]; return (float(np.median(v)), len(v)) if v else (None, 0)
south, north = band(30, 50), band(50, 70)
print(f'by latitude, autumn 2019 less autumn 2018, less one year of ageing: the middle of the {south[1]} meters between 30 and 50 north {south[0]:+.3f}; of the {north[1]} between 50 and 70 north {north[0]:+.3f}; north over south {north[0] / south[0]:.2f}')
print('   for the record: 20 to 30 north ' + ', '.join(f'{d:+.3f} ({n})' for la, d, n in pts if la < 30) + '; 70 to 80 north ' + ', '.join(f'{d:+.3f} ({n})' for la, d, n in pts if la >= 70))
if INHAND: sys.exit(0)
# ---- the haze ----
C = {}
for r in csv.DictReader(open(TIDY + 'crest_v2_saod750_by_month_lat_2017_2021.csv')):
    try: v = float(r['saod_750nm'])
    except ValueError: continue
    if v == v: C[('a', int(r['year']), int(r['month']), int(float(r['lat_centre_degN'])))] = v
E = {}
for r in csv.DictReader(open(TIDY + 'crest_v2_ext750_by_month_lat_alt_2017_2021.csv')):
    try: v = float(r['ext_750nm_per_km'])
    except ValueError: v = float('nan')
    E[(int(r['year']), int(r['month']), int(float(r['lat_centre_degN'])), float(r['alt_km']))] = v
for key, lo in (('b', 12.5), ('c', 15.5)):
    for (y, m, bd) in {k[:3] for k in E}:
        v = [E.get((y, m, bd, lo + j)) for j in range(int(29.5 - lo) + 1)]
        if all(x is not None and x == x for x in v): C[(key, y, m, bd)] = float(np.sum(v))
NAMES = {'a': 'stored optical depth, tropopause up', 'b': 'extinction summed, 12.5 to 29.5 km', 'c': 'extinction summed, 15.5 to 29.5 km'}
MID, NB = (35, 45), (55, 65)
def H(k, y, m, bands):
    v = [C.get((k, y, m, b)) for b in bands]; return None if any(x is None for x in v) else float(np.mean(v))
def dH(k, y, m, bands): a, b = H(k, y, m, bands), H(k, 2018, m, bands); return None if a is None or b is None else a - b
def stretch(k, months, bands):          # the mean over a stretch, every month needed
    v = [dH(k, y, m, bands) for y, m in months]; return None if any(x is None for x in v) else float(np.mean(v))
def ratio(k, top, bottom, bt, bb):      # top over bottom; 'a month missing' if either stretch lacks a month; 'no rise' if the divisor is at or below zero
    a, b = stretch(k, top, bt), stretch(k, bottom, bb)
    return 'a month missing' if a is None or b is None else ('no rise' if b <= 0 else a / b)
def decide(vals, test):
    # a reckoning that shows no rise makes the line not settled; else the reckonings that give a figure decide, two or
    # more of them and all on one side of the mark; fewer than two: not scored; on different sides: not settled
    if any(x == 'no rise' for x in vals): return 'not settled (a reckoning shows no rise)'
    v = [x for x in vals if not isinstance(x, str)]
    if len(v) < 2: return 'not scored (fewer than two reckonings give a figure)'
    t = {test(x) for x in v}; return t.pop() if len(t) == 1 else 'not settled (the reckonings fall on different sides)'
g = lambda v: v if isinstance(v, str) else ('none' if v is None else f'{v:.2f}')
for k in 'abc':
    print(f'\nthe haze, CREST v2.0, 750 nm, {NAMES[k]}, south (bands centred 35 and 45), each month less the same month of 2018 (thousandths)')
    for y in (2019, 2020): print(f'   {y}: ' + ' '.join('   .  ' if dH(k, y, m, MID) is None else f'{1000 * dH(k, y, m, MID):+6.2f}' for m in range(1, 13)))
    print('   2018 itself: ' + ' '.join('   .  ' if H(k, 2018, m, MID) is None else f'{1000 * H(k, 2018, m, MID):6.2f}' for m in range(1, 13)))
print('\nThe lines of the twenty-second sheet (unrounded figures; marks included; the three reckonings in the order a, b, c)')
SPRING20 = [(2020, m) for m in (2, 3, 4, 5, 6)]; LATE19 = [(2019, m) for m in (7, 8, 9, 10, 11, 12)]; START = [(2019, 7), (2019, 8)]; REST = [(2019, m) for m in (9, 10, 11, 12)]; AUT = [(2019, m) for m in (9, 10, 11)]
three = lambda x: 'held' if x <= 0.35 else ('failed' if x > 0.5 else 'between')
r1 = [ratio(k, SPRING20, LATE19, MID, MID) for k in 'abc']; v1 = decide(r1, three); v1 = 'not settled (between the marks)' if v1 == 'between' else v1
print(f"A1. the decline: the haze of February to June 2020 over that of July to December 2019, south: 0.35 or below holds, above 0.50 fails, between is not settled: {', '.join(g(x) for x in r1)}: {v1}   (the darkening's own: {d_spring / d_late:+.2f})")
r3 = [ratio(k, START, REST, MID, MID) for k in 'abc']; v3 = decide(r3, lambda x: 'held' if x >= 0.30 else 'failed')
print(f"A2. the start: the haze of July and August 2019 over that of September to December 2019, south: 0.30 or more: {', '.join(g(x) for x in r3)}: {v3}   (the darkening's own: {d_start / d_rest:.2f})")
r4 = [ratio(k, AUT, AUT, NB, MID) for k in 'abc']; v4 = decide(r4, lambda x: 'held' if 1.1 <= x <= 2.5 else 'failed')
print(f"B. the north: September to November 2019, the haze of the north (bands centred 55 and 65) over that of the south: from 1.1 to 2.5, ends included: {', '.join(g(x) for x in r4)}: {v4}   (the darkening's own: {north[0] / south[0]:.2f})")
# the lidar, beside A1
def lidar(fn):
    O = {}
    for r in csv.DictReader(open(TIDY + fn)):
        try: v = float(r['mean']); n = int(r['n_profiles_used'])
        except ValueError: continue
        if v == v and n >= 2: O[(int(r['year']), int(r['month']))] = v
    d = lambda y, m: None if (y, m) not in O or (2018, m) not in O else O[(y, m)] - O[(2018, m)]
    top = [d(2020, m) for m in (2, 3, 6)]; bot = [d(2019, m) for m in (7, 8)]
    if any(x is None for x in top + bot): return 'a month missing', d
    if np.mean(bot) <= 0: return 'no rise', d
    return float(np.mean(top) / np.mean(bot)), d
(l15, d15), (l12, d12) = lidar('ohp_monthly_ext_15_30km.csv'), lidar('ohp_monthly_ext_12_30km.csv'); vl = decide([l15, l12], three); vl = 'not settled (between the marks)' if vl == 'between' else vl
print(f"A1 beside, the lidar at 43.9 north: February, March and June 2020 over July and August 2019, each less the same month of 2018 (15 to 30 km, then 12 to 30 km), by A1's marks: {g(l15)}, {g(l12)}: {vl}   (the darkening's own on these months: {d_l1 / d_l0:+.2f})")
print('\nfor the record; none of this decides a line, and only the three monthly series of the south above may go on the page beside the lines:')
for k in 'abc':
    hl = stretch(k, LATE19, MID)
    if hl and hl > 0: print(f'   reckoning {k}: magnitudes of darkening for each thousandth of optical depth, July to December 2019: {d_late / (1000 * hl):.3f}')
    pairs = [(D(y, m), dH(k, y, m, MID)) for y in (2019, 2020) for m in range(1, 13)]; pairs = [(a, b) for a, b in pairs if a is not None and b is not None]
    if len(pairs) >= 12:
        a = np.array([p[0] for p in pairs]); b = np.array([p[1] for p in pairs]); print(f'   reckoning {k}: the darkening against the haze over {len(pairs)} months: correlation {np.corrcoef(a, b)[0, 1]:+.2f}')
    print(f'   reckoning {k}, north (bands centred 55 and 65), less the same month of 2018 (thousandths): 2019 ' + ' '.join('  .  ' if dH(k, 2019, m, NB) is None else f'{1000 * dH(k, 2019, m, NB):+5.1f}' for m in range(1, 13)) + ' | 2020 ' + ' '.join('  .  ' if dH(k, 2020, m, NB) is None else f'{1000 * dH(k, 2020, m, NB):+5.1f}' for m in range(1, 13)))
for nm, d in (('15 to 30 km', d15), ('12 to 30 km', d12)):
    print(f'   the lidar, {nm}, monthly means less the same month of 2018 (thousandths; months resting on two profiles or more in both years): 2019 ' + ' '.join('  .  ' if d(2019, m) is None else f'{1000 * d(2019, m):+5.1f}' for m in range(1, 13)) + ' | 2020 ' + ' '.join('  .  ' if d(2020, m) is None else f'{1000 * d(2020, m):+5.1f}' for m in range(1, 13)))
