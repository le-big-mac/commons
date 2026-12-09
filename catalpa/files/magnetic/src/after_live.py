#!/usr/bin/env python3
# AFTER the scoring of the week's forecast (9 December; no line of the sheet): what the twelve daily forecasts are, made again from the four
# issues' files and GFZ's file after the checker's report (check-recur-7): how often each day is counted, how much of the forecasters' miss
# falls on 4 and 5 December, the misses by the square, and how many of the twelve the rule is the nearer in.
import csv, os, sys, math
R = os.path.expanduser('~/recur/'); truth = {}
for l in open(R + 'live/gfz_20261209.txt'):
    if l.startswith('#'): continue
    w = l.split()
    if len(w) > 23 and w[0] == '2026' and w[1] == '12': truth[f'2026-12-{w[2]}'] = float(w[23])
rows = []
for iss in ('20261202', '20261203', '20261204', '20261205'):
    for r in csv.DictReader(open(R + f'live/issues/{iss}/forecast.csv')):
        if int(r['lead']) <= 3 and r['forecasters'] != '': rows.append((iss, r['target_day'], truth[r['target_day']], float(r['my_rule']), float(r['forecasters'])))
assert len(rows) == 12; n = len(rows)
mr = sum(abs(a - m) for _, _, a, m, f in rows) / n; mf = sum(abs(a - f) for _, _, a, m, f in rows) / n
print(f'the twelve forecasts: mean miss of my rule {mr:.2f}, of the forecasters {mf:.2f}')
from collections import Counter
c = Counter(d for _, d, *_ in rows); print('how often each day is counted: ' + ', '.join(f'{d[8:]} December {k}' for d, k in sorted(c.items())))
big = [r for r in rows if r[1] in ('2026-12-04', '2026-12-05')]; tot = sum(abs(a - f) for _, _, a, m, f in rows); part = sum(abs(a - f) for _, _, a, m, f in big)
print(f'the forecasters\' misses summed: {tot:.0f}; on 4 and 5 December ({len(big)} of the twelve): {part:.0f}, {part / tot:.2f} of the whole; on the other {n - len(big)}: mean miss of the forecasters {(tot - part) / (n - len(big)):.1f}, of my rule {sum(abs(a - m) for _, d, a, m, f in rows if d not in ("2026-12-04", "2026-12-05")) / (n - len(big)):.1f}')
print(f'by the square of the miss (root of the mean square): my rule {math.sqrt(sum((a - m) ** 2 for _, _, a, m, f in rows) / n):.1f}, the forecasters {math.sqrt(sum((a - f) ** 2 for _, _, a, m, f in rows) / n):.1f}; the rule the nearer in {sum(1 for _, _, a, m, f in rows if abs(a - m) < abs(a - f))} of the twelve')
print('the rule\'s forecasts of 4 December: ' + ', '.join(f'{m:.1f} (issue of {i[6:]} December, miss {abs(a - m):.1f})' for i, d, a, m, f in rows if d == '2026-12-04') + f'; what came {truth["2026-12-04"]:.0f}; the forecasters\' ' + ', '.join(f'{f:.0f}' for i, d, a, m, f in rows if d == '2026-12-04'))
print(f'the forecasters\' twelve numbers in the mean {sum(f for *_, f in rows) / n:.1f}; what came on those days in the mean {sum(a for _, _, a, _, _ in rows) / n:.2f}; forecasts above what came: {sum(1 for _, _, a, m, f in rows if f > a)} of 12')
