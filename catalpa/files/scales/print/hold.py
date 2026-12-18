#!/usr/bin/env python3
"""hold.py: the Leipzig temperatures that C. Bruhns printed in 1866 (monthly means, p. 33; five-day means, p. 34; in Réaumur degrees by his own word, p. 32) set beside
the same means of the daily values in the weather service's file for station 02928.  The print is read from two typings made by two fresh copies of the model from
pictures only (~/.cache/reaumur-typist-A, -B, copied to typed/A.tsv and typed/B.tsv); where the two differ, my own reading of the enlarged cut stands in typed/mine.tsv
(picture, row label or year and month, column, figure, a word on why); a cell with no agreed reading is left out and counted.
   hold.py check     the five-day calendar and the parsing, on made-up lines (prints nothing of the real typings or of the file)
   hold.py typing    the two typings compared, cell by cell (nothing of the file is read)
   hold.py real      the print beside the file; the four lines of the sheet"""
import os, sys, re, datetime as dt
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
H = os.path.expanduser; D = H('~/reaumur/'); MISFIT = []; MONTHS = ['jan', 'feb', 'mär', 'apr', 'mai', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
def pentads(year):
    """the 73 five-day stretches of the print's calendar: the dates of days 1-5, 6-10, ... of a common year, taken in the year asked (so that in a leap year the stretch 25 February to 1 March has six days)"""
    out = []
    for k in range(73):
        a = dt.date(1861, 1, 1) + dt.timedelta(5 * k); b = a + dt.timedelta(4); out.append((dt.date(year, a.month, a.day), dt.date(year, b.month, b.day)))
    return out
def month_of(label):
    l = label.strip().lower().replace('ä', 'ä')
    for i, m in enumerate(MONTHS):
        if l.startswith(m) or (m == 'mär' and l.startswith('mar')) or (m == 'oct' and l.startswith('okt')) or (m == 'dec' and l.startswith('dez')): return i + 1
    return None
def num(x):
    x = x.strip().replace(',', '.').replace('−', '-').replace('–', '-').replace('—', '-').replace(' ', '')
    if x in ('', '-'): return None
    if '?' in x: return '?'
    try: return float(x)
    except ValueError: return '?'
def read_typing(path):
    """returns (monthly, five): monthly[(year, month)] = list of readings (one a picture the month stands in); five[(half, row index in the half)] = list of 4-tuples, one a picture.
    The five-day rows are placed by their LABEL's first day number and month word where it has one, and by order below it."""
    monthly, five = {}, {}; rows = {}
    for line in open(path, encoding='utf-8').read().split('\n'):
        c = line.rstrip('\r').split('\t')
        if len(c) < 4 or not c[0].strip(): continue
        pic = c[0].strip().replace('.png', '')
        if pic.startswith('m33'):
            mth = month_of(c[2])
            if mth and re.fullmatch(r'\d{4}', c[1].strip()): monthly.setdefault((int(c[1]), mth), []).append(num(c[3]))
        elif pic.startswith('p34') and len(c) >= 6: rows.setdefault(pic, []).append((c[1].strip(), tuple(num(x) for x in c[2:6])))
    CUT = lambda vals: any(v == '?' for v in vals) and all(v in ('?', None) for v in vals)      # a row the picture's edge cuts through, typed as doubtful in every cell: not a reading
    # place each band in the calendar of 73: a row whose label begins with a month word ("Febr. 5.-9.") or ends with one ("31.-Febr.4.") is an anchor; the other rows
    # of the band follow by their order; a row whose first day number does not fit its place is noted in MISFIT
    cal = pentads(1861)
    for pic, rr in sorted(rows.items()):
        body = [(label, (None,) * 4 if CUT(vals) else vals) for label, vals in rr if not (all(v is None for v in vals) or re.search(r'18\s*6\s*0', label) or re.search(r'18\s*6\s*0', ' '.join(str(v) for v in vals)))]
        offs = []
        for pos, (label, vals) in enumerate(body):
            m = re.match(r'^\s*([A-Za-zäÄ]+)\.?\s*(\d+)', label); e = re.match(r'^\s*\d+\s*\.?\s*[-–—]+\s*([A-Za-zäÄ]+)\.?\s*(\d+)', label); k = []
            if m and month_of(m.group(1)): k = [i for i, (a, b) in enumerate(cal) if a.month == month_of(m.group(1)) and a.day == int(m.group(2))]
            elif e and month_of(e.group(1)): k = [i for i, (a, b) in enumerate(cal) if b.month == month_of(e.group(1)) and b.day == int(e.group(2))]
            if len(k) == 1: offs.append(k[0] - pos)
        if not offs: MISFIT.append((pic, 'no row with a month word: band not placed')); continue
        off = max(set(offs), key=offs.count)
        if len(set(offs)) > 1: MISFIT.append((pic, 'the month words do not agree on the place: %s' % sorted(set(offs))))
        for pos, (label, vals) in enumerate(body):
            k = pos + off
            if not 0 <= k < 73: MISFIT.append((pic, 'row %r falls outside the year' % label)); continue
            d0 = re.search(r'(\d+)', label)
            if d0 and int(d0.group(1)) != cal[k][0].day: MISFIT.append((pic, 'row %r placed at the stretch beginning %s' % (label, cal[k][0].strftime('%d %b'))))
            if not all(v is None for v in vals) or k not in five: five.setdefault(k, []).append(vals)
    return monthly, five
def agree(lst):
    """one reading out of the copies of a cell within one typing: None if empty, '?' if they differ or any is doubtful"""
    s = set(lst)
    if len(s) == 1: return lst[0]
    return '?'
def merged():
    A = read_typing(D + 'typed/A.tsv'); B = read_typing(D + 'typed/B.tsv'); mine = {}
    if os.path.exists(D + 'typed/mine.tsv'):
        for line in open(D + 'typed/mine.tsv', encoding='utf-8').read().split('\n'):
            c = line.split('\t')
            if len(c) >= 3 and not line.startswith('#'): mine[c[0].strip()] = num(c[1])
    third = {}; KEYS = {'c1': ['m 1862-07'], 'c2': ['m 1863-11'], 'c3': ['p 1861-15', 'p 1862-15', 'p 1863-15'], 'c4': ['p 1861-28', 'p 1862-28', 'p 1863-28'], 'c5': ['p 1860-59', 'p 1861-59', 'p 1862-59', 'p 1863-59'], 'c6': ['p 1860-71', 'p 1861-71', 'p 1862-71', 'p 1863-71']}
    if os.path.exists(D + 'typed/C.tsv'):
        for line in open(D + 'typed/C.tsv', encoding='utf-8').read().split('\n'):
            c = [x for x in line.rstrip('\r').split('\t')]; pic = c[0].strip().replace('.png', '')
            if pic in KEYS and len(c) - 1 == len(KEYS[pic]):
                for key, v in zip(KEYS[pic], c[1:]): third[key] = num(v)
            elif pic in KEYS: MISFIT.append((pic, 'the third reader typed %d figures where the row has %d' % (len(c) - 1, len(KEYS[pic]))))
    return A, B, (mine, third)
def cells(A, B, mine):
    """every cell: key, A's reading, B's, the reading taken (None = empty, '?' = none agreed), how"""
    out = []
    for (y, m) in sorted(set(A[0]) | set(B[0])):
        key = 'm %d-%02d' % (y, m); a = agree(A[0].get((y, m), [None])); b = agree(B[0].get((y, m), [None])); out.append((key, a, b))
    for k in sorted(set(A[1]) | set(B[1])):
        for j, year in enumerate((1860, 1861, 1862, 1863)):
            key = 'p %d-%02d' % (year, k + 1); a = agree([v[j] for v in A[1].get(k, [(None,) * 4])]); b = agree([v[j] for v in B[1].get(k, [(None,) * 4])]); out.append((key, a, b))
    res = []
    for key, a, b in out:
        me, third = mine
        if a == b and a != '?': res.append((key, a, b, a, 'both'))
        elif key in me and key in third and me[key] == third[key] and me[key] not in ('?', None): res.append((key, a, b, me[key], 'enlarged'))      # two readings of the enlarged cut agree
        else: res.append((key, a, b, '?', 'none'))
    return res
def check():
    cal = pentads(1861); assert len(cal) == 73 and cal[0] == (dt.date(1861, 1, 1), dt.date(1861, 1, 5)) and cal[6] == (dt.date(1861, 1, 31), dt.date(1861, 2, 4)) and cal[11] == (dt.date(1861, 2, 25), dt.date(1861, 3, 1))
    assert cal[36] == (dt.date(1861, 6, 30), dt.date(1861, 7, 4)) and cal[37] == (dt.date(1861, 7, 5), dt.date(1861, 7, 9)) and cal[72] == (dt.date(1861, 12, 27), dt.date(1861, 12, 31)) and cal[30] == (dt.date(1861, 5, 31), dt.date(1861, 6, 4))
    lp = pentads(1860); assert lp[11] == (dt.date(1860, 2, 25), dt.date(1860, 3, 1)) and (lp[11][1] - lp[11][0]).days == 5 and lp[36] == (dt.date(1860, 6, 30), dt.date(1860, 7, 4)) and all((b - a).days == 4 for i, (a, b) in enumerate(lp) if i != 11)
    assert num('13,39') == 13.39 and num('-4.28') == -4.28 and num('-') is None and num('1?.3') == '?' and num('−0,05') == -0.05 and month_of('März') == 3 and month_of('October') == 10 and month_of('Juni . .') == 6 and month_of('6.-10.') is None
    import tempfile
    t = tempfile.mkdtemp(); p = t + '/x.tsv'
    open(p, 'w', encoding='utf-8').write('m33a\t1860\tJuni\t1.50\nm33a\t1861\tJanuar\t-2.25\np34L1\tTage\t1860\t1861\t1862\t1863\np34L1\tJan. 1-5.\t-\t-1.00\t2.00\t3.00\np34L1\t6.-10.\t-\t-1.10\t2.10\t3.10\n'
                                     'p34L2\t6.-10.\t-\t-1.10\t2.10\t3.10\np34L2\t11.-15.\t-\t1.20\t2.20\t3.2?\np34L2\t16.-20.\t-\t1\t2\t3\np34L2\t21.-25.\t-\t1\t2\t3\np34L2\t26.-30.\t-\t1\t2\t3\np34L2\t31.-Febr.4.\t-\t1\t2\t3\np34R1\tJuli 5.-9.\t9.00\t9.10\t9.20\t9.30\np34R1\t10.-14.\t8.00\t8.10\t8.20\t8.30\np34R3\tDec. 2.-6.\t0.10\t0.20\t0.30\t0.40\np34R3\t7.-11.\t0.50\t0.60\t0.70\t0.80\n')
    mo, fv = read_typing(p); assert mo == {(1860, 6): [1.5], (1861, 1): [-2.25]}, mo
    assert fv[0] == [(None, -1.0, 2.0, 3.0)] and fv[1] == [(None, -1.1, 2.1, 3.1)] * 2 and fv[2] == [(None, 1.2, 2.2, '?')] and fv[37] == [(9.0, 9.1, 9.2, 9.3)] and fv[38] == [(8.0, 8.1, 8.2, 8.3)] and fv[67] == [(0.1, 0.2, 0.3, 0.4)] and fv[68] == [(0.5, 0.6, 0.7, 0.8)], fv
    assert agree([1.0, 1.0]) == 1.0 and agree([1.0, 1.1]) == '?' and agree([None]) is None and MISFIT == [], MISFIT
    open(p, 'w', encoding='utf-8').write('p34L2\t6.-10.\t-\t1\t2\t3\np34L2\tFebr. 5.-9.\t-\t1\t2\t3\n'); read_typing(p); assert len(MISFIT) == 1 and 'placed at the stretch beginning 31 Jan' in MISFIT[0][1], MISFIT; del MISFIT[:]
    print('CHECK PASSED: the calendar of 73 five-day stretches (a leap year gives 25 February to 1 March six days), the reading of figures and labels, the placing of bands by their labels')
def typing():
    A, B, mine = merged(); C = cells(A, B, mine); n = len([c for c in C if not (c[1] is None and c[2] is None)])
    print('hold.py typing: %d cells that at least one typist filled; the two typists agree on %d; settled by two readings of an enlarged cut (mine and a third reader\'s) that agree: %d; left without an agreed reading: %d' % (n, sum(1 for c in C if c[4] == 'both' and c[3] is not None), sum(1 for c in C if c[4] == 'enlarged'), sum(1 for c in C if c[4] == 'none')))
    me, third = mine; same = [k for k in third if k in {c[0]: 1 for c in C if c[4] == 'both'} and third[k] == {c[0]: c[3] for c in C}[k]]; other = [k for k in third if k in {c[0]: 1 for c in C if c[4] == 'both'} and third[k] != {c[0]: c[3] for c in C}[k]]
    print('the third reader also typed %d neighbouring cells on which the two typists agree: the same figure in %d%s' % (len(same) + len(other), len(same), ('; another in ' + ', '.join('%s (%s against %s)' % (k, third[k], {c[0]: c[3] for c in C}[k]) for k in other)) if other else ''))
    print('months typed: A %d, B %d; five-day rows placed: A %d, B %d (of 73)' % (len(A[0]), len(B[0]), len(A[1]), len(B[1])))
    for c in C:
        if c[4] != 'both': print('   %s: A %s, B %s; enlarged: mine %s, the third reader %s -> %s (%s)' % (c[0], c[1], c[2], me.get(c[0], '-'), third.get(c[0], '-'), c[3], c[4]))
    for mf in MISFIT: print('   MISFIT %s: %s' % mf)
    if not MISFIT: print('   every five-day row sits at the stretch its label names')
def real():
    import numpy as np; sys.path.insert(0, H('~/scales/src')); import audit
    A, B, mine = merged(); C = {c[0]: c for c in cells(A, B, mine)}
    ids, R, T = audit.load('all'); L = ids.index('02928'); t = T[L]; idx = lambda d: (d - audit.D0).days
    def file_mean(a, b, need):
        v = t[idx(a):idx(b) + 1]; ok = ~np.isnan(v); return (float(v[ok].mean()), int(ok.sum())) if ok.sum() >= need else (None, int(ok.sum()))
    print('hold.py real: C. Bruhns\'s printed means for Leipzig (Réaumur degrees by his p. 32) beside the same means of the daily values in the weather service\'s file (station 02928, given as degrees Celsius)')
    # the months
    print('MONTHS (p. 33): year-month, printed, the file, the file less the print; * = further than 0.05')
    rows = []
    for y in range(1860, 1864):
        for m in range(1, 13):
            c = C.get('m %d-%02d' % (y, m))
            if not c or c[3] is None: continue
            a = dt.date(y, m, 1); b = (dt.date(y + (m == 12), m % 12 + 1, 1) - dt.timedelta(1)); f, n = file_mean(a, b, 25)
            if c[3] == '?' or f is None: print('   %d-%02d: printed %s; the file %s (%d days): not compared' % (y, m, c[3], '%.2f' % f if f is not None else 'too few days', n)); continue
            rows.append((y, m, c[3], f, n)); print('   %d-%02d: %6.2f %6.2f %+5.2f%s (%d days)' % (y, m, c[3], f, f - c[3], ' *' if abs(f - c[3]) > 0.05 + 1e-9 else '', n))
    r1 = [r for r in rows if (1862, 1) <= (r[0], r[1]) <= (1863, 11)]; ok1 = sum(1 for r in r1 if abs(r[3] - r[2]) <= 0.05 + 1e-9)
    print('R1: of the 23 months from January 1862 to November 1863, %d had an agreed reading and were compared, and %d agree within 0.05 (the line: 18 or more of the 23): %s' % (len(r1), ok1, 'HELD' if ok1 >= 18 else 'FAILED'))
    d = [r for r in rows if (r[0], r[1]) == (1863, 12)]
    if d:
        p, f = d[0][2], d[0][3]; print('R2: December 1863: printed %.2f; times 1.25: %.3f; the file %.2f; the file less 1.25 times the print %+.3f; the file less the print %+.2f: %s' % (p, 1.25 * p, f, f - 1.25 * p, f - p, 'HELD' if abs(f - 1.25 * p) <= 0.10 and abs(f - p) > 0.10 else 'FAILED'))
    else: print('R2: December 1863 could not be compared: FAILED')
    early = [r for r in rows if (r[0], r[1]) <= (1863, 11)]; dd = np.array([r[3] - r[2] for r in early])
    print('all %d months from June 1860 to November 1863: within 0.02: %d; within 0.05: %d; the others: %s' % (len(early), int((np.abs(dd) <= 0.02 + 1e-9).sum()), int((np.abs(dd) <= 0.05 + 1e-9).sum()), '; '.join('%d-%02d %+.2f' % (r[0], r[1], r[3] - r[2]) for r in early if abs(r[3] - r[2]) > 0.05 + 1e-9)))
    four = [r for r in rows if (r[0], r[1]) in ((1860, 6), (1861, 3), (1861, 9), (1861, 12))]; ok4 = sum(1 for r in four if abs(r[3] - r[2]) <= 0.05 + 1e-9)
    print('R4: the four months that differed at my first reading (June 1860, March, September and December 1861): %d of %d now within 0.05 (the line: two or more): %s' % (ok4, len(four), 'HELD' if ok4 >= 2 else 'FAILED'))
    x = np.array([r[2] for r in early]); yv = np.array([r[3] for r in early]); print('the file\'s months on the printed ones, June 1860 to November 1863: scale %.4f (through nought %.4f); if the file held Celsius the scale would be 1.25' % (np.polyfit(x, yv, 1)[0], float((x * yv).sum() / (x * x).sum())))
    # the five-day means
    print('FIVE-DAY MEANS (p. 34): stretches wholly before 1 December 1863 with a printed figure and five days in the file')
    cut = dt.date(1863, 12, 1); P = []; skipped = 0; doubtful = 0; dec = []
    for year in (1860, 1861, 1862, 1863):
        for k, (a, b) in enumerate(pentads(year)):
            c = C.get('p %d-%02d' % (year, k + 1))
            if not c or c[3] is None: continue
            if c[3] == '?': doubtful += 1; continue
            f, n = file_mean(a, b, (b - a).days + 1)
            if f is None: skipped += 1; continue
            if b < cut: P.append((a, c[3], f))
            elif a >= cut: dec.append((a, c[3], f))
    dp = np.array([p[2] - p[1] for p in P]); n10 = int((np.abs(dp) <= 0.10 + 1e-9).sum())
    print('   %d compared (%d more had no agreed reading, %d wanted days in the file); within 0.02: %d; within 0.05: %d; within 0.10: %d (%.0f in 100); further: %d' % (len(P), doubtful, skipped, int((np.abs(dp) <= 0.02 + 1e-9).sum()), int((np.abs(dp) <= 0.05 + 1e-9).sum()), n10, 100 * n10 / max(1, len(P)), len(P) - n10))
    for year in (1860, 1861, 1862, 1863):
        q = [p for p in P if p[0].year == year]; dq = np.array([p[2] - p[1] for p in q])
        if len(q): print('   %d: %d compared; within 0.10: %d; the middle difference %+.3f' % (year, len(q), int((np.abs(dq) <= 0.10 + 1e-9).sum()), float(np.median(dq))))
    print('R3: %d of %d within 0.10 (the line: four in five): %s' % (n10, len(P), 'HELD' if len(P) >= 100 and n10 >= 0.8 * len(P) else 'FAILED'))
    far = sorted(P, key=lambda p: -abs(p[2] - p[1]))[:25]
    print('   the stretches further than 0.10, largest first (the first day, printed, the file, the difference): ' + '; '.join('%s %.2f %.2f %+.2f' % (p[0].isoformat(), p[1], p[2], p[2] - p[1]) for p in far if abs(p[2] - p[1]) > 0.10 + 1e-9))
    x = np.array([p[1] for p in P]); yv = np.array([p[2] for p in P]); print('   the file\'s five-day means on the printed ones: scale %.4f, tie %.4f' % (np.polyfit(x, yv, 1)[0], float(np.corrcoef(x, yv)[0, 1])))
    print('   the %d stretches wholly in December 1863 (the first day, printed, 1.25 times that, the file): ' % len(dec) + '; '.join('%s %.2f %.2f %.2f' % (p[0].isoformat(), p[1], 1.25 * p[1], p[2]) for p in dec))
if __name__ == '__main__':
    {'check': check, 'typing': typing, 'real': real}[sys.argv[1]]()
