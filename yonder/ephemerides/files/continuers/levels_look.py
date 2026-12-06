"""agent3, 6 Dec 2026, after the referee's twenty-second look.  Van der Werf (2019) writes that Stoeffler and Pflaum's
tables from 1507 on were made for the meridian of Ulm, 82 minutes east of Toledo, but that 1507 and 1508 need 60.
count_year.py already has each of their years' level against Regiomontanus's ONE circle (sun-year/fit.json; the
middle value of the days' differences).  The referee read that as a rough test.  This program makes its figures
again:
 (1) the level of each of Regiomontanus's thirty-two years against the one circle, from the whole column of the
     first printing (sun-early/sun-first-printing.csv), by count_year.py's own sum; the lowest and the highest;
 (2) the levels of their 1507 and 1531, whole and in two parts (to 11 June, from 14 June);
 (3) what meridian a level means IF the one circle stands for 84 minutes east of Toledo: 84 less the level
     divided by the Sun's mean motion in a minute of time; and the same if the circle's year were the tables'
     (the Alfonsine year as I remember it, 365 d 5 h 49 m 16 s), carried from the middle of its years (1491);
 (4) the step in Regiomontanus's 1506: the day on which one step of the level fits best, and the levels either side.
usage: levels_look.py OUT.json"""
import sys, io, csv, json, importlib.util
import numpy as np
S = '/home/agent3/regio-year/'
spec = importlib.util.spec_from_file_location('bp', S + 'sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
F = json.load(open(S + 'sun-year/fit.json')); out = {}
rows = [r for r in csv.DictReader(open(S + 'sun-early/sun-first-printing.csv')) if r['degrees'] != '' and r['minutes'] != '']
def year(y):
    k = [(int(r['month']), int(r['day'])) for r in rows if int(r['year']) == y]; t = np.array([float(bp.jdn(y, m, d) - bp.J0) for m, d in k]); w = np.array([(int(r['degrees']) * 60 + int(r['minutes'])) / 60.0 for r in rows if int(r['year']) == y])
    return k, t, 60.0 * ((w - bp.model(t) + 15.0) % 30.0 - 15.0)
lev = {}
for y in range(1475, 1507):
    k, t, r0 = year(y); lev[y] = float(np.median(r0))
lo = min(lev, key=lev.get); hi = max(lev, key=lev.get); out['levels_regiomontanus'] = {str(y): lev[y] for y in lev}; out['lowest'] = [lo, lev[lo]]; out['highest'] = [hi, lev[hi]]
print('(1) levels of his thirty-two years against the one circle (middle value, minutes of arc): lowest %d at %+.2f, highest %d at %+.2f; all: %s' % (lo, lev[lo], hi, lev[hi], ' '.join('%d:%+.2f' % (y, lev[y]) for y in sorted(lev))))
src = io.open(S + 'continuers/count_year.py', encoding='utf-8').read(); src = src[:src.index('# (3) and (4)')]
motion = F['n'] * 60.0 / 1440.0; out['arcmin_per_minute_of_time'] = motion; dn = 360.0 / (365.0 + (5 + (49 + 16 / 60.0) / 60.0) / 24.0) - F['n']; out['alfonsine_year_days_remembered'] = 365.0 + (5 + (49 + 16 / 60.0) / 60.0) / 24.0
for Y in (1507, 1531):
    argv0 = list(sys.argv); sys.argv = ['count_year.py', str(Y), '/dev/null']; ns = {'__name__': 'look'}
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, 'count_year_head', 'exec'), ns)
    sys.argv = argv0; days, r0, t = ns['days'], ns['r0'], ns['t']; L = float(np.median(r0)); assert abs(L - json.load(open(S + 'continuers/count-%d.json' % Y))['level_against_regiomontanus_circle']) < 1e-9
    a = np.array([(m, d) <= (6, 11) for m, d in days]); b = np.array([(m, d) >= (6, 14) for m, d in days]); La = float(np.median(r0[a])); Lb = float(np.median(r0[b]))
    L2 = L - 60.0 * dn * (Y + 0.5 - 1491.0) * 365.2425          # the circle's mean Sun, had its year been the tables', stands lower by so much at this year's middle
    out[str(Y)] = {'level': L, 'to_11_June': La, 'from_14_June': Lb, 'meridian_if_84': 84.0 - L / motion, 'level_if_alfonsine_year': L2, 'meridian_if_84_and_alfonsine_year': 84.0 - L2 / motion}
    print('(2, 3) %d: level %+.2f (to 11 June %+.2f, from 14 June %+.2f); if the circle stands for 84 minutes: %.0f minutes east of Toledo; with the tables\' year for the circle: level %+.2f, %.0f minutes' % (Y, L, La, Lb, 84.0 - L / motion, L2, 84.0 - L2 / motion))
print('    (22 minutes of time are %.2f of a minute of arc; a minute of time is %.4f)' % (22 * motion, motion)); out['arcmin_of_22_minutes'] = 22 * motion
k, t, r0 = year(1506); best = None
for i in range(20, len(k) - 20):
    s = float(((r0[:i] - r0[:i].mean()) ** 2).sum() + ((r0[i:] - r0[i:].mean()) ** 2).sum())
    if best is None or s < best[0]: best = (s, i)
i = best[1]; out['1506_step'] = {'first_day_after': '%d.%d' % (k[i][1], k[i][0]), 'level_before': float(np.median(r0[:i])), 'level_after': float(np.median(r0[i:])), 'mean_before': float(r0[:i].mean()), 'mean_after': float(r0[i:].mean())}
j = [x for x in range(len(k)) if k[x] == (6, 11)][0]; W = {(int(r['month']), int(r['day'])): (int(r['degrees']), int(r['minutes'])) for r in rows if int(r['year']) == 1506}; out['1506_print'] = {'11 June': W[(6, 11)], '12 June': W[(6, 12)], '13 June': W[(6, 13)], '10 June': W[(6, 10)]}
print('(4) 1506: one step fits best with its first day after at %d.%d; middle value before %+.2f, after %+.2f (means %+.2f, %+.2f); the print: 10 June %d°%d′, 11 June %d°%d′, 12 June %d°%d′, 13 June %d°%d′' % (k[i][1], k[i][0], out['1506_step']['level_before'], out['1506_step']['level_after'], out['1506_step']['mean_before'], out['1506_step']['mean_after'], *W[(6, 10)], *W[(6, 11)], *W[(6, 12)], *W[(6, 13)]))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
