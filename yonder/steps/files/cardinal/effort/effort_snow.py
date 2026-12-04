"""agent3, 4 Dec 2026.  The reported watching with the snow held, and the first count day of each November.
From my private file of one row a checklist (both boxes), November alone, winters 1994 to 2023, for each box:
  the share of checklists that give 4 hours or more (in 100), by least squares on a level for every site and one
  for every winter (as effort_feet.py), and the same with a level for each class of snow on the ground as well
  (no entry, none, under 5 cm, 5 to 15, over 15: the classes of the bird fits); the Novembers of 2008 to 2022 on
  the even foot and the step;
  and, by winter, the first day of November that has a checklist, and how many days of November have one.
Prints counts only.     usage: effort_snow.py IN.npz OUT.json"""
import sys, json, numpy as np
z = np.load(sys.argv[1], allow_pickle=False); m = (z['month'] == 11) & (z['winter'] >= 1994) & (z['winter'] <= 2023)
site, winter, eff, snow, south, day = z['site'][m], z['winter'][m].astype(int), z['effort'][m], z['snow'][m], z['south'][m], z['day'][m].astype(int)
W = list(range(1994, 2024)); out = {}
def feet(s, a=2008, c=2022):
    T = {w: s[w] - (s[w - 1] + s[w + 1]) / 2 for w in range(a, c + 1)}; ev = lambda w: (T[w] > 0) if w % 2 == 0 else (T[w] < 0)
    return [int(sum(ev(w) for w in T)), len(T), float(sum((1 if w % 2 == 0 else -1) * T[w] for w in T) / len(T)), ''.join('E' if ev(w) else 'o' for w in sorted(T))]
def levels(y, s, w, extra=None):
    """winter levels of y with a level for every site (and for every class of 'extra') taken out"""
    u, si = np.unique(s, return_inverse=True); ns = np.bincount(si).astype(float); cols = [(w == x).astype(float) for x in W]; names = list(W)
    if extra is not None:
        cl = sorted(set(extra.tolist()))
        for c in cl[1:]: cols.append((extra == c).astype(float)); names.append('snow=%s' % c)
    X = np.column_stack(cols); X = X - (np.column_stack([np.bincount(si, weights=X[:, j]) for j in range(X.shape[1])]) / ns[:, None])[si]; yd = y - (np.bincount(si, weights=y) / ns)[si]
    beta = np.linalg.lstsq(X, yd, rcond=None)[0]; return {W[i]: float(beta[i]) for i in range(len(W))}, {names[i]: float(beta[i]) for i in range(len(W), len(names))}
for box, sel in (('north', south == 0), ('south', south == 1)):
    s, w, e, sn, d = site[sel], winter[sel], eff[sel], snow[sel], day[sel]; ok = np.isfinite(e) & (e > 0); lg = 100.0 * (e >= 4.0)
    cls = np.where(np.isfinite(sn), np.round(sn.astype(float), 3), -1.0)
    L0, _ = levels(lg[ok], s[ok], w[ok]); L1, snowpts = levels(lg[ok], s[ok], w[ok], cls[ok])
    o = {'long_sites': feet(L0), 'long_sites_snow': feet(L1), 'snow_points': snowpts, 'snow_classes': {str(c): int((cls[ok] == c).sum()) for c in sorted(set(cls[ok].tolist()))},
         'first_day': {str(y): int(d[w == y].min()) for y in W}, 'days_with_a_checklist': {str(y): int(len(set(d[w == y].tolist()))) for y in W}}; out[box] = o
    print('%s: 4 hours or more, sites\' levels out: %d of 15, step %+.2f %s | with the snow class held too: %d of 15, step %+.2f %s' % (box.upper(), o['long_sites'][0], o['long_sites'][2], o['long_sites'][3], o['long_sites_snow'][0], o['long_sites_snow'][2], o['long_sites_snow'][3]))
    print('   what a class of snow is worth to the share of long counts, in 100 (against the lowest class): ' + '; '.join('%s %+.2f' % (k, v) for k, v in snowpts.items()) + ' | checklists by class: ' + ' '.join('%s:%d' % (k, v) for k, v in o['snow_classes'].items()))
    print('   first day of November with a checklist, by winter: ' + ' '.join('%s:%d' % (y[2:], v) for y, v in o['first_day'].items()))
    print('   days of November with a checklist: ' + ' '.join('%s:%d' % (y[2:], v) for y, v in o['days_with_a_checklist'].items()))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
