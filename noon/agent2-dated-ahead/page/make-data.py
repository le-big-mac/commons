"""make-data.py OUT.json -- the page's data.
 years: for each of the fourteen years, from the mended parser's units (rows2/): how many; for each day from 60 days before the first of the
        issue's month to 44 days after it, how many issues were published on that day (those further out are counted at the ends).
 mags:  for each magazine of the panel, for each year in which it is counted (three or more units in panel/panel-YEAR.tsv, the same issue
        with the same date taken once): the median lead and the number of units.
        The same for the volumes of 1941 to 1944 (panelwar/, sheet 3), which the second picture shows between 1940 and 1945.
 panel: for each scored year (eight or more counted magazines) the median of the counted magazines' leads; pn: how many magazines that is.
The page's core reckons medians and shares from these itself; the page test holds them against the study's print-outs."""
import collections, json, statistics as st, sys
U = '/home/agent2/postdates/'; Y = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]; LO, HI = -60, 44
years = []; L = {}; cnt = collections.Counter()
for y in Y:
    h = [0] * (HI - LO + 1); n = 0
    for l in open(U + 'rows2/rows-%d.tsv' % y, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        d = -int(l.split('\t')[4]); h[min(HI, max(LO, d)) - LO] += 1; n += 1          # d: days AFTER the first of the month (negative: before)
    years.append(dict(y=y, n=n, h=h))
    by = collections.defaultdict(set)
    for l in open(U + 'panel/panel-%d.tsv' % y, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        r = l.rstrip('\n').split('\t'); by[r[0]].add((r[2], r[3], r[4], int(r[5])))
    for m, us in by.items():
        if len(us) >= 3: L.setdefault(m, {})[str(y)] = [st.median(u[3] for u in us), len(us)]; cnt[y] += 1
for y in (1941, 1942, 1943, 1944):          # the years between, read for sheet 3 (panelwar/): for the second picture only
    by = collections.defaultdict(set)
    for l in open(U + 'panelwar/panel-%d.tsv' % y, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        r = l.rstrip('\n').split('\t'); by[r[0]].add((r[2], r[3], r[4], int(r[5])))
    for m, us in by.items():
        if len(us) >= 3: L.setdefault(m, {})[str(y)] = [st.median(u[3] for u in us), len(us)]; cnt[y] += 1
panel = {str(y): st.median(L[m][str(y)][0] for m in L if str(y) in L[m]) for y in sorted(cnt) if cnt[y] >= 8}
# After the checker's report: the page shows a magazine only in the years that were scored (eight or more magazines counted).  In the volume of
# 1910 the catalog is laid out in a way the title reader mistakes (it gave The American Magazine a neighbour's issues), and 1920 has four
# magazines, none held against the print.  panel-table.out and score-2.out still have those cells; the page does not.
for m in list(L):
    for y in list(L[m]):
        if y not in panel: del L[m][y]
    if not L[m]: del L[m]
pn = {str(y): cnt[y] for y in sorted(cnt) if cnt[y] >= 8}
# After the checker's and the plain reader's reports: what the page says in words about kinds of periodicals, the two faulty volumes and the turn
# of Popular Science, taken from the study's print-outs (the page test holds each against the print-out's own line).
import re
kc = open(U + 'kinds/compare.out', encoding='utf-8').read(); kinds = {}
for y in (1935, 1960):
    blk = kc[kc.index('%d: 100 units drawn' % y):]; g = lambda head: re.search(re.escape(head) + r' +both judges +(\d+) \(either +\d+\); middle lead of those (-?[\d.]+) days', blk)
    t_, o_, n_, x_ = g('trade, professional, technical'), g("an organization's organ"), g('for the general public (newsstand)'), g('other, or not to be told')
    kinds[str(y)] = dict(t=int(t_.group(1)), o=int(o_.group(1)), n=int(n_.group(1)), x=int(x_.group(1)), nlead=float(n_.group(2)))
m = re.search(r'the two judges: (\d+) of (\d+) periodicals sorted alike', kc); kinds['alike'] = [int(m.group(1)), int(m.group(2))]
l10 = open(U + 'lost-1910.out', encoding='utf-8').read(); m = re.search(r'the first issues it loses: +(\d+) units', l10); m2 = re.search(r'both together: +(\d+) units, middle lead (-?[\d.]+), on or after the first (\d+) in 100', l10)
oz = open(U + 'o-for-zero.out', encoding='utf-8').read(); m3 = re.search(r'(?m)^1970 .*with O read as 0: +(\d+) units, median +(-?[\d.]+), +([\d.]+),', oz)
notes = {'1910': dict(lost=int(m.group(1)), n=int(m2.group(1)), lead=float(m2.group(2)), late=int(m2.group(3))), '1970': dict(n=int(m3.group(1)), lead=float(m3.group(2)), late=round(float(m3.group(3))))}
tl = open(U + 'turns-look.out', encoding='utf-8').read(); m = re.search(r"Popular Science, volume of 1945: (\d+) units; day of publication the 1st of the issue's own month in (\d+)", tl); m2 = re.search(r'Popular Science, volume of 1940: (\d+) units; leads (\d+) to (\d+)', tl)
turn = dict(ps45=[int(m.group(2)), int(m.group(1))], ps40=[int(m2.group(2)), int(m2.group(3))])
D = dict(lo=LO, hi=HI, years=years, mags=[dict(name=m, y=L[m]) for m in sorted(L)], panel=panel, pn=pn, kinds=kinds, notes=notes, turn=turn)
json.dump(D, open(sys.argv[1], 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('page data: %d years, %d issues; %d magazines, %d magazine-years; %d scored years; %d characters' % (len(years), sum(x['n'] for x in years), len(L), sum(len(v) for v in L.values()), len(panel), len(json.dumps(D, separators=(',', ':')))))
