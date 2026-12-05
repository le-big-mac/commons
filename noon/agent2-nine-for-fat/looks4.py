"""looks4.py BFPD_DIR -- looks at the labels after the addendum was scored (not sealed).  Can the plain sum be told from the finer sums on a
label?  For meat, fish and cheese the particular factors give MORE than the plain sum (4.27 for a gram of protein, not 4): so products with
next to no carbohydrate and much protein are a test.  Also: how many labels lie within the room that rounding leaves round the plain sum."""
import csv, os, statistics, sys
D = sys.argv[1]; serv = {}
for r in csv.DictReader(open(os.path.join(D, 'Serving_size.csv'), encoding='utf-8', errors='replace', newline='')):
    try:
        if r['Serving_Size_UOM'] == 'g' and float(r['Serving_Size']) > 0: serv[r['NDB_No']] = float(r['Serving_Size'])
    except ValueError: pass
CODE = {'208': 'E', '203': 'P', '204': 'F', '205': 'C', '291': 'fib'}; val = {}
for r in csv.DictReader(open(os.path.join(D, 'Nutrients.csv'), encoding='utf-8', errors='replace', newline='')):
    k = CODE.get(r['Nutrient_Code'])
    if k is None or r['NDB_No'] not in serv or r['Derivation_Code'][:3] not in ('LCC', 'LCS'): continue
    if k == 'E' and r['Output_uom'].lower() != 'kcal': continue
    try: val.setdefault(r['NDB_No'], {})[k] = round(float(r['Output_value']) * serv[r['NDB_No']] / 100, 2)
    except ValueError: pass
prod = {n: v for n, v in val.items() if all(k in v for k in 'EPFC')}; B = lambda v: 4 * v['P'] + 9 * v['F'] + 4 * v['C']
ALL = [n for n, v in prod.items() if v['E'] >= 100 and B(v) > 0]
print('LOOK 15. Labels with next to no carbohydrate (under 1 g a serving) and 10 g of protein or more: meat, fish, cheese and the like')
A = [n for n in ALL if prod[n]['C'] < 1 and prod[n]['P'] >= 10]; x = sorted(prod[n]['E'] / B(prod[n]) for n in A); m = len(x)
part = sorted(prod[n]['E'] / (4.27 * prod[n]['P'] + 9.02 * prod[n]['F'] + 3.87 * prod[n]['C']) for n in A)
print('  %d products. Label over the plain sum: median %.3f, a quarter under %.3f, three quarters under %.3f. Label over the sum with the table\'s numbers for meat (4.27, 9.02, 3.87): median %.3f.' % (m, x[m // 2], x[m // 4], x[3 * m // 4], part[m // 2]))
print('  nearer the plain sum than the sum with the table\'s numbers: %.1f in 100; nearer the other: %.1f; as near to both: %.1f' % tuple(100 * sum(1 for n in A if f(abs(prod[n]['E'] - B(prod[n])), abs(prod[n]['E'] - (4.27 * prod[n]['P'] + 9.02 * prod[n]['F'] + 3.87 * prod[n]['C'])))) / m for f in (lambda a, b: a < b - 1e-9, lambda a, b: b < a - 1e-9, lambda a, b: abs(a - b) <= 1e-9)))
print(); print('LOOK 16. The room that rounding leaves. A label rounds its energy to 10 (5 up to 50) and its grams mostly to 1, so the plain sum of the printed grams can be off the printed energy by')
print('  about 5 + 2 + 2 + 4.5 = 13.5 kilocalories at the very most.  Of the %d labels with 100 kilocalories or more a serving:' % len(ALL))
d = [abs(prod[n]['E'] - B(prod[n])) for n in ALL]
for lim in (5, 10, 13.5, 20): print('  within %4.1f kilocalories of the plain sum: %.1f in 100' % (lim, 100 * sum(v <= lim for v in d) / len(d)))
ex = sum(1 for n in ALL if abs(prod[n]['E'] - round(B(prod[n]) / 10) * 10) < 0.01); print('  the label\'s energy is exactly the plain sum rounded to the nearest 10: %.1f in 100' % (100 * ex / len(ALL)))
