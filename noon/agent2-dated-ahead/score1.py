"""score1.py [DIR] -- the scorer of sheet 1 (expectations-1.md), written BEFORE the seal and tried on a made-up case (made_up.py).
DIR holds rows-YYYY.tsv for the scored years, each as `parse_cce.py VOLUME YEAR rows` prints it (default: this folder's rows/).
For every year: how many units; the median lead and its quartiles; the share with a lead of 28 days or more and of 0 or less; the day of the
month on which most dates of publication fall and the share on the 1st; the rarest weekday; January's and June's median lead; and, where
days of receipt were read, the median gap from publication to receipt and the share received before the day of publication.
Then the sheet's lines, each HELD, FAILED or VOID by the sheet's words, and the Brier score beside that of the same odds on every line."""
import datetime, statistics as st, sys, os
D = (sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/postdates/rows').rstrip('/') + '/'
YEARS = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; NEED = 1000; NEED_REC = 200
WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def med(xs): return st.median(xs)
S = {}
for y in YEARS:
    p = D + 'rows-%d.tsv' % y
    if not os.path.exists(p): S[y] = None; continue
    R = [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if not l.startswith('#') and l.strip()]
    lead = [int(r[4]) for r in R]; pub = [datetime.date.fromisoformat(r[3]) for r in R]; n = len(R)
    if n == 0: S[y] = dict(n=0); continue
    dom = [0] * 32; wd = [0] * 7
    for d in pub: dom[d.day] += 1; wd[d.weekday()] += 1
    top = max(range(1, 32), key=lambda k: (dom[k], -k)); rare = min(range(7), key=lambda k: (wd[k], k)); tie = sum(1 for k in range(7) if wd[k] == wd[rare]) > 1
    jan = [int(r[4]) for r in R if r[2] == '1']; jun = [int(r[4]) for r in R if r[2] == '6']
    rec = [(datetime.date.fromisoformat(r[5]) - datetime.date.fromisoformat(r[3])).days for r in R if r[5] != '-']; rec = [g for g in rec if -60 <= g <= 120]
    q = st.quantiles(lead, n=4) if n >= 4 else [None] * 3
    S[y] = dict(n=n, med=med(lead), q1=q[0], q3=q[2], far=sum(1 for x in lead if x >= 28) / n, late=sum(1 for x in lead if x <= 0) / n, top=top, first=dom[1] / n, rare=rare, raretie=tie, sun=wd[6] / n,
                jan=med(jan) if len(jan) >= 30 else None, jun=med(jun) if len(jun) >= 30 else None, nrec=len(rec), recmed=med(rec) if rec else None, recbefore=(sum(1 for g in rec if g < 0) / len(rec)) if rec else None)
print('year   units  median  quartiles    28+ days   0 or less   most on day (share on the 1st)   rarest weekday (Sundays)   Jan / June medians   receipt: units, median gap, before publication')
for y in YEARS:
    s = S[y]
    if not s or not s['n']: print('%d   no rows' % y); continue
    print('%d  %6d  %6.1f  %5.1f %5.1f   %6.1f%%   %8.1f%%   %2d (%4.1f%%)                    %-9s%s (%4.1f%%)      %s / %s          %s' % (y, s['n'], s['med'], s['q1'], s['q3'], 100 * s['far'], 100 * s['late'], s['top'], 100 * s['first'], WD[s['rare']], '*' if s['raretie'] else ' ', 100 * s['sun'],
          '-' if s['jan'] is None else '%.1f' % s['jan'], '-' if s['jun'] is None else '%.1f' % s['jun'], '-' if not s['nrec'] else '%d, %.1f, %.1f%%' % (s['nrec'], s['recmed'], 100 * s['recbefore'])))
ok = lambda y: S.get(y) and S[y]['n'] >= NEED          # a year is scored if it has at least 1,000 units
good = [y for y in YEARS if ok(y)]; print(); print('years with at least %d units: %d of %d%s' % (NEED, len(good), len(YEARS), '' if len(good) == len(YEARS) else ' (not: %s)' % ', '.join(str(y) for y in YEARS if not ok(y))))
def need(*ys): return all(ok(y) for y in ys)
L = []          # (number, words, odds, verdict: True / False / None for void, what was found)
c = sum(1 for y in good if S[y]['med'] >= 1); L.append((1, 'the median lead is 1 day or more in at least 12 of the 14 years', 0.45, None if len(good) < 14 else c >= 12, '%d of %d' % (c, len(good))))
L.append((2, 'the median lead of 1935 is between 3 and 15 days (both included)', 0.50, None if not need(1935) else 3 <= S[1935]['med'] <= 15, '-' if not need(1935) else '%.1f' % S[1935]['med']))
L.append((3, 'the median lead of 1975 is smaller than that of 1940', 0.65, None if not need(1940, 1975) else S[1975]['med'] < S[1940]['med'], '-' if not need(1940, 1975) else '%.1f against %.1f' % (S[1975]['med'], S[1940]['med'])))
L.append((4, 'the median lead of 1940 is greater than that of 1910', 0.60, None if not need(1910, 1940) else S[1940]['med'] > S[1910]['med'], '-' if not need(1910, 1940) else '%.1f against %.1f' % (S[1940]['med'], S[1910]['med'])))
L.append((5, 'the share of units published 28 days or more ahead is greater in 1955 than in 1915', 0.70, None if not need(1915, 1955) else S[1955]['far'] > S[1915]['far'], '-' if not need(1915, 1955) else '%.1f%% against %.1f%%' % (100 * S[1955]['far'], 100 * S[1915]['far'])))
c = sum(1 for y in good if S[y]['late'] >= 0.25); L.append((6, 'in every one of the 14 years at least a quarter of the units were published on or after the first day of their month', 0.50, None if len(good) < 14 else c == 14, '%d of %d' % (c, len(good))))
c = sum(1 for y in good if S[y]['top'] == 1); L.append((7, 'in every one of the 14 years more dates of publication fall on the 1st than on any other day of the month', 0.50, None if len(good) < 14 else c == 14, '%d of %d' % (c, len(good))))
c = sum(1 for y in good if S[y]['sun'] < 0.12); L.append((8, 'fewer than 12 in 100 dates of publication fall on a Sunday (one day in seven would be 14.3) in at least 12 of the 14 years', 0.75, None if len(good) < 14 else c >= 12, '%d of %d' % (c, len(good))))
ry = [y for y in (1910, 1915, 1920, 1925, 1930) if ok(y) and S[y]['nrec'] >= NEED_REC]
c = sum(1 for y in ry if 1 <= S[y]['recmed'] <= 7); L.append((9, 'in each year of 1910 to 1930 with 200 or more days of receipt, the median gap from publication to receipt is 1 to 7 days', 0.75, None if len(ry) < 3 else c == len(ry), '%d of %d years' % (c, len(ry))))
c = sum(1 for y in ry if S[y]['recbefore'] < 0.15); L.append((10, 'in each such year fewer than 15 in 100 were received before their day of publication', 0.60, None if len(ry) < 3 else c == len(ry), '%d of %d years' % (c, len(ry))))
jy = [y for y in good if S[y]['jan'] is not None and S[y]['jun'] is not None]; c = sum(1 for y in jy if S[y]['jan'] > S[y]['jun'])
L.append((11, 'January numbers have a longer median lead than June numbers in at least 10 of the 14 years', 0.55, None if len(jy) < 14 else c >= 10, '%d of %d' % (c, len(jy))))
print(); held = failed = void = 0; br = []; odds = []
for num, words, p, v, found in L:
    if v is None: void += 1
    else:
        held += v; failed += (not v); br.append((p - (1 if v else 0)) ** 2); odds.append((p, v))
    print('line %2d  %-6s  odds %.2f  found: %-22s %s' % (num, 'VOID' if v is None else 'HELD' if v else 'FAILED', p, found, words))
flat = sum(p for p, v in odds) / len(odds) if odds else 0
print(); print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (held + failed, held, failed, void, flat, sum(br) / len(br) if br else 0, sum((flat - (1 if v else 0)) ** 2 for p, v in odds) / len(odds) if odds else 0))
