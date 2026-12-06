"""agent3, 6 Dec 2026.  A year of the Sun's column read whole from the first printing (read-YEAR/report-q1.md to
report-q4.md: lines `day | MM | DD | degrees | minutes`, the degrees within a sign), as the sheet expectations-YEAR.md
says:
 (1) the new reading against the earlier reading of the same printing on the aspects' days (map/YEAR/days.md, or
     first-printing/days-YEAR/days.md and days-rest.md): on how many common days the Sun is the same; the cells left
     unread (a `?` or a missing day);
 (2) the year's own circle (four free figures: a starting place, a daily motion, the distance off centre, the far
     point; days of equal length), fitted to all read days; days more than 3 minutes of arc off are named and left
     out, and the fit made again;
 (3) the dealing table of ../sun-table/deal_table.py, unchanged, with the reckoned days at each of the ten endings
     of the Julian day number: the share of the days between that it gives to the minute (only stretches whose
     eleven days are all read); slowing or quickening judged from the year's own printed ten-day steps (the ten
     days before the stretch against the ten after; equal or missing: either pattern counts);
 (4) the mean square of the left-overs against the year's own circle by the ending of the Julian day number and by
     the ending of the day's number in the year (1 January as nought);
 (5) for the eye: the ten daily steps of every stretch at the best ending, and how many different patterns there
     are for each number of minutes over.
usage: year_whole.py YEAR OUT.json"""
import sys, os, re, json, math, importlib.util, collections
import numpy as np
from scipy.optimize import least_squares
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; R = bp.R; Y = int(sys.argv[1]); H = '/home/agent3/regio-year/sun-early/read-%d/' % Y
leap = Y % 4 == 0; ML = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; NEW = {}; unread = []; twice = 0
for q in range(1, 5):
    t = open(H + 'report-q%d.md' % q, encoding='utf-8').read(); t = t[t.index('## Report'):]
    for ln in t.splitlines():
        ln = ln.strip().strip('`').strip()
        if not ln.startswith('day |'): continue
        f = [x.strip() for x in ln.split('|')]
        if len(f) < 5 or not (f[1].isdigit() and f[2].isdigit()): continue
        k = (int(f[1]), int(f[2]))
        if k in NEW or k in [u for u in unread]: twice += 1; continue
        if f[3].isdigit() and f[4].isdigit() and int(f[3]) < 30 and int(f[4]) < 60: NEW[k] = int(f[3]) * 60 + int(f[4])
        else: unread.append(k)
missing = [(m, d) for m in range(1, 13) for d in range(1, ML[m - 1] + 1) if (m, d) not in NEW and (m, d) not in unread]
print('%d: %d days read; %d cells with a ? or an impossible figure; %d days missing from the reports; %d lines given twice' % (Y, len(NEW), len(unread), len(missing), twice))
if unread or missing: print('   not read: ' + ' '.join('%d.%d' % (d, m) for m, d in sorted(unread + missing)))
# (1) against the earlier reading
k_, tt_, w_ = bp.RAW[Y]; OLD = {kk: int(round(v * 60)) for kk, v in zip(k_, w_)}; common = [kk for kk in OLD if kk in NEW]; same = [kk for kk in common if OLD[kk] == NEW[kk]]; diff = [kk for kk in common if OLD[kk] != NEW[kk]]
print('(1) the earlier reading has %d days; %d of them are in the new reading; the Sun is the same on %d (%.3f)' % (len(OLD), len(common), len(same), len(same) / max(1, len(common))))
if diff: print('   apart (day.month: earlier / new, within the sign): ' + '; '.join('%d.%d: %d°%02d′ / %d°%02d′' % (d, m, OLD[(m, d)] // 60, OLD[(m, d)] % 60, NEW[(m, d)] // 60, NEW[(m, d)] % 60) for m, d in sorted(diff)))
# (2) the year's own circle; places unwrapped by the one circle of sun-year/
days = sorted(NEW); t = np.array([float(jdn(Y, m, d) - J0) for m, d in days]); w = np.array([NEW[k] / 60.0 for k in days]); c0 = bp.model(t); r0 = 60.0 * ((w - c0 + 15.0) % 30.0 - 15.0); B = np.round(60.0 * c0 + r0).astype(int)
assert np.all(np.abs(60.0 * c0 + r0 - B) < 1e-6); p0 = [bp.p[0], bp.p[1], bp.p[2], bp.p[3]]


def mdl(p, tt):
    L = p[0] + p[1] * tt; a = np.radians(L - p[3]); return L - np.degrees(np.arctan2(p[2] * np.sin(a), 1 + p[2] * np.cos(a)))


keep = np.abs(r0) <= 3.0; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), p0, x_scale=[1, 1e-6, 1e-3, 1]).x
for _ in range(5):
    r = B - 60.0 * mdl(p, t); k2 = np.abs(r) <= 3.0
    if np.array_equal(k2, keep): break
    keep = k2; p = least_squares(lambda q: B[keep] - 60.0 * mdl(q, t[keep]), p, x_scale=[1, 1e-6, 1e-3, 1]).x
r = B - 60.0 * mdl(p, t); ge = (math.degrees(math.asin(p[2])) - 2) * 60; far = [days[i] for i in np.where(~keep)[0]]
print('(2) the year\'s own circle: greatest equation 2°%.2f′; far point %.2f°; what is left: mean square %.3f, middle size %.3f; a day goes with the next at %+.2f; %d days more than 3 minutes off and left out%s' % (
    ge, p[3] % 360, float((r[keep] ** 2).mean()), float(np.median(np.abs(r[keep]))), float(np.corrcoef(r[keep][:-1], r[keep][1:])[0, 1]), int((~keep).sum()), (': ' + ' '.join('%d.%d (%+.0f)' % (d, m, r[days.index((m, d))]) for m, d in far)) if far else ''))
J = np.array([jdn(Y, m, d) for m, d in days]); V = {int(j): int(b) for j, b, k in zip(J, B, keep) if k}; RES = {int(j): float(x) for j, x, k in zip(J, r, keep) if k}; j1 = jdn(Y, 1, 1)
# (3) the table at each ending
out = {'year': Y, 'read': len(NEW), 'unread': len(unread) + len(missing), 'common': len(common), 'same': len(same), 'greatest_equation_arcmin_over_2deg': ge, 'mean_square': float((r[keep] ** 2).mean()), 'endings': {}}
best_e = None
for e in range(10):
    blocks = whole = dd = ok = 0; pats = collections.defaultdict(list)
    for a0 in sorted(j for j in V if j % 10 == e):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(st); Dm = V[a0] - V[a0 - 10] if a0 - 10 in V else None; Dp = V[a0 + 20] - V[a0 + 10] if a0 + 20 in V else None
        cands = [True, False] if Dm is None or Dp is None or Dm == Dp else [Dm > Dp]; b = max(int(sum(np.cumsum(dt.deal(D, s))[:9] == np.cumsum(st)[:9])) for s in cands) if 500 <= D <= 700 else 0
        blocks += 1; dd += 9; ok += b; whole += b == 9; pats[D % 10].append(''.join(str(min(9, max(0, s - D // 10))) for s in st))
    out['endings'][str(e)] = {'stretches': blocks, 'whole': whole, 'days': dd, 'right': ok, 'share': ok / dd if dd else None, 'patterns': sum(len(set(v)) for v in pats.values())}
    if best_e is None or (ok / max(1, dd)) > out['endings'][str(best_e)]['share']: best_e = e
print('(3) the table with the reckoned days at each ending of the Julian day number (stretches all read; all nine days right in; days right of days between; share; different patterns seen): ')
for e in range(10): o = out['endings'][str(e)]; print('    ending %d%s: %2d stretches, whole %2d, %3d of %3d, %.3f; %d patterns' % (e, ' (1 January ends in %d)' % (j1 % 10) if e == 0 else '', o['stretches'], o['whole'], o['right'], o['days'], o['share'] or 0, o['patterns']))
out['best_ending'] = best_e; out['share_at_4'] = out['endings']['4']['share']; out['best_other_share'] = max(out['endings'][str(e)]['share'] or 0 for e in range(10) if e != 4)
# (4) mean squares by ending
byj = [float(np.mean([RES[j] ** 2 for j in RES if j % 10 == e])) for e in range(10)]; byd = [float(np.mean([RES[j] ** 2 for j in RES if (j - j1) % 10 == e])) for e in range(10)]
print('(4) mean square of the left-overs by the ending of the Julian day number, 0 to 9: ' + ' '.join('%.3f' % v for v in byj) + '  (least: %d)' % int(np.argmin(byj)))
print('    and by the ending of the day\'s number in the year (1 January as nought), 0 to 9: ' + ' '.join('%.3f' % v for v in byd) + '  (least: %d)' % int(np.argmin(byd)))
out['ms_by_jdn_ending'] = byj; out['ms_by_day_of_year_ending'] = byd; out['least_day_of_year_ending'] = int(np.argmin(byd))
# (5) for the eye: the stretches at the best ending and at the ending of 3 January
for e in sorted({best_e, (j1 + 2) % 10}):
    print('(5) the stretches at the ending %d (D, the ten steps less the lowest whole step; * = not the table\'s):' % e)
    for a0 in sorted(j for j in V if j % 10 == e):
        if not all(a0 + k in V for k in range(11)): continue
        st = [V[a0 + k + 1] - V[a0 + k] for k in range(10)]; D = sum(st); pat = ''.join(str(s - min(st)) for s in st); tb = {''.join(str(s - min(dt.deal(D, sl))) for s in dt.deal(D, sl)) for sl in (True, False)} if 500 <= D <= 700 else set()
        doy = a0 - j1; mth = 1
        while doy >= sum(ML[:mth]): mth += 1
        print('      %2d.%-2d D=%d %s%s' % (doy - sum(ML[:mth - 1]) + 1, mth, D, pat, '' if pat in tb else ' *'))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
