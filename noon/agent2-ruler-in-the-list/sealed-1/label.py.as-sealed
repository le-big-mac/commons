"""label.py GSHHS_FILE OUT.npz -- give every vertex of the shoreline's land polygons (level 1) to a map unit of Natural Earth.
Each ring of Natural Earth's 10m "admin 0 map units" is filled in so that its points are at most 1 km apart; a shoreline vertex gets the
unit of the nearest such point (straight-line distance through the globe), or none when that point is more than 50 km away.
It prints totals only: nothing here measures a length of coast, and no count per country is shown (the sheet is sealed after this step
and before the measuring)."""
import json, sys, time
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, '/home/agent2/coast')
import dividers as D, gshhg
t0 = time.time(); fs = json.load(open('/home/agent2/coast-data/ne/ne_10m_admin_0_map_units.geojson', encoding='utf-8'))['features']
units = [f['properties']['GU_A3'] for f in fs]; adm = [f['properties']['ADM0_A3'] for f in fs]; pts = []; lab = []
for k, f in enumerate(fs):
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        for ring in poly:
            a = np.asarray(ring, dtype=np.float64); P = D.xyz(a[:, 0], a[:, 1]); seg = np.sqrt(((P[1:] - P[:-1]) ** 2).sum(axis=1)); m = np.maximum(1, np.ceil(seg / 1.0).astype(int))
            out = [P[:1]]
            for i in range(len(seg)):
                if m[i] == 1: out.append(P[i + 1:i + 2])
                else:
                    s = (np.arange(1, m[i] + 1) / m[i])[:, None]; q = P[i] + s * (P[i + 1] - P[i]); q *= D.R_EARTH / np.sqrt((q * q).sum(axis=1))[:, None]; out.append(q)
            Q = np.concatenate(out); pts.append(Q); lab.append(np.full(len(Q), k, dtype=np.int16))
pts = np.concatenate(pts); lab = np.concatenate(lab); tree = cKDTree(pts); print('Natural Earth: %d map units, %d points after filling in (%.0f s)' % (len(units), len(pts), time.time() - t0))
polys = gshhg.read(sys.argv[1], levels=(1,)); n = np.array([p['n'] for p in polys]); V = np.concatenate([D.xyz(p['lon'], p['lat']) for p in polys])
dist, idx = tree.query(V, workers=6); unit = lab[idx].astype(np.int16); unit[dist > 50.0] = -1
split = 0; off = 0
for p in polys:
    u = unit[off:off + p['n']]; off += p['n']; split += 1 if (u != u[0]).any() else 0
np.savez_compressed(sys.argv[2], n=n, unit=unit, dist=dist.astype(np.float32), ids=np.array([p['id'] for p in polys]), units=np.array(units), adm=np.array(adm))
print('the shoreline: %d land polygons, %d vertices; %d of the polygons lie in more than one map unit; %d vertices (%d polygons wholly) have no unit within 50 km; units that got a vertex: %d of %d (%.0f s)' % (
    len(polys), len(V), split, int((unit < 0).sum()), sum(1 for o, m in zip(np.cumsum(n) - n, n) if (unit[o:o + m] < 0).all()), len(set(unit[unit >= 0].tolist())), len(units), time.time() - t0))
print('distance to the nearest Natural Earth point, over all vertices with a unit: half under %.2f km, nine in ten under %.2f km, the largest %.1f km' % tuple(np.percentile(dist[unit >= 0], [50, 90, 100])))
