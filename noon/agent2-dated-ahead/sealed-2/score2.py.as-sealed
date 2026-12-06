"""score2.py [PANELDIR] [ROWSDIR] -- the scorer of sheet 2 (expectations-2.md): the PANEL of named newsstand magazines.  Written BEFORE the seal and
tried on a made-up case (made_up2.py).  PANELDIR holds panel-YYYY.tsv for the scored years, each as `titles.py VOLUME/ordered YEAR rows` prints it
(default: this folder's panel/); ROWSDIR the rows of all issues by the mended parser (default rows2/), for line 7.
A magazine-year is COUNTED if the magazine has 3 or more units in the year's volume, units with the same issue and the same date of publication
taken once.  Its lead is the median of its units' leads.  A year is SCORED if it has 8 or more counted magazines; the panel's lead of a year is
the median of its counted magazines' leads."""
import collections, os, statistics as st, sys
PD = (sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/postdates/panel').rstrip('/') + '/'; RD = (sys.argv[2] if len(sys.argv) > 2 else '/home/agent2/postdates/rows2').rstrip('/') + '/'
YEARS = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; COMICS = ('Action Comics', 'Detective Comics', "Walt Disney's Comics and Stories"); WOMEN = ("Ladies' Home Journal", "McCall's", "Woman's Home Companion")
L = {}; RNG = {}; N = {}
for y in YEARS:
    p = PD + 'panel-%d.tsv' % y
    if not os.path.exists(p): continue
    by = collections.defaultdict(set)
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        r = l.rstrip('\n').split('\t'); by[r[0]].add((r[2], r[3], r[4], int(r[5])))
    for m, us in by.items():
        if len(us) >= 3: leads = sorted(u[3] for u in us); L[(m, y)] = st.median(leads); RNG[(m, y)] = leads[-1] - leads[0]; N[(m, y)] = len(us)
count = {y: sum(1 for (m, yy) in L if yy == y) for y in YEARS}; scored = [y for y in YEARS if count[y] >= 8]
MP = {y: st.median([L[(m, yy)] for (m, yy) in L if yy == y]) for y in scored}
Q3 = {}
for y in YEARS:
    p = RD + 'rows-%d.tsv' % y
    if os.path.exists(p):
        ld = [int(l.split('\t')[4]) for l in open(p, encoding='utf-8') if not l.startswith('#') and l.strip()]
        if len(ld) >= 4: Q3[y] = st.quantiles(ld, n=4)[2]
print('year   counted magazines   the panel\'s lead   upper quartile of all issues')
for y in YEARS: print('%d   %3d                 %s              %s' % (y, count[y], ('%5.1f' % MP[y]) if y in MP else '  not scored', ('%5.1f' % Q3[y]) if y in Q3 else '-'))
print(); print('counted magazine-years: %d; years scored (8 or more counted magazines): %d of %d' % (len(L), len(scored), len(YEARS)))
lines = []
low = [y for y in scored if MP[y] < 5]; lines.append((1, 'the panel\'s lead is 5 days or more in all but at most two of the scored years', 0.70, None if len(scored) < 10 else len(low) <= 2, '%d of %d scored years below 5' % (len(low), len(scored))))
lines.append((2, 'the panel\'s lead of 1945 is smaller than that of 1940', 0.65, None if not (1940 in MP and 1945 in MP) else MP[1945] < MP[1940], '-' if not (1940 in MP and 1945 in MP) else '%.1f against %.1f' % (MP[1945], MP[1940])))
top = max(scored, key=lambda y: (MP[y], -y)) if scored else None; lines.append((3, 'the largest lead of the panel falls in 1930, 1935 or 1940', 0.45, None if len(scored) < 10 or not all(y in MP for y in (1930, 1935, 1940)) else top in (1930, 1935, 1940), '-' if top is None else 'largest in %d (%.1f)' % (top, MP[top])))
pos = sum(1 for k in L if L[k] > 0); lines.append((4, 'at least three in four counted magazine-years have a lead above 0', 0.75, None if len(L) < 40 else pos >= 0.75 * len(L), '%d of %d' % (pos, len(L))))
cm = [k for k in L if k[0] in COMICS]; c = sum(1 for k in cm if L[k] >= 30); lines.append((5, 'every counted magazine-year of the three comic books has a lead of 30 days or more', 0.55, None if len(cm) < 4 else c == len(cm), '%d of %d' % (c, len(cm))))
six = [k for k in L if N[k] >= 6]; c = sum(1 for k in six if RNG[k] <= 10); lines.append((6, 'in at least half of the counted magazine-years with 6 or more units the leads lie within 10 days of one another', 0.55, None if len(six) < 20 else c >= 0.5 * len(six), '%d of %d' % (c, len(six))))
both = [y for y in scored if y in Q3]; c = sum(1 for y in both if MP[y] >= Q3[y]); lines.append((7, 'the panel\'s lead is at least the upper quartile of all issues\' leads in at least 10 of the scored years', 0.50, None if len(both) < 12 else c >= 10, '%d of %d' % (c, len(both))))
lines.append((8, 'the panel\'s lead of 1975 is greater than that of 1960', 0.60, None if not (1960 in MP and 1975 in MP) else MP[1975] > MP[1960], '-' if not (1960 in MP and 1975 in MP) else '%.1f against %.1f' % (MP[1975], MP[1960])))
ps = [k for k in L if k[0] == 'Popular Science']; c = sum(1 for k in ps if 2 <= L[k] <= 12); lines.append((9, 'Popular Science has a lead of 2 to 12 days in every year in which it is counted', 0.75, None if len(ps) < 4 else c == len(ps), '%d of %d years' % (c, len(ps))))
w = [m for m in WOMEN if (m, 1940) in L and (m, 1945) in L]; c = sum(1 for m in w if L[(m, 1945)] < L[(m, 1940)]); lines.append((10, 'each of the Ladies\' Home Journal, McCall\'s and the Woman\'s Home Companion that is counted in 1940 and in 1945 has the smaller lead in 1945', 0.70, None if len(w) < 2 else c == len(w), '%d of %d' % (c, len(w))))
print(); held = failed = void = 0; odds = []
for num, words, p, v, found in lines:
    if v is None: void += 1
    else: held += v; failed += (not v); odds.append((p, v))
    print('line %2d  %-6s  odds %.2f  found: %-28s %s' % (num, 'VOID' if v is None else 'HELD' if v else 'FAILED', p, found, words))
flat = sum(p for p, v in odds) / len(odds) if odds else 0
print(); print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f (the same odds on every line would score %.3f)' % (held + failed, held, failed, void, flat, sum((p - (1 if v else 0)) ** 2 for p, v in odds) / len(odds) if odds else 0, sum((flat - (1 if v else 0)) ** 2 for p, v in odds) / len(odds) if odds else 0))
if '--table' in sys.argv:
    print(); mags = sorted(set(m for m, y in L))
    for m in mags: print('%-34s %s' % (m[:34], ' '.join(('%4.0f' % L[(m, y)]) if (m, y) in L else '   .' for y in YEARS)))
