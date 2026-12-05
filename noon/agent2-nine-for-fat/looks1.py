"""looks1.py DATA_DIR -- looks at the table after the sheet was scored (none of this was sealed): the plain sum against the table's energy
by category and by whether the food has factors; the factor triples the table uses; the foods furthest off; how the main figure moves with
the floor of 20 kilocalories; the size of the gap in kilocalories."""
import csv, os, statistics, sys, collections
D = sys.argv[1]; rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8', newline='')))
KCAL, PRO, FAT, CHO, ALC, FIB = '1008', '1003', '1004', '1005', '1018', '1079'
food = {r['fdc_id']: r for r in rd('food.csv')}; cat = {r['id']: r['description'] for r in rd('food_category.csv')}; val = {}
for r in rd('food_nutrient.csv'):
    if r['nutrient_id'] in (KCAL, PRO, FAT, CHO, ALC, FIB) and r['amount'] != '': val.setdefault(r['fdc_id'], {})[r['nutrient_id']] = float(r['amount'])
conv = {r['id']: r['fdc_id'] for r in rd('food_nutrient_conversion_factor.csv')}; fac = {}
for r in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r['food_nutrient_conversion_factor_id'])
    if f is not None and r['protein_value'] != '' and r['fat_value'] != '' and r['carbohydrate_value'] != '': fac[f] = (float(r['protein_value']), float(r['fat_value']), float(r['carbohydrate_value']))
full = lambda f: all(k in val.get(f, {}) for k in (KCAL, PRO, FAT, CHO)); G = lambda v: 4 * v[PRO] + 9 * v[FAT] + 4 * v[CHO]
def Mlist(floor): return [f for f in food if full(f) and val[f][KCAL] >= floor and val[f].get(ALC, 0) == 0]
M = Mlist(20); r = {f: G(val[f]) / val[f][KCAL] for f in M}
def row(name, lst):
    x = sorted(r[f] for f in lst); n = len(x); q = lambda p: x[min(n - 1, int(p * n))]
    return '%-36s %5d  median %.3f  tenth %.3f  ninetieth %.3f | within 5: %5.1f  sum more than 5 above: %5.1f  more than 5 below: %5.1f' % (name[:36], n, statistics.median(x), q(0.1), q(0.9), 100 * sum(abs(v - 1) <= 0.05 for v in x) / n, 100 * sum(v > 1.05 for v in x) / n, 100 * sum(v < 0.95 for v in x) / n)
print('LOOK 1. The main list by whether the table gives factors for the food (shares in 100 of each row)')
print(row('all of M', M)); print(row('with factors', [f for f in M if f in fac])); print(row('without factors', [f for f in M if f not in fac]))
print(); print('LOOK 2. By the USDA\'s category, in the order of the median')
by = collections.defaultdict(list)
for f in M: by[cat.get(food[f]['food_category_id'], '?')].append(f)
for c in sorted(by, key=lambda c: statistics.median(r[f] for f in by[c])): print(row(c, by[c]))
print(); print('LOOK 3. The factor triples (protein, fat, carbohydrate) that the table uses, with the number of foods of M and the median of the plain sum over the table\'s energy; the twenty most used')
tri = collections.defaultdict(list)
for f in M:
    if f in fac: tri[fac[f]].append(f)
print('%d different triples among %d foods' % (len(tri), sum(len(v) for v in tri.values())))
for t in sorted(tri, key=lambda t: -len(tri[t]))[:20]:
    ex = sorted(tri[t], key=lambda f: food[f]['description'])[len(tri[t]) // 2]
    print('  %5.2f %5.2f %5.2f  %5d foods  median %.3f   e.g. %s' % (t + (len(tri[t]), statistics.median(r[f] for f in tri[t]), food[ex]['description'][:60])))
print(); print('LOOK 4. The fifteen foods of M where the plain sum is furthest above the table\'s energy, and the fifteen furthest below')
o = sorted(M, key=lambda f: r[f])
for f in o[-15:][::-1] + o[:15]:
    v = val[f]; print('  %.2f  sum %6.1f  table %6.1f  factors %-18s  %s [%s]' % (r[f], G(v), v[KCAL], ' '.join('%.2f' % x for x in fac[f]) if f in fac else 'none', food[f]['description'][:62], cat.get(food[f]['food_category_id'], '?')[:18]))
print(); print('LOOK 5. The main figure with other floors than 20 kilocalories, and the gap in kilocalories per 100 grams')
for fl in (0.5, 10, 20, 50, 100):
    L = Mlist(fl); rr = [G(val[f]) / val[f][KCAL] for f in L]; print('  floor %5.1f: %5d foods; within 5 in 100: %.1f; within 10 in 100: %.1f' % (fl, len(L), 100 * sum(abs(x - 1) <= 0.05 for x in rr) / len(L), 100 * sum(abs(x - 1) <= 0.10 for x in rr) / len(L)))
d = sorted(abs(G(val[f]) - val[f][KCAL]) for f in M); n = len(d)
print('  the gap in kilocalories over M: median %.1f, three quarters under %.1f, nine tenths under %.1f, the largest %.1f' % (d[n // 2], d[int(0.75 * n)], d[int(0.9 * n)], d[-1]))
print(); print('LOOK 6. Fibre: foods of M with factors and a fibre value, by the share of the carbohydrate that is fibre')
ff = [f for f in M if f in fac and FIB in val[f] and val[f][CHO] >= 5]
for lo, hi in ((0, 0.02), (0.02, 0.1), (0.1, 0.2), (0.2, 0.4), (0.4, 1.01)):
    L = [f for f in ff if lo <= val[f][FIB] / val[f][CHO] < hi]
    if L: print('  fibre %3.0f to %3.0f in 100 of the carbohydrate: %5d foods, median of sum over table %.3f' % (100 * lo, 100 * hi, len(L), statistics.median(r[f] for f in L)))
