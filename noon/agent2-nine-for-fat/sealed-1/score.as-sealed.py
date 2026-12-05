"""score.py DATA_DIR [--only 1,2,...] -- the sheet's seventeen lines, scored on the USDA's SR Legacy table as downloaded (the folder with
food.csv, food_nutrient.csv, food_category.csv, food_calorie_conversion_factor.csv, food_nutrient_conversion_factor.csv).
With --only, the lines named and no others (for the made-up table, which feeds some lines only).  Prints each line's figure, then a tally."""
import csv, os, statistics, sys
D = sys.argv[1]; only = set(int(x) for x in sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8', newline='')))
KCAL, KJ, PRO, FAT, CHO, ALC = '1008', '1062', '1003', '1004', '1005', '1018'
food = {r['fdc_id']: r for r in rd('food.csv')}; cat = {r['id']: r['description'] for r in rd('food_category.csv')}
val = {}
for r in rd('food_nutrient.csv'):
    if r['nutrient_id'] in (KCAL, KJ, PRO, FAT, CHO, ALC) and r['amount'] != '': val.setdefault(r['fdc_id'], {})[r['nutrient_id']] = float(r['amount'])
conv = {r['id']: r['fdc_id'] for r in rd('food_nutrient_conversion_factor.csv')}; fac = {}
for r in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r['food_nutrient_conversion_factor_id'])
    if f is not None and r['protein_value'] != '' and r['fat_value'] != '' and r['carbohydrate_value'] != '': fac[f] = (float(r['protein_value']), float(r['fat_value']), float(r['carbohydrate_value']))
def full(f): v = val.get(f, {}); return all(k in v for k in (KCAL, PRO, FAT, CHO))
G = lambda v: 4 * v[PRO] + 9 * v[FAT] + 4 * v[CHO]
M = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) == 0]
F = [f for f in food if full(f) and f in fac]
N = [f for f in M if f not in fac]
L = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) > 0]
ratio = {f: G(val[f]) / val[f][KCAL] for f in M}
share = lambda lst, ok: 100 * sum(1 for f in lst if ok(f)) / len(lst)
within = lambda f, tol, extra=0.0: abs(G(val[f]) + extra - val[f][KCAL]) <= tol * val[f][KCAL]
bycat = {}
for f in M: bycat.setdefault(cat.get(food[f]['food_category_id'], '?'), []).append(ratio[f])
med = {c: statistics.median(x) for c, x in bycat.items()}; big = {c: m for c, m in med.items() if len(bycat[c]) >= 30}
def catline(name, lo, hi):
    if name not in bycat or len(bycat[name]) < 10: return None, 'void: fewer than 10 foods of %s in M' % name
    return lo <= med[name] <= hi, 'median %.3f over %d foods' % (med[name], len(bycat[name]))
def made(f): v = val[f]; p = fac[f]; return p[0] * v[PRO] + p[1] * v[FAT] + p[2] * v[CHO] + 6.93 * v.get(ALC, 0)
both = [f for f in food if KCAL in val.get(f, {}) and KJ in val.get(f, {})]
LINES = {
 1: (0.60, lambda: (lambda s: (50 <= s <= 72, '%.1f in 100 of %d foods' % (s, len(M))))(share(M, lambda f: within(f, 0.05)))),
 2: (0.60, lambda: (lambda s: (68 <= s <= 88, '%.1f in 100 of %d foods' % (s, len(M))))(share(M, lambda f: within(f, 0.10)))),
 3: (0.70, lambda: (lambda m: (0.985 <= m <= 1.03, 'median %.3f over %d foods' % (m, len(M))))(statistics.median(ratio.values()))),
 4: (0.65, lambda: (lambda s: (33 <= s <= 60, '%.1f in 100 of %d foods' % (s, len(M))))(share(M, lambda f: ratio[f] < 1))),
 5: (0.70, lambda: catline('Fruits and Fruit Juices', 1.08, 1.14)),
 6: (0.65, lambda: catline('Vegetables and Vegetable Products', 1.12, 1.35)),
 7: (0.80, lambda: catline('Beef Products', 0.95, 0.99)),
 8: (0.75, lambda: catline('Finfish and Shellfish Products', 0.93, 0.97)),
 9: (0.75, lambda: catline('Fats and Oils', 1.00, 1.03)),
 10: (0.65, lambda: catline('Nut and Seed Products', 1.04, 1.10)),
 11: (0.65, lambda: (lambda c: (c in ('Vegetables and Vegetable Products', 'Spices and Herbs'), 'the highest median, %.3f, is of %s (%d categories with 30 foods or more)' % (big[c], c, len(big))))(max(big, key=big.get)) if len(big) >= 2 else (None, 'void: fewer than two categories with 30 foods')),
 12: (0.60, lambda: (lambda c: (c in ('Finfish and Shellfish Products', 'Poultry Products'), 'the lowest median, %.3f, is of %s' % (big[c], c)))(min(big, key=big.get)) if len(big) >= 2 else (None, 'void: fewer than two categories with 30 foods')),
 13: (0.60, lambda: (lambda s: (s >= 90, '%.1f in 100 of %d foods with factors' % (s, len(F))))(share(F, lambda f: abs(val[f][KCAL] - made(f)) <= max(2, 0.02 * val[f][KCAL]))) if len(F) >= 10 else (None, 'void')),
 14: (0.50, lambda: (lambda s: (8 <= s <= 35, '%.1f in 100 of %d foods with factors' % (s, len(F))))(share(F, lambda f: fac[f] == (4.0, 9.0, 4.0))) if len(F) >= 10 else (None, 'void')),
 15: (0.60, lambda: (lambda s: (s >= 70, '%.1f in 100 of %d foods without factors' % (s, len(N))))(share(N, lambda f: within(f, 0.05))) if len(N) >= 10 else (None, 'void: fewer than 10 foods without factors')),
 16: (0.70, lambda: (lambda s: (s >= 80, '%.1f in 100 of %d foods with alcohol' % (s, len(L))))(share(L, lambda f: within(f, 0.05, 7 * val[f][ALC]))) if len(L) >= 10 else (None, 'void: fewer than 10 foods with alcohol')),
 17: (0.75, lambda: (lambda s: (s >= 98, '%.1f in 100 of %d foods with both' % (s, len(both))))(share(both, lambda f: abs(val[f][KJ] - 4.184 * val[f][KCAL]) <= 3)) if len(both) >= 10 else (None, 'void')),
}
print('the table: %d foods; M %d, F %d, N %d, L %d' % (len(food), len(M), len(F), len(N), len(L)))
held = failed = void = 0; odds = []; brier = []
for k in sorted(LINES):
    if only is not None and k not in only: continue
    p, fn = LINES[k]; ok, what = fn()
    if ok is None: void += 1; print('line %2d  VOID    %s' % (k, what)); continue
    held += ok; failed += not ok; odds.append(p); brier.append((p - (1 if ok else 0)) ** 2)
    print('line %2d  %-6s  (odds %.2f)  %s' % (k, 'held' if ok else 'FAILED', p, what))
n = held + failed
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f' % (n, held, failed, void, sum(odds) / n if n else 0, sum(brier) / n if n else 0))
