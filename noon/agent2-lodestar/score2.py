"""score2.py -- the scorer of the SECOND sheet of the lodestar study: the mariners' rule of the eight positions of the Guards (the numbers
that Bourne's book of 1574 prints and that Wright's book calls the account "which alwaies hath bin made") against the sky.  Written before
the sheet was sealed; sky.regiment had then been run for the year 2000 only.

RULE: for the Guard straight above the Pole Star ("in the north"), then every 45 degrees round by the east: how far the Pole Star stands
above the pole, in minutes of arc (negative: under).  The sky's eight figures for a year and a latitude come from offsets(year, lat);
the ruler gives the scorer a made-up sky instead."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RULE = {0: -180, 45: -210, 90: -90, 135: 30, 180: 180, 225: 210, 270: 90, 315: -30}
NAME = {0: 'north', 45: 'north-east', 90: 'east', 135: 'south-east', 180: 'south', 225: 'south-west', 270: 'west', 315: 'north-west'}
ODDS = {1: 0.80, 2: 0.50, 3: 0.55, 4: 0.75, 5: 0.60, 6: 0.55}
YEARS = range(1300, 1701)


def sky_offsets(year, lat):
    import sky, stars
    return {int(round(t)): 60 * d for name, t, lst, d in sky.regiment(stars.POLARIS, stars.KOCHAB, year + 0.5, lat)}


def diffs(off): return {b: RULE[b] - off[b] for b in RULE}
def rms(off): return math.sqrt(sum(d * d for d in diffs(off).values()) / 8)


def lines(offsets=sky_offsets):
    out = []
    d74 = diffs(offsets(1574, 50)); worst = max(d74, key=lambda b: abs(d74[b]))
    out.append((1, 'HELD' if abs(d74[worst]) > 30 else 'FAILED', '1574, latitude 50: the rule is furthest from the sky with the Guards in the %s, by %+.1f minutes (the line: more than 30)' % (NAME[worst], d74[worst])))
    fit = {y: rms(offsets(y, 40)) for y in YEARS}; best = min(YEARS, key=lambda y: (fit[y], y))
    out.append((2, 'HELD' if 1440 <= best <= 1520 else 'FAILED', 'latitude 40: the year from 1300 to 1700 whose sky the eight numbers fit best is %d (the line: 1440 to 1520)' % best))
    out.append((3, 'HELD' if fit[best] < 15 else 'FAILED', 'in that year the root of the mean squared difference is %.1f minutes (the line: under 15)' % fit[best]))
    ob = offsets(best, 40); agree = sum(1 for b in RULE if (RULE[b] > 0) == (ob[b] > 0))
    out.append((4, 'HELD' if agree == 8 else 'FAILED', 'in that year the rule and the sky agree on above or under in %d of the 8 positions (the line: all 8)' % agree))
    n30 = sum(1 for b in d74 if abs(d74[b]) > 30)
    out.append((5, 'HELD' if n30 >= 2 else 'FAILED', '1574, latitude 50: positions in which the rule is more than 30 minutes (30 sea miles of latitude) from the sky: %d (the line: 2 or more)' % n30))
    out.append((6, 'HELD' if worst in (45, 225) else 'FAILED', '1574, latitude 50: the position of the largest difference is the %s (the line: north-east or south-west)' % NAME[worst]))
    return out


def tally(ls):
    held = sum(1 for k, v, w in ls if v == 'HELD'); failed = sum(1 for k, v, w in ls if v == 'FAILED')
    brier = sum((ODDS[k] - (1 if v == 'HELD' else 0)) ** 2 for k, v, w in ls) / len(ls); mean = sum(ODDS[k] for k, v, w in ls) / len(ls)
    bmean = sum((mean - (1 if v == 'HELD' else 0)) ** 2 for k, v, w in ls) / len(ls)
    return held, failed, brier, bmean


if __name__ == '__main__':
    ls = lines()
    for k, v, w in ls: print('LINE %d (odds %.2f): %-7s | %s' % (k, ODDS[k], v, w))
    held, failed, brier, bmean = tally(ls)
    print('TALLY: %d lines; %d held, %d failed' % (len(ls), held, failed))
    print('BRIER: %.3f (a flat one half: 0.250; the mean of my odds: %.3f)' % (brier, bmean))
