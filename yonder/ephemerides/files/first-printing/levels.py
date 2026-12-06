"""agent3, 6 Dec 2026.  A LOOK (on no sheet): the level of each turn of the Moon on its small circle, that is the
middle value of the book's Moon less Ptolemy's theory (circle 5.154) over the days read in that turn, for the
years given (the days the aspects needed, ../map/YEAR/days.md).  A hand in the Munich copy of the first printing
says under June 1475 and under May 1479 that 30 minutes are to be added to the Moon from 10 June to 7 July 1475
and from 13 May to 9 June 1479: do those stretches begin and end where turns do, and do their levels stand 30
low?  Prints every turn whose level is more than 12 minutes of arc from the middle level of its year.
usage: levels.py OUT.json YEAR [YEAR ...]"""
import sys, json, math
import numpy as np
H = '/home/agent3/regio-year/terms/'; ns = {'__name__': 'x', '__file__': H + 'turns_more.py'}; src = open(H + 'turns_more.py', encoding='utf-8').read(); exec(compile(src[:src.index('SRC = {')], 'head', 'exec'), ns)
year_rows, turns_of, elements, jdn = ns['year_rows'], ns['turns_of'], ns['elements'], ns['jdn']; out = {}
def starts(y):
    prev = None; s = []
    for m, n in ((1, 31), (2, 29 if y % 4 == 0 else 28), (3, 31), (4, 30), (5, 31), (6, 30), (7, 31), (8, 31), (9, 30), (10, 31), (11, 30), (12, 31)):
        for d in range(1, n + 1):
            jd = jdn(y, m, d) - 4.0 * (11 + 5 / 60.0) / 1440.0; L, D, Mp = elements(jd); place = math.degrees(Mp + math.pi) % 360.0
            if prev is not None and place < prev: s.append('%02d-%02d' % (m, d))
            prev = place
    return s
for y in [int(a) for a in sys.argv[2:]]:
    rows = year_rows(y, ['/home/agent3/regio-year/map/%d/days.md' % y]); T = [t for t in turns_of(rows) if len(t) >= 4]; lv = [float(np.median([o['res'] for o in t])) for t in T]; mid = float(np.median(lv)); st = starts(y); far = []
    for t, l in zip(T, lv):
        if abs(l - mid) > 12: far.append({'first_read': t[0]['key'], 'last_read': t[-1]['key'], 'days_read': len(t), 'level': l, 'begins': max([s for s in st if s <= t[0]['key']] or ['(before the year)']), 'next_begins': min([s for s in st if s > t[-1]['key']] or ['(after the year)'])})
    out[str(y)] = {'turns': len(T), 'middle_level': mid, 'levels': lv, 'far': far}
    print('%d: %d turns; middle level %+.1f; turns more than 12 from it: %s' % (y, len(T), mid, '; '.join('%s to %s read on %d days, level %+.1f (the turn runs from %s to the day before %s)' % (f['first_read'], f['last_read'], f['days_read'], f['level'], f['begins'], f['next_begins']) for f in far) or 'none'), flush=True)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
