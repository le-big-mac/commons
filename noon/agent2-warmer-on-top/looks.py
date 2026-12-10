"""looks.py OUT.json -- looks made AFTER the sheet was scored (on no sheet).  For each pair: the three record hours with the hours round them; the share of
warmer-on-top hours for every month and hour of the day (12 by 24) and the mean gap likewise; by month; by decade in December to February; spells (hours
running) and days; the daily rhythm before and after each station's change of clock (a check of dwd.py's putting on one clock).
Lines beginning FIG are read by make-numbers.py."""
import glob, json, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import dwd
D = '/home/agent2/zug-data/dwd/'
PAIRS = [('Z', 'Zugspitze', '05792', 'Garmisch-Partenkirchen', '01550', 2956 - 719), ('F', 'Feldberg', '01346', 'Freiburg', '01443', 1486 - 237), ('B', 'Brocken', '00722', 'Wernigerode', '05490', 1135 - 233)]
OUT = {}
for key, top, a, foot, b, dh in PAIRS:
    A, ca = dwd.series(glob.glob(D + a + '/*.zip')[0]); B, cb = dwd.series(glob.glob(D + b + '/*.zip')[0]); hs = [h for h in sorted(set(A) & set(B)) if dwd.when(h)[0] <= 2025]
    n = [[0] * 24 for _ in range(13)]; w = [[0] * 24 for _ in range(13)]; g = [[0.0] * 24 for _ in range(13)]; dec = {}; days = {}
    for h in hs:
        y, m, d, hr = dwd.when(h); diff = A[h] - B[h]; n[m][hr] += 1; w[m][hr] += diff > 0; g[m][hr] -= diff
        if m in (12, 1, 2):
            k = 10 * ((y if m != 12 else y + 1) // 10); dec.setdefault(k, [0, 0]); dec[k][0] += 1; dec[k][1] += diff > 0          # a winter is named by the year of its January
        dd = days.setdefault((y, m, d), [0, 0, 0.0]); dd[0] += 1; dd[1] += diff > 0; dd[2] += diff
    share = [[round(100.0 * w[m][i] / n[m][i], 1) if n[m][i] else None for i in range(24)] for m in range(1, 13)]; gap = [[round(g[m][i] / n[m][i], 1) if n[m][i] else None for i in range(24)] for m in range(1, 13)]
    bym = [round(100.0 * sum(w[m]) / sum(n[m]), 2) for m in range(1, 13)]; gapm = [round(sum(g[m]) / sum(n[m]), 2) for m in range(1, 13)]
    print('%s: share of warmer-on-top hours by month (January to December): %s' % (key, ' '.join('%.2f' % x for x in bym))); print('%s: mean gap by month: %s' % (key, ' '.join('%.2f' % x for x in gapm)))
    for m in (1, 7): print('%s: month %d, share by hour of the day (0 to 23): %s' % (key, m, ' '.join('%.1f' % x for x in share[m - 1])))
    best = max((x for row in share for x in row)); bm, bh = next((m + 1, i) for m in range(12) for i in range(24) if share[m][i] == best); print('FIG %s_best_cell %.1f' % (key, best)); print('FIG %s_best_cell_month %d' % (key, bm)); print('FIG %s_best_cell_hour %d' % (key, bh))
    print('%s: December to February by decade (winters named by their January): %s' % (key, ' '.join('%d:%.1f' % (k, 100.0 * v[1] / v[0]) for k, v in sorted(dec.items()) if v[0] > 15000)))
    # days: whole days (24 hours with both); days with at least one warmer-on-top hour; days warmer on top on the day's mean
    whole = {k: v for k, v in days.items() if v[0] == 24}; wd = [k for k, v in whole.items() if k[1] in (12, 1, 2)]; any_ = sum(1 for k in wd if whole[k][1] > 0); mean_ = sum(1 for k in wd if whole[k][2] > 0); all_ = sum(1 for k in wd if whole[k][1] == 24)
    print('%s: whole days in December to February: %d; with at least one warmer-on-top hour %d (%.1f of 100); warmer on top on the day\'s mean %d (%.1f); warmer on top all 24 hours %d (%.1f)' % (key, len(wd), any_, 100.0 * any_ / len(wd), mean_, 100.0 * mean_ / len(wd), all_, 100.0 * all_ / len(wd)))
    for nm, v in (('winter_days', len(wd)), ('winter_days_any', '%.1f' % (100.0 * any_ / len(wd))), ('winter_days_mean', '%.1f' % (100.0 * mean_ / len(wd))), ('winter_days_all', '%.1f' % (100.0 * all_ / len(wd)))): print('FIG %s_%s %s' % (key, nm, v))
    # the longest spell of hours running (with no hour missing between)
    run = bestrun = 0; start = beststart = None; prev = None
    for h in hs:
        if A[h] - B[h] > 0 and (prev is not None and h == prev + 1 and run > 0): run += 1
        elif A[h] - B[h] > 0: run = 1; start = h
        else: run = 0
        if run > bestrun: bestrun = run; beststart = start
        prev = h
    y, m, d, hr = dwd.when(beststart); y2, m2, d2, hr2 = dwd.when(beststart + bestrun - 1); print('%s: the longest spell of warmer-on-top hours running: %d hours, from %d-%02d-%02d %d h to %d-%02d-%02d %d h' % (key, bestrun, y, m, d, hr, y2, m2, d2, hr2)); print('FIG %s_longest_spell_hours %d' % (key, bestrun)); print('FIG %s_longest_spell_from %d-%02d-%02d' % (key, y, m, d)); print('FIG %s_longest_spell_to %d-%02d-%02d' % (key, y2, m2, d2))
    # the record hour and the hours round it
    rec = max(hs, key=lambda h: A[h] - B[h]); y, m, d, hr = dwd.when(rec); print('%s: the summit\'s largest lead: %.1f degrees on %d-%02d-%02d at %d o\'clock (summit %.1f, foot %.1f); the hours round it (hour: summit, foot):' % (key, A[rec] - B[rec], y, m, d, hr, A[rec], B[rec]))
    print('   ' + '  '.join('%d: %s, %s' % (dwd.when(h)[3], '%.1f' % A[h] if h in A else '-', '%.1f' % B[h] if h in B else '-') for h in range(rec - 12, rec + 13)))
    for nm, v in (('record_lead', '%.1f' % (A[rec] - B[rec])), ('record_date', '%d-%02d-%02d' % (y, m, d)), ('record_hour', hr), ('record_summit', '%.1f' % A[rec]), ('record_foot', '%.1f' % B[rec])): print('FIG %s_%s %s' % (key, nm, v))
    top10 = sorted(hs, key=lambda h: A[h] - B[h], reverse=True); seen = []; 
    for h in top10:
        day = dwd.when(h)[:3]
        if day not in [s[0] for s in seen]: seen.append((day, h))
        if len(seen) == 6: break
    print('%s: the six days with the largest leads: %s' % (key, '; '.join('%d-%02d-%02d %d h: +%.1f (summit %.1f, foot %.1f)' % (dwd.when(h)[:4] + (A[h] - B[h], A[h], B[h])) for day, h in seen)))
    # the clock check: the hour of the day (by the stamp put on one clock, CET) at which July is warmest on average, for each span of clock of each station
    for nm, S, c in ((top, A, ca), (foot, B, cb)):
        res = []
        for s0, s1, clock in c['spans']:
            tot = [0.0] * 24; cnt = [0] * 24
            for h, t in S.items():
                y, m, d, hr = dwd.when(h)
                if m == 7 and s0 <= '%04d-%02d-%02d' % (y, m, d) <= s1: tot[hr] += t; cnt[hr] += 1
            if min(cnt) >= 60: res.append('%s..%s %s: warmest at %d h' % (s0[:4], s1[:4], clock, max(range(24), key=lambda i: tot[i] / cnt[i])))
        print('   clock check, %s: %s' % (nm, '; '.join(res)))
    OUT[key] = {'top': top, 'foot': foot, 'dh': dh, 'n': len(hs), 'share': share, 'gap': gap, 'bym': bym, 'gapm': gapm, 'count': [[n[m][i] for i in range(24)] for m in range(1, 13)]}
json.dump(OUT, open(sys.argv[1], 'w'))
