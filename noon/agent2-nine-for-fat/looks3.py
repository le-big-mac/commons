"""looks3.py DATA_DIR -- the checker's "one thing": what is done with fibre.  For the foods with particular factors that have a fibre value,
three sums against the table's energy: the plain sum (fibre counted as carbohydrate, at 4); fibre left out (at 0); fibre at 2 (the European
Union's way; the United States' third way lies between the last two, with 2 for soluble fibre and 0 for the rest).  Not sealed."""
import csv, os, statistics, sys, collections, json
D = sys.argv[1]; rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8', newline='')))
KCAL, PRO, FAT, CHO, ALC, FIB = '1008', '1003', '1004', '1005', '1018', '1079'
food = {r['fdc_id']: r for r in rd('food.csv')}; cat = {r['id']: r['description'] for r in rd('food_category.csv')}; val = {}
for r in rd('food_nutrient.csv'):
    if r['nutrient_id'] in (KCAL, PRO, FAT, CHO, ALC, FIB) and r['amount'] != '': val.setdefault(r['fdc_id'], {})[r['nutrient_id']] = float(r['amount'])
conv = {r['id']: r['fdc_id'] for r in rd('food_nutrient_conversion_factor.csv')}; fac = {}; part = {}
for r in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r['food_nutrient_conversion_factor_id']); v = (r['protein_value'], r['fat_value'], r['carbohydrate_value'])
    if f is None: continue
    if all(x != '' for x in v): fac[f] = tuple(float(x) for x in v)
    elif any(x != '' for x in v): part[f] = v
full = lambda f: all(k in val.get(f, {}) for k in (KCAL, PRO, FAT, CHO))
M = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) == 0]; S = [f for f in M if f in fac and fac[f] != (4.0, 9.0, 4.0)]
def G(f, fib): v = val[f]; x = min(v.get(FIB, 0), v[CHO]); return 4 * v[PRO] + 9 * v[FAT] + 4 * (v[CHO] - x) + fib * x
WAYS = (('the plain sum (fibre at 4)', 4), ('fibre left out (at 0)', 0), ('fibre at 2', 2))
def shares(lst, fib): x = [G(f, fib) / val[f][KCAL] for f in lst]; n = len(x); return (statistics.median(x), 100 * sum(abs(v - 1) <= 0.05 for v in x) / n, 100 * sum(v > 1.05 for v in x) / n, 100 * sum(v < 0.95 for v in x) / n)
Sf = [f for f in S if FIB in val[f]]
print('LOOK 11. Fibre. Of the %d foods with particular factors, %d have a fibre value. Over those, by what is done with the fibre:' % (len(S), len(Sf)))
for name, fib in WAYS: print('  %-28s median %.3f | within 5 in 100: %5.1f   more than 5 higher: %5.1f   more than 5 lower: %5.1f' % ((name,) + shares(Sf, fib)))
print('  (over all %d, a food without a fibre value taken as having none: ' % len(S) + '; '.join('%s: %.1f / %.1f / %.1f' % ((name,) + shares(S, fib)[1:]) for name, fib in WAYS) + ')')
print(); print('LOOK 12. The same by kind of food (medians of the sum over the table\'s energy; kinds with 30 foods or more that have a fibre value)')
by = collections.defaultdict(list)
for f in Sf: by[cat[food[f]['food_category_id']]].append(f)
print('  %-36s %5s  %8s %8s %8s' % ('', 'foods', 'at 4', 'at 0', 'at 2'))
for c in sorted(by, key=lambda c: statistics.median(G(f, 4) / val[f][KCAL] for f in by[c])):
    if len(by[c]) >= 30: print('  %-36s %5d  %8.3f %8.3f %8.3f' % (c[:36], len(by[c]), *(statistics.median(G(f, fib) / val[f][KCAL] for f in by[c]) for _, fib in WAYS)))
print(); print('LOOK 13. Some foods: the table, then the three sums')
for fid, name in (('169593', 'Cocoa powder'), ('169722', 'Wheat bran'), ('170567', 'Almonds'), ('168462', 'Spinach'), ('171688', 'Apple'), ('175194', 'Kidney beans, boiled'), ('168893', 'Wholemeal flour'), ('170931', 'Black pepper'), ('172688', 'Wholemeal bread'), ('174924', 'White bread')):
    v = val[fid]; print('  %-22s fibre %5.1f g  table %4.0f | at 4: %4.0f  at 0: %4.0f  at 2: %4.0f' % (name, v.get(FIB, 0), v[KCAL], G(fid, 4), G(fid, 0), G(fid, 2)))
print(); print('LOOK 14. The table\'s cocoa powders, and rows of factors that are not a full set')
for f in food:
    if food[f]['description'].lower().startswith('cocoa, dry powder') and full(f): print('  %-78s table %4.0f  plain sum %4.0f  factors %s' % (food[f]['description'][:78], val[f][KCAL], G(f, 4), ' '.join('%.2f' % x for x in fac[f]) if f in fac else ('a part: ' + '/'.join(x or '-' for x in part[f]) if f in part else 'none')))
pm = [f for f in M if f in part]; print('  %d foods of the main list have a row with one or two factors only (e.g. %s); they are among the %d without a full set' % (len(pm), '; '.join('%s: %s' % (food[f]['description'][:28], '/'.join(x or '-' for x in part[f])) for f in pm[:3]), sum(1 for f in M if f not in fac)))
ok = [f for f in pm if all((x != '' or val[f][k] <= 0.5) for x, k in zip(part[f], (PRO, FAT, CHO)))]; r = [G(f, 4) / val[f][KCAL] for f in ok]
print('  of those, %d have next to nothing (0.5 g or less) of every nutrient whose factor is missing; for them the plain sum is within 5 in 100 for %d, higher by more for %d, lower by more for %d' % (len(ok), sum(abs(x - 1) <= 0.05 for x in r), sum(x > 1.05 for x in r), sum(x < 0.95 for x in r)))
no = [f for f in M if f not in fac]; meat = ('Beef Products', 'Pork Products', 'Poultry Products', 'Lamb, Veal, and Game Products', 'Finfish and Shellfish Products', 'Sausages and Luncheon Meats')
kc = [f for f in no if abs(G(f, 4) - val[f][KCAL]) <= 1]; c2 = collections.Counter(cat[food[f]['food_category_id']] for f in kc)
print('  the %d foods without a full set whose energy is the plain sum to the kilocalorie, by category: %s' % (len(kc), '; '.join('%s %d' % (k, v) for k, v in c2.most_common(12))))
print('  of them in the six categories of meat and fish: %d' % sum(c2[k] for k in meat))
