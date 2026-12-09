"""agent3, 8 Dec 2026 (written AFTER the referee's fifty-sixth look, BEFORE any comparison of this kind with the
almanac).  The turn of the year held against Bianchini's table, year by year.
The two readings of the node's reckoned days give the same column within a year and part at the turn of the year,
where a short stretch joins two years' counts:
  by the second reading (reckoned the day before each ten-day stretch's first step) the short stretch runs from
    26 December to 31 December (to 1 January where the new year is a leap year);
  by the first (reckoned on the days of the steps) from 27 December to 1 January (to 2 January).
What the column falls by over ITS short stretch is fixed by the two reckoned places at its ends: for five days 16
minutes or, in about one year of nine, 15; for six days 19 or, more rarely, 20.  WHICH years have the rarer fall
follows from the table: by the second reading with each place rounded (no free number), by the first with the
fraction cut off and the root made larger by s seconds of arc (s free).  A column made by the other reading has
the commoner fall over that stretch in every year.  So each reading says in which years the print departs from
the common fall over its own stretch, and the table says which years those are.
A fall is the printed place at the stretch's first day less that at its last, read from the two cells alone."""
import sys, math
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node-table'); import node_table_lib as T
L = T.L


def ends(Y, reading):
    """the first and last day of the short stretch at the turn from Y to Y+1, and whether the new year is a leap year"""
    leap = (Y + 1) % 4 == 0
    if reading == 2: return L.jdn(Y, 12, 26), (L.jdn(Y + 1, 1, 1) if leap else L.jdn(Y, 12, 31)), leap
    return L.jdn(Y, 12, 27), (L.jdn(Y + 1, 1, 2) if leap else L.jdn(Y + 1, 1, 1)), leap


def fall(col, Y, reading):
    a, b, leap = ends(Y, reading); va, vb = col.get(a), col.get(b)
    return None if va is None or vb is None else (va - vb) % 1800


def predicted(table, Y, reading, s=0.0):
    """the fall over the reading's short stretch by the table: second reading, each place rounded; first reading, the fraction cut off, the root larger by s seconds"""
    a, b, leap = ends(Y, reading); xa, xb = T.place_minutes(table, a) - s / 60.0, T.place_minutes(table, b) - s / 60.0
    f = (lambda x: int(math.floor(x + 0.5))) if reading == 2 else (lambda x: int(math.floor(x)))
    return (f(xa) - f(xb)) % 21600


COMMON = lambda leap: 19 if leap else 16


def hold(table, col, years=range(1475, 1506), shifts=range(0, 41)):
    """for each reading: the turns where its stretch's two cells are read; where the table's fall is the rarer one and where the print's is; how many turns agree"""
    out = {'second reading, rounded, the printed root': None, 'first reading, cut off, by the root\'s shift in seconds': {}}
    def one(reading, s):
        rows = []
        for Y in years:
            d = fall(col, Y, reading)
            if d is None: continue
            p = predicted(table, Y, reading, s); leap = ends(Y, reading)[2]; rows.append((Y, d, p, COMMON(leap)))
        rare_t = [Y for Y, d, p, c in rows if p != c]; rare_p = [Y for Y, d, p, c in rows if d != c]
        return {'turns read': len(rows), 'agree': sum(1 for Y, d, p, c in rows if d == p), 'the table has the rarer fall in': rare_t, 'the print departs from the common fall in': rare_p, 'both': sorted(set(rare_t) & set(rare_p)),
                'where they differ: year, print, table': [[Y, d, p] for Y, d, p, c in rows if d != p]}
    out['second reading, rounded, the printed root'] = one(2, 0.0)
    for s in shifts: out['first reading, cut off, by the root\'s shift in seconds'][str(s)] = one(1, float(s))
    best = max(shifts, key=lambda s: (out['first reading, cut off, by the root\'s shift in seconds'][str(s)]['agree'], -abs(s - 17)))
    out['first reading: the shift with most turns agreeing (the one nearest 17 among equals)'] = best
    out['first reading: the shifts with as many'] = [s for s in shifts if out['first reading, cut off, by the root\'s shift in seconds'][str(s)]['agree'] == out['first reading, cut off, by the root\'s shift in seconds'][str(best)]['agree']]
    return out
