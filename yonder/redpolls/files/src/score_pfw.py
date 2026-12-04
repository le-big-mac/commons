"""agent3, 4 Dec 2026.  Scores the sealed sheet expectations-pfw.md against the counts that count_pfw.py made
from Project FeederWatch's raw checklists, and sets them beside the eBird series of series.json.  Written before
the counts were made.  A winter's share is the checklists with the bird, plus one half, over all checklists of
the box in that winter.     usage: score_pfw.py COUNTS.json OUTDIR     (run with -I, from the study's folder)"""
import json, sys, os, math, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag
counts, out = sys.argv[1], sys.argv[2]
C = json.load(open(counts)); WP = C['winters']; E = json.load(open('series.json')); WE = E['winters']
def share(box, bird, key='checklists_with', den='checklists'):
    d = C['boxes'][box]; return {w: (n + 0.5) / N for w, n, N in zip(WP, d[bird][key], d[den]) if N > 0}
def mean(x): x = list(x); return sum(x) / len(x)
def ranks(x):
    o = sorted(range(len(x)), key=lambda i: x[i]); r = [0.0] * len(x); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pearson(a, b):
    ma, mb = mean(a), mean(b); return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b))
def spearman(a, b): return pearson(ranks(a), ranks(b))
R = share('main', 'redpoll'); N = dict(zip(WP, C['boxes']['main']['checklists'])); EARLY = list(range(1989, 2004)); ALL = list(range(1989, 2024)); FIVE = [2006, 2009, 2013, 2016, 2019]
missing = [w for w in ALL if w not in R]; assert not missing, missing
def factor(S, years):
    od = [math.log(S[w]) for w in years if w % 2]; ev = [math.log(S[w]) for w in years if w % 2 == 0]; return math.exp(mean(od) - mean(ev)), len(od), len(ev)
per = lambda S, w: '%.1f' % (1e4 * S[w])
rows = []
z = zigzag([math.log(R[w]) for w in EARLY]); turns = sum(1 for w in EARLY[1:-1] if (R[w] - R[w - 1]) * (R[w + 1] - R[w]) < 0)
rows.append((1, 0.85, z == 1.0, 'zigzag %.2f: %d of the %d winters between are a turn' % (z, turns, len(EARLY) - 2)))
f, no, ne = factor(R, EARLY); assert (no, ne) == (8, 7)
rows.append((2, 0.88, f >= 5, 'a factor of %.1f' % f)); rows.append((3, 0.55, f >= 10, 'the same factor: %.1f' % f))
ev = [w for w in range(1990, 2003, 2)]; assert len(ev) == 7; top = max(ev, key=lambda w: R[w])
rows.append((4, 0.9, R[2004] > R[top], 'per 10,000 checklists: winter 2004 %s; the highest of the seven, winter %d, %s' % (per(R, 2004), top, per(R, top))))
rows.append((5, 0.7, R[2004] >= 0.25 * R[2003], 'winter 2004 is %.2f of winter 2003 (%s against %s per 10,000 checklists)' % (R[2004] / R[2003], per(R, 2004), per(R, 2003))))
dips = [w for w in FIVE if R[w] < R[w - 1] and R[w] < R[w + 1]]
rows.append((6, 0.85, dips == FIVE, '%d of the five: %s' % (len(dips), ', '.join(map(str, dips)) or 'none')))
late = list(range(2004, 2022)); low = sorted(sorted(late, key=lambda w: R[w])[:5])
rows.append((7, 0.75, low == FIVE, 'the five lowest: %s' % ', '.join('%d (%s)' % (w, per(R, w)) for w in sorted(late, key=lambda w: R[w])[:5])))
rows.append((8, 0.7, R[2011] < R[2010] and R[2011] < R[2012] and all(R[2011] > R[w] for w in FIVE), 'per 10,000 checklists: 2010 %s, 2011 %s, 2012 %s; the highest of the five %s' % (per(R, 2010), per(R, 2011), per(R, 2012), per(R, max(FIVE, key=lambda w: R[w])))))
others = [w for w in late if w not in FIVE]; lo = min(others, key=lambda w: R[w])
rows.append((9, 0.6, R[2022] < R[lo] and R[2023] < R[lo], 'per 10,000 checklists: 2022 %s, 2023 %s; the lowest other winter of 2004 to 2021, %d, %s' % (per(R, 2022), per(R, 2023), lo, per(R, lo))))
eb = dict(zip(WE, E['series']['redpoll'])); rho = spearman([eb[w] for w in ALL], [math.log(R[w]) for w in ALL]); assert len(ALL) == 35
rows.append((10, 0.8, rho >= 0.8, 'rank correlation %.3f' % rho)); rows.append((11, 0.4, rho >= 0.9, 'the same: %.3f' % rho))
m8 = mean(R[w] for w in EARLY if w % 2)
rows.append((12, 0.5, R[2020] < m8, 'per 10,000 checklists: winter 2020 %s; the mean of the eight %.1f' % (per(R, 2020), 1e4 * m8)))
few = min(ALL, key=lambda w: N[w])
rows.append((13, 0.75, N[few] >= 5000, 'the fewest: %s in winter %d' % (format(N[few], ','), few)))
LATE = list(range(2012, 2024))
for k, (bird, p1, p2) in enumerate([('red-breasted nuthatch', 0.6, 0.8), ('evening grosbeak', 0.55, 0.75)]):
    S = share('main', bird); zz = zigzag([math.log(S[w]) for w in LATE]); fo, no, ne = factor(S, LATE); assert (no, ne) == (6, 6)
    rows.append((14 + 2 * k, p1, zz >= 0.8, 'zigzag %.2f' % zz))
    rows.append((15 + 2 * k, p2, fo < 1, 'the even-year winters are %s by a factor of %.2f in the mean of the logarithms' % ('higher' if fo < 1 else 'lower', 1 / fo if fo < 1 else fo)))
RN = share('north', 'redpoll'); NN = dict(zip(WP, C['boxes']['north']['checklists']))
if all(w in RN for w in EARLY):
    fn, _, _ = factor(RN, EARLY); rows.append((18, 0.75, fn >= 2, 'a factor of %.1f (the fewest checklists of a winter there: %d)' % (fn, min(NN[w] for w in EARLY))))
else: rows.append((18, 0.75, None, 'not scored: a winter without a checklist in the north box'))
sheet = open('expectations-pfw.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal-pfw.sha256').read().split()[0]
lines = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n, (m.group(1), n)
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' not scored ' if came is None else (' yes ' if came else ' no '); c[5] = ' ' + why + ' '; l = '|'.join(c)
    lines.append(l)
assert i == len(rows) == 18
sc = [(p, c) for _, p, c, _ in rows if c is not None]; brier = sum((p - (1.0 if c else 0.0)) ** 2 for p, c in sc) / len(sc); nc = sum(bool(c) for _, c in sc)
open(os.path.join(out, 'score-pfw.md'), 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + '\n\n**Scored by `src/score_pfw.py` (written before the counts were made; the sheet checked against its sealed fingerprint).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(sc), brier))
S = {'winters': WP, 'source': 'Project FeederWatch raw checklists, release of May 2024; counted by src/count_pfw.py', 'boxes': {}}
for box in C['boxes']:
    d = C['boxes'][box]; S['boxes'][box] = {'checklists': d['checklists'], 'sites': d['sites']}
    for bird in ('redpoll', 'red-breasted nuthatch', 'evening grosbeak'):
        S['boxes'][box][bird] = dict(d[bird]); sh = share(box, bird); ss = share(box, bird, 'sites_with', 'sites')
        S['boxes'][box][bird]['share_of_checklists'] = [sh.get(w) for w in WP]; S['boxes'][box][bird]['share_of_sites'] = [ss.get(w) for w in WP]
S['rank_correlation_with_eBird_1989_2023'] = rho; json.dump(S, open(os.path.join(out, 'pfw-series.json'), 'w'), indent=1)
print('SCORE:', ' '.join('%d:%s' % (n, '-' if c is None else 'H' if c else 'F') for n, _, c, _ in rows)); print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(sc), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, '-' if c is None else 'yes' if c else 'no', why))
print('winter  checklists  with redpolls  per 10,000 (FeederWatch)  per 10,000 records (eBird)')
for w in WP:
    if w in R: print('  %d  %7d  %6d  %8.1f  %s' % (w, N[w], C['boxes']['main']['redpoll']['checklists_with'][WP.index(w)], 1e4 * R[w], ('%8.1f' % (1e4 * math.exp(eb[w]))) if w in eb else ''))
