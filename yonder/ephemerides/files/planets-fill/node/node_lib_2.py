"""agent3, 8 Dec 2026.  THE SUCCESSOR of node_lib.py (whose measure counted the days by the last figure of the
Julian day number: made when three looks of mine, in 1492 and 1494, had the node's larger steps on such days; a
fourth and a fifth look, at May 1475 and February 1485, showed that the days go with the YEAR).  Here a day has its
PLACE IN THE YEAR: the count of days from 1 January (place 0) as in a common year, so that the same date has the
same place in every year; 29 February has no place.  The sample, the made-up columns and the dealing are the first
library's; the makings 'tens from 1 January, by the dates' and 'fives from 1 January, by the dates' are new."""
import sys
sys.path.insert(0, '/home/agent3/regio-year/planets-fill/node'); import node_lib as L
jdn, SAMPLE, MLEN, deal, exact, R, fill, tens, plain, measures, A, B = L.jdn, L.SAMPLE, L.MLEN, L.deal, L.exact, L.R, L.fill, L.tens, L.plain, L.measures, L.A, L.B
CUM = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]


def place(Y, m, d): return None if (m == 2 and d == 29) else CUM[m - 1] + d - 1


def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; m = (5 * e + 2) // 153; return d - 4800 + m // 10, m + 3 - 12 * (m // 10), e - (153 * m + 2) // 5 + 1


assert date(jdn(1492, 2, 29)) == (1492, 2, 29) and date(jdn(1475, 1, 1)) == (1475, 1, 1) and place(1492, 3, 1) == 59 and place(1493, 12, 27) == 360


def tally(months, skip_leap_february=True):
    """months: list of (Y, m, {jdn: value}).  A four is a step of 4 minutes; it is counted at the day on which it ARRIVES."""
    out = {'steps read': 0, 'steps neither 3 nor 4': 0, 'fours': 0, 'fours on a day whose place ends in 0 or 5': 0, 'fours by the last figure of the place': {}, 'fours from 21 to 29 February of a leap year (not counted)': 0, 'months with a four': 0, 'months in which every four is on such a day': 0, 'gaps between fours': {}, 'the missing four of a ten-day gap, by the last figure of its place': {}, 'by month': []}
    for Y, m, vals in months:
        steps, fours, odd = measures(vals); out['steps read'] += len(steps); out['steps neither 3 nor 4'] += len(odd); mine = []
        for j in fours:
            y, mm, dd = date(j); p = place(y, mm, dd)
            if y % 4 == 0 and mm == 2 and dd >= 21 and skip_leap_february: out['fours from 21 to 29 February of a leap year (not counted)'] += 1; continue
            mine.append(p % 10); k = str(p % 10); out['fours by the last figure of the place'][k] = out['fours by the last figure of the place'].get(k, 0) + 1
        out['fours'] += len(mine); good = sum(1 for r in mine if r in (0, 5)); out['fours on a day whose place ends in 0 or 5'] += good
        if mine: out['months with a four'] += 1; out['months in which every four is on such a day'] += int(good == len(mine))
        for a, b in zip(fours, fours[1:]):
            if all((a + k) in steps and steps[a + k] == 3 for k in range(1, b - a)):
                out['gaps between fours'][str(b - a)] = out['gaps between fours'].get(str(b - a), 0) + 1
                if b - a == 10:
                    y, mm, dd = date(a + 5); p = place(y, mm, dd); k = 'none' if p is None else str(p % 10); out['the missing four of a ten-day gap, by the last figure of its place'][k] = out['the missing four of a ten-day gap, by the last figure of its place'].get(k, 0) + 1
        out['by month'].append([Y, m, len(steps), len(odd), sorted(mine), good])
    return out


def made_up(way, apogee_noon=None):
    if way in ('tens from 1 January, by the dates', 'fives from 1 January, by the dates'):
        step = 10 if way.startswith('tens') else 5; pts = []
        for Y in range(1474, 1508):
            for p in range(0, 365, step):
                m = max(i for i in range(12) if CUM[i] <= p) + 1; pts.append(jdn(Y, m, p - CUM[m - 1] + 1))
        pts = sorted(set(j for j in pts if A - 40 <= j <= B + 40)); return fill([(j, R(exact(j))) for j in pts], tens)
    return L.made_up(way, apogee_noon)


def month_of(col, Y, m): return (Y, m, L.month_of(col, Y, m))
