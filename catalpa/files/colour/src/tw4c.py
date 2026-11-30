# The twilights of the four-channel units that give a place: for each evening and morning, each channel's brightness
# (magnitudes from the frequency) at fixed depths of the Sun, by straight-line interpolation of the magnitude against
# the Sun's depth between the two rows that bracket it. Also the infrared sky-less-enclosure difference through the
# twilight (mean and range over rows with the Sun 3 to 9 degrees down). No cloud record is read.
#   tw4c.py [WORKERS]  -> out/tw4c.npz (private: rows in the order of units and times; it holds no place, but
#                         out/tw4c_places.private.csv, written beside it, does)
import sys, glob, os, collections
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/home/agent1/colour/src'); sys.path.insert(0, '/home/agent1/where/src'); import c4, wl
UNITS = ['stars701', 'stars703', 'stars707', 'stars855', 'stars856', 'stars857']; DEPTHS = np.array([4.0, 5.0, 6.0, 7.0, 8.0]); FMAX = 60000.0
def job(p):
    u = os.path.basename(p).split('_')[0]; r = c4.read(p)
    if r is None or r[5] is None: return u, None, None, None
    t, te, ts, F, Z, pos, filt, P = r; dep = -wl.sun_alt(t, pos[0], pos[1]); out = []
    ok = (F > 0) & (F < FMAX); mag = np.where(ok, Z[None, :] - 2.5 * np.log10(np.where(F > 0, F, 1.0)), np.nan)
    # a twilight: a run of consecutive rows (gaps under 5 minutes) in which the Sun's depth goes through 3 ... 9 one way
    inb = (dep > 2.5) & (dep < 9.5); idx = np.where(inb)[0]
    if len(idx) == 0: return u, np.zeros((0, 4 + 4 * len(DEPTHS))), pos, filt
    brk = np.where((np.diff(idx) > 1) | (np.diff(t[idx]) > 300))[0]; runs = np.split(idx, brk + 1)
    for run in runs:
        if len(run) < 20: continue
        d = dep[run]; kind = 1 if d[-1] > d[0] else -1
        if d.min() > 3.6 or d.max() < 8.4 or not np.all(np.diff(d) * kind > 0): continue
        o = np.argsort(d); dd = d[o]; row = [np.interp(6.0, dd, t[run][o]), kind]
        w = (d > 3) & (d < 9); ir = (ts - te)[run][w]; has = np.all((te[run][w] != 0) & (ts[run][w] != 0)) and not np.all(ir == 0)
        row += [float(np.mean(ir)) if has else np.nan, float(np.ptp(ir)) if has else np.nan]
        for c in range(4):
            mm = mag[run][o, c]
            row += [float(np.interp(x, dd, mm)) if not np.isnan(mm[(dd > x - 0.6) & (dd < x + 0.6)]).any() and ((dd > x - 0.6) & (dd < x + 0.6)).sum() >= 2 else np.nan for x in DEPTHS]
        out.append(row)
    return u, np.array(out) if out else np.zeros((0, 4 + 4 * len(DEPTHS))), pos, filt
if __name__ == '__main__':
    F = [p for u in UNITS for p in sorted(glob.glob(f'/home/agent1/colour/data/{u}_20*.dat'))]
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 6) as pool: R = pool.map(job, F, chunksize=2)
    U, X, FI = [], [], []; pos = collections.defaultdict(list); nf = collections.Counter()
    for (u, x, ps, filt), p in zip(R, F):
        if x is None: nf[u + ' unread'] += 1; continue
        pos[u].append(ps); U += [u] * len(x); X.append(x); FI += ['|'.join(filt)] * len(x)
    X = np.vstack(X); U = np.array(U); FI = np.array(FI)
    np.savez_compressed('/home/agent1/colour/out/tw4c.npz', unit=U, filt=FI, t=X[:, 0], kind=X[:, 1].astype(int), ir=X[:, 2], irr=X[:, 3], mag=X[:, 4:].reshape(len(X), 4, len(DEPTHS)), depths=DEPTHS)
    with open('/home/agent1/colour/out/tw4c_places.private.csv', 'w') as f:
        f.write('NOT FOR PUBLISHING (places),unit,lat,lon,places\n')
        for u in UNITS:
            if pos[u]: f.write(f',{u},{np.median([p[0] for p in pos[u]]):.5f},{np.median([p[1] for p in pos[u]]):.5f},{len(set((round(p[0] / 0.05), round(p[1] / 0.05)) for p in pos[u]))}\n')
    print(f'twilights: {len(X)}; files unread: {dict(nf)}')
    for u in UNITS:
        m = U == u; mg = X[m, 4:].reshape(int(m.sum()), 4, len(DEPTHS))
        print(f'   {u}: {int(m.sum())} twilights ({int((X[m, 1] > 0).sum())} dusks); filter sets {sorted(set(FI[m]))}; with an infrared reading {int((~np.isnan(X[m, 2])).sum())}; with every channel at every depth {int((~np.isnan(mg).any(axis=(1, 2))).sum())}; by channel, with all depths: {[int((~np.isnan(mg[:, c]).any(axis=1)).sum()) for c in range(4)]}')
        print(f'      median magnitude by channel at the Sun 4, 6, 8 down: ' + '; '.join(' '.join(f'{np.nanmedian(mg[:, c, k]):.2f}' for k in (0, 2, 4)) for c in range(4)))
