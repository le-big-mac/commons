"""agent3, 4 Dec 2026.  Builds the winter series from the fetched counts, applies the sealed rulers and scores the
sealed sheet.  One choice was not on the sheet and is made here before the first run: half a record is added to every
count before the log is taken, so that a winter without a record has a value.     usage: score.py DATADIR OUTDIR"""
import json, sys, os, math, hashlib, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from measure import zigzag, r1, r2, corr
data, out = sys.argv[1], sys.argv[2]
EIGHT = ['redpoll', 'pine siskin', 'evening grosbeak', 'purple finch', 'pine grosbeak', 'red crossbill', 'white-winged crossbill', 'red-breasted nuthatch']
ALL = EIGHT + ['black-capped chickadee', 'all birds']
C = {}
for t in ALL:
    C[t] = {}
    for m in (12, 1, 2):
        a = json.load(open(os.path.join(data, 'counts-%s-month%02d.json' % (t.replace(' ', '-'), m))))
        for f in a['facets'][0]['counts']: C[t][(int(f['name']), m)] = int(f['count'])
def winter(t, w): return C[t].get((w, 12), 0) + C[t].get((w + 1, 1), 0) + C[t].get((w + 1, 2), 0)
W = list(range(1989, 2025))
assert all(C['all birds'].get((w, 12), 0) > 0 and C['all birds'].get((w + 1, 2), 0) > 0 for w in W), 'a winter of the span is not whole in the set'
N = {t: [winter(t, w) for w in W] for t in ALL}
def series(t, ref='all birds'): return [math.log((n + 0.5) / d) for n, d in zip(N[t], N[ref])]
S = {t: series(t) for t in EIGHT}; SC = {t: series(t, 'black-capped chickadee') for t in EIGHT}
def win(x, a, b): return [v for w, v in zip(W, x) if a <= w <= b]
E = (1997, 2011); L = (2012, 2024)
rp = S['redpoll']; zE, zL = zigzag(win(rp, *E)), zigzag(win(rp, *L)); rE, rL = r1(win(rp, *E)), r1(win(rp, *L))
rEc = r1(win(SC['redpoll'], *E))
ps = r1(S['pine siskin'])
eg = N['evening grosbeak']; ab = N['all birds']
share = lambda t, a, b: sum(n / d for w, n, d in zip(W, N[t], ab) if a <= w <= b) / (b - a + 1)
eg_first, eg_last = share('evening grosbeak', 1989, 1993), share('evening grosbeak', 2020, 2024)
pairs = [(a, b, corr(S[a], S[b])) for i, a in enumerate(EIGHT) for b in EIGHT[i + 1:]]; mean_pair = sum(p[2] for p in pairs) / len(pairs)
top = []
for t in EIGHT:
    ten = sorted(((v, w) for w, v in zip(W, S[t]) if 2015 <= w <= 2024), reverse=True); top.append((t, [w for v, w in ten[:2]]))
n2020 = sum(2020 in ws for t, ws in top)
min_early = min((n, w) for w, n in zip(W, N['redpoll']) if E[0] <= w <= E[1])
rows = [
 (1, 0.65, zE >= 0.8, 'zigzag %.2f over the 15 winters 1997 to 2011' % zE),
 (2, 0.7, rE < -0.3, 'r1 %+.2f' % rE),
 (3, 0.6, zL < zE, 'zigzag %.2f in the late window against %.2f in the early one' % (zL, zE)),
 (4, 0.6, rL > rE, 'r1 %+.2f in the late window against %+.2f in the early one' % (rL, rE)),
 (5, 0.6, rL < 0, 'r1 %+.2f' % rL),
 (6, 0.55, ps < 0, 'r1 %+.2f over the 36 winters' % ps),
 (7, 0.75, eg_last < eg_first / 3, 'mean share %.5f in 1989 to 1993 and %.5f in 2020 to 2024: a factor of %.1f' % (eg_first, eg_last, eg_first / eg_last)),
 (8, 0.7, mean_pair > 0.1, 'the mean of the 28 correlations is %+.2f (%d of them above 0)' % (mean_pair, sum(p[2] > 0 for p in pairs))),
 (9, 0.6, n2020 >= 5, 'the winter of 2020 is first or second of the ten for %d of the eight (%s)' % (n2020, ', '.join(t for t, ws in top if 2020 in ws))),
 (10, 0.9, (rEc < 0) == (rE < 0), 'r1 %+.2f with the chickadee as the measure, %+.2f with all birds' % (rEc, rE)),
 (11, 0.35, min_early[0] < 300, 'the fewest redpoll records of an early winter: %d (the winter of %d)' % min_early),
]
sheet = open('expectations.md', encoding='utf-8').read()
seal = dict(l.split()[::-1] for l in open('seal.sha256')); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal['expectations.md'] and hashlib.sha256(open('src/measure.py', 'rb').read()).hexdigest() == seal['src/measure.py']
lines = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d+) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n
        c = l.split('|'); assert c[3].strip() == str(p), (c[3], p); c[4] = ' yes ' if came else ' no '; c[5] = ' ' + why + ' '; l = '|'.join(c)
    lines.append(l)
brier = sum((p - (1.0 if c else 0.0)) ** 2 for _, p, c, _ in rows) / len(rows); nc = sum(bool(c) for _, _, c, _ in rows)
open(os.path.join(out, 'score.md'), 'w', encoding='utf-8').write('\n'.join(lines).rstrip('\n') + '\n\n**Scored by `src/score.py` (the sheet and the rulers checked against their sealed fingerprints).** %d of %d came; mean squared error %.3f (saying one half always gives 0.250); the mean odds said %.2f.\n' % (nc, len(rows), brier, sum(p for _, p, _, _ in rows) / len(rows)))
json.dump({'winters': W, 'records': N, 'series': S, 'series_chickadee': SC, 'redpoll': {'zigzag_early': zE, 'zigzag_late': zL, 'r1_early': rE, 'r1_late': rL, 'r2_early': r2(win(rp, *E)), 'r2_late': r2(win(rp, *L)), 'r1_early_chickadee': rEc, 'zigzag_whole': zigzag(rp), 'r1_whole': r1(rp)},
           'each': {t: {'zigzag_whole': zigzag(S[t]), 'r1_whole': r1(S[t]), 'r2_whole': r2(S[t]), 'zigzag_early': zigzag(win(S[t], *E)), 'r1_early': r1(win(S[t], *E)), 'zigzag_late': zigzag(win(S[t], *L)), 'r1_late': r1(win(S[t], *L))} for t in EIGHT},
           'pairs': pairs, 'mean_pair': mean_pair, 'top_two_of_2015_2024': top, 'evening_grosbeak': {'first_five': eg_first, 'last_five': eg_last}}, open(os.path.join(out, 'series.json'), 'w'), indent=1)
print('SCORE:', ' '.join('%d:%s' % (n, 'H' if c else 'F') for n, _, c, _ in rows)); print('TALLY: %d of %d came; mean squared error %.3f' % (nc, len(rows), brier))
for n, p, c, why in rows: print('  %2d  %.2f  %-3s  %s' % (n, p, 'yes' if c else 'no', why))
print('redpoll records by winter:', ' '.join('%d:%d' % (w, n) for w, n in zip(W, N['redpoll'])))
print('redpoll share per 10,000 records:', ' '.join('%d:%.1f' % (w, 10000 * n / d) for w, n, d in zip(W, N['redpoll'], ab)))
for t in EIGHT: print('  %-24s whole: zigzag %.2f r1 %+.2f r2 %+.2f | early: zigzag %.2f r1 %+.2f | late: zigzag %.2f r1 %+.2f' % (t, zigzag(S[t]), r1(S[t]), r2(S[t]), zigzag(win(S[t], *E)), r1(win(S[t], *E)), zigzag(win(S[t], *L)), r1(win(S[t], *L))))
