# Ordinary nights only (the storm's two nights are masked and never read): what the NETWORK's middle does.
# For each ordinary night: over the meters whose ordinary nights are dark (20.5 magnitudes or darker) or middling
# (19 to 20.5), north of 36 N, clear in the window: the middle of their MEAN excess (dull.py), how many meters, and the
# share of them with a MEAN of +0.10 or more. Also in two latitude bands. And, bin by bin, the middle over those meters of
# the excess in each quarter of an hour (the largest of those middles in the night).
import sys, csv
import numpy as np
sys.path.insert(0, '/home/agent1/aurora/src'); import dull
MONTH = dull.MONTH; U, B, N, M, ok, P, ORD = dull.U, dull.B, dull.N, dull.M, dull.ok, dull.P, dull.ORD
def night_stats(d, ref, units, lev):
    rows = []
    for u in units:
        r = dull.measures(u, d, ref)
        if r: rows.append((P[u][0], lev[u], r[0], r[1], r[3]))
    return np.array(rows)
if __name__ == '__main__':
    lev = {}
    for u in sorted(set(U)):
        q = (U == u) & ok & np.isin(N, ORD)
        if q.sum() >= 100: lev[u] = float(np.median(M[q]))
    units = [u for u in lev if P[u][0] >= 36 and lev[u] >= 19]; print(f'{MONTH}: meters north of 36 N with ordinary nights of 19 magnitudes or darker: {len(units)} ({sum(lev[u] >= 20.5 for u in units)} of them 20.5 or darker)')
    out = []
    for d in ORD:
        x = night_stats(d, [y for y in ORD if y != d], units, lev)
        if len(x) < 8: print(f'   night {d - dull.D0:+d}: only {len(x)} meters clear'); continue
        dk = x[:, 1] >= 20.5; south = x[:, 0] < 42; out.append(np.median(x[:, 3]))
        print(f'   night {d - dull.D0:+d} (evening, days from the storm\'s): meters {len(x)}; middle MEAN {np.median(x[:, 3]):+.3f}; dark only ({int(dk.sum())}) {np.median(x[dk, 3]) if dk.sum() else np.nan:+.3f}; 36 to 42 N ({int(south.sum())}) {np.median(x[south, 3]) if south.sum() else np.nan:+.3f}; 42 N and north ({int((~south).sum())}) {np.median(x[~south, 3]) if (~south).sum() else np.nan:+.3f}; share with MEAN +0.10 or more: {100 * np.mean(x[:, 3] >= 0.10):.0f} in 100; middle PEAK {np.median(x[:, 2]):+.3f}')
    out = np.array(out); print(f'the network\'s middle MEAN over {len(out)} ordinary nights: from {out.min():+.3f} to {out.max():+.3f}; spread (sd) {out.std():.3f}')
