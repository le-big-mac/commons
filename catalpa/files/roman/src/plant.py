# Make up the thing looked for: a worn Roman grid laid into the real roads of fields that never had one, and count how often the rule for a Roman field finds it.
#   plant.py SEGS.npz      (roads only; no church is read)
# The made-up grid: lines 710.4 m apart both ways at a bearing drawn anyhow between -45 and 45 degrees, through the whole field; of every line each stretch of 710.4 m between
# two crossings survives as a road with chance KEEP, wandering 8 m (one draw to a stretch); the field's real roads stay.
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import module as M
BAND, AMIN, KMMIN, RMIN = (700.0, 720.0), 0.5, 40.0, 0.35
def flag(R, e, n):
    ein = BAND[0] <= e[1] <= BAND[1]; nin = BAND[0] <= n[1] <= BAND[1]
    if R < RMIN: return None
    if ein and nin: return 'both'
    if (ein and e[0] >= AMIN and e[3] >= KMMIN) or (nin and n[0] >= AMIN and n[3] >= KMMIN): return 'one'
    return None
def grid(rng, T, keep, half_x, half_y, S=710.4, step=25.0, wander=8.0):
    X, Y, B, L = [], [], [], []; r = math.hypot(half_x, half_y); off = rng.uniform(0, S, 2)
    for a, Ta in ((0, T), (1, T + 90.0)):
        t = math.radians(Ta); d = (math.sin(t), math.cos(t)); nrm = (math.cos(t), -math.sin(t))
        for u0 in np.arange(-r + off[a], r, S):
            for s0 in np.arange(-r + off[1 - a], r, S):
                if rng.random() >= keep: continue
                s = np.arange(s0, s0 + S, step) + step / 2; u = u0 + rng.normal(0, wander); x = u * nrm[0] + s * d[0]; y = u * nrm[1] + s * d[1]; m = (np.abs(x) <= half_x) & (np.abs(y) <= half_y)
                if m.any(): X.append(x[m]); Y.append(y[m]); B.append(np.full(int(m.sum()), Ta % 180.0)); L.append(np.full(int(m.sum()), step))
    cat = lambda v: np.concatenate(v) if v else np.zeros(0)
    return cat(X), cat(Y), cat(B), cat(L)
def run(path, nfield=60):
    z = np.load(path); lat, lon, b, L = z['lat'], z['lon'], z['b'].astype(float), z['L'].astype(float); fk = M.field_key(lat, lon); keys = [k for k in np.unique(fk).tolist() if L[fk == k].sum() >= 200000.0]
    rng = np.random.default_rng(20261206); keys = [keys[i] for i in rng.permutation(len(keys))[:nfield]]; print(f'{len(keys)} real fields with 200 km of road or more; the rule: cross strength {RMIN} or more and both arms in {BAND[0]:.0f} to {BAND[1]:.0f} m, or one arm with A {AMIN} or more and {KMMIN:.0f} km along it')
    base = 0
    for k in keys:
        m = fk == k; la0, lo0 = M.corner(k); x, y = M.xy(lat[m], lon[m], la0 + 0.05, lo0 + 0.05); R, rho, tot, e, n = M.field(x, y, b[m], L[m]); base += flag(R, e, n) is not None
    print(f'with nothing laid in: {base} of {len(keys)} flagged')
    for keep in (0.1, 0.2, 0.3, 0.5, 0.8):
        hit = collections.Counter(); errT = []; sp = []
        for k in keys:
            m = fk == k; la0, lo0 = M.corner(k); x, y = M.xy(lat[m], lon[m], la0 + 0.05, lo0 + 0.05); T = rng.uniform(-45, 45); gx, gy, gb, gl = grid(rng, T, keep, np.abs(x).max(), np.abs(y).max())
            R, rho, tot, e, n = M.field(np.concatenate([x, gx]), np.concatenate([y, gy]), np.concatenate([b[m], gb]), np.concatenate([L[m], gl])); f = flag(R, e, n); hit[f] += 1
            if f == 'both': errT.append(abs(((n[2] - T + 45) % 90) - 45)); sp += [e[1], n[1]]
        print(f'a grid of which {keep:.1f} of the stretches survive ({gl.sum() / 1000:.0f} km of made-up road in the last field, beside {L[m].sum() / 1000:.0f} km real): flagged by both arms {hit["both"]}, by one {hit["one"]}, not {hit[None]} of {len(keys)}' + (f'; where both, the bearing is found within {np.median(errT):.2f} degrees (middle) and the spacing at {np.mean(sp):.1f} m (mean; s.d. {np.std(sp):.1f})' if errT else ''))
import collections
if __name__ == '__main__': run(sys.argv[1])
