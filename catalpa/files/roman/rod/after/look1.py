# After the scoring of the rod sheet: the figures of the checker's nineteenth report that the page will use, counted again by me.  Not sealed; no expectation written
# (I had read the report).  Roads only.
import sys, os, math, collections
import numpy as np
RM = os.path.expanduser('~/roman/'); sys.path.insert(0, RM + 'rod'); import score_rod as SRD, score_rod_run as RUN
M, S = SRD.M, SRD.S; ROD = SRD.ROD
C = {c: SRD.cells(c) for c in ('poland', 'denmark', 'germany')}
def ride_count(x, y, b, L, T, near, tol=0.12):
    """the rides counted one by one: strips of 10 m across the arm at bearing T; a ride is a strip (with its two neighbours) holding 1.5 km of road or more along the arm and more
    than any strip within 100 m; the rides' places against their count along a ladder of the spacing `near`; a straight line through them: (spacing, standard error, rides used)"""
    d = np.abs((b - T + 90.0) % 180.0 - 90.0); m = d <= M.TOL; t = math.radians(T); u = x[m] * math.cos(t) - y[m] * math.sin(t); lo = u.min(); nb = int((u.max() - lo) / 10.0) + 1
    h = np.bincount(((u - lo) / 10.0).astype(int), weights=L[m], minlength=nb); h3 = np.convolve(h, np.ones(3), 'same'); pk = [i for i in range(nb) if h3[i] >= 1500.0 and h3[i] == h3[max(0, i - 10):i + 11].max()]
    if len(pk) < 5: return float('nan'), float('nan'), len(pk)
    pos = np.array([np.average(lo + (np.arange(i - 1, i + 2) + 0.5) * 10.0, weights=h[i - 1:i + 2]) for i in pk if 0 < i < nb - 1]); n = np.round((pos - pos[0]) / near); r = (pos - pos[0]) / near - n; ok = np.abs(r) <= tol
    if ok.sum() < 5: return float('nan'), float('nan'), int(ok.sum())
    A = np.vstack([n[ok], np.ones(ok.sum())]).T; sol, res, rk, sv = np.linalg.lstsq(A, pos[ok], rcond=None); fit = A @ sol; se = math.sqrt(((pos[ok] - fit) ** 2).sum() / max(ok.sum() - 2, 1) / ((n[ok] - n[ok].mean()) ** 2).sum()); return float(sol[0]), float(se), int(ok.sum())
# a. the forest by Kleve: the other arm searched lower down; tracks and paths alone
z = RUN.cut('germany', {'reichswald': (5.95, 51.71, 6.10, 51.79)})['reichswald']; lat, lon, b, L, kd = z; x, y = M.xy(lat, lon, 51.75, 6.025); R, rho, tot = M.SR.grain(np.bincount(b.astype(int) % 180, weights=L, minlength=180)); tn = float(S.fold45(-rho))
for nm, mk in (('all roads', np.ones(len(L), bool)), ('tracks and paths alone', kd == 3)):
    a1 = SRD.best(x[mk], y[mk], b[mk], L[mk], tn % 180.0, 300.0, 500.0); a2 = SRD.best(x[mk], y[mk], b[mk], L[mk], (tn + 90.0) % 180.0, 700.0, 800.0); a3 = SRD.best(x[mk], y[mk], b[mk], L[mk], tn % 180.0, 700.0, 800.0)
    print(f'a. the Kleve box, {nm} ({L[mk].sum() / 1000:.0f} km): along the arm nearest north, searched from 300 to 500 m: {a1[1]:.1f} m (evenness {a1[0]:.2f}); from 700 to 800 m: {a3[1]:.1f} ({a3[0]:.2f}); along the arm nearest east, from 700 to 800 m: {a2[1]:.1f} m ({a2[0]:.2f})')
rc = ride_count(x, y, b, L, SRD.best(x, y, b, L, tn % 180.0, 300.0, 500.0)[2], 379.8); print(f'   its rides along the arm nearest north counted one by one: {rc[0]:.2f} m apart (standard error {rc[1]:.2f}; {rc[2]} rides); in Prussian rods of {ROD:.4f} m: {rc[0] / ROD:.1f} for the half')
# b. every rod cell again: the long way and the half, cell by cell
Z = {}; long_, half = [], []
for c in C:
    zz = RUN.cut(c, {f'{c}-{k[0]}-{k[1]}': (k[1] / 10.0, k[0] / 10.0, k[1] / 10.0 + 0.1, k[0] / 10.0 + 0.1) for k in C[c]})
    for k, v in sorted(C[c].items()):
        x, y, b, L, kd = SRD.one_cell(zz[f'{c}-{k[0]}-{k[1]}'], k, v['tn']); Z[(c, k)] = (x, y, b, L, kd)
        for arm in 'en':
            T = (v['tn'] + (90.0 if arm == 'e' else 0.0)) % 180.0
            if arm in v['arms']:
                A, Sp, Tb, m = SRD.best(x, y, b, L, T, 700.0, 800.0); tr = float(L[m][kd[m] == 3].sum() / L[m].sum()); long_.append((c, k, arm, A, Sp, tr, float(L[m].sum()) / 1000.0))
            elif v['kind'] == 'one':
                A, Sp, Tb, m = SRD.best(x, y, b, L, T, 300.0, 500.0); half.append((c, k, arm, A, Sp, Tb))
for c in C:
    q = [v for v in long_ if v[0] == c]; sp = np.array([v[4] for v in q]); cl = np.array([v[4] for v in q if v[3] >= 0.9])
    print(f'b. {c}: the {len(q)} arms found in the band read {sp.min():.1f} to {sp.max():.1f} m, middle {np.median(sp):.1f}' + (f'; the {len(cl)} with an evenness of 0.9 or more, {cl.min():.1f} to {cl.max():.1f}, middle {np.median(cl):.1f}' if len(cl) else '; none with an evenness of 0.9 or more') + f'; largest evenness {max(v[3] for v in q):.2f}; arms that are mostly tracks and paths: {sum(1 for v in q if v[5] > 0.5)}; least road along an arm {min(v[6] for v in q):.0f} km')
h = np.array([v[4] for v in half]); near = h[(h >= 360) & (h <= 395)]; clean = sorted(v[4] for v in half if v[3] >= 0.9 and 360 <= v[4] <= 395)
print(f'   the other arm: all {len(near)} tops between 360 and 395 m: mean {near.mean():.1f}, middle {np.median(near):.2f}; the {int(((h >= 370) & (h <= 383)).sum())} between 370 and 383: mean {h[(h >= 370) & (h <= 383)].mean():.1f}; the {len(clean)} with an evenness of 0.9 or more: ' + ' '.join(f'{v:.1f}' for v in clean) + f' (in rods: {clean[0] / ROD:.1f} to {clean[-1] / ROD:.1f})')
print('   Germany\'s six cells: ' + '; '.join(f'{k[0] / 10:.1f}/{k[1] / 10:.1f} long way {[v[4] for v in long_ if v[0] == "germany" and v[1] == k][0]:.1f} (tracks {[v[5] for v in long_ if v[0] == "germany" and v[1] == k][0]:.2f}), other arm {[v[4] for v in half if v[0] == "germany" and v[1] == k][0]:.1f} (evenness {[v[3] for v in half if v[0] == "germany" and v[1] == k][0]:.2f})' for k in sorted(C['germany'])))
# c. the rides counted one by one in the cleanest cells
print('c. the rides counted one by one, beside the finder:')
for c, k in (('germany', (521, 137)), ('poland', (513, 151)), ('poland', (518, 159)), ('poland', (536, 143)), ('poland', (534, 148))):
    x, y, b, L, kd = Z[(c, k)]; v = [q for q in half if q[0] == c and q[1] == k][0]; rc = ride_count(x, y, b, L, v[5], v[4]); print(f'   {c} {k[0] / 10:.1f}/{k[1] / 10:.1f}, the half: finder {v[4]:.1f} m; counted {rc[0]:.2f} (standard error {rc[1]:.2f}; {rc[2]} rides); in rods {rc[0] / ROD:.2f}')
# d. made-up rides of the legal length laid into real Polish cells that have no rod grid
zp = np.load(RM + 'work/plant-poland.npz'); la, lo, b_, L_ = zp['lat'], zp['lon'], zp['b'].astype(float), zp['L'].astype(float); fk = M.field_key(la, lo); keys = [k for k in np.unique(fk).tolist() if L_[fk == k].sum() >= 200000.0]; rng = np.random.default_rng(20261206); keys = [keys[i] for i in rng.permutation(len(keys))[:20]]
for keep, wander in ((0.8, 0.0), (0.5, 8.0)):
    g1, g2 = [], []
    for k in keys:
        m = fk == k; la0, lo0 = M.corner(k); x, y = M.xy(la[m], lo[m], la0 + 0.05, lo0 + 0.05); T = rng.uniform(-45, 45); X, Y, B, LL = [x], [y], [b_[m]], [L_[m]]
        for Ta, Sp in ((T, SRD.U200), (T + 90.0, SRD.U100)):
            t = math.radians(Ta); r = 7000.0
            for u0 in np.arange(-r + rng.uniform(0, Sp), r, Sp):
                for s0 in np.arange(-r, r, 753.25):
                    if rng.random() >= keep: continue
                    s = np.arange(s0, s0 + 753.25, 25.0) + 12.5; u = u0 + (rng.normal(0, wander) if wander else 0.0); xx = u * math.cos(t) + s * math.sin(t); yy = -u * math.sin(t) + s * math.cos(t); mm = (np.abs(xx) <= np.abs(x).max()) & (np.abs(yy) <= np.abs(y).max())
                    if mm.any(): X.append(xx[mm]); Y.append(yy[mm]); B.append(np.full(int(mm.sum()), Ta % 180.0)); LL.append(np.full(int(mm.sum()), 25.0))
        xa, ya, ba, lla = [np.concatenate(v) for v in (X, Y, B, LL)]; a1 = SRD.best(xa, ya, ba, lla, T % 180.0, 700.0, 800.0); a2 = SRD.best(xa, ya, ba, lla, (T + 90.0) % 180.0, 300.0, 500.0)
        if a1[1] == a1[1] and abs(a1[1] - SRD.U200) < 15: g1.append(a1[1])
        if a2[1] == a2[1] and abs(a2[1] - SRD.U100) < 8: g2.append(a2[1])
    print(f'd. made-up rides of {SRD.U200:.2f} and {SRD.U100:.2f} m laid into {len(keys)} real Polish cells, {keep:.1f} of their stretches surviving' + (f', wandering {wander:.0f} m' if wander else '') + f': read back as {np.mean(g1):.2f} m (s.d. {np.std(g1):.2f}; {len(g1)} cells) and {np.mean(g2):.2f} (s.d. {np.std(g2):.2f}; {len(g2)} cells)')
