"""looks2.py DATA_DIR -- more looks after the sheet (not sealed): which foods have no factors, by category; the foods with factors whose
energy cannot be made again from them; the foods with alcohol; whether the table carries the two newer energy fields; how the energy of
the foods without factors relates to the plain sum exactly."""
import csv, os, statistics, sys, collections
D = sys.argv[1]; rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8', newline='')))
KCAL, PRO, FAT, CHO, ALC, FIB = '1008', '1003', '1004', '1005', '1018', '1079'
food = {r['fdc_id']: r for r in rd('food.csv')}; cat = {r['id']: r['description'] for r in rd('food_category.csv')}; val = {}; other = collections.Counter()
for r in rd('food_nutrient.csv'):
    if r['nutrient_id'] in ('2047', '2048'): other[r['nutrient_id']] += 1
    if r['nutrient_id'] in (KCAL, PRO, FAT, CHO, ALC, FIB) and r['amount'] != '': val.setdefault(r['fdc_id'], {})[r['nutrient_id']] = float(r['amount'])
conv = {r['id']: r['fdc_id'] for r in rd('food_nutrient_conversion_factor.csv')}; fac = {}
for r in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r['food_nutrient_conversion_factor_id'])
    if f is not None and r['protein_value'] != '' and r['fat_value'] != '' and r['carbohydrate_value'] != '': fac[f] = (float(r['protein_value']), float(r['fat_value']), float(r['carbohydrate_value']))
full = lambda f: all(k in val.get(f, {}) for k in (KCAL, PRO, FAT, CHO)); G = lambda v: 4 * v[PRO] + 9 * v[FAT] + 4 * v[CHO]
M = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) == 0]
print('LOOK 7. The table has %d values of "Energy (Atwater General Factors)" and %d of "Energy (Atwater Specific Factors)"; foods not in any list for want of a value: %d' % (other['2047'], other['2048'], sum(1 for f in food if not full(f))))
print(); print('LOOK 8. Foods of M without factors, by category (of the category\'s foods in M), and how many of them the plain sum hits to the kilocalorie (within 1) and to 5 in 100')
by = collections.defaultdict(list)
for f in M: by[cat.get(food[f]['food_category_id'], '?')].append(f)
for c in sorted(by, key=lambda c: -sum(1 for f in by[c] if f not in fac)):
    no = [f for f in by[c] if f not in fac]
    if no: print('  %-36s %4d of %4d without factors; plain sum within 1 kcal for %4d, within 5 in 100 for %4d' % (c[:36], len(no), len(by[c]), sum(abs(G(val[f]) - val[f][KCAL]) <= 1 for f in no), sum(abs(G(val[f]) - val[f][KCAL]) <= 0.05 * val[f][KCAL] for f in no)))
no = [f for f in M if f not in fac]; print('  all: %d without factors; within 1 kcal for %d (%.1f in 100); within 5 in 100 for %d' % (len(no), sum(abs(G(val[f]) - val[f][KCAL]) <= 1 for f in no), 100 * sum(abs(G(val[f]) - val[f][KCAL]) <= 1 for f in no) / len(no), sum(abs(G(val[f]) - val[f][KCAL]) <= 0.05 * val[f][KCAL] for f in no)))
print(); print('LOOK 9. Foods with factors whose energy is not made again from them (more than 2 kcal and 2 in 100 off): the count, and the twelve furthest')
F = [f for f in food if full(f) and f in fac]; made = lambda f: fac[f][0] * val[f][PRO] + fac[f][1] * val[f][FAT] + fac[f][2] * val[f][CHO] + 6.93 * val[f].get(ALC, 0)
off = sorted((f for f in F if abs(val[f][KCAL] - made(f)) > max(2, 0.02 * val[f][KCAL])), key=lambda f: -abs(val[f][KCAL] - made(f))); print('  %d of %d' % (len(off), len(F)))
for f in off[:12]: print('  table %6.1f  from its factors %6.1f  factors %s  %s' % (val[f][KCAL], made(f), ' '.join('%.2f' % x for x in fac[f]), food[f]['description'][:70]))
print(); print('LOOK 10. Foods with alcohol (A of 20 or more): with 7 a gram added to the plain sum, and without')
L = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) > 0]
print('  %d foods; within 5 in 100 with 7 a gram: %d; without the alcohol: %d; median of the plain sum without alcohol over the table: %.2f' % (len(L), sum(abs(G(val[f]) + 7 * val[f][ALC] - val[f][KCAL]) <= 0.05 * val[f][KCAL] for f in L), sum(abs(G(val[f]) - val[f][KCAL]) <= 0.05 * val[f][KCAL] for f in L), statistics.median(G(val[f]) / val[f][KCAL] for f in L)))
for f in L:
    if abs(G(val[f]) + 7 * val[f][ALC] - val[f][KCAL]) > 0.05 * val[f][KCAL]: print('  outside: table %.0f, sum with alcohol %.1f: %s' % (val[f][KCAL], G(val[f]) + 7 * val[f][ALC], food[f]['description'][:70]))
