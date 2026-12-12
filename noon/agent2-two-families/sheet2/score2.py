# score2.py LEVELS3.tsv LEVELS4.tsv STATS4.tsv : scores the second sheet of 12 December 2026 on Chomp (expectations2.md):
# three rows to 50,000 (sieve3.c), four rows to 6,000 (sieve2s.c: the table of levels and the table of the cut).
# Each line prints what was measured and HELD or FAILED (VOID if its table stops short); then the count and the Brier score
# beside two flat forecasts (one half on every line; the mean of my odds on every line).
import math, sys
ODDS = {1: 0.80, 2: 0.72, 3: 0.97, 4: 0.85, 5: 0.72, 6: 0.88, 7: 0.92, 8: 0.88, 9: 0.92, 10: 0.95, 11: 0.96, 12: 0.88, 13: 0.80, 14: 0.72, 15: 0.72, 16: 0.60, 17: 0.75}
def read(path):
    L = {}
    for k, line in enumerate(open(path)):
        if k == 0: head = line.rstrip('\n').split('\t'); continue
        r = dict(zip(head, map(int, line.rstrip('\n').split('\t')))); L[r['a']] = r
    return L
def slope(pairs):
    n = len(pairs); st = sum(t for a, t in pairs); sa = sum(a for a, t in pairs); stt = sum(t * t for a, t in pairs); sta = sum(t * a for a, t in pairs)
    return (n * sta - st * sa) / (n * stt - st * st)
mean = lambda v: sum(v) / len(v)
def score(L3, L4, S4):
    out = []
    def line(k, ok, what): out.append((k, None if ok is None else bool(ok), what))
    # ---- three rows, levels 2,000 to 50,000
    if not all(a in L3 for a in range(1, 50001)):
        for k in (1, 2, 3, 4, 5): line(k, None, 'the three-row table does not hold every level from 1 to 50000')
    else:
        lev = range(2000, 50001); two = [a for a in lev if L3[a]['row2_t'] >= 0]; three = [a for a in lev if L3[a]['row2_t'] < 0]
        odd = [a for a in lev if (L3[a]['row2_t'] >= 0) == (L3[a]['row3_t'] >= 0)]; capbad = [a for a in two if L3[a]['max_c'] != L3[a]['row2_t']]
        m = lambda a: L3[a]['med_c'] / a; m3 = mean([m(a) for a in three]); m2 = mean([m(a) for a in two])
        line(1, abs(m3 - 0.5) <= 0.001, 'three rows, levels 2000 to 50000: mean middle c over a at the %d row-3 levels: %.5f (one half: apart by %.5f)  [checks, not lines: levels with other than one bite: %d; row-2 levels whose largest c is not the bite\'s t: %d]' % (len(three), m3, abs(m3 - 0.5), len(odd), len(capbad)))
        line(2, abs(m2 - math.sqrt(2) / 4) <= 0.001, 'mean middle c over a at the %d row-2 levels: %.5f (sqrt(2)/4 = %.5f: apart by %.5f)' % (len(two), m2, math.sqrt(2) / 4, abs(m2 - math.sqrt(2) / 4)))
        hi2 = max(m(a) for a in two); lo3 = min(m(a) for a in three)
        line(3, hi2 < lo3, 'the highest middle c over a among the row-2 levels %.4f, the lowest among the row-3 levels %.4f' % (hi2, lo3))
        own = sum(1 for a in three if L3[a]['max_c'] == L3[a]['row3_t']); line(4, own == len(three), 'row-3 levels whose largest c is the bite\'s own t: %d of %d' % (own, len(three)))
        r = mean([L3[a]['lost'] / a for a in two]) / mean([L3[a]['lost'] / a for a in three]); line(5, abs(r - 1 / math.sqrt(2)) <= 0.002, 'lost positions a level over a: the mean at row-2 levels (%.5f) over the mean at row-3 levels (%.5f): %.5f (1/sqrt(2) = %.5f: apart by %.5f)' % (mean([L3[a]['lost'] / a for a in two]), mean([L3[a]['lost'] / a for a in three]), r, 1 / math.sqrt(2), abs(r - 1 / math.sqrt(2))))
    # ---- four rows
    full4 = all(a in L4 for a in range(1, 6001)); fulls = all(a in S4 for a in range(5001, 6001))
    if not (full4 and fulls):
        for k in (6, 7, 8, 9): line(k, None, 'the four-row tables do not hold every level to 6000')
    else:
        lev = range(5001, 6001); high = [a for a in lev if L4[a]['row2_t'] < 0]; low = [a for a in lev if L4[a]['row2_t'] >= 0]
        cutbad = [a for a in lev if S4[a]['cut'] != (4379 * a) // 10000 or S4[a]['above'] + S4[a]['below'] != L4[a]['lost']]
        sh = mean([S4[a]['above'] / L4[a]['lost'] for a in high]); line(6, 0.240 <= sh <= 0.254, 'four rows, the %d HIGH levels of 5001 to 6000: mean share of lost positions with d above the cut: %.4f  [checks: levels whose cut or counts do not add up: %d; lost positions above the cut at the %d LOW levels: %d of %d]' % (len(high), sh, len(cutbad), len(low), sum(S4[a]['above'] for a in low), sum(L4[a]['lost'] for a in low)))
        dl = mean([L4[a]['med_d'] / a for a in low]); dh = mean([S4[a]['med_d_below'] / a for a in high]); line(7, abs(dh - dl) <= 0.0010, 'middle d over a: under the cut at HIGH levels %.5f, at LOW levels %.5f; apart by %.5f' % (dh, dl, abs(dh - dl)))
        cl = mean([L4[a]['med_c'] / a for a in low]); ch = mean([S4[a]['med_c_below'] / a for a in high]); bl = mean([L4[a]['med_b'] / a for a in low]); bh = mean([S4[a]['med_b_below'] / a for a in high])
        line(8, abs(ch - cl) <= 0.0015 and abs(bh - bl) <= 0.0015, 'middle c over a: under the cut at HIGH levels %.5f, at LOW levels %.5f; middle b over a: %.5f and %.5f' % (ch, cl, bh, bl))
        nh = mean([S4[a]['below'] / a / a for a in high]); nl = mean([L4[a]['lost'] / a / a for a in low]); line(9, abs(nh / nl - 1) < 0.01, 'lost positions over a squared: under the cut at HIGH levels %.5f, at LOW levels %.5f; the one over the other %.4f' % (nh, nl, nh / nl))
    if not full4:
        for k in range(10, 18): line(k, None, 'the four-row table does not hold every level from 1 to 6000')
    else:
        lev = range(3001, 6001); m = lambda a: L4[a]['med_d'] / a
        dis = [a for a in lev if (m(a) <= 0.21) != (L4[a]['row2_t'] >= 0)]; line(10, not dis, 'levels 3001 to 6000 at which "middle d over a at most 0.21" and "the bite lies in row 2" do not go together: %d of %d%s' % (len(dis), len(lev), (' (the first: %d)' % dis[0]) if dis else ''))
        multi = [a for a in lev if sum(1 for key in ('row2_t', 'row3_t', 'row4_t') if L4[a][key] >= 0) != 1]; line(11, not multi, 'bars of 3001 to 6000 columns with other than one winning first bite: %d%s' % (len(multi), (' (the first: %d)' % multi[0]) if multi else ''))
        m3 = [m(a) for a in lev if L4[a]['row3_t'] >= 0]; m4 = [m(a) for a in lev if L4[a]['row4_t'] >= 0]; d = mean(m4) - mean(m3); line(12, abs(d) < 0.001, 'mean middle d over a at row-4 levels less that at row-3 levels: %+.5f' % d)
        sh = [100 * sum(1 for a in lev if L4[a][key] >= 0) / len(lev) for key in ('row2_t', 'row3_t', 'row4_t')]
        line(13, 43.6 <= sh[0] <= 44.1, 'share of the bars of 3001 to 6000 columns whose bite lies in row 2: %.2f of 100' % sh[0]); line(14, 36.5 <= sh[1] <= 38.5, 'in row 3: %.2f of 100' % sh[1]); line(15, 17.8 <= sh[2] <= 19.6, 'in row 4: %.2f of 100' % sh[2])
        loc = [1 / slope([(a, L4[a]['row3_t']) for a in range(lo, hi + 1) if L4[a]['row3_t'] >= 0]) for lo, hi in ((3001, 4000), (4001, 5000), (5001, 6000))]
        line(16, all(0.578 <= x <= 0.590 for x in loc), 'row 3: t over a by the slope of a on t within 3001-4000, 4001-5000, 5001-6000: %s' % ', '.join('%.5f' % x for x in loc))
        hm = mean([m(a) for a in range(5001, 6001) if L4[a]['row2_t'] < 0]); line(17, hm > 0.2500, 'mean middle d over a at the HIGH levels of 5001 to 6000: %.5f' % hm)
    return sorted(out)
def summary(out):
    held = sum(1 for k, ok, w in out if ok is True); failed = sum(1 for k, ok, w in out if ok is False); void = sum(1 for k, ok, w in out if ok is None)
    dec = [(k, ok) for k, ok, w in out if ok is not None]; s = 'scored %d lines; held %d, failed %d, void %d' % (len(out), held, failed, void)
    if dec:
        br = mean([(ODDS[k] - (1.0 if ok else 0.0)) ** 2 for k, ok in dec]); mo = mean([ODDS[k] for k, ok in dec])
        s += '\nBrier score of the sealed odds: %.3f; of one half on every line: %.3f; of the mean of my odds (%.3f) on every line: %.3f' % (br, 0.25, mo, mean([(mo - (1.0 if ok else 0.0)) ** 2 for k, ok in dec]))
    return s
if __name__ == '__main__':
    out = score(read(sys.argv[1]), read(sys.argv[2]), read(sys.argv[3]))
    for k, ok, w in out: print('%2d  %-6s (odds %.2f)  %s' % (k, 'VOID' if ok is None else ('HELD' if ok else 'FAILED'), ODDS[k], w))
    print(summary(out))
