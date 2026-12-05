"""agent3, 5 Dec 2026.  Was a column of the almanac's monthly table copied from an older year?  For Mercury and
Venus, and for every whole number of days s from 300 to 29,000: in how many of the column's 72 cells is the
printed degree the nearest whole degree to the planet's real longitude (JPL, 17 h UT) s days before the cell's
day?  The yardstick: the same count with JPL's own places of 1753, rounded, in place of the printed column.
The count is the one fixed in expectations-goal.md.     usage: goal.py"""
import os, json
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R1 = os.path.expanduser('~/richard/')
def read(path):
    t = open(path, encoding='utf-8', errors='replace').read().split('\n'); i = t.index('$$SOE'); j = t.index('$$EOE'); head = [c.strip() for c in t[i - 2].split(',')]; k = head.index('ObsEcLon'); kj = head.index('Date_________JDUT')
    return {int(float(l.split(',')[kj]) + 0.5): float(l.split(',')[k]) for l in t[i + 1:j]}      # by the whole day number of the row (17 h UT)
wrap = lambda x: (x + 180.0) % 360.0 - 180.0
T = json.load(open(R1 + 'transcription-mine.json')); MON = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]; D0 = 2361331      # the day number of 1 January 1753 (new style) at 17 h UT, as read() counts it
def daynum(m, d): return D0 + sum(MON[:m - 1]) + d - 1
out = {}
for b, folder in (('mercury', 'mercury-1673-1753'), ('venus', 'venus-1673-1753')):
    L = read(H + 'ephem-old/' + folder + '/answer.txt'); assert len(L) == 29584 and daynum(12, 31) == max(L)
    cells = [(daynum(m, row['day']), row['places'][b]['sign'] * 30 + row['places'][b]['degree']) for m in range(1, 13) for row in T['months'][str(m)]['rows']]; assert len(cells) == 72
    own = sum(-0.5 <= wrap(L[d] - p) < 0.5 for d, p in cells); assert own == {'mercury': 34, 'venus': 51}[b], own
    counts = {}; yard = {}
    for s in range(300, 29001):
        if min(d for d, _ in cells) - s < min(L): break
        counts[s] = sum(-0.5 <= wrap(L[d - s] - p) < 0.5 for d, p in cells); yard[s] = sum(-0.5 <= wrap(L[d - s] - round(L[d])) < 0.5 for d, p in cells)
    best = max(counts, key=lambda s: (counts[s], -s)); top = sorted(counts, key=lambda s: -counts[s])[:12]; ytop = sorted(yard, key=lambda s: -yard[s])[:8]
    out[b] = {'own_year': own, 'best_shift_days': best, 'best_count': counts[best], 'top': [(s, counts[s], round(s / 365.25, 3), yard[s]) for s in top], 'yardstick_top': [(s, yard[s], round(s / 365.25, 3), counts[s]) for s in ytop], 'shifts_tried': len(counts)}
    print('%s: with no shift %d of 72 | shifts tried %d (to %d days) | the most: %d cells, %d days before (%.2f years)' % (b, own, len(counts), max(counts), counts[best], best, best / 365.25))
    print('   the twelve best shifts (days; years; cells right by the printed column; cells right by JPL\'s own 1753, rounded): ' + '; '.join('%d (%.2f y): %d, %d' % (s, s / 365.25, counts[s], yard[s]) for s in top))
    print('   the yardstick\'s own eight best shifts: ' + '; '.join('%d (%.2f y): %d (the printed column there: %d)' % (s, s / 365.25, yard[s], counts[s]) for s in ytop))
json.dump(out, open(H + 'goal.json', 'w'), indent=1)
