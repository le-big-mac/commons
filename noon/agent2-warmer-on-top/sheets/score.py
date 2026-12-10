"""score.py [DIR] -- the scorer of the sheet expectations.md ("Warmer on top"): three pairs of stations of the German weather service, a summit and a place at
its foot; every hour for which both have a temperature at the same instant (dwd.py puts both on one clock), in the years up to 2025.
"Warmer on top": the summit's temperature is higher than the foot's.  Months, days and hours of the day are by the clock of Central European Time, with
no summer time.  DIR holds one folder for each station's archive (default: my data folder); the ruler gives a folder of made-up archives.
Prints the figures of each pair and the verdicts of the sheet's thirteen lines."""
import glob, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/zug-data/dwd/'
PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550', 2956 - 719), ('F', 'Feldberg/Schwarzwald', '01346', 'Freiburg', '01443', 1486 - 237), ('B', 'Brocken', '00722', 'Wernigerode', '05490', 1135 - 233)]
ODDS = [0.70, 0.60, 0.65, 0.60, 0.75, 0.65, 0.70, 0.60, 0.70, 0.60, 0.80, 0.55, 0.60]
S = {}
for key, top, a, foot, b, dh in PAIRS:
    A, _ = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, _ = dwd.series(glob.glob(D + b + '/*.zip')[0])
    n = w = 0; nm = [0] * 13; wm = [0] * 13; gm = [0.0] * 13; nh = [0] * 24; wh = [0] * 24; n7 = w7 = 0; gsum = 0.0; best = (-99.0, None); per = {'early': [0, 0], 'late': [0, 0]}; ns = ws = 0
    for h in sorted(set(A) & set(B)):
        y, m, d, hr = dwd.when(h)
        if y > 2025: continue
        diff = A[h] - B[h]; warm = diff > 0; n += 1; w += warm; nm[m] += 1; wm[m] += warm; gm[m] -= diff; gsum -= diff
        if diff > best[0]: best = (diff, (y, m, d, hr))
        if m in (12, 1, 2):
            nh[hr] += 1; wh[hr] += warm
            if 1951 <= y <= 1980: per['early'][0] += 1; per['early'][1] += warm
            if 1991 <= y <= 2020: per['late'][0] += 1; per['late'][1] += warm
        if m in (6, 7, 8): ns += 1; ws += warm
        if m == 1 and hr == 7: n7 += 1; w7 += warm
    sh_m = [100.0 * wm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]; sh_h = [100.0 * wh[i] / nh[i] if nh[i] else 0.0 for i in range(24)]; gap_m = [gm[m] / nm[m] if nm[m] else 0.0 for m in range(13)]
    djf_n, djf_w = sum(nh), sum(wh)
    S[key] = dict(n=n, share=100.0 * w / n, jan=sh_m[1], jan7=100.0 * w7 / n7, month_most=max(range(1, 13), key=lambda m: sh_m[m]), hour_most=max(range(24), key=lambda i: sh_h[i]), djf=100.0 * djf_w / djf_n, jja=100.0 * ws / ns, best=best,
                  gap=gsum / n, per100=100.0 * gsum / n / dh, month_gap_most=max(range(1, 13), key=lambda m: gap_m[m]), month_gap_least=min(range(1, 13), key=lambda m: gap_m[m]),
                  early=100.0 * per['early'][1] / per['early'][0] if per['early'][0] else None, late=100.0 * per['late'][1] / per['late'][0] if per['late'][0] else None, sh_m=sh_m, sh_h=sh_h, gap_m=gap_m)
    s = S[key]
    print('%s (%s over %s, %d m apart): hours with both %d; warmer on top in %.3f of 100; in January %.2f, at 7 o\'clock in January %.2f; December to February %.2f, June to August %.3f; the month with most: %d, the hour of the day with most in December to February: %d' % (key, top, foot, dh, n, s['share'], s['jan'], s['jan7'], s['djf'], s['jja'], s['month_most'], s['hour_most']))
    print('   the summit\'s largest lead: %.1f degrees on %d-%02d-%02d at %d o\'clock; the foot warmer by %.2f degrees on average, %.3f a hundred metres; the month with the largest such gap: %d, with the smallest: %d; December to February 1951-1980: %s of 100, 1991-2020: %s' % ((s['best'][0],) + s['best'][1] + (s['gap'], s['per100'], s['month_gap_most'], s['month_gap_least'], '%.2f' % s['early'] if s['early'] is not None else '-', '%.2f' % s['late'] if s['late'] is not None else '-')))
Z, F, B = S['Z'], S['F'], S['B']; every = (Z, F, B)
V = [Z['share'] < 1.0, 1.0 <= Z['jan7'] <= 8.0, 8.0 <= F['jan'] <= 25.0, 6.0 <= B['jan'] <= 22.0, all(s['month_most'] in (12, 1) for s in every), all(5 <= s['hour_most'] <= 9 and s['djf'] > 0 for s in every),
     all(s['djf'] > 0 and s['jja'] < s['djf'] / 10 for s in every), 4.0 <= Z['best'][0] <= 12.0, 0.48 <= Z['per100'] <= 0.58, all(s['month_gap_most'] in (4, 5, 6) for s in every), all(s['month_gap_least'] in (12, 1) for s in every),
     bool(Z['early'] and Z['late'] and 0.5 <= Z['late'] / Z['early'] <= 2.0), F['share'] > B['share'] > Z['share']]
W = ['Z: warmer on top in under 1 of 100 of all hours: %.3f' % Z['share'], 'Z: at 7 o\'clock in January, 1 to 8 of 100: %.2f' % Z['jan7'], 'F: of all January hours, 8 to 25 of 100: %.2f' % F['jan'], 'B: of all January hours, 6 to 22 of 100: %.2f' % B['jan'],
     'each pair: the month with the largest share is December or January: %s' % ' '.join(str(s['month_most']) for s in every), 'each pair: in December to February the hour with the largest share lies from 5 to 9: %s' % ' '.join(str(s['hour_most']) for s in every),
     'each pair: June to August under a tenth of December to February: %s' % ' '.join('%.3f/%.2f' % (s['jja'], s['djf']) for s in every), 'Z: the summit\'s largest lead from 4 to 12 degrees: %.1f' % Z['best'][0], 'Z: the mean gap is 0.48 to 0.58 degrees a hundred metres: %.3f' % Z['per100'],
     'each pair: the month of the largest mean gap is April, May or June: %s' % ' '.join(str(s['month_gap_most']) for s in every), 'each pair: the month of the smallest mean gap is December or January: %s' % ' '.join(str(s['month_gap_least']) for s in every),
     'Z: December to February, 1991-2020 against 1951-1980, between half and twice: %s' % ('%.2f against %.2f' % (Z['late'], Z['early']) if Z['early'] is not None and Z['late'] is not None else 'no figure'), 'the share of all hours: F above B above Z: %.3f %.3f %.3f' % (F['share'], B['share'], Z['share'])]
for i in range(13): print('LINE %d (odds %.2f): %s | %s' % (i + 1, ODDS[i], 'HELD' if V[i] else 'FAILED', W[i]))
print('TALLY: 13 lines; %d held, %d failed' % (sum(V), 13 - sum(V))); m = sum(ODDS) / 13
print('BRIER over the 13: mine %.3f; flat one half %.3f; flat at the mean of my odds (%.2f) %.3f' % (sum((o - v) ** 2 for o, v in zip(ODDS, V)) / 13, 0.25, m, sum((m - v) ** 2 for v in V) / 13))
