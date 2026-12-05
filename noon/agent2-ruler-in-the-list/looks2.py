"""looks2.py -- more looks after the score (not sealed).
LOOK 6: the dimension over 8 to 128 km of a country's LARGEST piece alone (the island of Great Britain; mainland Australia; South Africa's
        arc of Africa; Norway's arc of Eurasia; and others), beside the dimension with every island in, which is what the sheet asked.
LOOK 7: how much the starting point matters: for the island of Great Britain, the dividers' length from 32 starting vertices at five openings.
LOOK 8: where two countries' lengths cross: Finland and Spain; Norway and Brazil; Chile and Italy."""
import json, math, sys
import numpy as np
sys.path.insert(0, '/home/agent2/coast'); import dividers as D, gshhg, measure as M
L = np.load('/home/agent2/coast-data/labels-full.npz'); units = [str(x) for x in L['units']]; adm = [str(x) for x in L['adm']]; ent = M.entities(units, adm); codes = sorted(set(ent))
polys = gshhg.read('/home/agent2/coast-data/gshhg/bin/gshhs_f.b', levels=(1,)); PC, nobody = M.pieces(polys, L['unit'], ent, codes); del polys
MJ = json.load(open('/home/agent2/coast/measure.json')); R = MJ['rulers']; C = MJ['countries']; lr = [math.log(r) for r in R]
def slope(Lv, lo, hi):
    pts = [(lr[k], math.log(Lv[k])) for k in range(len(R)) if lo - 1e-9 <= R[k] <= hi + 1e-9 and Lv[k] > 0]; n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    return sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
print('LOOK 6. The dimension over 8 to 128 km: every island in (as the sheet asked), and the largest piece alone.')
for c, what in (('GBR', 'the island of Great Britain'), ('AUS', 'mainland Australia'), ('ZAF', 'South Africa\'s shore of Africa'), ('NOR', 'Norway\'s shore of the mainland'), ('IRL', 'Ireland\'s part of its island'), ('JPN', 'Honshu'), ('ITA', 'Italy\'s shore of the mainland'), ('CHL', 'Chile\'s shore of the mainland'), ('USA', 'the largest piece of the United States'), ('ISL', 'Iceland\'s main island'), ('MDG', 'Madagascar\'s main island')):
    big = max(PC[c], key=lambda x: D.raw_length(x[1])); Lv = [M.length_of([big], r) for r in R]; raw = M.raw_of([big])
    print('  %-4s all in: %.3f (raw %7.0f km) | %-38s %s, raw %7.0f km: %.3f; over 32 to 256 km: %.3f; at 0.5, 8, 45, 128 km: %.0f, %.0f, %.0f, %.0f' % (c, 1 - slope(C[c]['L'], 8, 128), C[c]['raw'], what, 'closed' if big[0] else 'an arc', raw, 1 - slope(Lv, 8, 128), 1 - slope(Lv, 32, 256), Lv[0], Lv[8], Lv[13], Lv[16]))
gb = max(PC['GBR'], key=lambda x: D.raw_length(x[1])); P = gb[1]; n = len(P); print('\nLOOK 7. The island of Great Britain (%d vertices), from 32 starting vertices spread evenly:' % n)
for k in (0, 6, 10, 13, 16, 18):
    v = []
    for t in range(32):
        s = int(round(t * n / 32)) % n; Q = np.concatenate([P[s:], P[:s + 1]]); st, rem = D.walk(Q, R[k]); v.append(st * R[k] + rem)
    v = np.array(v); print('  opening %6.1f km: mean %7.0f km, smallest %7.0f, largest %7.0f; standard deviation %.1f in 100 of the mean; the mean of four starts moves about half that' % (R[k], v.mean(), v.min(), v.max(), 100 * v.std() / v.mean()))
print('\nLOOK 8. Where two countries\' lengths cross (a straight line in logarithms between neighbouring openings):')
def cross(a, b):
    out = []
    for k in range(len(R) - 1):
        d0 = math.log(C[a]['L'][k]) - math.log(C[b]['L'][k]) if C[a]['L'][k] > 0 and C[b]['L'][k] > 0 else None; d1 = math.log(C[a]['L'][k + 1]) - math.log(C[b]['L'][k + 1]) if C[a]['L'][k + 1] > 0 and C[b]['L'][k + 1] > 0 else None
        if d0 is not None and d1 is not None and d0 * d1 < 0: out.append(math.exp(lr[k] + d0 / (d0 - d1) * (lr[k + 1] - lr[k])))
    return out
for a, b in (('FIN', 'ESP'), ('NOR', 'BRA'), ('CHL', 'ITA'), ('SWE', 'ITA'), ('NOR', 'MEX'), ('FIN', 'IRL'), ('GRC', 'ITA'), ('GBR', 'FRA'), ('CUB', 'MDG')):
    x = cross(a, b); print('  %s and %s: %s | at 0.5 km %.0f and %.0f; at 45.3 km %.0f and %.0f; at 181 km %.0f and %.0f' % (a, b, 'cross at ' + ', '.join('%.1f km' % v for v in x) if x else 'never cross', C[a]['L'][0], C[b]['L'][0], C[a]['L'][13], C[b]['L'][13], C[a]['L'][17], C[b]['L'][17]))
