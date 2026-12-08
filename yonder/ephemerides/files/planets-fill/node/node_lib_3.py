"""agent3, 8 Dec 2026.  For a SECOND sheet on the node's column (expectations-node-2.md): the January and February
of leap years.  The first sheet's count (afterwards) had the fours of three leap years' Februaries a day later than
in a common year.  The second sample: January of the eight leap years, February of the five leap years not yet
read, and January of the eight years that follow a leap year.  New makings for the made-up columns: the leap year
begun on 2 January (its tenth days of January and February a day later, the stretch before it of six days), and
the leap year begun on 1 January with a first stretch of eleven days.  Measures and places are node_lib_2.py's."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib_2 as L
jdn, MLEN, date, place, measures, exact, R, fill, tens, CUM = L.jdn, L.MLEN, L.date, L.place, L.measures, L.exact, L.R, L.fill, L.tens, L.CUM
LEAP = [1476, 1480, 1484, 1488, 1492, 1496, 1500, 1504]
SAMPLE2 = [(Y, 1) for Y in LEAP] + [(Y, 2) for Y in (1480, 1484, 1492, 1496, 1504)] + [(Y + 1, 1) for Y in LEAP]
FIRST = set(L.SAMPLE); assert not (set(SAMPLE2) & FIRST) and len(SAMPLE2) == 21          # none of them was read for the first sheet


def made_up(way):
    if way in ('leap years begun on 2 January', 'leap years with a first stretch of eleven days'):
        pts = []
        for Y in range(1474, 1508):
            for p in range(0, 365, 10):
                m = max(i for i in range(12) if CUM[i] <= p) + 1; j = jdn(Y, m, p - CUM[m - 1] + 1)
                if Y % 4 == 0 and p < 59: j += 1          # a leap year's January and February: a day later
                if Y % 4 == 0 and p == 0 and way.endswith('eleven days'): j -= 1          # ... but its first reckoned day is 1 January
                pts.append(j)
        pts = sorted(set(j for j in pts if L.A - 40 <= j <= L.B + 40)); return fill([(j, R(exact(j))) for j in pts], tens)
    return L.made_up(way)


def tally2(months):
    """months: list of (Y, m, {jdn: value}).  The counts of the second sheet."""
    out = {'leap months': {'fours from 3 January on': 0, 'on a place ending in 1 or 6': 0, 'on a place ending in 0 or 5': 0, 'ten-day gaps': 0, 'missing four at a place ending in 6': 0, 'by month': []}, 'common Januaries': {'fours': 0, 'on a place ending in 0 or 5': 0, 'by month': []},
           'step from 1 to 2 January': {'a four, leap years': [], 'not a four, leap years': [], 'not read, leap years': [], 'a four, common years': [], 'not a four, common years': [], 'not read, common years': []}, 'steps read': 0, 'steps neither 3 nor 4': 0}
    for Y, m, vals in months:
        steps, fours, odd = measures(vals); out['steps read'] += len(steps); out['steps neither 3 nor 4'] += len(odd); leap = Y % 4 == 0
        if m == 1:
            s = steps.get(jdn(Y, 1, 2)); k = ('a four' if s == 4 else 'not read' if s is None else 'not a four') + (', leap years' if leap else ', common years'); out['step from 1 to 2 January'][k].append(Y)
        pl = [(date(j)[2], place(*date(j))) for j in fours]
        if leap:
            g = out['leap months']; mine = [(d, p) for d, p in pl if p is not None and not (m == 1 and d <= 2)]; g['fours from 3 January on'] += len(mine); a = sum(1 for d, p in mine if p % 5 == 1); b = sum(1 for d, p in mine if p % 5 == 0); g['on a place ending in 1 or 6'] += a; g['on a place ending in 0 or 5'] += b; g['by month'].append([Y, m, len(steps), len(odd), [p for d, p in mine], a])
            for x, y in zip(fours, fours[1:]):
                if y - x == 10 and all(steps.get(x + k) == 3 for k in range(1, 10)):
                    p = place(*date(x + 5)); g['ten-day gaps'] += 1; g['missing four at a place ending in 6'] += int(p is not None and p % 10 == 6)
        else:
            g = out['common Januaries']; g['fours'] += len(pl); a = sum(1 for d, p in pl if p % 5 == 0); g['on a place ending in 0 or 5'] += a; g['by month'].append([Y, m, len(steps), len(odd), [p for d, p in pl], a])
    return out


def month_of(col, Y, m): return L.month_of(col, Y, m)
