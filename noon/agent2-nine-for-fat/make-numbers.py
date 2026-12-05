"""make-numbers.py DATA_DIR -- every figure that the write-up and the page use, from the USDA's table as downloaded, from the two sheets' scores
and from the looks at the labels: numbers.json (figures for the write-up) and page-data.json (the rows of the page's picture, for three ways
of counting fibre, and its list of foods).  Middles and tenths are kept to five places, so that no figure is rounded twice."""
import csv, json, os, re, statistics, sys, collections
D = sys.argv[1]; R = os.path.dirname(os.path.abspath(__file__)) + '/'; rd = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8', newline='')))
KCAL, PRO, FAT, CHO, ALC, FIB = '1008', '1003', '1004', '1005', '1018', '1079'
food = {r['fdc_id']: r for r in rd('food.csv')}; cat = {r['id']: r['description'] for r in rd('food_category.csv')}; val = {}
for r in rd('food_nutrient.csv'):
    if r['nutrient_id'] in (KCAL, PRO, FAT, CHO, ALC, FIB) and r['amount'] != '': val.setdefault(r['fdc_id'], {})[r['nutrient_id']] = float(r['amount'])
conv = {r['id']: r['fdc_id'] for r in rd('food_nutrient_conversion_factor.csv')}; fac = {}
for r in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r['food_nutrient_conversion_factor_id'])
    if f is not None and r['protein_value'] != '' and r['fat_value'] != '' and r['carbohydrate_value'] != '': fac[f] = (float(r['protein_value']), float(r['fat_value']), float(r['carbohydrate_value']))
full = lambda f: all(k in val.get(f, {}) for k in (KCAL, PRO, FAT, CHO)); G = lambda f: 4 * val[f][PRO] + 9 * val[f][FAT] + 4 * val[f][CHO]
M = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) == 0]; r = {f: G(f) / val[f][KCAL] for f in M}
W = [f for f in M if f in fac]; P494 = [f for f in W if fac[f] == (4.0, 9.0, 4.0)]; S = [f for f in W if fac[f] != (4.0, 9.0, 4.0)]; N = [f for f in M if f not in fac]
def stats(lst):
    x = sorted(r[f] for f in lst); n = len(x); q = lambda p: x[min(n - 1, int(p * n))]; pc = lambda k: round(100 * k / n, 3); o = sum(v > 1.05 + 1e-9 for v in x); u = sum(v < 0.95 - 1e-9 for v in x)          # (a food at exactly 5 in 100 counts as within, as on the sheet)
    return dict(n=n, median=round(statistics.median(x), 5), p10=round(q(0.1), 5), p90=round(q(0.9), 5), within5=pc(n - o - u), within10=pc(n - sum(v > 1.10 for v in x) - sum(v < 0.90 for v in x)),
                over5=pc(o), under5=pc(u), over10=pc(sum(v > 1.10 for v in x)), below1=pc(sum(v < 1 for v in x)))          # 'within' is whatever is neither higher nor lower by more, so the three add up
num = {'foods': len(food), 'M': stats(M), 'W': stats(W), 'S': stats(S), 'N': stats(N), 'n494': len(P494)}
num['N_to_the_kcal'] = sum(abs(G(f) - val[f][KCAL]) <= 1 for f in N); num['N_to_the_kcal_share'] = round(100 * num['N_to_the_kcal'] / len(N), 1)
d = sorted(abs(G(f) - val[f][KCAL]) for f in S); n = len(d); num['S_gap_median'] = round(d[n // 2], 1); num['S_gap_p90'] = round(d[int(0.9 * n)], 1)
by = collections.defaultdict(list)
for f in S: by[cat[food[f]['food_category_id']]].append(f)
SHORT = {'Finfish and Shellfish Products': 'Fish and shellfish', 'Poultry Products': 'Poultry', 'Lamb, Veal, and Game Products': 'Lamb, veal and game', 'Pork Products': 'Pork', 'Beef Products': 'Beef', 'Sausages and Luncheon Meats': 'Sausages',
         'Cereal Grains and Pasta': 'Grains and pasta', 'Dairy and Egg Products': 'Dairy and eggs', 'Baked Products': 'Baked things', 'Baby Foods': 'Baby foods', 'Sweets': 'Sweets', 'Soups, Sauces, and Gravies': 'Soups and sauces', 'Beverages': 'Drinks',
         'Fats and Oils': 'Fats and oils', 'Legumes and Legume Products': 'Beans and lentils', 'Breakfast Cereals': 'Breakfast cereals', 'Nut and Seed Products': 'Nuts and seeds', 'Fruits and Fruit Juices': 'Fruit', 'Vegetables and Vegetable Products': 'Vegetables',
         'Spices and Herbs': 'Spices and herbs', 'Snacks': 'Snacks', 'Fast Foods': 'Fast foods'}
rows = []
for c, lst in by.items():
    if len(lst) >= 30: s = stats(lst); rows.append(dict(cat=c, name=SHORT.get(c, c), **s))
rows.sort(key=lambda x: x['median']); num['cats'] = rows; num['cats_left_out'] = sorted((c, len(l)) for c, l in by.items() if len(l) < 30)
bycM = collections.defaultdict(list)
for f in M: bycM[cat[food[f]['food_category_id']]].append(f)
num['catsM'] = {c: stats(l) for c, l in bycM.items()}
# ---- three ways of counting fibre, over the foods with particular factors that have a fibre value
def Gf(f, fib): v = val[f]; x = min(v.get(FIB, 0), v[CHO]); return 4 * v[PRO] + 9 * v[FAT] + 4 * (v[CHO] - x) + fib * x
Sf = [f for f in S if FIB in val[f]]; WAYS = (('4', 4), ('2', 2), ('0', 0)); byf = collections.defaultdict(list)
for f in Sf: byf[cat[food[f]['food_category_id']]].append(f)
def stats_way(lst, fib):
    x = sorted(Gf(f, fib) / val[f][KCAL] for f in lst); n = len(x); q = lambda p: x[min(n - 1, int(p * n))]; pc = lambda k: round(100 * k / n, 3); o = sum(v > 1.05 + 1e-9 for v in x); u = sum(v < 0.95 - 1e-9 for v in x)          # (a food at exactly 5 in 100 counts as within, as on the sheet)
    return dict(n=n, median=round(statistics.median(x), 5), p10=round(q(0.1), 5), p90=round(q(0.9), 5), within5=pc(n - o - u), over5=pc(o), under5=pc(u))
kinds = sorted((c for c in byf if len(byf[c]) >= 30), key=lambda c: statistics.median(Gf(f, 4) / val[f][KCAL] for f in byf[c]))          # the rows keep the order of the plain sum's middles
num['Sf'] = {w: stats_way(Sf, fib) for w, fib in WAYS}; num['Sf_n'] = len(Sf); num['Sf_cats'] = [dict(cat=c, name=SHORT.get(c, c), n=len(byf[c]), ways={w: stats_way(byf[c], fib) for w, fib in WAYS}) for c in kinds]
PICK = [('174036', 'Minced beef, raw'), ('173410', 'Butter'), ('174924', 'White bread'), ('169593', 'Cocoa powder'), ('171688', 'Apple'), ('173944', 'Banana'), ('169097', 'Orange'), ('167747', 'Lemon juice'), ('168462', 'Spinach'),
        ('170393', 'Carrot'), ('169975', 'Cabbage'), ('170457', 'Tomato'), ('169251', 'Mushrooms'), ('170440', 'Potato, boiled'), ('170567', 'Almonds'), ('170187', 'Walnuts'), ('172421', 'Lentils, boiled'), ('175194', 'Kidney beans, boiled'),
        ('172475', 'Tofu'), ('171265', 'Milk'), ('171284', 'Yogurt'), ('171287', 'Egg'), ('172183', 'Egg white'), ('171955', 'Cod'), ('175167', 'Salmon'), ('171077', 'Chicken breast, raw'), ('168230', 'Pork loin, lean, raw'),
        ('168877', 'White rice, dry'), ('169736', 'Pasta, dry'), ('168894', 'White flour'), ('168893', 'Wholemeal flour'), ('169705', 'Oats'), ('169722', 'Wheat bran'), ('171413', 'Olive oil'), ('169655', 'Sugar'), ('169640', 'Honey'),
        ('170273', 'Dark chocolate'), ('170931', 'Black pepper'), ('171320', 'Cinnamon'), ('173469', 'Cider vinegar')]
picks = []
for f, name in PICK:
    assert f in food and full(f), f; v = val[f]
    picks.append(dict(id=f, name=name, usda=food[f]['description'], cat=cat[food[f]['food_category_id']], p=v[PRO], f=v[FAT], c=v[CHO], fibre=v.get(FIB), table=v[KCAL], sum=round(G(f), 1), ratio=round(G(f) / v[KCAL], 5),
                      factors=list(fac[f]) if f in fac else None, alcohol=v.get(ALC, 0), inM=f in r, inS=f in S))
num['picks'] = {p['name']: p for p in picks}
o = sorted(S, key=lambda f: r[f]); show = lambda f: dict(usda=food[f]['description'], cat=cat[food[f]['food_category_id']], table=val[f][KCAL], sum=round(G(f), 1), ratio=round(r[f], 2), factors=list(fac[f]))
num['S_highest'] = [show(f) for f in o[-8:][::-1]]; num['S_lowest'] = [show(f) for f in o[:8]]
L = [f for f in food if full(f) and val[f][KCAL] >= 20 and val[f].get(ALC, 0) > 0]; num['L'] = len(L); num['L_within5_with7'] = sum(abs(G(f) + 7 * val[f][ALC] - val[f][KCAL]) <= 0.05 * val[f][KCAL] for f in L)
F = [f for f in food if full(f) and f in fac]; made = lambda f: fac[f][0] * val[f][PRO] + fac[f][1] * val[f][FAT] + fac[f][2] * val[f][CHO] + 6.93 * val[f].get(ALC, 0)
num['F'] = len(F); num['F_made_again'] = sum(abs(val[f][KCAL] - made(f)) <= max(2, 0.02 * val[f][KCAL]) for f in F); num['F_made_again_share'] = round(100 * num['F_made_again'] / len(F), 1)
tri = collections.Counter(fac[f] for f in S); num['triples'] = len(tri); num['top_triples'] = [dict(factors=list(t), n=k, median=round(statistics.median(r[f] for f in S if fac[f] == t), 3)) for t, k in tri.most_common(8)]
ff = [f for f in S if FIB in val[f] and val[f][CHO] >= 5]; num['fibre'] = []
for lo, hi in ((0, 0.02), (0.02, 0.1), (0.1, 0.2), (0.2, 0.4), (0.4, 1.01)):
    Lf = [f for f in ff if lo <= val[f][FIB] / val[f][CHO] < hi]; num['fibre'].append(dict(lo=round(100 * lo), hi=min(100, round(100 * hi)), n=len(Lf), median=round(statistics.median(r[f] for f in Lf), 3)))
# ---- the rows of factors that are not a full set; the table's cocoa powders; which foods carry the plain sum itself
part = {}
for r0 in rd('food_calorie_conversion_factor.csv'):
    f = conv.get(r0['food_nutrient_conversion_factor_id']); v3 = (r0['protein_value'], r0['fat_value'], r0['carbohydrate_value'])
    if f is not None and any(x != '' for x in v3) and not all(x != '' for x in v3): part[f] = v3
num['N_partial'] = sum(1 for f in N if f in part); kc = [f for f in N if abs(G(f) - val[f][KCAL]) <= 1]; MEAT = ('Beef Products', 'Pork Products', 'Poultry Products', 'Lamb, Veal, and Game Products', 'Finfish and Shellfish Products', 'Sausages and Luncheon Meats')
ckc = collections.Counter(cat[food[f]['food_category_id']] for f in kc); num['N_kcal_by_cat'] = ckc.most_common(8); num['N_kcal_meat'] = sum(ckc[k] for k in MEAT)
num['cocoas'] = [dict(usda=food[f]['description'], table=val[f][KCAL], sum=round(G(f), 1), full=f in fac) for f in food if food[f]['description'].lower().startswith('cocoa, dry powder') and full(f)]
plant = ('Fruits and Fruit Juices', 'Vegetables and Vegetable Products', 'Nut and Seed Products', 'Spices and Herbs', 'Legumes and Legume Products', 'Cereal Grains and Pasta', 'Breakfast Cereals', 'Sweets', 'Baked Products', 'Snacks', 'Beverages')
hi = [f for f in S if r[f] > 1.05]; num['S_over5_n'] = len(hi); num['S_over5_plant_kinds'] = sum(1 for f in hi if cat[food[f]['food_category_id']] in ('Fruits and Fruit Juices', 'Vegetables and Vegetable Products', 'Nut and Seed Products', 'Spices and Herbs', 'Legumes and Legume Products', 'Cereal Grains and Pasta', 'Breakfast Cereals'))
# ---- the labels: the addendum's score and the looks after it
s2 = open(R + 'score-2.out', encoding='utf-8').read(); g2 = lambda pat: re.search(pat, s2)
m2 = g2(r'the file: (\d+) products with a serving in grams and the four values; ALL (\d+), H (\d+), Z (\d+)'); lab = dict(products=int(m2.group(1)), ALL=int(m2.group(2)), H=int(m2.group(3)), Z=int(m2.group(4)))
lab['within10'] = float(g2(r'line A1 .*?([\d.]+) in 100 of').group(1)); lab['median'] = float(g2(r'line A2 .*?median ([\d.]+) over').group(1)); lab['Z_within10'] = float(g2(r'line A3 .*?([\d.]+) in 100 of').group(1))
m6 = g2(r'nearest the sum with the fibre left out: (\d+); with the fibre at 2: (\d+); the plain sum: (\d+); a tie of the first two: (\d+)'); lab['H_out'], lab['H_two'], lab['H_plain'], lab['H_tie'] = (int(x) for x in m6.groups()); assert lab['H_out'] + lab['H_two'] + lab['H_plain'] + lab['H_tie'] == lab['H']
lab['H_k'] = float(g2(r'line A5 .*?median ([\d.]+) over').group(1)); lab['within5'] = float(g2(r'ALL\s+\d+ products: .*?within 5 in 100: ([\d.]+);').group(1))
m7 = g2(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+)'); num['sheet2'] = dict(scored=int(m7.group(1)), held=int(m7.group(2)), failed=int(m7.group(3)), void=int(m7.group(4)), odds=m7.group(5), brier=m7.group(6)); num['sheet2_failed'] = [l.strip() for l in s2.split('\n') if 'FAILED' in l]
l4 = open(R + 'looks4.out', encoding='utf-8').read(); m8 = re.search(r'(\d+) products\. Label over the plain sum: median ([\d.]+),.*?median ([\d.]+)\.', l4); lab['meat_n'], lab['meat_over_plain'], lab['meat_over_particular'] = int(m8.group(1)), float(m8.group(2)), float(m8.group(3))
lab['within_13'] = float(re.search(r'within 13\.5 kilocalories of the plain sum: ([\d.]+) in 100', l4).group(1))
l5 = open(R + 'looks5.out', encoding='utf-8').read(); pl = [float(x) for x in re.findall(r'NOT PLAIN: ([\d.]+)', l5)]; assert len(pl) == 5; lab['noise_low'], lab['noise_high'] = min(pl), max(pl)          # what rounding alone puts in the class 'not plain', over five seeds
lab['H_not_plain'] = round(100 * (lab['H'] - lab['H_plain']) / lab['H'], 1)
l6 = open(R + 'looks6.out', encoding='utf-8').read()          # the labels that state their insoluble fibre, and those that state sugar alcohols (looks6.py)
m = re.search(r'of the (\d+) high in fibre \(6 g or more a serving\), (\d+)\.\n  high in fibre, insoluble fibre of 0\.01 g or more a serving \(and not more than the fibre\): (\d+) labels; in the middle (\d+) in 100 of their fibre is insoluble\n    of two sums, nearest the plain sum: (\d+) \([\d.]+ in 100\); the sum with the insoluble fibre left out: (\d+) ', l6)
assert m and int(m.group(1)) == lab['H'] and int(m.group(2)) == int(m.group(3)) and int(m.group(5)) + int(m.group(6)) == int(m.group(3)), 'looks6.out is not as expected'
lab['ins_n'], lab['ins_share'], lab['ins_plain'], lab['ins_out'] = int(m.group(3)), int(m.group(4)), int(m.group(5)), int(m.group(6))
m = re.search(r'for comparison, the (\d+) labels high in fibre that do not state their insoluble fibre: nearest the plain sum (\d+) \(', l6); assert m and int(m.group(1)) + lab['ins_n'] == lab['H']; lab['noins_n'], lab['noins_plain'] = int(m.group(1)), int(m.group(2))
m = re.search(r'of the (\d+) high in fibre: (\d+) \([\d.]+ in 100\)\.\n.*\n  the (\d+) of them that state sugar alcohols: nearest the plain sum (\d+) \(.*\n  the (\d+) that state none: nearest the plain sum (\d+) \(([\d.]+) in 100\); the fibre at 2: (\d+) \(([\d.]+)\); the fibre left out: (\d+) \(([\d.]+)\)', l6)
assert m and int(m.group(1)) == lab['H'] and int(m.group(2)) == int(m.group(3)) and int(m.group(3)) + int(m.group(5)) == lab['H'], 'looks6.out, sugar alcohols: not as expected'
lab['pol_n'], lab['pol_plain'], lab['nopol_n'], lab['nopol_shares'] = int(m.group(3)), int(m.group(4)), int(m.group(5)), [float(m.group(7)), float(m.group(9)), float(m.group(11))]
num['labels'] = lab
sc = open(R + 'score-1.out', encoding='utf-8').read(); m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+)', sc)
num['sheet'] = dict(scored=int(m.group(1)), held=int(m.group(2)), failed=int(m.group(3)), void=int(m.group(4)), odds=m.group(5), brier=m.group(6)); num['sheet_failed'] = [l.strip() for l in sc.split('\n') if 'FAILED' in l]
json.dump(num, open(R + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
page = dict(rows=[dict(name=x['name'], n=x['n'], ways={w: dict(p10=x['ways'][w]['p10'], median=x['ways'][w]['median'], p90=x['ways'][w]['p90']) for w in ('4', '2', '0')}) for x in num['Sf_cats']],
            all={w: dict(within5=num['Sf'][w]['within5'], over5=num['Sf'][w]['over5'], under5=num['Sf'][w]['under5']) for w in ('4', '2', '0')}, Sf_n=num['Sf_n'],
            labels=dict(ALL=lab['ALL'], within10=lab['within10'], H=lab['H'], H_plain=lab['H_plain'], noise_low=lab['noise_low'], noise_high=lab['noise_high'], ins_n=lab['ins_n'], ins_out=lab['ins_out']),
            foods=[dict(name=p['name'], p=p['p'], f=p['f'], c=p['c'], fibre=p['fibre'], table=p['table'], factors=p['factors']) for p in picks],
            S=dict(n=num['S']['n'], within5=num['S']['within5'], over5=num['S']['over5'], under5=num['S']['under5']), M=dict(n=num['M']['n'], within5=num['M']['within5']),
            foods_all=num['foods'], N=dict(n=num['N']['n']), n494=num['n494'])
json.dump(page, open(R + 'page-data.json', 'w', encoding='utf-8'), ensure_ascii=False)
print('numbers.json and page-data.json written: M %d, with factors %d (of them 4-9-4: %d; particular: %d), without %d; %d categories with 30 or more particular foods; %d foods picked' % (len(M), len(W), len(P494), len(S), len(N), len(rows), len(picks)))
print('S (finer factors): within 5 in 100: %(within5)s; the sum higher by more than 5: %(over5)s; lower by more than 5: %(under5)s; median %(median)s' % num['S']); print('Sf, three ways:', {w: (num['Sf'][w]['within5'], num['Sf'][w]['over5'], num['Sf'][w]['under5']) for w in '420'}); print('M:', num['M']['within5'], num['M']['within10'], '| labels noise:', lab['noise_low'], lab['noise_high'], lab['H_not_plain'])
for x in num['Sf_cats']: print('  %-22s %4d  ' % (x['name'], x['n']) + '   '.join('fibre at %s: %.3f [%.3f to %.3f]' % (w, x['ways'][w]['median'], x['ways'][w]['p10'], x['ways'][w]['p90']) for w in ('4', '2', '0')))
print('the lowest tenth and the highest ninetieth of any row, any way:', min(x['ways'][w]['p10'] for x in num['Sf_cats'] for w in '420'), max(x['ways'][w]['p90'] for x in num['Sf_cats'] for w in '420'))
print('labels:', lab)
for p in picks: print('  %-22s P %5.1f F %5.1f C %5.1f  sum %6.1f  table %6.1f  ratio %.3f  %s%s' % (p['name'], p['p'], p['f'], p['c'], p['sum'], p['table'], p['ratio'], 'factors ' + ' '.join('%.2f' % x for x in p['factors']) if p['factors'] else 'no factors', '' if p['inS'] else '  (not in S)'))
