#!/usr/bin/env python3
"""looks.py (after the run of hold.py; 17 December 2026): the print judged by its own arithmetic, and the cells where print and file differ.
   a. every month: the printed monthly mean; the same month rebuilt from the printed five-day means (each day given the mean of its stretch); the file's monthly mean; and
      the file's month rebuilt in the same way from the file's own five-day means, which shows how far such a rebuild can be off.
   b. the five-day means that differ from the file by more than 0.10: is the printed figure, as read, one look-alike digit from the file's (3/8, 6/8, 3/6, 5/6, 3/9, 0/9, 1/4)?
      And which of the two does the PRINT'S OWN monthly mean sit nearer to, when the month is rebuilt with the one and with the other?
   c. the yearly means printed on p. 136 (read on the scan) beside the print's months and the file's days."""
import os, sys, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True; H = os.path.expanduser; sys.path.insert(0, H('~/reaumur/src')); sys.path.insert(0, H('~/scales/src'))
import numpy as np, hold, audit
A, B, mine = hold.merged(); C = {c[0]: c for c in hold.cells(A, B, mine)}
ids, R, T = audit.load('all'); t = T[ids.index('02928')]; idx = lambda d: (d - audit.D0).days
LOOK = {frozenset(p) for p in ('38', '68', '36', '56', '39', '09', '14')}
def lookalike(a, b):
    """the two figures written with two decimals differ in exactly one digit, and that pair is one of the look-alikes"""
    x, y = '%.2f' % a, '%.2f' % b
    if len(x) != len(y): return None
    d = [(p, q) for p, q in zip(x, y) if p != q]
    return ''.join(d[0]) if len(d) == 1 and frozenset(d[0]) in LOOK else None
print('looks.py')
# the printed five-day means and the file's, day by day
pr, fl = {}, {}
for year in (1860, 1861, 1862, 1863):
    for k, (a, b) in enumerate(hold.pentads(year)):
        c = C.get('p %d-%02d' % (year, k + 1)); v = t[idx(a):idx(b) + 1]; fm = float(np.nanmean(v)) if not np.isnan(v).any() else None
        for i in range((b - a).days + 1):
            d = a + dt.timedelta(i)
            if c and c[3] not in (None, '?'): pr[d] = (c[3], a)
            if fm is not None: fl[d] = (fm, a)
def rebuilt(y, m, src, swap=None):
    a = dt.date(y, m, 1); n = ((dt.date(y + (m == 12), m % 12 + 1, 1)) - a).days; vals = []
    for i in range(n):
        d = a + dt.timedelta(i)
        if d not in src: return None
        v, first = src[d]; vals.append(swap[1] if swap and first == swap[0] else v)
    return sum(vals) / n
print('a. THE MONTHS: printed; rebuilt from the printed five-day means; the file; the file\'s month rebuilt from the file\'s five-day means')
res_ok, res_file = [], []
for y in range(1860, 1864):
    for m in range(1, 13):
        c = C.get('m %d-%02d' % (y, m))
        if not c or c[3] in (None, '?') or (y, m) == (1863, 12): continue
        a = dt.date(y, m, 1); b = dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(1); f = float(np.nanmean(t[idx(a):idx(b) + 1])); rp = rebuilt(y, m, pr); rf = rebuilt(y, m, fl)
        res_file.append(rf - f)
        if rp is not None and abs(f - c[3]) <= 0.05: res_ok.append(rp - c[3])
        print('   %d-%02d: %6.2f  %s  %6.2f  %6.2f%s' % (y, m, c[3], '%6.2f' % rp if rp is not None else '   ...', f, rf, '   <- print and file differ by %+.2f; the rebuild from the printed five-day means is %+.2f from the printed month and %+.2f from the file\'s' % (f - c[3], rp - c[3], rp - f) if abs(f - c[3]) > 0.05 and rp is not None else ''))
print('   how far a rebuild is off: the file\'s months rebuilt from its own five-day means less the file\'s months: spread %.3f, largest %.2f (%d months); the printed months that agree with the file, rebuilt from the printed five-day means, less the printed month: spread %.3f, largest %.2f (%d months)' % (np.std(res_file), np.abs(res_file).max(), len(res_file), np.std(res_ok), np.abs(res_ok).max(), len(res_ok)))
# b
print('b. THE FIVE-DAY MEANS FURTHER THAN 0.10 FROM THE FILE: first day; printed (as read); the file; one look-alike digit apart?; the printed month(s) it lies in, rebuilt with the printed figure and with the file\'s, beside the printed monthly mean')
cut = dt.date(1863, 12, 1); n_look = n_file = n_print = 0
for year in (1860, 1861, 1862, 1863):
    for k, (a, b) in enumerate(hold.pentads(year)):
        c = C.get('p %d-%02d' % (year, k + 1))
        if not c or c[3] in (None, '?') or b >= cut or a not in fl: continue
        f = fl[a][0]
        if abs(f - c[3]) <= 0.10 + 1e-9: continue
        la = lookalike(c[3], round(f, 2)); out = []; verdict = []
        for (y, m) in sorted({(a.year, a.month), (b.year, b.month)}):
            cm = C.get('m %d-%02d' % (y, m)); days = sum(1 for i in range((b - a).days + 1) if (a + dt.timedelta(i)).month == m)
            if not cm or cm[3] in (None, '?') or days < 2: continue
            r1 = rebuilt(y, m, pr); r2 = rebuilt(y, m, pr, swap=(a, f))
            if r1 is None: continue
            out.append('%d-%02d (%d days): %.2f and %.2f beside %.2f' % (y, m, days, r1, r2, cm[3])); verdict.append('file' if abs(r2 - cm[3]) + 0.03 < abs(r1 - cm[3]) else 'print' if abs(r1 - cm[3]) + 0.03 < abs(r2 - cm[3]) else 'neither')
        v = 'the printed month sits nearer the FILE\'S figure' if verdict and all(x == 'file' for x in verdict) else 'the printed month sits nearer the figure AS READ' if verdict and all(x == 'print' for x in verdict) else 'the printed month does not tell'
        n_look += bool(la); n_file += v.endswith('FILE\'S figure'); n_print += v.endswith('AS READ')
        print('   %s: %6.2f %6.2f (%+.2f); %s; %s: %s' % (a.isoformat(), c[3], f, f - c[3], ('one look-alike digit apart (%s)' % la) if la else 'not one look-alike digit apart', '; '.join(out), v))
print('   of these: one look-alike digit from the file\'s figure: %d; the printed month sits nearer the file\'s figure: %d; nearer the figure as read: %d' % (n_look, n_file, n_print))
# c
print('c. THE YEARLY MEANS printed on p. 136 (read on the scan): Leipzig 1861 = 6.96, 1862 = 7.05, 1863 = 7.44, 1864 = 5.29; "die mittlere Jahrestemperatur Leipzigs anzunehmen zu 6,78"')
for y, p in ((1861, 6.96), (1862, 7.05), (1863, 7.44), (1864, 5.29)):
    v = t[idx(dt.date(y, 1, 1)):idx(dt.date(y, 12, 31)) + 1].astype(float).copy(); n = int((~np.isnan(v)).sum()); raw = float(np.nanmean(v))
    if y == 1863: v[idx(cut) - idx(dt.date(y, 1, 1)):] *= 0.8
    if y == 1864: v *= 0.8
    ms = [C['m %d-%02d' % (y, m)][3] for m in range(1, 13) if ('m %d-%02d' % (y, m)) in C and C['m %d-%02d' % (y, m)][3] not in (None, '?')]
    print('   %d: printed %.2f; the mean of the file\'s days as they stand %.2f (%d days)%s%s' % (y, p, raw, n, '; with the days from 1 December 1863 taken at four fifths: %.2f' % float(np.nanmean(v)) if y == 1863 else '; taken at four fifths: %.2f' % float(np.nanmean(v)) if y == 1864 else '', '; the mean of the twelve printed months as read: %.2f' % (sum(ms) / 12) if len(ms) == 12 else '; one printed month has no agreed reading' if ms else ''))
print('   6.78 Réaumur degrees are %.2f degrees Celsius; the file\'s mean of whole years 1864 to 1900 is 8.47 (~/scales/out/looks.out)' % (6.78 * 1.25))
# d (after the checker's report 133): a witness from outside for WHICH scale the shared numbers are in: Jena, a record not in question, in the same file.
J = T[ids.index('02444')]
def mon(v, y, m):
    a = dt.date(y, m, 1); b = dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(1); w = v[idx(a):idx(b) + 1]; ok = ~np.isnan(w); return float(w[ok].mean()) if ok.sum() >= 25 else None
P_, F_, J_ = [], [], []
for y in range(1860, 1864):
    for m in range(1, 13):
        c = C.get('m %d-%02d' % (y, m))
        if not c or c[3] in (None, '?') or (y, m) == (1863, 12): continue
        j = mon(J, y, m)
        if j is None: continue
        P_.append(c[3]); F_.append(mon(t, y, m)); J_.append(j)
P_, F_, J_ = np.array(P_), np.array(F_), np.array(J_); L64 = np.array([mon(t, 1864, m) for m in range(1, 13)]); J64 = np.array([mon(J, 1864, m) for m in range(1, 13)])
print('d. JENA, A RECORD NOT IN QUESTION: its monthly means in the file on the PRINTED Leipzig months (%d months, June 1860 to November 1863): scale %.3f, tie %.3f; on the file\'s Leipzig months of the same months: scale %.3f; on the file\'s Leipzig months of 1864: scale %.3f' % (len(P_), np.polyfit(P_, J_, 1)[0], float(np.corrcoef(P_, J_)[0, 1]), np.polyfit(F_, J_, 1)[0], np.polyfit(L64, J64, 1)[0]))
print('   the printed Leipzig months less Jena\'s, on average: %+.2f; 1.25 times the printed less Jena\'s: %+.2f; the file\'s Leipzig of 1864 less Jena\'s: %+.2f' % (float((P_ - J_).mean()), float((1.25 * P_ - J_).mean()), float((L64 - J64).mean())))
# e: the sixth disputed cell, 17 to 21 December 1863 (2,49 or 2,43): the file's five days taken at four fifths
a = dt.date(1863, 12, 17); v = t[idx(a):idx(a) + 5]; print('e. 17 TO 21 DECEMBER 1863, left without an agreed reading (2,49 by one typist, 2,43 by the third reader): the file\'s five days give %.2f; at four fifths %.2f' % (float(v.mean()), 0.8 * float(v.mean())))
