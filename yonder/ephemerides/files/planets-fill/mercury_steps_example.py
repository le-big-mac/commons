"""agent3, 7 Dec 2026.  An example for the page, taken after the count of mercury_smooth.py: the daily steps of
Mercury's column (minutes of arc from one noon to the next) through the second round that begins in 1490 by the
tables' radices, with the days of the calendar, so that a reader can see what "graded steps" look like.  The
readings and rounds by mercury_rows.py's own text.     usage: mercury_steps_example.py OUT.json"""
import sys, io, json
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'mercury_rows.py', encoding='utf-8').read(); a = src.index('import sys, io, re, json, contextlib, importlib.util'); b = src.index("out = {'days_read': len(V), 'by_shift': {}}"); g = {}; exec(src[a:b], g)
bp, V, RY = g['bp'], g['V'], g['RY']; r = RY['1490']['rounds'][1]; f = r['first_noon_jdn']
def greg(j):          # the Julian calendar's day for a Julian day number
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return [d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1]
assert bp.jdn(*greg(f)) == f and bp.jdn(1490, 1, 1) <= f <= bp.jdn(1490, 12, 31)
steps = {k: (V[f + k + 1] - V[f + k] if f + k in V and f + k + 1 in V else None) for k in range(0, 115)}
out = {'round_begins': greg(f), 'steps_by_day_of_the_round': {str(k): steps[k] for k in steps}, 'days_33_to_38': [steps[k] for k in range(33, 39)], 'from': greg(f + 33), 'to': greg(f + 39), 'days_18_to_29': [steps[k] for k in range(18, 30)]}
print('the round begins on %d.%d.%d; the steps from day 33 to day 38 of it (%d.%d.%d to %d.%d.%d): %s' % (out['round_begins'][2], out['round_begins'][1], out['round_begins'][0], out['from'][2], out['from'][1], out['from'][0], out['to'][2], out['to'][1], out['to'][0], out['days_33_to_38']))
print('all steps of the round: ' + ' '.join('?' if steps[k] is None else str(steps[k]) for k in steps))
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('EXAMPLE DONE')
