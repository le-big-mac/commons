"""agent3, 4 Dec 2026.  Scores expectations-acorns.md by the letter: the oak series of the MASTREE+ collection in
eastern North America, by odd and even years.  Written before any crop value was read.  Writes yearly means of the
series and their standings only.     usage: parity.py MASTREE.csv OUT.md OUT.json     (run with -I, in acorns/)"""
import csv, sys, json, re, hashlib, collections
src, out_md, out_json = sys.argv[1:4]
V = collections.defaultdict(lambda: collections.defaultdict(list))
for x in csv.DictReader(open(src, newline='', encoding='utf-8', errors='replace')):
    try: la, lo, y, v = float(x['Latitude']), float(x['Longitude']), int(x['Year']), float(x['Value'])
    except (ValueError, KeyError): continue
    if not (30 <= la <= 47 and -95 <= lo <= -67) or x['Species'].split()[0] != 'Quercus': continue
    V[(x['Study_ID'], x['Species'], round(la, 1), round(lo, 1))][y].append(v)
S = {k: {y: sum(v) / len(v) for y, v in d.items()} for k, d in V.items() if sum(1996 <= y <= 2022 for y in d) >= 12}
def standings(d): return {y: d[y] - (d[y - 1] + d[y + 1]) / 2 for y in d if y - 1 in d and y + 1 in d and 1997 <= y <= 2017}
def feet(T, a=1997, b=2017):
    ys = [y for y in T if a <= y <= b and T[y] != 0]; return sum(((T[y] > 0) if y % 2 else (T[y] < 0)) for y in ys), len(ys)
south = {k: v for k, v in S.items() if k[2] < 40}; north = {k: v for k, v in S.items() if k[2] >= 40}; assert len(south) == 9 and len(north) == 13, (len(south), len(north))      # the sheet says eleven northern series: I had miscounted my own list of thirteen; the first run stopped here, before any crop was read (parity.as-first-run.py.txt)
def together(G, a=1997, b=2017):
    n = t = 0
    for k, d in G.items():
        x, y = feet(standings(d), a, b); n += x; t += y
    return n, t
def place(keys):                       # the mean over the species of the standings, each divided by its series' mean
    T = collections.defaultdict(list)
    for k in keys:
        m = sum(S[k].values()) / len(S[k])
        for y, s in standings(S[k]).items(): T[y].append(s / m)
    return {y: sum(v) / len(v) for y, v in T.items() if len(v) == len(keys)}
nc5 = [k for k in south if k[0] == 'A02546']; oh2 = [k for k in south if k[0] == 'A02559']; ci = [k for k in south if k[0] == 'M00041']; assert (len(nc5), len(oh2), len(ci)) == (5, 2, 1)
pct = lambda n, t: 100.0 * n / t
a, b = together(south); a1, b1 = together(south, 1997, 2007); a2, b2 = together(south, 2008, 2017); c, d = together(north); p5 = feet(place(nc5)); p2 = feet(place(oh2)); p1 = feet(standings(S[ci[0]]))
rows = [(1, pct(a, b) >= 60, '%d of %d series-years (%.0f in 100)' % (a, b, pct(a, b))), (2, pct(a1, b1) >= 60, '%d of %d (%.0f in 100)' % (a1, b1, pct(a1, b1))), (3, pct(a2, b2) >= 60, '%d of %d (%.0f in 100)' % (a2, b2, pct(a2, b2))),
        (4, pct(c, d) < 60, '%d of %d (%.0f in 100); the northern series are thirteen, not eleven as the sheet says: my miscount of the list, found by the program\'s own guard before any crop was read' % (c, d, pct(c, d))), (5, p5[0] >= 10 and p5[1] == 15, '%d of %d years' % p5), (6, p2[0] >= 11 and p2[1] == 17, '%d of %d years' % p2), (7, p1[0] >= 12 and p1[1] == 18, '%d of %d years' % p1)]
sheet = open('expectations-acorns.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-acorns.sha256').read().split()[0], 'the sheet is not the sealed one'
lines = []; i = 0; sc = []
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; cc = l.split('|'); p = float(cc[3].split('→')[-1]); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc); sc.append((p, bool(came)))
    lines.append(l)
assert i == 7; nc = sum(x for _, x in sc); br = sum((p - x) ** 2 for p, x in sc) / len(sc)
def row(k, d):
    T = standings(d); f = feet(T); ys = sorted(T); e = [d[y] for y in d if 1996 <= y <= 2018 and y % 2 == 0]; o = [d[y] for y in d if 1996 <= y <= 2018 and y % 2]
    return '| %s, %s, %.1f N %.1f W | %d to %d | %d of %d | %.3g | %.3g | %s |' % (k[0], k[1], k[2], -k[3], min(d), max(d), f[0], f[1], sum(e) / len(e), sum(o) / len(o), ''.join(('O' if ((T[y] > 0) if y % 2 else (T[y] < 0)) else 'e') if T[y] != 0 else '.' for y in ys))
table = ('\n\n| series | years | on the odd-heavy foot, 1997 to 2017 | mean of the even years 1996 to 2018 | mean of the odd years | year by year from %s (O: on the odd-heavy foot; e: on the other) |\n|---|---|---|---|---|---|\n' % 'its first year with both neighbours'
         + '\n'.join(row(k, S[k]) for k in sorted(south, key=lambda k: (k[2], k[0], k[1]))) + '\n| *the north* | | | | | |\n' + '\n'.join(row(k, S[k]) for k in sorted(north, key=lambda k: (k[2], k[0], k[1]))))
tail = '\n\n**Scored by `parity.py` (written before any crop value was read; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).' % (nc, len(sc), br)
open(out_md, 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + tail + table + '\n')
json.dump({'source': 'MASTREE+ version 2 (26 June 2024), github.com/JJFoest/MASTREEplus; yearly means of the series only', 'series': [{'study': k[0], 'species': k[1], 'latitude': k[2], 'longitude': k[3], 'years': sorted(d), 'mean': [d[y] for y in sorted(d)]} for k, d in sorted(S.items())]}, open(out_json, 'w'), indent=1)
print(tail.strip())
for n, came, why in rows: print('  %d  %-3s  %s' % (n, 'yes' if came else 'no', why))
print(table)
