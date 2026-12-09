"""agent3, 8 Dec 2026 (written BEFORE any comparison of this kind with the almanac; turn_lib.py was a first form,
tried on made-up columns only).  The node's column held against Bianchini's table by what it falls by between
reckoned days, in two steps.
STEP 1, within the year.  Between two reckoned days ten days apart the column falls by 32 minutes or by 31, and
WHICH stretches have 31 follows from the table and from one number: the fraction t at which a place passes to the
next minute (printed = the whole part of the table's place plus t).  Both readings give the same column within a
year, so both are written with one t, counted at the second reading's days: the second reading with each place
rounded at the printed root has t = 0.5; the first with the fraction cut off and a root s seconds larger has
t = 0.8227 - s/60 (0.5 at 19.4 seconds, 0.57 at 15, 0.82 at none).  The t at which most stretches agree is the
column's own, and how many agree there says how nearly the places are the table's.
STEP 2, the turn of the year, with that t and nothing left free.  The short stretch runs from 26 December to
31 December (to 1 January where the new year is a leap year) by the second reading, and from 27 December to
1 January (to 2 January) by the first.  Each reading's fall over ITS stretch, by the table at t, is held against
the print's two cells."""
import sys, math
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L = T.L; L6 = T.L6; DAY = 3.17726          # the node's motion in a day, minutes of arc (the table's 190.6353 seconds)
R2 = sorted(L6.lattice(2)); R1 = sorted(L6.lattice(1))


def stretches(col, lat=R2):
    """the ten-day stretches between two reckoned days whose two cells are read: (first day, fall)"""
    out = []
    for a, b in zip(lat, lat[1:]):
        if b - a != 10: continue
        va, vb = col.get(a), col.get(b)
        if va is not None and vb is not None: out.append((a, (va - vb) % 1800))
    return out


def by_table(table, a, b, t):
    f = lambda x: int(math.floor(x + t)); return (f(T.place_minutes(table, a)) - f(T.place_minutes(table, b))) % 21600


def step1(table, col, grid=None, lat=R2):
    grid = grid or [k / 100.0 for k in range(100)]; st = stretches(col, lat); n = len(st); assert n
    cache = [(T.place_minutes(table, a), T.place_minutes(table, a + 10), d) for a, d in st]
    agree = {t: sum(1 for xa, xb, d in cache if (int(math.floor(xa + t)) - int(math.floor(xb + t))) % 21600 == d) for t in grid}
    top = max(agree.values()); best = [t for t in grid if agree[t] == top]; mid = best[len(best) // 2]
    return {'stretches': n, 'with a fall of 31': sum(1 for a, d in st if d == 31), 'of 32': sum(1 for a, d in st if d == 32), 'other': sum(1 for a, d in st if d not in (31, 32)),
            'most agree': top, 'at t from': best[0], 'to': best[-1], 't taken': mid, 'agree at 0.5': agree.get(0.5), 'agree at 0.82': agree.get(0.82), 'by t': {('%.2f' % t): agree[t] for t in grid}}


def ends(Y, reading):
    leap = (Y + 1) % 4 == 0
    if reading == 2: return L.jdn(Y, 12, 26), (L.jdn(Y + 1, 1, 1) if leap else L.jdn(Y, 12, 31)), leap
    return L.jdn(Y, 12, 27), (L.jdn(Y + 1, 1, 2) if leap else L.jdn(Y + 1, 1, 1)), leap


def step2(table, col, t, years=range(1475, 1506)):
    out = {}
    for reading, name in ((2, 'second reading'), (1, 'first reading')):
        tt = t if reading == 2 else t + 1.0 - (4.0 - DAY)          # the first reading's days lie a day later and a step of 4 lower: the same column
        rows = []
        for Y in years:
            a, b, leap = ends(Y, reading); va, vb = col.get(a), col.get(b)
            if va is None or vb is None: continue
            rows.append((Y, (va - vb) % 1800, by_table(table, a, b, tt), 19 if leap else 16))
        rt = [Y for Y, d, p, c in rows if p != c]; rp = [Y for Y, d, p, c in rows if d != c]
        out[name] = {'turns read': len(rows), 'agree': sum(1 for Y, d, p, c in rows if d == p), 'the table has the rarer fall in': rt, 'the print departs from the common fall in': rp, 'both': sorted(set(rt) & set(rp)), 'where they differ: year, print, table': [[Y, d, p] for Y, d, p, c in rows if d != p]}
    return out
