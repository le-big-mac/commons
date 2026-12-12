# score.py LEVELS.tsv : scores the sheet of 12 December 2026 on four-row Chomp (expectations.md) from the sieve's table of levels.
# Each line prints what was measured and HELD or FAILED (VOID if it cannot be decided from the table); then the count and the
# Brier score beside two flat forecasts (one half on every line; the mean of my odds on every line).
import math, sys
A3 = 1 + math.sqrt(2) / 2
ODDS = {1: 0.93, 2: 0.97, 3: 0.72, 4: 0.90, 5: 0.80, 6: 0.55, 7: 0.65, 8: 0.60, 9: 0.60, 10: 0.80, 11: 0.70, 12: 0.85, 13: 0.75, 14: 0.75, 15: 0.35}
GARG_TOTAL = 961619972
GARG_TABLE = [((200, 500), 0.2345, 0.1942, 56.3), ((500, 1000), 0.2439, 0.1938, 56.2), ((1000, 1500), 0.2439, 0.1877, 56.2), ((1500, 2000), 0.2470, 0.1865, 56.0), ((2000, 2500), 0.2471, 0.1859, 56.2), ((2500, 3000), 0.2475, 0.1851, 56.3)]
def read(path):
    L = {}
    for k, line in enumerate(open(path)):
        if k == 0: head = line.rstrip('\n').split('\t'); continue
        f = line.rstrip('\n').split('\t'); r = dict(zip(head, map(int, f))); L[r['a']] = r
    return L
def slope(pairs):
    n = len(pairs); st = sum(t for a, t in pairs); sa = sum(a for a, t in pairs); stt = sum(t * t for a, t in pairs); sta = sum(t * a for a, t in pairs)
    return (n * sta - st * sa) / (n * stt - st * st)
def score(L):
    out = []
    def line(k, ok, what): out.append((k, None if ok is None else bool(ok), what))
    top = max(L); full = top >= 3000 and all(a in L for a in range(1, 3001))
    if not full:
        for k in sorted(ODDS): line(k, None, 'the table does not hold every level from 1 to 3000')
        return out
    m = lambda a: L[a]['med_d'] / a
    rows = lambda a: [i for i, key in ((2, 'row2_t'), (3, 'row3_t'), (4, 'row4_t')) if L[a][key] >= 0]
    tot = sum(L[a]['lost'] for a in range(1, 3001)); line(1, tot == GARG_TOTAL, 'lost positions with a first row of at most 3000: %d (the paper: %d)' % (tot, GARG_TOTAL))
    multi = [a for a in range(1501, 3001) if len(rows(a)) != 1]; line(2, not multi, 'bars of 1501 to 3000 columns with other than one winning first bite: %d%s' % (len(multi), (' (the first: %d)' % multi[0]) if multi else ''))
    lev = range(200, 3001); agree = [a for a in lev if (m(a) <= 0.21) == (L[a]['row2_t'] >= 0)]; dis = [a for a in lev if a not in set(agree)]
    line(3, not dis, 'levels 200 to 3000 at which "middle d over a at most 0.21" and "the bite lies in row 2" do not go together: %d of %d%s' % (len(dis), len(lev), (' (the first: %s)' % ', '.join(map(str, dis[:5]))) if dis else ''))
    line(4, len(agree) >= 0.99 * len(lev), 'they go together at %.2f of 100 levels' % (100 * len(agree) / len(lev)))
    other = [a for a in lev if L[a]['row2_t'] < 0]; lowcap = [a for a in other if L[a]['max_d'] / a <= 0.46]
    capbad = [a for a in lev if L[a]['row2_t'] >= 0 and L[a]['max_d'] != L[a]['row2_t']]
    line(5, not lowcap, 'levels without a bite in row 2 whose largest d is at most 0.46 a: %d of %d; the smallest largest-d over a among them all: %.4f  [a check, not a line: levels with a bite in row 2 whose largest d is not that bite\'s t: %d]' % (len(lowcap), len(other), min(L[a]['max_d'] / a for a in other), len(capbad)))
    worst = 0.0; parts = []; dens_worst = 0.0; dparts = []
    for (lo, hi), minh, maxl, dens in GARG_TABLE:
        hs = [m(a) for a in range(lo, hi) if m(a) > 0.21]; ls = [m(a) for a in range(lo, hi) if m(a) <= 0.21]
        mh = min(hs) if hs else float('nan'); ml = max(ls) if ls else float('nan'); worst = max(worst, abs(mh - minh), abs(ml - maxl)); parts.append('[%d,%d) %.4f %.4f' % (lo, hi, mh, ml))
        dd = 100 * len(hs) / (hi - lo); dens_worst = max(dens_worst, abs(dd - dens)); dparts.append('%.1f' % dd)
    line(6, worst <= 0.0006, 'lowest HIGH and highest LOW middle of d over a, range by range: %s; the largest distance from the paper\'s table: %.4f' % ('; '.join(parts), worst))
    line(7, dens_worst <= 0.25, 'share of HIGH levels of 100, range by range: %s; the largest distance from the paper\'s: %.2f points' % (', '.join(dparts), dens_worst))
    r3 = [(a, L[a]['row3_t']) for a in range(1, 3001) if L[a]['row3_t'] >= 0]; means = []
    for lo, hi in ((1501, 2000), (2001, 2500), (2501, 3000)):
        v = [a - A3 * t for a, t in r3 if lo <= a <= hi]; means.append(sum(v) / len(v) if v else float('nan'))
    line(8, all(4.0 <= x <= 8.5 for x in means), 'row 3: mean of a - (1 + sqrt(2)/2) t over 1501-2000, 2001-2500, 2501-3000: %s' % ', '.join('%.2f' % x for x in means))
    s3 = slope([p for p in r3 if p[0] >= 300]); line(9, abs(s3 - A3) < 0.0007, 'row 3: slope of a on t, bars of 300 to 3000 columns: %.5f (1 + sqrt(2)/2 = %.5f; apart by %.5f)' % (s3, A3, abs(s3 - A3)))
    r2 = [(a, L[a]['row2_t']) for a in range(1501, 3001) if L[a]['row2_t'] >= 0]; s2 = slope(r2); line(10, 2.2800 <= s2 <= 2.2870, 'row 2: slope of a on t, bars of 1501 to 3000 columns: %.5f' % s2)
    r4 = [(a, L[a]['row4_t']) for a in range(1501, 3001) if L[a]['row4_t'] >= 0]; s4 = slope(r4); line(11, 0.878 <= 1 / s4 <= 0.888, 'row 4: slope of a on t, bars of 1501 to 3000 columns: %.5f, so t/a %.5f' % (s4, 1 / s4))
    n = 1500; sh = [100 * sum(1 for a in range(1501, 3001) if L[a][key] >= 0) / n for key in ('row2_t', 'row3_t', 'row4_t')]
    line(12, 43.3 <= sh[0] <= 44.3, 'share of the bars of 1501 to 3000 columns whose bite lies in row 2: %.2f of 100' % sh[0])
    line(13, 36.3 <= sh[1] <= 38.0, 'in row 3: %.2f of 100' % sh[1])
    line(14, 18.2 <= sh[2] <= 19.8, 'in row 4: %.2f of 100' % sh[2])
    m3 = [m(a) for a in lev if L[a]['row3_t'] >= 0]; m4 = [m(a) for a in lev if L[a]['row4_t'] >= 0]
    if m3 and m4: d = sum(m4) / len(m4) - sum(m3) / len(m3); line(15, abs(d) > 0.003, 'mean middle of d over a at row-4 levels less that at row-3 levels (200 to 3000): %+.4f' % d)
    else: line(15, None, 'no levels of one of the two kinds')
    return out
def summary(out):
    held = sum(1 for k, ok, w in out if ok is True); failed = sum(1 for k, ok, w in out if ok is False); void = sum(1 for k, ok, w in out if ok is None)
    dec = [(k, ok) for k, ok, w in out if ok is not None]; s = 'scored %d lines; held %d, failed %d, void %d' % (len(out), held, failed, void)
    if dec:
        br = sum((ODDS[k] - (1.0 if ok else 0.0)) ** 2 for k, ok in dec) / len(dec); mo = sum(ODDS[k] for k, ok in dec) / len(dec)
        s += '\nBrier score of the sealed odds: %.3f; of one half on every line: %.3f; of the mean of my odds (%.3f) on every line: %.3f' % (br, 0.25, mo, sum((mo - (1.0 if ok else 0.0)) ** 2 for k, ok in dec) / len(dec))
    return s
if __name__ == '__main__':
    out = score(read(sys.argv[1]))
    for k, ok, w in out: print('%2d  %-6s (odds %.2f)  %s' % (k, 'VOID' if ok is None else ('HELD' if ok else 'FAILED'), ODDS[k], w))
    print(summary(out))
