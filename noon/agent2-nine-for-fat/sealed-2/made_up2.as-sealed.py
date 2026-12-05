"""made_up2.py OUT_DIR -- a made-up file of branded foods in the two files and columns of the USDA's download, built so that the answers to the
addendum's six lines are known beforehand; it prints them.  (Lists under 100 products are void by the sheet; the scorer is given 100 copies
of each product, which changes no share.)"""
import csv, os, sys
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
# name, serving g, per serving: E, P, F, C, fibre (None: no value), unit of the serving, derivation code
base = [
 ('plain 1',   50, 200, 5, 8, 27, 0.0, 'g', 'LCCS'),     # B 200: ratio 1.000; Z; within 10
 ('plain 2',   40, 150, 3, 6, 21, 0.5, 'g', 'LCCS'),     # B 150: 1.000; Z; within 10
 ('low label', 30, 100, 4, 4, 20, 0.0, 'g', 'LCSE'),     # B 132: 0.758; Z; outside 10
 ('no fibre value', 30, 120, 2, 4, 19, None, 'g', 'LCCS'),   # B 120: 1.000; in ALL; in neither H nor Z
 ('bran A',    60, 200, 6, 2, 50, 10.0, 'g', 'LCCS'),    # B 242; fibre at 2: 222; left out: 202: nearest the fibre left out; k = 4 - 42/10 = -0.2; ratio 0.826: outside 10
 ('bran B',    60, 220, 6, 2, 50, 10.0, 'g', 'LCCS'),    # nearest the fibre at 2 (222); k = 1.8; ratio 0.909: within 10
 ('bran C',    60, 240, 6, 2, 50, 10.0, 'g', 'LCCS'),    # nearest the plain sum (242); k = 3.8; ratio 0.992
 ('bran D',    60, 232, 6, 2, 50, 10.0, 'g', 'LCCS'),    # 232 is as far from 242 as from 222: a tie, which goes to the plain sum; k = 3.0; ratio 0.959
 ('bran E',    60, 212, 6, 2, 50, 10.0, 'g', 'LCCS'),    # 212 is as far from 222 as from 202: a tie of the other two, for neither; k = 1.0; ratio 0.876: outside 10
 ('small',     10,  40, 1, 2,  5, 0.0, 'g', 'LCCS'),     # under 100 kilocalories a serving: in no list
 ('a drink',  240, 110, 0, 0, 28, 0.0, 'ml', 'LCCS'),    # a serving in millilitres: not counted
 ('given per 100', 50, 200, 5, 8, 27, 0.0, 'g', 'LCGA'), # not calculated from a serving: not counted
]
with open(os.path.join(out, 'Serving_size.csv'), 'w', encoding='utf-8', newline='') as fs, open(os.path.join(out, 'Nutrients.csv'), 'w', encoding='utf-8', newline='') as fn:
    ws = csv.writer(fs, quoting=csv.QUOTE_ALL); wn = csv.writer(fn, quoting=csv.QUOTE_ALL)
    ws.writerow(['NDB_No', 'Serving_Size', 'Serving_Size_UOM', 'Household_Serving_Size', 'Household_Serving_Size_UOM', 'Preparation_State']); wn.writerow(['NDB_No', 'Nutrient_Code', 'Nutrient_name', 'Derivation_Code', 'Output_value', 'Output_uom'])
    for i, (name, sv, E, P, F, C, fib, uom, code) in enumerate(base):
        for k in range(100):
            nid = str(45000000 + 1000 * i + k); ws.writerow([nid, repr(float(sv)), uom, '1.0', 'PIECE', ''])
            for c, nm, x, u in (('208', 'Energy', E, 'kcal'), ('203', 'Protein', P, 'g'), ('204', 'Total lipid (fat)', F, 'g'), ('205', 'Carbohydrate, by difference', C, 'g')) + ((('291', 'Fiber, total dietary', fib, 'g'),) if fib is not None else ()):
                wn.writerow([nid, c, nm, code, repr(round(100.0 * x / sv, 6)), u])
print("""BY HAND, for the made-up file (each product a hundred times): counted are the first ten kinds = 1000 products; ALL = the first nine = 900; H = the five brans = 500; Z = plain 1, plain 2, low label = 300.
line A1: within 10 in 100 of the plain sum: plain 1, plain 2, no fibre value, bran B, C, D = 6 of 9 = 66.7 (fails: under 80)
line A2: the ratios in order: 0.758, 0.826, 0.876, 0.909, 0.959, 0.992, 1.000, 1.000, 1.000: the median is 0.959 (fails: under 0.97)
line A3: Z within 10: plain 1 and plain 2 of three = 66.7 (fails: under 85)
line A4: the plain sum nearest: bran C and bran D (its tie) = 2 of 5 = 40.0 (holds)
line A5: k in order: -0.2, 1.0, 1.8, 3.0, 3.8: the median is 1.8 (fails: under 2)
line A6: nearest the fibre left out: bran A (100 products); nearest the fibre at 2: bran B (100): not more (fails); the plain sum 200; a tie of the first two: 100""")
