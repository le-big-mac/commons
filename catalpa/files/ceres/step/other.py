#!/usr/bin/env python3
# AFTER THE LOCK of the step sheet. Neither line has a verdict: none of the three sources found states the circle's position. By the sheet's rule,
# the other circumstances that the sources give night by night are reported here with their counts, and no line.
#   X  Piazzi's memoir of 1801, p. 24: the right ascension too was taken at the circle "nei primi quattro giorni, e nel giorno 13 Gennajo"
#      (no observation at the transit instrument on those nights).
#   Y  the same page: after his re-examination with other comparison stars, 1.5 sec should be taken from the first four right ascensions,
#      1.5 added to those of 10, 11, 14, 19, 21, 23, 28, 30, 31 January and 1 February, and 3 taken from those of 5 and 8 February
#      (three values, and nights that are not named; by the sheet's rule reported and NOT folded into two; the folding below is a look
#      afterwards, against that rule, and is said to be so).
import itertools, re, os
t = open(os.path.expanduser('~/ceres/out/score-real.out')).read(); t = t[t.index('the rows against the truth'):]; err = {}
for l in t.split('\n'):
    m = re.match(r'\s+1801-(\d\d-\d\d)\s+([-+]\d+\.\d)(x?)\s+([-+]\d+\.\d)(x?)', l)
    if m and not m.group(5): err[m.group(1)] = float(m.group(4))
    if len(err) == 19: break
dates = sorted(err); high = {d: err[d] >= 4.0 for d in dates}; n = len(dates); assert n == 19 and sum(high.values()) == 6
def wrong(side):
    w = sum(1 for d in dates if side[d] != high[d]); return min(w, n - w), [d for d in dates if side[d] != high[d]] if w <= n - w else [d for d in dates if side[d] == high[d]]
def changes(side): return sum(1 for a, b in zip(dates, dates[1:]) if side[a] != side[b])
def chance(c, k):
    tot = ok = 0
    for cuts in itertools.combinations(range(1, n), c):
        s = 0; w = 0
        for i, d in enumerate(dates):
            if i in cuts: s = 1 - s
            w += (s == 1) != high[d]
        tot += 1; ok += min(w, n - w) <= k
    return ok, tot
mean = lambda ds: sum(err[d] for d in ds) / len(ds)
X = {d: d in ('01-01', '01-02', '01-03', '01-04', '01-13') for d in dates}; w, which = wrong(X); c = changes(X); ok, tot = chance(c, w)
print(f'X (the right ascension taken at the circle: 1, 2, 3, 4 and 13 January): {w} of 19 nights on the wrong side of the heaps ({", ".join(which)}); the state changes {c} times; so few on the wrong side in {ok} of {tot} placings of {c} changes')
print(f'   mean figure of the five nights {mean([d for d in dates if X[d]]):+.2f}, of the other fourteen {mean([d for d in dates if not X[d]]):+.2f}')
G = {'-1.5': ['01-01', '01-02', '01-03', '01-04'], '+1.5': ['01-10', '01-14', '01-19', '01-21', '01-23', '01-28', '01-30', '01-31', '02-01'], '-3': ['02-05', '02-08']}
named = [d for g in G.values() for d in g]; G['not named'] = [d for d in dates if d not in named]
print('Y (what his re-examination would change in the right ascension), by its own values:')
for g, ds in G.items(): print(f'   {g:>9}: {len(ds)} nights with a declination that entered; mean figure {mean(ds):+.2f} ({", ".join(f"{d} {err[d]:+.1f}" for d in ds)})')
# the seven ways of folding Y's four groups into two (the checker's count)
names = list(G); folds = []
for r in range(1, 3):
    for combo in itertools.combinations(names, r):
        if r == 2 and names[0] not in combo: continue          # each split of four into two and two once
        side = {d: any(d in G[g] for g in combo) for d in dates}; folds.append((wrong(side)[0], ' and '.join(combo)))
assert len(folds) == 7; print('   the seven ways of folding its four groups into two, nights on the wrong side: ' + '; '.join(f'{c}: {w}' for w, c in sorted(folds)))
# Z  the memoir of 1802, section XXV: on 2, 3 and 4 January, having another star close by to observe, he had to set the planet under the
#    horizontal wire as it first came into the field, at the edge of the lens (found by the checker; I had missed it)
Z = {d: d in ('01-02', '01-03', '01-04') for d in dates}; w, which = wrong(Z); c = changes(Z); ok, tot = chance(c, w)
print(f'Z (set under the wire at the edge of the field: 2, 3 and 4 January): {w} of 19 nights on the wrong side of the heaps ({", ".join(which)}); the state changes {c} times; so few on the wrong side in {ok} of {tot} placings of {c} changes; mean figure of the three nights {mean([d for d in dates if Z[d]]):+.2f}, of the other sixteen {mean([d for d in dates if not Z[d]]):+.2f}')
Yf = {d: d in G['-1.5'] + G['-3'] for d in dates}; w, which = wrong(Yf); c = changes(Yf); ok, tot = chance(c, w)
print(f'   folded afterwards, against the sheet\'s rule, into "something to take away" and the rest: {w} of 19 on the wrong side ({", ".join(which)}); the state changes {c} times; so few on the wrong side in {ok} of {tot} placings ({ok / tot:.3f}); three circumstances were tried, and this folding is the best of the seven')
