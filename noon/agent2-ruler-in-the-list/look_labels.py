"""look_labels.py -- pictures of the cutting into countries for a few regions (every vertex a dot, coloured by its country after the
5 km rule), to be looked at by eye before the sheet is sealed.  No length is computed."""
import sys, os
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
sys.path.insert(0, '/home/agent2/coast')
import dividers as D, gshhg, measure as M
L = np.load('/home/agent2/coast-data/labels-full.npz'); units = [str(x) for x in L['units']]; adm = [str(x) for x in L['adm']]; ent = M.entities(units, adm); codes = sorted(set(ent))
polys = gshhg.read('/home/agent2/coast-data/gshhg/bin/gshhs_f.b', levels=(1,)); ix = {c: i for i, c in enumerate(codes)}; e_of_u = np.array([ix[c] for c in ent] + [-1])
lon = []; lat = []; lab = []; off = 0; unit = L['unit']          # (taken out once: each asking unpacks the whole file)
for p in polys:
    n = p['n']; l = e_of_u[unit[off:off + n]]; off += n
    if 'RUS' in ix:
        box = (l == ix['RUS']) & (p['lon'] >= M.CRIMEA[0]) & (p['lon'] <= M.CRIMEA[1]) & (p['lat'] >= M.CRIMEA[2]) & (p['lat'] <= M.CRIMEA[3]); l = np.where(box, ix['UKR'], l)
    if not (l == l[0]).all():
        P = D.xyz(p['lon'], p['lat']); seg = np.sqrt(((np.roll(P, -1, axis=0) - P) ** 2).sum(axis=1)); l = M.smooth(l, seg)
    lon.append(p['lon']); lat.append(p['lat']); lab.append(l)
lon = np.concatenate(lon); lat = np.concatenate(lat); lab = np.concatenate(lab)
REG = [('north-west Europe', -11, 13, 48.5, 61.5), ('the Baltic', 9, 31, 53.5, 66), ('Crimea and the Sea of Azov', 29, 42, 43, 48), ('the Aegean', 19, 30, 34.5, 42), ('Japan, Korea, the Kurils', 124, 150, 30, 47),
       ('Borneo, the Philippines, Sulawesi', 108, 128, -6, 20), ('New Guinea and the Torres Strait', 130, 156, -14, 1), ('the Caribbean', -90, -58, 9, 28), ('Vancouver to Alaska', -140, -120, 46, 61), ('Tierra del Fuego', -77, -62, -56, -47),
       ('the Persian Gulf and the Red Sea', 32, 60, 11, 31), ('the Gulf of Guinea', -18, 14, -2, 17)]
rng = np.random.RandomState(1); col = rng.rand(len(codes) + 1, 3) * 0.85; col[-1] = (0.6, 0.6, 0.6)
os.makedirs('/home/agent2/coast/looks', exist_ok=True)
for k, (name, w, e, s, n) in enumerate(REG):
    m = (lon >= w) & (lon <= e) & (lat >= s) & (lat <= n); fig = plt.figure(figsize=(9, 9 * (n - s) / ((e - w) * np.cos(np.radians((s + n) / 2)))), dpi=110); ax = fig.add_axes([0.04, 0.04, 0.94, 0.9])
    ax.scatter(lon[m], lat[m], s=0.6, c=col[lab[m]], linewidths=0); ax.set_xlim(w, e); ax.set_ylim(s, n); ax.set_title(name + ': each dot a vertex, coloured by the country it is counted with (grey: nobody)', fontsize=9)
    here = [c for c in np.unique(lab[m]) if c >= 0]; cnt = {c: int((lab[m] == c).sum()) for c in here}
    for c in here:
        if cnt[c] < 150: continue
        mm = m & (lab == c); ax.text(float(np.median(lon[mm])), float(np.median(lat[mm])), codes[c], fontsize=8, color=col[c], weight='bold', bbox=dict(facecolor='white', edgecolor='none', alpha=0.7, pad=0.5))
    fig.savefig('/home/agent2/coast/looks/labels-%02d.png' % (k + 1)); plt.close(fig)
print('pictures written:', len(REG))
