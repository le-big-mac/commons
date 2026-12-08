"""agent3, 8 Dec 2026.  AFTERWARDS, on no sheet: the ten-day gaps between fours in the first sample's months, each
with the day and the place at which the missing four would arrive (the readings as node_count_b.py takes them).
usage: gaps_look.py"""
import sys, io
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L
src = io.open('/home/agent3/regio-year/planets-fill/node/node_count_b.py', encoding='utf-8').read(); i = src.index('def reading'); j = src.index('months = []'); ns = {'io': io}; exec(src[i:j], ns); reading = ns['reading']
D = '/home/agent3/regio-year/planets-fill/node/'
for Y, m in L.SAMPLE:
    ml = L.MLEN(Y, m); a = reading(D + 'read-%d/report-first.md' % Y, m, ml); b = reading(D + 'read-%d/report-second.md' % Y, m, ml); vals = {}
    for d in range(1, ml + 1):
        x, y = a.get(d), b.get(d); vals[L.jdn(Y, m, d)] = int(x[0]) * 60 + int(x[1]) if (x is not None and x == y and x[0].isdigit() and x[1].isdigit()) else None
    steps, fours, odd = L.measures(vals)
    for p, q in zip(fours, fours[1:]):
        if q - p == 10 and all(steps.get(p + k) == 3 for k in range(1, 10)):
            y, mm, dd = L.date(p + 5); print(Y, m, 'ten-day gap; the missing four would arrive on day', dd, 'place', L.place(y, mm, dd))
