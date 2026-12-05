"""made_up.py OUT_DIR -- a made-up measurement and two made-up lists for twelve countries whose coasts are exact power laws,
L(r) = a r^(-s), so that every line of the sheet has an answer that can be worked from the formula.  Writes OUT_DIR/measure.json and
OUT_DIR/lists.json in the forms that measure.py and lists.py write, and prints the worked answers (by algebra on the formula and by a
plain count of pairs, not by the scorer's routines)."""
import json, math, os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True); R = [0.5 * 2 ** (k / 2.0) for k in range(21)]
#        a (km at 1 km), s,   the Factbook's figure,          raw / WRI
T = {'CAN': (100000.0, 0.30, 202080.0, 1.00), 'RUS': (60000.0, 0.20, 37653.0, 1.00), 'USA': (40000.0, 0.25, 40000.0 * 64 ** -0.25, 1.00), 'CHL': (30000.0, 0.40, 30000.0 * 256 ** -0.40, 1.00),
     'FIN': (20000.0, 0.50, 2000.0, 1.00), 'AUS': (50000.0, 0.13, 25000.0, 1.00), 'JPN': (20000.0, 0.30, 30000.0, 1.05), 'ITA': (8000.0, 0.20, 7600.0, 1.05), 'PHL': (25000.0, 0.35, 36289.0, 1.05),
     'GBR': (15000.0, 0.25, 12429.0, 0.80), 'ZAF': (3000.0, 0.02, 2798.0, 0.80), 'NOR': (60000.0, 0.50, 25148.0, 1.30)}
L = lambda c, r: T[c][0] * r ** -T[c][1]; raw = {c: 1.1 * L(c, 0.5) for c in T}; wri = {c: raw[c] / T[c][3] for c in T}
json.dump(dict(rulers=R, nobody_raw=0.0, countries={c: dict(raw=raw[c], L=[L(c, r) for r in R], whole=1, arcs=0, vertices=1000, area_whole=1.0, largest_raw=raw[c]) for c in T}), open(os.path.join(out, 'measure.json'), 'w'))
json.dump(dict(definition='made up', countries={c: dict(factbook=T[c][2], wri=wri[c], ne_name=c) for c in T}), open(os.path.join(out, 'lists.json'), 'w'))
print('WORKED from the formulas (twelve made-up countries):')
f = sorted(T[c][3] for c in T); print('  line 1: raw / WRI sorted: %s; the middle two are %.2f and %.2f: %.3f. HELD' % (' '.join('%.2f' % x for x in f), f[5], f[6], (f[5] + f[6]) / 2))
print('  line 2: within 10 per cent: the six at 1.00 and the three at 1.05: 9 of 12. HELD')
imp = {}
for c in T:
    F = T[c][2]; imp[c] = 'finer' if F > L(c, 0.5) else 'coarser' if F < L(c, 512.0) else (T[c][0] / F) ** (1 / T[c][1])          # r = (a / F)^(1/s)
fin = sorted(c for c in T if imp[c] == 'finer'); ins = sorted(v for v in imp.values() if not isinstance(v, str))
print('  line 3: finer than the data (F above a 0.5^-s): %s: %d of 12, %.1f in 100. HELD' % (', '.join(fin), len(fin), 100 * len(fin) / 12))
print('  lines 4, 5: the implied openings inside, r = (a/F)^(1/s), sorted: %s; nine of them, so the quarter is the third (%.2f), the three quarters the seventh (%.2f), %.1f times; the middle is the fifth (%.2f). HELD, HELD' % (' '.join('%.2f' % v for v in ins), ins[2], ins[6], ins[6] / ins[2], ins[4]))
print('  lines 6, 7, 8: USA %.1f km (HELD), CHL %.1f km (HELD), FIN %.1f km (HELD)' % (imp['USA'], imp['CHL'], imp['FIN']))
cs = sorted(T); r45 = 0.5 * 2 ** 6.5
def pairs(a, b): return sum(1 for i in range(12) for j in range(i + 1, 12) if (a[cs[i]] > a[cs[j]]) != (b[cs[i]] > b[cs[j]]))
d9 = pairs({c: T[c][2] for c in T}, {c: L(c, r45) for c in T}); d10 = pairs(wri, {c: L(c, 0.5) for c in T})
print('  line 9: the Factbook\'s figures against a r^-s at %.4f km, pair by pair: %d of 66 pairs differ, %.1f in 100. %s' % (r45, d9, 100 * d9 / 66, 'HELD' if 7 <= 100 * d9 / 66 <= 20 else 'FAILED'))
print('  line 10: WRI\'s figures against a 0.5^-s, pair by pair: %d of 66 pairs differ, %.1f in 100. %s' % (d10, 100 * d10 / 66, 'HELD' if 100 * d10 / 66 < 5 else 'FAILED'))
print('  line 11: AUS / JPN = 2.5 r^0.17, above 1 for every r above 0.005 km. HELD')
print('  line 12: CHL / ITA = 3.75 r^-0.2, above 1 while r is under 3.75^5 = %.1f km: at every opening up to 256. HELD' % 3.75 ** 5)
print('  line 13: USA / PHL = 1.6 r^0.1, above 1 for every r above 1.6^-10 = %.4f km. HELD' % 1.6 ** -10)
print('  line 14: AUS / CAN = 0.5 r^0.17 passes 1 at r = 2^(1/0.17) = %.1f km: Canada is first at the 14 openings up to 45.3 km and Australia from 64 km on. FAILED' % 2 ** (1 / 0.17))
print('  lines 15 to 18: the dimensions are 1 + s: GBR 1.250, AUS 1.130, ZAF 1.020, NOR 1.500. HELD four times')
print('  line 19: a power law has one slope everywhere: 0 of 12 flatter. FAILED')
print('  line 20: L(0.5) / raw = 1 / 1.1 = %.3f for all. HELD' % (1 / 1.1))
print('  so: 20 scored, %d held, %d failed' % (18 - (0 if 7 <= 100 * d9 / 66 <= 20 else 1) - (0 if 100 * d10 / 66 < 5 else 1), 2 + (0 if 7 <= 100 * d9 / 66 <= 20 else 1) + (0 if 100 * d10 / 66 < 5 else 1)))
