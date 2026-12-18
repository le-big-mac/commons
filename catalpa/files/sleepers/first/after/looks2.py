#!/usr/bin/env python3
"""looks2.py: looks made AFTER the checker's report 128, to make its chief figures again with my own sums before I use them.  None was named in the
sealed sheet; all were chosen knowing the run.  They are told as looks.
   a. L1 and the lot: the pooled lean's range with 8,000 draws of the years (20 lots of 400), and how many of the 20 lots call it clear.
   b. The 61 placings taken together, under the deals (one deal of the years for all stations AND all placings, so that the placings overlap in the
      deals as they do in the record): the mean of the 61 rates, the best of the 61, the mean of the placings that begin from 1 to 19 July, of those
      that begin in June, July's less June's; for each, the share of 2,000 deals that reach the record's figure.  By rain and by warmth; all stations,
      the south, the north; with the 49 days and with ten days left out.
   c. The same figures with the years drawn again (400 draws, one draw for all stations and placings): their middle 95 in 100.
usage: looks2.py check   a made-up record of 30 stations with nothing in it (no lean, no spells; warmth with its day-to-day memory only)
       looks2.py real"""
import os, sys
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_v] = '1'
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser('~/swithin2/src'))
import numpy as np, sw2
H = os.path.expanduser
JUL = np.arange(sw2.PLACES.index((7, 1)), sw2.PLACES.index((7, 19)) + 1); JUN = np.arange(0, sw2.PLACES.index((6, 30)) + 1)
def stats(r):      # r: the 61 rates of a group
    return np.array([np.nanmean(r), np.nanmax(r), np.nanmean(r[JUL]), np.nanmean(r[JUN]), np.nanmean(r[JUL]) - np.nanmean(r[JUN]), r[sw2.K27]])
NAMES = ['the mean of the 61', 'the best of the 61', 'placings beginning 1 to 19 July', 'placings beginning in June', 'July\'s less June\'s', 'the Seven Sleepers\' placing']
def grate(cE, cA, ix, w=None):
    """the group's rate at each placing: cE, cA are (61, stations, years)"""
    v = (cE != 0) & (cA != 0); h = (cE == cA) & v; keep = v.sum(2) >= 30
    if w is None: n = v.sum(2); k = h.sum(2)
    else: n = (v * w[None, None, :]).sum(2); k = (h * w[None, None, :]).sum(2)
    with np.errstate(invalid='ignore', divide='ignore'): r = np.where(keep & (n > 0), k / np.maximum(n, 1e-9), np.nan)
    with np.errstate(invalid='ignore'): return np.nanmean(r[:, ix], axis=1)
def placings_look(R, T, used, groups, P, deals=2000, draws=400, seed=128):
    S, NS = sw2.stretch(sw2.E29); gs = [np.where(S == s)[0] for s in range(NS)]
    for gap, word in ((0, 'the 49 days'), (sw2.GAP, 'ten days left out')):
        C = [[sw2.period_classes(R[s], T[s], 1.0, m, d, gap) for s in used] for (m, d) in sw2.PLACES]
        for kind, j in (('RAIN', 0), ('WARMTH', 2)):
            cE = np.array([[c[j] for c in row] for row in C], dtype=np.int8); cA = np.array([[c[j + 1] for c in row] for row in C], dtype=np.int8); rng = np.random.default_rng(seed + j + gap)
            base = {g: stats(grate(cE, cA, ix)) for g, ix in groups}; dl = {g: np.empty((deals, 6)) for g, _ in groups}; dr = {g: np.empty((draws, 6)) for g, _ in groups}
            for k in range(deals):
                p = np.arange(sw2.NY)
                for g_ in gs: p[g_] = g_[rng.permutation(len(g_))]
                cEp = cE[:, :, p]
                for g, ix in groups: dl[g][k] = stats(grate(cEp, cA, ix))
            for k in range(draws):
                w = sw2.draw_years(rng, S, NS)
                for g, ix in groups: dr[g][k] = stats(grate(cE, cA, ix, w))
            for g, ix in groups:
                P('   %s, %s, %s stations:' % (kind, word, g))
                for i, nm in enumerate(NAMES):
                    q = np.percentile(dl[g][:, i], [2.5, 50, 97.5]); qd = np.percentile(dr[g][:, i], [2.5, 97.5]); share = float(np.mean(dl[g][:, i] >= base[g][i]))
                    P('     %-32s %+6.1f  | the deals: middle %+.1f, 95 in 100 from %+.1f to %+.1f; share of deals as high %.4f | the years drawn again: %+.1f to %+.1f' % (nm + ':', 100 * base[g][i], 100 * q[1], 100 * q[0], 100 * q[2], share, 100 * qd[0], 100 * qd[1]))
def lot_look(R, used, P, lots=20, seed=1280):
    TS = [sw2.tables(sw2.wet(R[s], 1.0), sw2.SUMMER) for s in used]; b, d = sw2.lean(TS, sw2.E29, 400 * lots, seed); pooled = d[:, :, 1].mean(1); v = b[:, 1].mean()
    q = np.percentile(pooled, [2.5, 97.5]); clear = [np.percentile(pooled[k * 400:(k + 1) * 400], 2.5) > 0 for k in range(lots)]; lows = [np.percentile(pooled[k * 400:(k + 1) * 400], 2.5) for k in range(lots)]
    P('a. L1 AND THE LOT: the pooled lean %+.4f; with %d draws the middle 95 in 100 runs from %+.4f to %+.4f; the spread of the draws %.4f (the figure stands %.2f of them from nought); the share of draws at or below nought %.4f' % (v, 400 * lots, q[0], q[1], pooled.std(ddof=1), v / pooled.std(ddof=1), np.mean(pooled <= 0)))
    P('   in lots of 400 draws: the lower mark from %+.4f to %+.4f; called clear in %d of the %d lots' % (min(lows), max(lows), sum(clear), lots))
if __name__ == '__main__':
    mode = sys.argv[1]; out = []; P = out.append
    if mode == 'check':
        rng = np.random.default_rng(128); lat = np.array([47.8, 48.0, 49.0, 49.0, 49.5, 49.5, 49.97, 49.99] + [50.4 + 0.13 * k for k in range(15)] + [52.5, 53.0, 53.5, 53.6, 53.7, 54.0, 54.4])
        R, T = sw2.made_up(rng, nst=30, r=0.0); used = np.arange(30); P('looks2.py check: a made-up record of 30 stations with nothing in it (expected: every share of deals middling, every rate near 50 by rain; by warmth a little above 50 with the 49 days, from the day-to-day memory)')
        lot_look(R, used, P, lots=4); P('b, c. THE PLACINGS TAKEN TOGETHER'); placings_look(R, T, used, [('all', used), ('south', np.where(lat < 50)[0])], P, deals=300, draws=100)
    else:
        assert sw2.sealed() and os.path.exists(H('~/swithin2/out/run.out')); ids, st, R, T = sw2.load_all(); lat = np.array([st[s][1] for s in ids])
        fl = [sw2.wet(R[s], 1.0) for s in range(len(ids))]; k77 = list(sw2.SUMMER).index(sw2.DAYS.index((7, 7))); n77 = np.array([int(np.sum(~np.isnan(sw2.tables(f, sw2.SUMMER)[0][:, k77]))) for f in fl]); used = np.where(n77 >= 60)[0]
        la = lat[used]; P('looks2.py real: looks made after the checker\'s report 128 (not named in the sheet; chosen knowing the run)'); lot_look(R, used, P)
        P('b, c. THE 61 PLACINGS TAKEN TOGETHER (rates in 100)'); placings_look(R[used], T[used], np.arange(len(used)), [('all', np.arange(len(used))), ('south', np.where(la < sw2.SOUTH)[0]), ('north', np.where(la >= sw2.NORTH)[0])], P)
    print('\n'.join(out))
