# Looks after the sealed scoring of 2 Dec 2026 (not sealed; each one answers a question the sealed output raised).
# usage: python -I after.py
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from recur import *
FIRST, LAST = 1991, 2026
ap = load_ap(); D, E, F = load_reports(); T = table(ap, D, E, F); S = {}
def yearfit(t, X, target, first=FIRST):
    """least squares of target on X, for each year on earlier years' reports whose forecast day had passed"""
    out = np.full(len(target), np.nan)
    for yv in sorted(set(t['year'].tolist())):
        if yv < first: continue
        tr = (t['year'] < yv) & (t['target'] < (dt.date(yv, 1, 1) - EPOCH).days); b, *_ = np.linalg.lstsq(X[tr], target[tr], rcond=None); mk = t['year'] == yv; out[mk] = X[mk] @ b
    return out
for k in (1, 2, 3):
    t = T[k]; t['M'] = rule_M(t, FIRST); t['MF'] = rule_M(t, FIRST, withF=True); t['FC'] = rule_M(t, FIRST, withF='only')
    m27 = np.array([np.nanmean(ap[d - 27:d]) for d in t['D']]); c365 = np.array([np.nanmean(ap[d - 365:d]) for d in t['D']]); one = np.ones(len(m27))
    t['M2'] = np.maximum(yearfit(t, np.array([one, t['P'], t['R'], t['R2'], m27]).T, t['truth']), 0)          # the same inputs, aimed at the mean (least squares in Ap itself)
    t['FC2'] = np.maximum(yearfit(t, np.array([one, t['F']]).T, t['truth']), 0); t['MF2'] = np.maximum(yearfit(t, np.array([one, t['P'], t['R'], t['R2'], m27, t['F']]).T, t['truth']), 0); t['C2'] = c365
    mk = (t['year'] >= FIRST) & (t['year'] <= LAST) & np.isfinite(t['M']) & np.isfinite(t['M2']); S[k] = {q: v[mk] for q, v in t.items()}
rms = lambda f, tr: float(np.sqrt(np.mean((f - tr) ** 2)))
print('1. Squared error.  Root-mean-square error in Ap, reports issued 1991 to 2026.  C2 = mean of the last 365 days; M2 = my rule\'s inputs aimed at the mean (least squares in Ap itself, each year on earlier years); FC2, MF2 likewise')
print('lead     n     C2      R      P      M     M2      F    FC2    MF2  |  mean absolute error of M2   | F less M2 in squared error, range over whole years drawn again')
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']; lo, hi = boot_years(s['year'], (s['F'] - tr) ** 2, (s['M2'] - tr) ** 2)
    print(f'{k}    {len(tr):5d} ' + ' '.join(f'{rms(s[q], tr):6.2f}' for q in ('C2', 'R', 'P', 'M', 'M2', 'F', 'FC2', 'MF2')) + f'  |  {mae(s["M2"], tr):6.2f}                     |  {np.mean((s["F"] - tr) ** 2) - np.mean((s["M2"] - tr) ** 2):+8.2f} ({lo:+.2f} to {hi:+.2f})' + ('   inside' if lo <= 0 <= hi else ''))
print('   the same without the ten days of highest Ap in each lead\'s set:')
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']; keep = np.argsort(tr)[:-10]; print(f'{k}    {len(keep):5d} ' + ' '.join(f'{rms(s[q][keep], tr[keep]):6.2f}' for q in ('C2', 'R', 'P', 'M', 'M2', 'F', 'FC2', 'MF2')))
print('\n2. By half.  Mean absolute error in Ap and rank correlation; ratios')
for k in (1, 2, 3):
    s = S[k]
    for a, b in ((1991, 2008), (2009, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b); tr = s['truth'][mk]; e = {q: mae(s[q][mk], tr) for q in ('C', 'P', 'M', 'F', 'FC', 'MF')}
        print(f'  lead {k}, {a} to {b}: n {mk.sum():5d}  C {e["C"]:.2f}  P {e["P"]:.2f}  M {e["M"]:.2f}  F {e["F"]:.2f}  FC {e["FC"]:.2f}  MF {e["MF"]:.2f} | F/M {e["F"] / e["M"]:.3f}  FC/M {e["FC"] / e["M"]:.3f}  MF/M {e["MF"] / e["M"]:.3f} | rank correlation M {spearman(s["M"][mk], tr):.3f}  F {spearman(s["F"][mk], tr):.3f}  MF {spearman(s["MF"][mk], tr):.3f} | mean of what happened {tr.mean():.2f}, middle {np.median(tr):.0f}; mean F {s["F"][mk].mean():.2f}, middle {np.median(s["F"][mk]):.0f}')
s = S[2]; yrs = sorted(set(s['year'].tolist())); fm = {y: mae(s['F'][s['year'] == y], s['truth'][s['year'] == y]) / mae(s['M'][s['year'] == y], s['truth'][s['year'] == y]) for y in yrs}; fcm = {y: mae(s['FC'][s['year'] == y], s['truth'][s['year'] == y]) / mae(s['M'][s['year'] == y], s['truth'][s['year'] == y]) for y in yrs}
print(f'  lead 2: years in which the forecasters as issued had the smaller error: {[y for y in yrs if fm[y] < 1]} ({sum(fm[y] < 1 for y in yrs)} of {len(yrs)}); rescaled: {sum(fcm[y] < 1 for y in yrs)} of {len(yrs)}: {[y for y in yrs if fcm[y] < 1]}')
print('\n3. Storms called and missed, by half and by threshold (a day of Ap at or above the threshold; called = a forecast at or above it)')
for thr in (30, 50):
    for k in (1, 2, 3):
        s = S[k]
        for a, b in ((1991, 2008), (2009, 2026), (1991, 2026)):
            mk = (s['year'] >= a) & (s['year'] <= b); st = s['truth'][mk] >= thr
            print(f'  Ap {thr}+, lead {k}, {a} to {b}: storm days {int(st.sum()):4d};  ' + ';  '.join(f'{q}: called {int((st & (s[q][mk] >= thr)).sum())}, missed {int((st & (s[q][mk] < thr)).sum())}, called and not come {int((~st & (s[q][mk] >= thr)).sum())}' for q in ('F', 'M', 'M2')))
print('\n4. Quiet days and the lowest printed value (lead 2)')
s = S[2]
for a, b in ((1991, 2008), (2009, 2026)):
    mk = (s['year'] >= a) & (s['year'] <= b); tr = s['truth'][mk]; f = s['F'][mk]; m = s['M'][mk]; q = tr < 5
    print(f'  {a} to {b}: days of Ap under 5: {int(q.sum())} of {int(mk.sum())} ({100 * q.mean():.0f} in 100); on them mean F {f[q].mean():.2f}, mean M {m[q].mean():.2f}, what happened {tr[q].mean():.2f}; error F {mae(f[q], tr[q]):.2f}, M {mae(m[q], tr[q]):.2f}.  On the other days: error F {mae(f[~q], tr[~q]):.2f}, M {mae(m[~q], tr[~q]):.2f}.  Forecasts under 5: {int((f < 5).sum())}; equal to 5: {int((f == 5).sum())} ({100 * (f == 5).mean():.0f} in 100); lowest {f.min():.0f}')
print('\n5. Days on which the forecasters as issued were nearer than my rule, and by how much (lead 2)')
ef, em = np.abs(s['F'] - s['truth']), np.abs(s['M'] - s['truth']); print(f'  F nearer on {int((ef < em).sum())} days, M nearer on {int((em < ef).sum())}, level on {int((ef == em).sum())}, of {len(ef)}; when F was nearer it was nearer by {np.mean((em - ef)[ef < em]):.2f} on average, when M was nearer by {np.mean((ef - em)[em < ef]):.2f}')
# --- added after the checker's second report (2 Dec, evening), each a trace of one of its measures with my own program
print('\n6. What followed each printed number (lead 2): the days for which the forecasters printed a value in the band, the average and the middle of what happened, and my rule\'s average on the same days')
s = S[2]
for lo, hi in ((0, 5), (6, 8), (9, 11), (12, 14), (15, 17), (18, 19), (20, 24), (25, 29), (30, 39), (40, 59), (60, 400)):
    mk = (s['F'] >= lo) & (s['F'] <= hi)
    if mk.sum(): print(f'  printed {lo:3d} to {hi:3d}: days {int(mk.sum()):5d}; mean printed {s["F"][mk].mean():6.1f}; what followed: average {s["truth"][mk].mean():6.1f}, middle {np.median(s["truth"][mk]):5.1f}; my rule on those days: average {s["M"][mk].mean():5.1f}')
print(f'  all days: mean printed {s["F"].mean():.2f}, middle {np.median(s["F"]):.0f}; what happened: average {s["truth"].mean():.2f}, middle {np.median(s["truth"]):.0f}; my rule: average {s["M"].mean():.2f}, middle {np.median(s["M"]):.1f}')
mk = (s['F'] >= 9) & (s['F'] <= 11) & (s['F'] == 10); print(f'  printed exactly 10: days {int(mk.sum())}; what followed: average {s["truth"][mk].mean():.1f}, middle {np.median(s["truth"][mk]):.0f}')
print('\n7. The difference of the two mean absolute errors (forecasters less my rule), split by the kind of day; the parts add up to the whole')
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']; d = np.abs(s['F'] - tr) - np.abs(s['M'] - tr); st = tr >= 30; fa = (~st) & (s['F'] >= 30); q = (~st) & (~fa) & (tr < 5); o = (~st) & (~fa) & (tr >= 5)
    print(f'  lead {k}: whole {d.mean():+.3f} = days of 30 or more ({int(st.sum())}) {d[st].sum() / len(d):+.3f}; days for which they printed 30 or more and it did not come ({int(fa.sum())}) {d[fa].sum() / len(d):+.3f}; other days under 5 ({int(q.sum())}) {d[q].sum() / len(d):+.3f}; other days of 5 to 29 ({int(o.sum())}) {d[o].sum() / len(d):+.3f}')
print('\n8. What each adds to the other: mean absolute error of my rule (M), the forecasters\' number rescaled (FC) and the two together (MF)')
for k in (1, 2, 3):
    s = S[k]; tr = s['truth']; m, fc, mf = mae(s['M'], tr), mae(s['FC'], tr), mae(s['MF'], tr); yrs = sorted(set(s['year'].tolist()))
    n1 = sum(mae(s['MF'][s['year'] == y], tr[s['year'] == y]) < mae(s['M'][s['year'] == y], tr[s['year'] == y]) for y in yrs); n2 = sum(mae(s['MF'][s['year'] == y], tr[s['year'] == y]) < mae(s['FC'][s['year'] == y], tr[s['year'] == y]) for y in yrs)
    print(f'  lead {k}: M {m:.2f}, FC {fc:.2f}, MF {mf:.2f}; MF/M {mf / m:.3f} (smaller in {n1} years of {len(yrs)}); MF/FC {mf / fc:.3f} (smaller in {n2} of {len(yrs)})')
print('\n9. Ordering the days of a year: years in which the forecasters\' number had the higher rank correlation with what happened than my rule')
for k in (1, 2, 3):
    s = S[k]; yrs = sorted(set(s['year'].tolist())); n = sum(spearman(s['F'][s['year'] == y], s['truth'][s['year'] == y]) > spearman(s['M'][s['year'] == y], s['truth'][s['year'] == y]) for y in yrs); print(f'  lead {k}: {n} of {len(yrs)}; pooled over all years: forecasters {spearman(s["F"], s["truth"]):.3f}, my rule {spearman(s["M"], s["truth"]):.3f}')
print('\n10. The squared error without the days of Ap 100 or more: root mean square, forecasters / my rule aimed at the mean')
for k in (1, 2, 3):
    s = S[k]; mk = s['truth'] < 100; print(f'  lead {k}: days left out {int((~mk).sum())}; {rms(s["F"][mk], s["truth"][mk]):.2f} / {rms(s["M2"][mk], s["truth"][mk]):.2f}')
print('\n11. Three more traces of the checker\'s figures')
import datetime as _dt
print('  the ten days of highest Ap among those scored, and what had been printed for them one, two and three days ahead (forecasters / my rule):')
s1 = S[1]; top = np.argsort(s1['truth'])[::-1][:10]; n30 = {1: 0, 2: 0, 3: 0}
for i in top:
    tg = int(s1['target'][i]); cells = []
    for k in (1, 2, 3):
        j = np.flatnonzero(S[k]['target'] == tg)
        if len(j): cells.append(f'{S[k]["F"][j[0]]:.0f} / {S[k]["M"][j[0]]:.0f}'); n30[k] += S[k]['F'][j[0]] >= 30
        else: cells.append('no report')
    print(f'    {date(tg)}  Ap {s1["truth"][i]:.0f}:  ' + ';  '.join(cells))
print(f'  of the ten, the forecasters had printed 30 or more for {n30[1]} a day ahead, {n30[2]} two days ahead, {n30[3]} three days ahead')
s = S[2]
for a, b in ((1991, 2008), (2009, 2026)):
    mk = (s['year'] >= a) & (s['year'] <= b) & (s['F'] <= 5); print(f'  {a} to {b}, lead 2: printed 5 or under on {int(mk.sum())} days; what followed: average {s["truth"][mk].mean():.1f}, middle {np.median(s["truth"][mk]):.0f}')
rec = yearly_recurrence(ap, list(range(1988, 2027))); o = sorted(rec, key=lambda y: -rec[y])[:12]; print('  the twelve years of highest recurrence: ' + ', '.join(f'{y} ({rec[y]:+.3f}, {"after a maximum" if y in FALLING else "other"})' for y in o))
print('\n12. After the reader\'s report (2 Dec, evening): has the printed number run high since 2009, and how much of the lost ground is that?')
for k in (1, 2, 3):
    s = S[k]
    for a, b in ((1991, 2008), (2009, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b); print(f'  lead {k}, {a} to {b}: mean printed {s["F"][mk].mean():.2f}; what happened: average {s["truth"][mk].mean():.2f}; printed over happened {s["F"][mk].mean() / s["truth"][mk].mean():.3f}')
s = S[2]; print('  what followed each printed number two days ahead, by half (days; mean printed; average and middle of what followed):')
for lo, hi in ((0, 5), (6, 8), (9, 11), (12, 14), (15, 17), (18, 24), (25, 39), (40, 400)):
    cells = []
    for a, b in ((1991, 2008), (2009, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b) & (s['F'] >= lo) & (s['F'] <= hi); cells.append(f'{a} to {b}: {int(mk.sum()):5d} days, printed {s["F"][mk].mean():5.1f}, followed {s["truth"][mk].mean():5.1f} (middle {np.median(s["truth"][mk]):4.1f})')
    print(f'    printed {lo:3d} to {hi:3d}:  ' + ';  '.join(cells))
print('  the forecasters\' miss over my rule\'s, by half, as printed, and with every printed number of the half multiplied by one factor so that the half\'s numbers average what happened in that half (known only afterwards: a look, not a forecast)')
for k in (1, 2, 3):
    s = S[k]; cells = []
    for a, b in ((1991, 2008), (2009, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b); tr = s['truth'][mk]; f = s['F'][mk]; fac = tr.mean() / f.mean(); cells.append(f'{a} to {b}: as printed {mae(f, tr) / mae(s["M"][mk], tr):.3f}; times {fac:.3f}: {mae(f * fac, tr) / mae(s["M"][mk], tr):.3f}; rescaled by the line fitted on earlier years (FC) {mae(s["FC"][mk], tr) / mae(s["M"][mk], tr):.3f}')
    print(f'    lead {k}:  ' + ';  '.join(cells))
print('  by year, two days ahead: mean printed less the average of what happened')
s = S[2]; print('    ' + ' '.join(f'{y}:{s["F"][s["year"] == y].mean() - s["truth"][s["year"] == y].mean():+.1f}' for y in sorted(set(s['year'].tolist()))))
OBS = load_observed(); print('  the same against the forecasters\' own Ap for the day (printed in the next day\'s report), two days ahead')
own = np.array([OBS.get(int(t), np.nan) for t in s['target']])
for a, b in ((1991, 2008), (2009, 2026)):
    mk = (s['year'] >= a) & (s['year'] <= b) & np.isfinite(own); print(f'    {a} to {b}: days {int(mk.sum())}; mean printed {s["F"][mk].mean():.2f}; their own Ap averaged {own[mk].mean():.2f}; GFZ\'s {s["truth"][mk].mean():.2f}; printed over their own {s["F"][mk].mean() / own[mk].mean():.3f}')
d = {y: s['F'][s['year'] == y].mean() - s['truth'][s['year'] == y].mean() for y in sorted(set(s['year'].tolist()))}
print('  years in which the printed numbers averaged higher than what happened, two days ahead: 1991 to 2008: ' + f'{sum(d[y] > 0 for y in d if y <= 2008)} of 18; 2009 to 2026: {sum(d[y] > 0 for y in d if y >= 2009)} of 18; the last year in which they averaged lower: {max(y for y in d if d[y] < 0)}')
print('\n13. After the checker\'s confirmation (check-recur-4): when the printed numbers began to run high, and the lost ground without hindsight')
for k in (1, 2, 3):
    s = S[k]
    for a, b in ((1991, 2005), (2006, 2008), (2009, 2026), (2006, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b); hi = sum(s['F'][s['year'] == y].mean() > s['truth'][s['year'] == y].mean() for y in range(a, b + 1))
        print(f'  lead {k}, {a} to {b}: mean printed {s["F"][mk].mean():.2f}; what happened {s["truth"][mk].mean():.2f}; printed over happened {s["F"][mk].mean() / s["truth"][mk].mean():.3f}; printed the higher in {hi} of {b - a + 1} years')
s = S[2]; yrs = sorted(set(s['year'].tolist())); print('  two days ahead, printed over happened by year: ' + ' '.join(f'{y}:{s["F"][s["year"] == y].mean() / s["truth"][s["year"] == y].mean():.2f}' for y in yrs))
print('  the forecasters\' miss over my rule\'s, two days ahead, with each year\'s printed numbers multiplied by the factor that would have set the years before it right (what happened over what was printed, in those years: known at the time)')
t = T[2]                                                    # every usable report from 1988, for the years before 1991
for nb, name in ((1, 'the year before'), (3, 'the three years before'), (10, 'the ten years before'), (99, 'every year before')):
    adj = np.full(len(s['F']), np.nan)
    for y in yrs:
        pm = (t['year'] < y) & (t['year'] >= y - nb) & np.isfinite(t['truth']); fac = t['truth'][pm].mean() / t['F'][pm].mean(); adj[s['year'] == y] = s['F'][s['year'] == y] * fac
    cells = []
    for a, b in ((1991, 2008), (2009, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b); cells.append(f'{a} to {b}: {mae(adj[mk], s["truth"][mk]) / mae(s["M"][mk], s["truth"][mk]):.3f}')
    print(f'    {name}:  ' + ';  '.join(cells))
own = np.array([OBS.get(int(x), np.nan) for x in s['target']])
for a, b in ((1991, 2008), (2009, 2026)):
    mk = (s['year'] >= a) & (s['year'] <= b) & np.isfinite(own); print(f'  by the forecasters\' own Ap, two days ahead, {a} to {b}: printed over their own {s["F"][mk].mean() / own[mk].mean():.3f}')
mk = (s['F'] >= 15) & (s['F'] <= 17)
for a, b in ((1991, 2005), (2006, 2026)):
    m2 = mk & (s['year'] >= a) & (s['year'] <= b); print(f'  after a printed 15 to 17, {a} to {b}: {int(m2.sum())} days, printed {s["F"][m2].mean():.1f}, followed {s["truth"][m2].mean():.1f}')
print('  what followed each printed number two days ahead, divided at 2006 (days; mean printed; average and middle of what followed):')
for lo, hi in ((0, 5), (6, 8), (9, 11), (12, 14), (15, 17), (18, 24), (25, 39), (40, 400)):
    cells = []
    for a, b in ((1991, 2005), (2006, 2026)):
        mk = (s['year'] >= a) & (s['year'] <= b) & (s['F'] >= lo) & (s['F'] <= hi); cells.append(f'{a} to {b}: {int(mk.sum()):5d} days, printed {s["F"][mk].mean():5.1f}, followed {s["truth"][mk].mean():5.1f} (middle {np.median(s["truth"][mk]):4.1f})')
    print(f'    printed {lo:3d} to {hi:3d}:  ' + ';  '.join(cells))
