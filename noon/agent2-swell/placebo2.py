"""placebo2.py : what the made-up arrivals (placebo.py) say about the sealed sheet's lines and about the year.
    python -I placebo2.py > placebo2.out"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import json, numpy as np
P = json.load(open(HERE + 'placebo-2022.json')); S = {o['id']: o for o in json.load(open(HERE + 'storms-2022.after.json'))}
SH = sorted({p['shift_days'] for o in P for p in o['placebos']})
print('ridges %d; made-up arrivals a ridge: %d to %d (some leave 2022); in all %d' % (len(P), min(len(o['placebos']) for o in P), max(len(o['placebos']) for o in P), sum(len(o['placebos']) for o in P)))
print('\n== 1. does the wind at the true time stand out from the winds at made-up times?')
nr = np.array([(o['rank'] - 0.5) / o['n'] for o in P]); print('place of the true U_max among its made-up rivals, as a fraction (0 = strongest, 1 = weakest; 0.5 expected if the time meant nothing): mean %.3f, median %.3f over %d ridges' % (nr.mean(), np.median(nr), len(nr)))
for k in (1, 2, 3):
    got = sum(o['rank'] <= k for o in P); exp = sum(min(1, k / o['n']) for o in P); print('   true U_max among the %d strongest of its set: %d of %d ridges (by chance %.1f): ids %s' % (k, got, len(P), exp, ' '.join(str(o['id']) for o in P if o['rank'] <= k)))
rng = np.random.default_rng(1); sims = np.array([np.mean([(rng.integers(1, o['n'] + 1) - 0.5) / o['n'] for o in P]) for _ in range(20000)]); print('   a mean as low as %.3f arises by chance in %d of 20,000 drawings' % (nr.mean(), int((sims <= nr.mean()).sum())))
print('\n== 2. the sheet\'s lines 2, 3, 4, 5 scored as if each made-up shift were the truth (all ridges with that shift; the sheet asked 65 in 100; 55 in 100; 1.08 to 1.60; 0.90 to 1.25)')
def lines(pairs):
    """pairs: (d_R, d_T or None, r)"""
    a = np.array([p[0] / p[2] for p in pairs]); t = np.array([p[1] / p[2] for p in pairs if p[1] is not None]); near = sum(abs(p[1] - p[2]) < abs(p[0] - p[2]) for p in pairs if p[1] is not None)
    return 100 * (a > 1).mean(), 100 * near / max(1, len(t)), float(np.median(a)), float(np.median(t)), float(np.percentile(np.log(a), 75) - np.percentile(np.log(a), 25)), float(np.percentile(np.log(t), 75) - np.percentile(np.log(t), 25)), len(a)
true = lines([(o['d_R'], o['d_T'], o['r_storm']) for o in P]); print('TRUE time      : d_R > r in %3.0f in 100; T nearer in %3.0f in 100; median d_R/r %.3f; median d_T/r %.3f; spread (quartile range of ln ratio) R %.2f, T %.2f; n %d' % true)
rows = []
for sh in SH:
    pr = [(o['d_R'], o['d_T'], p['r_storm']) for o in P for p in o['placebos'] if p['shift_days'] == sh]
    if len(pr) < 14: continue
    L = lines(pr); rows.append(L); held = (L[0] >= 65, L[1] >= 55, 1.08 <= L[2] <= 1.60, 0.90 <= L[3] <= 1.25)
    print('shift %+3d days : d_R > r in %3.0f in 100; T nearer in %3.0f in 100; median d_R/r %.3f; median d_T/r %.3f; spread R %.2f, T %.2f; n %d | lines 2 3 4 5 would have: %s' % (sh, *L, ' '.join('HELD' if h else 'fail' for h in held)))
rows = np.array(rows); print('made-up shifts with at least 14 ridges: %d' % len(rows))
for i, nm, lo, hi in ((0, 'line 2 (d_R > r in at least 65 in 100)', 65, 1e9), (1, 'line 3 (T nearer in at least 55 in 100)', 55, 1e9), (2, 'line 4 (median d_R/r 1.08 to 1.60)', 1.08, 1.60), (3, 'line 5 (median d_T/r 0.90 to 1.25)', 0.90, 1.25)):
    print('   %-42s would have held at %2d of %d made-up shifts; made-up values run %.2f to %.2f (median %.2f); true value %.2f' % (nm, int(((rows[:, i] >= lo) & (rows[:, i] <= hi)).sum()), len(rows), rows[:, i].min(), rows[:, i].max(), np.median(rows[:, i]), true[i]))
print('   spread of ln(d_R/r): true %.2f; made-up %.2f to %.2f (median %.2f); made-up shifts tighter than the truth: %d of %d' % (true[4], rows[:, 4].min(), rows[:, 4].max(), np.median(rows[:, 4]), int((rows[:, 4] < true[4]).sum()), len(rows)))
print('   spread of ln(d_T/r): true %.2f; made-up %.2f to %.2f (median %.2f); made-up shifts tighter than the truth: %d of %d' % (true[5], rows[:, 5].min(), rows[:, 5].max(), np.median(rows[:, 5]), int((rows[:, 5] < true[5]).sum()), len(rows)))
print('\n== 3. the ridges whose wind stands out (true U_max among the 2 strongest of its set), path over water')
sel = [o for o in P if o['rank'] <= 2 and o['clear']]
for o in sel:
    s = S[o['id']]; print('   ridge %2d %s arrives %s: U_max %.1f, number %d of %d; storm %.1f %.1f, r %5.0f km; d_R %5.0f (x%.2f)%s; made-up r: median %5.0f' % (o['id'], o['station'], s['first_utc'][5:10], o['U_max'], o['rank'], o['n'], s['storm']['lat'], s['storm']['lon'], o['r_storm'], o['d_R'], o['d_R'] / o['r_storm'], (', d_T %5.0f (x%.2f)' % (o['d_T'], o['d_T'] / o['r_storm'])) if o['d_T'] else ', no T', np.median([p['r_storm'] for p in o['placebos']])))
if sel:
    a = [o['d_R'] / o['r_storm'] for o in sel]; t = [o['d_T'] / o['r_storm'] for o in sel if o['d_T']]; print('   %d ridges: d_R/r above 1 for %d, median %.2f; d_T/r (%d ridges) above 1 for %d, median %.2f' % (len(sel), sum(x > 1 for x in a), np.median(a), len(t), sum(x > 1 for x in t), np.median(t)))
print('\n== 4. the two readings against each other, no storm needed')
rt = np.array([o['d_R'] / o['d_T'] for o in P if o['d_T']]); print('d_R / d_T over %d ridges with both: above 1 for %d; median %.3f, quartiles %.2f and %.2f' % (len(rt), int((rt > 1).sum()), np.median(rt), np.percentile(rt, 25), np.percentile(rt, 75)))
import sys; sys.path.insert(0, HERE); import geo
print('\n== 5. the stand-out ridges of part 3 as storms (two ridges are one storm if their storms lie within 600 km and 18 h, as in after.py)')
groups = []
for o in sel:
    s = S[o['id']]['storm']
    for gq in groups:
        t = S[gq[0]['id']]['storm']
        if geo.dist(s['lat'], s['lon'], t['lat'], t['lon']) <= 600 and abs(s['time'] - t['time']) <= 18 * 3600: gq.append(o); break
    else: groups.append([o])
a = [o['d_R'] / o['r_storm'] for o in sel]
print('STAND-OUT: %d ridges, %d storms (ridges per storm: %s); d_R/r least %.2f, greatest %.2f; above 1 for %d' % (len(sel), len(groups), ' '.join(str(len(gq)) for gq in groups), min(a), max(a), sum(x > 1 for x in a)))
print('\n== 6. the same with other marks for "stands out" (path over water): the mark of part 3 was chosen after these counts were seen')
for k in (1, 2, 3):
    ss = [o for o in P if o['rank'] <= k and o['clear']]; a = [o['d_R'] / o['r_storm'] for o in ss]
    print('MARK %d: among the %d strongest of its set: %d ridges; d_R/r above 1 for %d; least %.2f, greatest %.2f, median %.2f; ids %s' % (k, k, len(ss), sum(x > 1 for x in a), min(a), max(a), np.median(a), ' '.join(str(o['id']) for o in ss)))
print('\n== 7. the chance figure of part 1 again, with two million drawings, and counting each storm once (the blind referee\'s point 3)')
allg = []
for o in P:
    s = S[o['id']]['storm']
    for gq in allg:
        q = S[gq[0]['id']]['storm']
        if geo.dist(s['lat'], s['lon'], q['lat'], q['lon']) <= 600 and abs(s['time'] - q['time']) <= 18 * 3600: gq.append(o); break
    else: allg.append([o])
obs = nr.mean(); rng = np.random.default_rng(7); N = 2000000; ns = np.array([o['n'] for o in P])
u = rng.random((N, len(P))); sim1 = ((np.floor(u * ns) + 0.5) / ns).mean(axis=1); h1 = int((sim1 <= obs).sum())
gi = np.array([k for k, gq in enumerate(allg) for _ in gq]); order = [o['id'] for gq in allg for o in gq]; nso = np.array([o['n'] for gq in allg for o in gq])
u2 = rng.random((N, len(allg)))[:, gi]; sim2 = ((np.floor(u2 * nso) + 0.5) / nso).mean(axis=1); h2 = int((sim2 <= obs).sum())
print('CHANCE ridges: a mean place as low as %.3f in %d of %d drawings, each ridge drawn alone: 1 in %.0f' % (obs, h1, N, N / max(h1, 1)))
print('CHANCE storms: the %d ridges are %d storms; with the ridges of one storm drawn together: %d of %d drawings: 1 in %.0f' % (len(P), len(allg), h2, N, N / max(h2, 1)))
print('\n== 8. the two readings against each other, over open water only, and by storms')
cl = [o for o in P if o['clear'] and o['d_T']]; rt2 = np.array([o['d_R'] / o['d_T'] for o in cl]); print('OPEN WATER: d_R / d_T over %d ridges: above 1 for %d; median %.3f' % (len(cl), int((rt2 > 1).sum()), np.median(rt2)))
print('ALL WITH BOTH: %d ridges have both readings (%d of them beyond land); %d have no second reading: ids %s' % (len([o for o in P if o['d_T']]), sum(1 for o in P if o['d_T'] and not o['clear']), sum(1 for o in P if not o['d_T']), ' '.join(str(o['id']) for o in P if not o['d_T'])))
print('\n== 9. how much "too far for all six" says')
import math as _m
clear = [o for o in P if o['clear']]; far = sum(1 for o in clear if o['d_R'] > o['r_storm']); k = len(sel)
print('ANY SIX: the line is too far for %d of the %d ridges over open water; %d ridges drawn from them at random are all too far with chance %.2f' % (far, len(clear), k, _m.comb(far, k) / _m.comb(len(clear), k)))
print('AT MADE-UP RATE: at the made-up weeks\' middle rate of %.0f in 100, %d storms all too far has chance %.3f' % (np.median(rows[:, 0]), len(groups), (np.median(rows[:, 0]) / 100) ** len(groups)))
print('STAND-OUT with land: of the %d ridges among the two strongest, %d lie beyond land: ids %s' % (sum(1 for o in P if o['rank'] <= 2), sum(1 for o in P if o['rank'] <= 2 and not o['clear']), ' '.join(str(o['id']) for o in P if o['rank'] <= 2 and not o['clear'])))
g1 = []
for o in [q for q in P if q['rank'] <= 1 and q['clear']]:
    s = S[o['id']]['storm']
    for gq in g1:
        q = S[gq[0]['id']]['storm']
        if geo.dist(s['lat'], s['lon'], q['lat'], q['lon']) <= 600 and abs(s['time'] - q['time']) <= 18 * 3600: gq.append(o); break
    else: g1.append([o])
print('MARK 1 as storms: %d ridges are %d storms' % (sum(len(gq) for gq in g1), len(g1)))
print('\n== 10. two buoys on one storm: how far apart are the directions they give')
prs = []
for gq in allg:
    for x in range(len(gq)):
        for y in range(x + 1, len(gq)):
            a_, b_ = S[gq[x]['id']], S[gq[y]['id']]; d = abs((a_['dir_from'] - b_['dir_from'] + 180) % 360 - 180); prs.append(d); print('   ridges %d (%s) and %d (%s): %.0f degrees apart' % (a_['id'], a_['station'], b_['id'], b_['station'], d))
print('PAIRS: %d pairs of ridges of one storm; their directions differ by %.0f to %.0f degrees; more than the 13 of the middle case for %d' % (len(prs), min(prs), max(prs), sum(1 for d in prs if d > 13)))
