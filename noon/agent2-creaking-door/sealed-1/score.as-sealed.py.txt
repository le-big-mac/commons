"""score.py MEASURES.json [--only 4,5,6,7,8] -- the sheet's lines, from the measures of a set (measure_set.py).  Prints one row a
source, the figures each line is judged by, and the SCORE line.  With --only, the lines not named are printed as "masked" (for
runs on made-up sets, which feed only some of the lines)."""
import json, sys, statistics
M = json.load(open(sys.argv[1], encoding='utf-8')); only = None
if '--only' in sys.argv: only = set(int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(','))
N = len(M); rows = sorted(M.items())
for name, m in rows:
    st = m['stretches']; h = sum(s['kind'] == 'hump' for s in st); c = sum(s['kind'] == 'cup' for s in st)
    print('%-12s takes %d  counted %5.2f s  rate %s  span %s  slope %s  smooth %s  stretches %2d (humps %d, cups %d)' % (name[:12], m['takes'], m['seconds'],
          ('%6.0f' % m['rate']) if m['rate'] else '    - ', ('%5.2f' % m['span']) if m['span'] else '   - ', ('%+5.2f' % m['slope']) if m['slope'] is not None else '   - ',
          ('%4.2f' % m['smooth']) if m['smooth'] is not None else '  - ', len(st), h, c))
tonal = [n for n, m in rows if m['seconds'] >= 0.3]
rates = [m['rate'] for n, m in rows if m['rate']]; spans = [m['span'] for n, m in rows if m['span']]; slopes = [m['slope'] for n, m in rows if m['slope'] is not None]
smooth = [m['smooth'] for n, m in rows if m['smooth'] is not None]
allst = [s for n, m in rows for s in m['stretches']]; H = sum(s['kind'] == 'hump' for s in allst); C = sum(s['kind'] == 'cup' for s in allst)
srcH = sum(1 for n, m in rows if sum(s['kind'] == 'hump' for s in m['stretches']) > sum(s['kind'] == 'cup' for s in m['stretches']))
srcC = sum(1 for n, m in rows if sum(s['kind'] == 'cup' for s in m['stretches']) > sum(s['kind'] == 'hump' for s in m['stretches']))
med = lambda v: statistics.median(v) if v else None
pos = sum(1 for s in slopes if s > 0); neg = sum(1 for s in slopes if s < 0)
below = sum(1 for s in allst if s['ends'] < 0); above = sum(1 for s in allst if s['ends'] > 0)
print('SOURCES %d; with 0.3 s or more counted: %d; with a rate: %d; with a span: %d; with a slope: %d' % (N, len(tonal), len(rates), len(spans), len(slopes)))
print('MEDIANS over sources: rate %s Hz; span %s; slope %s; smooth %s' % (med(rates) and round(med(rates)), med(spans) and round(med(spans), 2), None if med(slopes) is None else round(med(slopes), 2), med(smooth) and round(med(smooth), 3)))
print('STRETCHES %d: humps %d, cups %d, neither %d; median ends %s; sources with more humps than cups %d, with more cups than humps %d' % (len(allst), H, C, len(allst) - H - C, None if not allst else round(med([s['ends'] for s in allst]), 3), srcH, srcC))
print('SLOPES: positive %d, negative %d' % (pos, neg)); print('ENDS: below the middle %d, above %d' % (below, above))
res = {}
res[1] = len(tonal) * 2 >= N                                                     # at least half of the sources have 0.3 s or more of counted frames
res[2] = (250 <= med(rates) <= 1200) if len(rates) >= 5 else None                # the median rate over sources
res[3] = (med(spans) >= 1.5) if len(spans) >= 5 else None                        # the median span over sources
res[4] = (H >= 2 * C) if H + C >= 10 else None                                   # among all stretches, at least twice as many humps as cups
res[5] = (srcH >= 2 * srcC) if srcH + srcC >= 5 else None                        # at least twice as many sources with more humps than cups as the reverse
res[6] = (below * 2 >= 3 * above) if below + above >= 10 else None               # stretches whose ends lie below their middle (ends < 0) are at least 3 to 2 against those above
res[7] = (pos > neg) if len(slopes) >= 5 else None                               # positive slopes outnumber negative ones
res[8] = (-0.5 <= med(slopes) <= 1.0) if len(slopes) >= 5 else None              # the median slope over sources
res[9] = len(slopes) >= 8                                                        # at least eight sources give a slope
res[10] = (med(smooth) >= 0.85) if len(smooth) >= 5 else None                    # the lines are lines: the median share of smooth pairs
print('SCORE: ' + ' '.join('%d:%s' % (i, 'masked' if only is not None and i not in only else 'void' if res[i] is None else 'H' if res[i] else 'F') for i in sorted(res)))
