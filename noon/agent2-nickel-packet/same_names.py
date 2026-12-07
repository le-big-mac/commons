"""same_names.py -- a look made after sheet 3's score: when a house changed, what happened to the SAME variety, and to its ounce?
For the houses that went from 5 cents to 10 or more with the catalog of 1919 and of 1925, and for those that went back to 5 cents in
1920: a variety is a name in capitals (two to four words) that stands within 260 characters before exactly one packet price in the
catalog of the year before and exactly one in the catalog of the year; for each such name the packet's price in both years, and the
price of the ounce where "oz." with a price in cents follows the packet's price within forty characters in both years.  It is a rough
instrument (names are matched by their letters only, and the machine's reading of small figures is poor): the counts show a direction."""
import json, re, sys
sys.path.insert(0, '/home/agent2/pansy'); import packets as P, panel
D = '/home/agent2/pansy-data/'; C, tried, K = panel.read(D); cl = lambda m: 'n' if m == 5 else 'hi' if m >= 10 else 'o'
NAME = re.compile(r'\b([A-Z][A-Z\'’]{3,}(?: [A-Z][A-Z\'’]{2,}){1,3})\b'); OZ = re.compile(r'(?i)\boz\.?,? ?(\d{1,3}) ?(?:cts?|c)\b')
def entries(i):
    flat = re.sub(r'\s+', ' ', open(D + 'text/%s.txt' % i, encoding='utf-8', errors='replace').read()); out = {}
    for p, v in P.units(flat):
        names = NAME.findall(flat[max(0, p - 260):p]); oz = OZ.search(flat[p:p + 60])
        if names: out.setdefault(names[-1], []).append((v, int(oz.group(1)) if oz else None))
    return {n: e[0] for n, e in out.items() if len(e) == 1}
def look(y, frm, to, label):
    hs = [h for h in K if y in C[h] and y - 1 in C[h] and (cl(C[h][y - 1]['mode']), cl(C[h][y]['mode'])) == (frm, to)]; T = [0] * 8
    print('%s (%d houses): house | names matched | packet 5c -> 10c | 10c -> 5c | the same | other | of the packets that moved between 5c and 10c with an ounce price in both years: ounce the same, ounce moved the same way, ounce moved the other way' % (label, len(hs)))
    for h in hs:
        a, b = entries(C[h][y - 1]['id']), entries(C[h][y]['id']); both = [n for n in a if n in b]; up = [n for n in both if a[n][0] == 5 and b[n][0] == 10]; dn = [n for n in both if a[n][0] == 10 and b[n][0] == 5]; same = [n for n in both if a[n][0] == b[n][0]]
        mv = [(n, 1) for n in up] + [(n, -1) for n in dn]; oz = [(a[n][1], b[n][1], s) for n, s in mv if a[n][1] and b[n][1]]; r = [len(both), len(up), len(dn), len(same), len(both) - len(up) - len(dn) - len(same), sum(x == z for x, z, s in oz), sum((z - x) * s > 0 for x, z, s in oz), sum((z - x) * s < 0 for x, z, s in oz)]
        print('  %-40s %4d | %3d | %3d | %4d | %3d | %3d %3d %3d' % tuple([h[:40]] + r)); T = [t + v for t, v in zip(T, r)]
    print('  %-40s %4d | %3d | %3d | %4d | %3d | %3d %3d %3d' % tuple(['IN ALL'] + T)); print()
look(1919, 'n', 'hi', 'To ten cents with the catalog of 1919'); look(1920, 'hi', 'n', 'Back to five cents with the catalog of 1920'); look(1925, 'n', 'hi', 'To ten cents with the catalog of 1925')
