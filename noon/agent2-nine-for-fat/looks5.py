"""looks5.py BFPD_DIR -- how much of "the label counts its fibre for less" is rounding alone?  (The checker's test in its second look, done again
by my own program; not sealed.)  Each label high in fibre lends its grams of fibre to a label that has next to none (under 1 g a serving) and
an energy within 10 in 100 of its own, picked by a fixed seed; that label, which cannot have left any fibre out, is then sorted as the real one
was: nearest the plain sum, the sum with the borrowed fibre at 2, or the sum with it left out.  What comes out "not plain" is noise."""
import bisect, csv, os, random, sys, collections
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
ALL = sorted(n for n, v in prod.items() if v['E'] >= 100 and B(v) > 0); H = [n for n in ALL if prod[n].get('fib', 0) >= 6]; Z = sorted((n for n in ALL if 'fib' in prod[n] and prod[n]['fib'] < 1), key=lambda n: (prod[n]['E'], n)); zE = [prod[n]['E'] for n in Z]
def nearest(E, b, f):
    d = {w: abs(E - (b - (4 - w) * f)) for w in (4, 2, 0)}; m = min(d.values())
    if d[4] <= m + 1e-9: return 4
    if abs(d[2] - d[0]) <= 1e-9: return None
    return 2 if d[2] < d[0] else 0
real = collections.Counter(nearest(prod[n]['E'], B(prod[n]), prod[n]['fib']) for n in H)
print('LOOK 17. The %d labels high in fibre, as they are: nearest the plain sum %.1f in 100; the fibre at 2: %.1f; the fibre left out: %.1f' % (len(H), 100 * real[4] / len(H), 100 * real[2] / len(H), 100 * real[0] / len(H)))
print('  not nearest the plain sum: %.1f in 100' % (100 * (len(H) - real[4]) / len(H)))
for seed in (4122026, 1, 2, 3, 4):
    rng = random.Random(seed); fake = collections.Counter(); none = 0
    for n in H:
        E = prod[n]['E']; lo = bisect.bisect_left(zE, 0.9 * E); hi = bisect.bisect_right(zE, 1.1 * E)
        if hi <= lo: none += 1; continue
        z = prod[Z[rng.randrange(lo, hi)]]; fake[nearest(z['E'], B(z), prod[n]['fib'])] += 1
    m = sum(fake.values()); print('  with the fibre lent to labels that have none (seed %d; %d labels found a partner, %d did not): nearest the plain sum %.1f in 100; the fibre at 2: %.1f; the fibre left out: %.1f; NOT PLAIN: %.1f' % (seed, m, none, 100 * fake[4] / m, 100 * fake[2] / m, 100 * fake[0] / m, 100 * (m - fake[4]) / m))
