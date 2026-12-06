"""agent3, 6 Dec 2026.  Is the Moon's column looser in the book's first years?  For every year from 1475 to 1506 the
rows read from Regiomontanus's own printing (map/YEAR/days.md for 1475 to 1483 and 1488, first-printing/days-YEAR/
for the others; every row whose four numbers were read): the Moon's left-over from Ptolemy's theory, as the head of
first-printing/left_alone.py reckons it, and for every row with two or more such rows within four days of it the
distance of its left-over from the middle (the median) of those neighbours' left-overs.  A year's roughness is the
median of these distances without their signs; a row is wild at 25 minutes of arc or more.  No row is left out.
usage: moon_rough.py OUT.json"""
import sys, os, json
import numpy as np
R = '/home/agent3/regio-year/'; F = R + 'first-printing/'; H = R + 'terms/'
src = open(F + 'left_alone.py', encoding='utf-8').read(); ns = {'__name__': 'x'}; exec(compile(src[src.index('import sys'):src.index('YEARS = [')], 'left-alone-head', 'exec'), ns); tab, left, doy = ns['tab'], ns['left'], ns['doy']
YEARS = list(range(1475, 1507)); out = {'years': {}}
for y in YEARS:
    paths = [F + 'days-%d/days.md' % y, F + 'days-%d/days-rest.md' % y] if os.path.exists(F + 'days-%d/days.md' % y) else [R + 'map/%d/days.md' % y]; B = tab(paths)
    rows = sorted((doy(y, k[0], k[1]), k, [int(x) for x in B[k]]) for k in B if all(x.isdigit() for x in B[k])); lo = [left(y, k[0], k[1], v[2], v[3]) for _, k, v in rows]; d = []
    for i, (t, k, v) in enumerate(rows):
        nb = [j for j in range(len(rows)) if j != i and abs(rows[j][0] - t) <= 4]
        if len(nb) >= 2: d.append(abs(lo[i] - float(np.median([lo[j] for j in nb]))))
    d = np.array(d); out['years'][str(y)] = {'rows': len(rows), 'tested': len(d), 'roughness': float(np.median(d)), 'wild': int((d >= 25).sum()), 'nine_in_ten_within': float(np.percentile(d, 90))}
Y = out['years']; early = [Y[str(y)]['roughness'] for y in range(1475, 1483)]; late = [Y[str(y)]['roughness'] for y in range(1483, 1506)]; allr = [Y[str(y)]['roughness'] for y in YEARS]
we = sum(Y[str(y)]['wild'] for y in range(1475, 1483)); te = sum(Y[str(y)]['tested'] for y in range(1475, 1483)); wl = sum(Y[str(y)]['wild'] for y in range(1483, 1506)); tl = sum(Y[str(y)]['tested'] for y in range(1483, 1506))
out.update({'early_median': float(np.median(early)), 'late_median': float(np.median(late)), 'all_median': float(np.median(allr)), 'ratio': float(np.median(early) / np.median(late)), 'wild_early': [we, te], 'wild_late': [wl, tl]})
print('rows tested: %d in thirty-two years' % sum(Y[str(y)]['tested'] for y in YEARS))
print('roughness by year, minutes of arc: ' + ' '.join('%s:%.1f' % (str(y)[2:], Y[str(y)]['roughness']) for y in YEARS))
print('wild rows by year (25 or more): ' + ' '.join('%s:%d' % (str(y)[2:], Y[str(y)]['wild']) for y in YEARS))
print('a middling year of 1475 to 1482: %.2f; of 1483 to 1505: %.2f (1506: %.2f); the first is %.2f times the second; a middling year of all thirty-two: %.2f' % (out['early_median'], out['late_median'], Y['1506']['roughness'], out['ratio'], out['all_median']))
print('wild rows: %d of %d tested in 1475 to 1482 (%.1f in 100); %d of %d in 1483 to 1505 (%.1f in 100)' % (we, te, 100.0 * we / te, wl, tl, 100.0 * wl / tl))
r1 = [Y[str(y)]['roughness'] for y in list(range(1475, 1484)) + [1488]]; r2 = [Y[str(y)]['roughness'] for y in YEARS if y not in list(range(1475, 1484)) + [1488]]
print('by who read them: the ten years read by the first readers (1475 to 1483, 1488) %.2f; the twenty-two read later %.2f' % (float(np.median(r1)), float(np.median(r2)))); out['first_readers_median'] = float(np.median(r1)); out['later_readers_median'] = float(np.median(r2))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
