"""agent3, 8 Dec 2026.  For a study of the node's column against Giovanni Bianchini's own table of the node's mean
motion (Tabulae, Venice 1495, the Munich copy, picture 71: "Tabula solis et capitis draconis in mediis motibus":
a table of radices (Christ, 1400, 1440), the mean motion in years (1000 down to 100 by hundreds, 80, 60, 40, 20, and
19 down to 1) and in days (300, 200, 100, 90 down to 10 by tens, 9 down to 1), each in signs of sixty degrees,
degrees, minutes and seconds).
The node's MOTION grows with time; its PLACE in the zodiac is the circle less the motion.  A year's count of days
begins at noon of 31 December, and the years of the table are whole years with the leap day in every fourth
(the entry for 4 years is that for 3 with 366 days more), so the motion at noon of day d of a year Y is
radix(1440) + years(Y - 1 - 1440) + days(d), with d counted truly (a leap year's days after February one more).
Measures: for a day that is read, r = the printed minutes less the table's place at that noon, in minutes of arc,
taken within the sign (the readers give degrees and minutes within the sign, and so does the comparison)."""
import sys, io, math
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L1, node_lib_2 as L, node_lib_3 as L3, node_lib_4 as L4, node_lib_5 as L5, node_lib_6 as L6
SEC = lambda s, g, m, x: ((s * 60 + g) * 60 + m) * 60 + x          # signs of sixty degrees, degrees, minutes, seconds -> seconds of arc
CIRCLE = 360 * 3600
YEAR_ROWS = [1000, 900, 800, 700, 600, 500, 400, 300, 200, 100, 80, 60, 40, 20] + list(range(19, 0, -1)); DAY_ROWS = [300, 200, 100] + list(range(90, 0, -10)) + list(range(9, 0, -1))


def compose(n, rows):
    """n as a sum of the table's rows, the largest first, as a reckoner takes them"""
    out = []
    for r in sorted(rows, reverse=True):
        while n >= r and r > 0: out.append(r); n -= r
    assert n == 0; return out


def motion(table, Y, m, d):
    """the node's motion in seconds of arc at noon of the day (Y, m, d), by the table"""
    yrs = Y - 1 - 1440; assert yrs >= 0; days = L.jdn(Y, m, d) - L.jdn(Y - 1, 12, 31)
    return (table['radix'][1440] + sum(table['years'][k] for k in compose(yrs, table['years'])) + sum(table['days'][k] for k in compose(days, table['days']))) % CIRCLE


def place_minutes(table, j):
    """the node's place at noon of the day with Julian day number j, in minutes of arc on the whole circle (a real number)"""
    Y, m, d = L.date(j); return ((CIRCLE - motion(table, Y, m, d)) % CIRCLE) / 60.0


def made_table(radix_seconds):
    """a made-up table with the same rows: a daily motion of 0;3,10,38,7 degrees, each entry rounded to the second as a printed table is"""
    mu = (3 * 60 + 10 + 38 / 60.0 + 7 / 3600.0); R = lambda x: int(math.floor(x + 0.5))
    days = {k: R(mu * k) for k in DAY_ROWS}; years = {}
    for k in YEAR_ROWS: years[k] = R(mu * (365 * k + k // 4)) % CIRCLE
    return {'radix': {1440: radix_seconds}, 'years': years, 'days': days}


def made_column(table, reading, cut, steps=False):
    """a made-up column of the node from a table: reckoned on the days of the reading (1: the days on which the fours arrive; 2: the days before),
    each place rounded to the minute or its fraction cut off, and filled in between as the reading has it.
    steps=True: within a year only the first reckoned place is taken from the table; the others by adding the table's own ten days' motion, rounded to the second, again and again."""
    pts = []; first = {}
    for j in L6.lattice(reading):
        Y = L.date(j)[0]; x = place_minutes(table, j)
        if steps:
            if Y not in first: first[Y] = (j, x)
            j0, x0 = first[Y]; x = x0 - (j - j0) / 10.0 * table['days'][10] / 60.0 if (j - j0) % 10 == 0 else x
        pts.append((j, int(math.floor(x)) if cut else int(math.floor(x + 0.5))))
    return L.fill(pts, L6.dealer(reading, 'last' if reading == 1 else 'first'))


def first_days():
    """the days of the first reading: those whose place in the year ends in 0, a leap year's January and February a day later"""
    return set(L6.lattice(1))


def measure(table, col):
    """col: {jdn: printed minutes within the sign (0..1799)}.  Returns the figures of the comparison."""
    T1 = first_days(); r = {}; 
    for j, v in col.items():
        if v is None: continue
        x = place_minutes(table, j); d = (v - x) % 1800.0; r[j] = d - 1800.0 if d > 900 else d
    allr = sorted(r.values()); r1 = sorted(r[j] for j in r if j in T1); q = lambda a, p: a[min(len(a) - 1, max(0, int(round(p * (len(a) - 1)))))] if a else None
    quarter = lambda lo, hi: sorted(r[j] for j in r if j in T1 and lo <= (j - L.jdn(L.date(j)[0] - 1, 12, 31)) <= hi)
    a, b = quarter(1, 91), quarter(275, 366)
    return {'days compared': len(allr), 'within 2 minutes': sum(1 for x in allr if abs(x) <= 2.0), 'median of all': q(allr, 0.5), 'days of the first reading compared': len(r1), 'median at the days of the first reading': q(r1, 0.5), 'their 5th and 95th of a hundred': [q(r1, 0.05), q(r1, 0.95)],
            'median at those days in the year\'s first quarter': q(a, 0.5), 'in its last quarter': q(b, 0.5)}


def verdict(mm):
    """which making the median at the days of the first reading speaks for, by the bands fixed beforehand; None where it lies within 0.1 of a band's edge"""
    x = mm['median at the days of the first reading']
    for lo, hi, name in ((-0.25, 0.25, 'the first reading, rounded'), (-0.66, -0.25, 'the first reading, the fraction cut off'), (-1.07, -0.66, 'the second reading, rounded'), (-1.57, -1.07, 'the second reading, the fraction cut off')):
        if lo < x <= hi: return name if (x - lo >= 0.1 and hi - x >= 0.1) else None
    return None
