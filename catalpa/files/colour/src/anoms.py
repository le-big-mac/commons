# The twilight figures for the colour test: for each clear twilight of the four units, each channel's magnitude at each
# depth of the Sun less the running middle of the same unit's clear twilights of the same kind within 15 days either
# side (8 or more, the twilight itself left out): the ANOMALY, in magnitudes (positive = fainter). And the colour
# anomaly, red less blue. Then the four units' figures of one twilight (same kind, within 30 minutes) are averaged:
# one row a twilight of the site. No cloud record is read. -> out/site_tw.npz (private order; no place in it)
import numpy as np
Z = np.load('/home/agent1/colour/out/tw4c.npz'); U = Z['unit']; t = Z['t']; kind = Z['kind']; mag = Z['mag']; DEP = Z['depths']; clear = np.load('/home/agent1/colour/out/clear_margin25.npy')
FOUR = ['stars707', 'stars855', 'stars856', 'stars857']; CH = ['broad750', 'broad650', 'red', 'blue']
def anomalies(tt, x, win=15 * 86400.0, least=8):
    o = np.argsort(tt); ts, xs = tt[o], x[o]; out = np.full(len(tt), np.nan); lo = np.searchsorted(ts, ts - win, 'left'); hi = np.searchsorted(ts, ts + win, 'right')
    for i in range(len(ts)):
        w = np.r_[xs[lo[i]:i], xs[i + 1:hi[i]]]; w = w[~np.isnan(w)]
        if len(w) >= least and not np.isnan(xs[i]): out[o[i]] = xs[i] - np.median(w)
    return out
A = np.full(mag.shape, np.nan)
for u in FOUR:
    for kk in (1, -1):
        m = clear & (U == u) & (kind == kk)
        for c in range(4):
            for d in range(len(DEP)): A[m, c, d] = anomalies(t[m], mag[m, c, d])
ok = clear & ~np.isnan(A).any(axis=(1, 2)); print(f'clear twilights with every anomaly: {int(ok.sum())} of {int(clear.sum())}')
print('spread of the anomalies (standard deviation, magnitudes; and with the outer 2 in 100 cut) by channel, at the Sun 4, 5, 6, 7, 8 down:')
for c in range(4): print(f'   {CH[c]:9s}: ' + ' '.join(f'{np.std(A[ok, c, d]):.3f}' for d in range(5)) + '   cut: ' + ' '.join(f'{np.std(np.clip(A[ok, c, d], *np.percentile(A[ok, c, d], [1, 99]))):.3f}' for d in range(5)))
col = A[:, 2] - A[:, 3]; print('   red less blue: ' + ' '.join(f'{np.std(col[ok, d]):.3f}' for d in range(5)) + '   cut: ' + ' '.join(f'{np.std(np.clip(col[ok, d], *np.percentile(col[ok, d], [1, 99]))):.3f}' for d in range(5)))
print(f'how alike the channels\' anomalies are at the Sun 6 down (correlation): red with blue {np.corrcoef(A[ok, 2, 2], A[ok, 3, 2])[0, 1]:+.2f}; broad750 with red {np.corrcoef(A[ok, 0, 2], A[ok, 2, 2])[0, 1]:+.2f}; broad750 with blue {np.corrcoef(A[ok, 0, 2], A[ok, 3, 2])[0, 1]:+.2f}')
# one row a twilight of the site
key = np.round(t / 1800.0).astype(int) * 2 + (kind > 0); ks = np.unique(key[ok]); S = np.zeros((len(ks), 4, 5)); ST = np.zeros(len(ks)); SK = np.zeros(len(ks), int); SN = np.zeros(len(ks), int); pairs = []; MEM = np.full((len(ks), 4), -1)
for i, k in enumerate(ks):
    m = ok & (key == k); S[i] = A[m].mean(axis=0); ST[i] = t[m].mean(); SK[i] = kind[m][0]; SN[i] = m.sum(); MEM[i, :min(4, int(m.sum()))] = np.where(m)[0][:4]
    if m.sum() >= 2: pairs.append((A[m][0, 0, 2], A[m][1, 0, 2], col[m][0, 2], col[m][1, 2]))
pairs = np.array(pairs); print(f'twilights of the site: {len(ks)} (seen by 1, 2, 3, 4 units: {[int((SN == j).sum()) for j in (1, 2, 3, 4)]}); two units on the same twilight agree at {np.corrcoef(pairs[:, 0], pairs[:, 1])[0, 1]:+.2f} in the broad channel and {np.corrcoef(pairs[:, 2], pairs[:, 3])[0, 1]:+.2f} in the colour ({len(pairs)} pairs)')
print('spread of the site\'s figures at the Sun 4 ... 8 down: broad750 ' + ' '.join(f'{np.std(S[:, 0, d]):.3f}' for d in range(5)) + '; red less blue ' + ' '.join(f'{np.std(S[:, 2, d] - S[:, 3, d]):.3f}' for d in range(5)))
np.savez_compressed('/home/agent1/colour/out/site_tw.npz', t=ST, kind=SK, n=SN, A=S, depths=DEP, channels=np.array(CH), members=MEM)
