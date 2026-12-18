#!/usr/bin/env python3
"""looks.py: the looks that the sealed sheet named, made after the run with the sealed program's own functions (nothing here is a counted line).
   1. the stations' table with height and years;  2. the hit rates stretch by stretch;  3. the 61 placings by rain and by warmth, for all
   stations, the south and the north (written to after/out/placings.tsv for the page's picture);  4. Oxford's figures beside (from out/pilot.out);
   5. the seven weeks split in two (8 to 31 July; 1 to 25 August);  6. how far the stations share their lean and their hits (as if how many
   stood alone);  7. my own choices, each moved once (a wet day at 2.0 mm; the rule of 60 years at 100; neighbours of 10 and of 20 years for
   warmth; the south below 49.6 N).
usage: looks.py check   the same looks on a made-up record of 30 stations whose summers lean together (planted lean +0.357; hit rates with endless
                        years: rain 54.9, warmth 58.6; nothing differs between south and north, between the two halves' ties but by their lengths)
       looks.py real    the German records"""
import os, sys, re
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw2
H = os.path.expanduser; OUT = H('~/swithin2/after/out/')

def hits(R, T, used, thr=1.0, gap=0, alen=None, deals=2000, seed=91):
    old = sw2.ALEN
    if alen: sw2.ALEN = alen
    try: cl = [sw2.period_classes(R[s], T[s], thr, 6, 27, gap) for s in used]
    finally: sw2.ALEN = old
    r = sw2.deal(np.array([c[0] for c in cl]), np.array([c[1] for c in cl]), deals, seed); w = sw2.deal(np.array([c[2] for c in cl]), np.array([c[3] for c in cl]), deals, seed + 1)
    return cl, r, w
def looks(R, T, lat, names, height, P, draws=400, deals=2000, tag='real'):
    ns = len(R); fl = [sw2.wet(R[s], 1.0) for s in range(ns)]; TS = [sw2.tables(f, sw2.SUMMER) for f in fl]; k77 = list(sw2.SUMMER).index(sw2.DAYS.index((7, 7)))
    n77 = np.array([int(np.sum(~np.isnan(t[0][:, k77]))) for t in TS]); used = np.where(n77 >= 60)[0]; allk = np.arange(len(used))
    south = np.array([k for k, s in enumerate(used) if lat[s] < sw2.SOUTH], int); north = np.array([k for k, s in enumerate(used) if lat[s] >= sw2.NORTH], int)
    b, d = sw2.lean([TS[s] for s in used], sw2.E29, draws, 2026); cl, hr, hw = hits(R, T, used, deals=deals)
    P('1. THE STATIONS (lat, height in m, years with 7 July\'s window; lean of days 11 to 40 with its own give or take; hit rate by rain, by warmth)')
    for k, s in enumerate(used):
        r1 = sw2.rng_of(b[k, 1], d[:, k, 1]); P('     %-28s %5.2f %5d %4d   %+.3f (%.3f)%s   %5.1f  %5.1f' % (names[s][:28], lat[s], height[s], n77[s], r1['v'], r1['half'], ' clear' if r1['clear'] else '      ', 100 * hr[0][k], 100 * hw[0][k]))
    one = [sw2.rng_of(b[k, 1], d[:, k, 1]) for k in range(len(used))]; P('     stations whose own lean is clear of nought: %d above, %d below, of %d; the stations\' own give or take: %.3f to %.3f, the middle one %.3f' % (sum(r['clear'] and r['v'] > 0 for r in one), sum(r['clear'] and r['v'] < 0 for r in one), len(one), min(r['half'] for r in one), max(r['half'] for r in one), np.median([r['half'] for r in one])))
    S, NS = sw2.stretch(sw2.E29)
    P('2. THE HIT RATES STRETCH BY STRETCH (all stations\' years together: hits of years classed)')
    for kind, j in (('rain', 0), ('warmth', 2)):
        cE = np.array([c[j] for c in cl]); cA = np.array([c[j + 1] for c in cl]); v = (cE != 0) & (cA != 0); h = (cE == cA) & v
        P('     %-6s ' % kind + '; '.join('%d: %.1f (%d of %d)' % (sw2.E29[s], 100 * h[:, S == s].sum() / max(1, v[:, S == s].sum()), h[:, S == s].sum(), v[:, S == s].sum()) for s in range(NS)))
    P('3. THE 61 PLACINGS (hit rates in 100; the Seven Sleepers\' placing is the 27th, beginning 27 June)')
    rows = ['start\train_all\twarm_all\train_south\twarm_south\train_north\twarm_north']; cols = []
    for name, ix in (('all', allk), ('south', south), ('north', north)):
        pl = sw2.placings(R[used[ix]], T[used[ix]], 1.0); cols.append(pl)
        for j, kind in ((0, 'rain'), (1, 'warmth')):
            P('     %-5s %-6s from %.1f to %.1f, the middle one %.1f; the Seven Sleepers\' %.1f, number %d of 61; the best placing begins %d/%d (%.1f)' % (name, kind, 100 * pl[:, j].min(), 100 * pl[:, j].max(), 100 * np.median(pl[:, j]), 100 * pl[sw2.K27, j], 1 + int(np.sum(pl[:, j] > pl[sw2.K27, j])), sw2.PLACES[int(np.argmax(pl[:, j]))][1], sw2.PLACES[int(np.argmax(pl[:, j]))][0], 100 * pl[:, j].max()))
    for k, (m, dd) in enumerate(sw2.PLACES): rows.append('%d/%d\t' % (dd, m) + '\t'.join('%.4f\t%.4f' % (c[k, 0], c[k, 1]) for c in cols))
    open(OUT + 'placings-%s.tsv' % tag, 'w').write('\n'.join(rows) + '\n')
    P('5. THE SEVEN WEEKS SPLIT IN TWO (all stations; chance 50)')
    for name, gap, alen in (('8 to 31 July (24 days)', 0, 24), ('1 to 25 August (25 days)', 24, None)):
        _, r, w = hits(R, T, used, gap=gap, alen=alen, deals=deals, seed=95)
        P('     %-26s rain: %s' % (name, sw2.tellh(sw2.rate_of(r[0], r[2], allk)))); P('     %-26s warmth: %s' % (name, sw2.tellh(sw2.rate_of(w[0], w[2], allk))))
    P('6. HOW FAR THE STATIONS SHARE ("as if how many stood alone": the mean square of one station\'s give or take over the square of the group\'s)')
    hs = np.array([r['half'] for r in one]); pooled = sw2.rng_of(b[:, 1].mean(), d[:, :, 1].mean(1)); c = np.corrcoef(d[:, :, 1].T); iu = np.triu_indices(len(used), 1)
    P('     the lean: one station\'s give or take %.3f (the root of the mean square); the pooled figure\'s %.3f; so the %d count as if %.1f stood alone; the stations\' figures go together from draw to draw by %.2f on average (from %.2f to %.2f)' % (np.sqrt(np.mean(hs ** 2)), pooled['half'], len(used), np.mean(hs ** 2) / pooled['half'] ** 2, c[iu].mean(), c[iu].min(), c[iu].max()))
    for kind, x in (('rain', hr), ('warmth', hw)):
        sh = np.array([sw2.rate_of(x[0], x[2], np.array([k]))['half'] for k in range(len(used))]); ph = sw2.rate_of(x[0], x[2], allk)['half']
        P('     the hit rate by %s: one station\'s give or take %.1f in 100; all stations\' %.1f; as if %.1f stood alone' % (kind, 100 * np.sqrt(np.mean(sh ** 2)), 100 * ph, np.mean(sh ** 2) / ph ** 2))
    P('7. MY OWN CHOICES, EACH MOVED ONCE')
    T2 = [sw2.tables(sw2.wet(R[s], 2.0), sw2.SUMMER) for s in used]; b2, d2 = sw2.lean(T2, sw2.E29, draws, 2026); P('     a wet day at 2.0 mm: the lean of days 11 to 40: ' + sw2.tellr(sw2.rng_of(b2[:, 1].mean(), d2[:, :, 1].mean(1))))
    cl2 = [sw2.period_classes(R[s], T[s], 2.0, 6, 27) for s in used]; r2 = sw2.deal(np.array([c_[0] for c_ in cl2]), np.array([c_[1] for c_ in cl2]), deals, 96); P('     a wet day at 2.0 mm: the rain hit rate, all stations: ' + sw2.tellh(sw2.rate_of(r2[0], r2[2], allk)))
    long_ = np.array([k for k, s in enumerate(used) if n77[s] >= 100], int)
    P('     the rule of 100 years (%d stations): the lean ' % len(long_) + sw2.tellr(sw2.rng_of(b[long_, 1].mean(), d[:, long_, 1].mean(1)))); P('       rain hit rate: ' + sw2.tellh(sw2.rate_of(hr[0], hr[2], long_))); P('       warmth hit rate: ' + sw2.tellh(sw2.rate_of(hw[0], hw[2], long_)))
    orig = sw2.anomaly
    for span in (10, 20):
        sw2.anomaly = lambda v, span=span: orig(v, span)
        try: _, _, w = hits(R, T, used, deals=deals, seed=97)
        finally: sw2.anomaly = orig
        P('     warmth against neighbours of %d years: all stations %s' % (span, sw2.tellh(sw2.rate_of(w[0], w[2], allk)))); P('       the south: %s' % sw2.tellh(sw2.rate_of(w[0], w[2], south)))
    s2 = np.array([k for k, s in enumerate(used) if lat[s] < 49.6], int)
    P('     the south below 49.6 N (%d stations): the lean %+.3f; rain hit rate %s' % (len(s2), b[s2, 1].mean(), sw2.tellh(sw2.rate_of(hr[0], hr[2], s2)))); P('       warmth hit rate: %s' % sw2.tellh(sw2.rate_of(hw[0], hw[2], s2)))

if __name__ == '__main__':
    mode = sys.argv[1]; out = []; P = out.append
    if mode == 'check':
        rng = np.random.default_rng(41); lat30 = np.array([47.8, 48.0, 49.0, 49.0, 49.5, 49.5, 49.97, 49.99] + [50.4 + 0.13 * k for k in range(15)] + [52.5, 53.0, 53.5, 53.6, 53.7, 54.0, 54.4])
        R, T = sw2.made_up(rng, nst=30, r=0.3, sig=0.05, tpers=0.8, wanting=((3, 1882, 1935), (20, 1940, 1950)))
        P('looks.py check: a made-up record of 30 stations whose summers lean together (planted: lean +0.357; hit rates with endless years: rain 54.9, warmth 58.6; the year\'s chance is shared wholly and the days not at all)')
        looks(R, T, lat30, ['made-up %d' % k for k in range(30)], np.zeros(30, int), P, draws=100, deals=400, tag='check')
    else:
        assert sw2.sealed() and os.path.exists(H('~/swithin2/out/run.out')), 'the looks come after the sealed run'
        ids, st, R, T = sw2.load_all(); lat = np.array([st[s][1] for s in ids]); names = [st[s][0] for s in ids]; height = np.array([st[s][3] for s in ids])
        P('looks.py real: the looks the sheet named, on the German records (not counted lines)'); looks(R, T, lat, names, height, P)
        P('4. OXFORD BESIDE (out/pilot.out: the same sums, 1882 to 2025, one station)')
        for l in open(H('~/swithin2/out/pilot.out')).read().split('\n'):
            if re.search(r'days 11 to 40: |days 1 to 10: |RAIN, the 49 days, all|WARMTH, the 49 days, all|placings', l): P('   ' + l.strip())
    print('\n'.join(out))
