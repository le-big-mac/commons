"""made_up.py OUT_DIR -- a made-up table of thirty-one foods in the files and columns of the USDA's download, built so that the answers to
lines 1 to 4 and 13 to 17 of the sheet are known beforehand; it prints those answers.  (The other lines are about the USDA's categories
with thirty foods or more: this table does not feed them, and the scorer is run on it with --only.)"""
import csv, os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
# name, category, P, F, C, alcohol or None, factors or None, A as "the table" has it (None: made from the factors)
foods = [
 ('lean fish',      15, 20.0,  1.0,  0.0, None, (4.27, 9.02, 3.87), None),   # G 89, A 94.42: ratio 0.943, outside 5, within 10, below
 ('fat beef',       13, 18.0, 20.0,  0.0, None, (4.27, 9.02, 3.87), None),   # G 252, A 257.26: 0.980, within 5, below
 ('milk',            1,  3.2,  3.3,  4.8, None, (4.27, 8.79, 3.87), None),   # G 61.7, A 61.25: 1.007, within 5, above
 ('oil',             4,  0.0, 100.0, 0.0, None, (4.0, 8.84, 4.0), None),     # G 900, A 884: 1.018, within 5
 ('apple',           9,  0.3,  0.2, 13.8, None, (3.36, 8.37, 3.60), None),   # G 58.2, A 52.36: 1.112, outside 10
 ('spinach',        11,  2.9,  0.4,  3.6, None, (2.44, 8.37, 3.57), None),   # G 29.6, A 23.28: 1.272, outside 10
 ('almonds',        12, 21.0, 50.0, 22.0, None, (3.47, 8.37, 4.07), None),   # G 622, A 580.9: 1.071, outside 5, within 10
 ('biscuit',        18,  6.0, 10.0, 70.0, None, (4.0, 9.0, 4.0), None),      # G 394 = A: within 5; factors exactly 4, 9, 4
 ('a wrong row',    18,  5.0,  5.0, 50.0, None, (4.0, 9.0, 4.0), 300.0),     # made from factors 265, table says 300: line 13 fails for it; G/A 0.883: outside 10, below
 ('ready meal',     22,  8.0,  6.0, 15.0, None, None, 146.0),                # no factors; G 146: within 5
 ('fibre bar',      23, 10.0, 10.0, 60.0, None, None, 330.0),                # no factors; G 370: 1.121, outside 10
 ('lettuce water',  11,  0.5,  0.1,  1.0, None, (2.44, 8.37, 3.57), None),   # A 5.6: under 20, not in M; in F
 ('wine',           14,  0.1,  0.0,  2.6, 10.6, (4.0, 9.0, 4.0), None),      # in L: A = 0.4 + 10.4 + 73.458 = 84.258; G + 7 alc = 85: within 5; factors exactly 4, 9, 4
 ('a liqueur',      14,  0.0,  0.3, 32.0, 26.0, (4.0, 9.0, 3.87), 320.0),    # in L: G + 7 alc = 312.7; table says 320: 0.977 within 5; made from factors 306.7: line 13 fails for it
] + [('ready meal %d' % k, 22, 8.0, 6.0, 15.0, None, None, 146.0) for k in range(2, 8)] + [          # six more without factors, G = A
 ('bran bar %d' % k, 23, 10.0, 10.0, 60.0, None, None, 342.6) for k in (1, 2)] + [                    # two without factors: G 370, ratio 1.080: outside 5, within 10
 ('spirit %d' % k, 14, 0.0, 0.0, 0.0, 33.4, None, 231.5) for k in range(1, 9)] + [                    # eight in L: 7 x 33.4 = 233.8 against 231.5: within 5
 ('odd beer', 14, 0.5, 0.0, 3.6, 3.9, None, 60.0)]                                                    # in L: G + 7 alc = 43.7 against 60: outside
rows_food, rows_fn, rows_conv, rows_fac = [], [], [], []; nid = 0
for i, (name, c, P, Fa, C, alc, fc, A) in enumerate(foods):
    fid = str(900000 + i); made = None if fc is None else fc[0] * P + fc[1] * Fa + fc[2] * C + 6.93 * (alc or 0)
    A = made if A is None else A; kj = 4.184 * A if name != 'a wrong row' else 1000.0          # one food's kilojoules are wrong on purpose
    rows_food.append(dict(fdc_id=fid, data_type='sr_legacy_food', description=name, food_category_id=str(c), publication_date='2019-04-01'))
    for n, a in (('1008', A), ('1062', kj), ('1003', P), ('1004', Fa), ('1005', C)) + ((('1018', alc),) if alc is not None else ()):
        nid += 1; rows_fn.append(dict(id=str(nid), fdc_id=fid, nutrient_id=n, amount=repr(round(a, 3)), data_points='', derivation_id='', min='', max='', median='', footnote='', min_year_acquired=''))
    if fc is not None:
        rows_conv.append(dict(id=str(5000 + i), fdc_id=fid)); rows_fac.append(dict(food_nutrient_conversion_factor_id=str(5000 + i), protein_value=repr(fc[0]), fat_value=repr(fc[1]), carbohydrate_value=repr(fc[2])))
def wr(name, rows, cols):
    with open(os.path.join(out, name), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols, quoting=csv.QUOTE_ALL); w.writeheader(); w.writerows(rows)
wr('food.csv', rows_food, ['fdc_id', 'data_type', 'description', 'food_category_id', 'publication_date'])
wr('food_nutrient.csv', rows_fn, ['id', 'fdc_id', 'nutrient_id', 'amount', 'data_points', 'derivation_id', 'min', 'max', 'median', 'footnote', 'min_year_acquired'])
wr('food_nutrient_conversion_factor.csv', rows_conv, ['id', 'fdc_id']); wr('food_calorie_conversion_factor.csv', rows_fac, ['food_nutrient_conversion_factor_id', 'protein_value', 'fat_value', 'carbohydrate_value'])
wr('food_category.csv', [dict(id=str(k), code='', description=d) for k, d in ((1, 'Dairy and Egg Products'), (4, 'Fats and Oils'), (9, 'Fruits and Fruit Juices'), (11, 'Vegetables and Vegetable Products'), (12, 'Nut and Seed Products'), (13, 'Beef Products'), (14, 'Beverages'), (15, 'Finfish and Shellfish Products'), (18, 'Baked Products'), (22, 'Meals, Entrees, and Side Dishes'), (23, 'Snacks'))], ['id', 'code', 'description'])
print("""BY HAND, for the made-up table of 31 foods: M has 19 (all but 'lettuce water' and the eleven with alcohol); F has 12; N has 10; L has 11.
line 1: within 5 in 100: fat beef, milk, oil, biscuit, the seven ready meals = 11 of 19 = 57.9 in 100 (holds)
line 2: within 10 in 100: those eleven, lean fish, almonds, the two bran bars = 15 of 19 = 78.9 (holds)
line 3: the ratios in order: 0.883, 0.943, 0.980, eight of 1.000, 1.007, 1.018, 1.071, 1.080, 1.080, 1.112, 1.121, 1.272: the tenth of nineteen is 1.000 (holds)
line 4: below 1: a wrong row, lean fish, fat beef = 3 of 19 = 15.8 (fails: under 33)
line 13: made again from the factors: all of F but 'a wrong row' and 'a liqueur' = 10 of 12 = 83.3 (fails: under 90)
line 14: exactly 4, 9, 4: biscuit, a wrong row, wine = 3 of 12 = 25.0 (holds)
line 15: without factors, within 5: the seven ready meals of ten = 70.0 (holds, at its edge)
line 16: with 7 for alcohol, within 5: wine, a liqueur, eight spirits = 10 of 11 = 90.9 (holds)
line 17: kilojoules: all but 'a wrong row' = 30 of 31 = 96.8 (fails: under 98)""")
