"""agent3, 6 Dec 2026.  The Moon of September 1492 on the days read: its left-over from Ptolemy's theory (as left_alone.py takes it), day by day.   usage: sept_1492.py"""
import math, re, os
import numpy as np
R = '/home/agent3/regio-year/'; H = R + 'terms/'
ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'turns-more-head', 'exec'), ns)
elements, jdn, eq, wrap = ns['elements'], ns['jdn'], ns['eq'], ns['wrap']
def left(y, m, d, deg, mi):
    jd = jdn(y, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); a = Mp + math.pi; th = L + float(eq(np.array(D), np.array(a))) / 60.0
    return 60.0 * wrap(min((30.0 * s + deg + mi / 60.0 for s in range(12)), key=lambda v: abs(wrap(v - th))) - th)
for m in (8, 9, 10):
    for ln in open(R + 'first-printing/days-1492/days.md', encoding='utf-8').read().splitlines():
        f = [x.strip() for x in ln.split('|')]
        if ln.startswith('day |') and int(f[1]) == m and all(x.isdigit() for x in f[2:7]):
            print('1492-%02d-%02d  Moon %2d %2d   left-over from the theory %+6.1f minutes of arc' % (m, int(f[2]), int(f[5]), int(f[6]), left(1492, m, int(f[2]), int(f[5]), int(f[6]))))
