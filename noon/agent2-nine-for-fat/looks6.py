"""looks6.py BFPD_DIR -- two looks made after the second searcher's report (not sealed; the figures of the sheets and of looks4 and looks5 were known).
LOOK 18: some labels state how much of their fibre does not dissolve.  Until 2016 the rule's way (C) took that part, and only that, off the
carbohydrate.  For the labels high in fibre that state it: is the label's energy nearest the plain sum, the sum with the insoluble fibre left
out, or the sum with all fibre left out?
LOOK 19: some labels state sugar alcohols, which the rule also lets a maker count for less than 4.  How many of the labels high in fibre do, and
what is left of look 17's shares without them?"""
import csv, os, sys, collections
D = sys.argv[1]; serv = {}
for r in csv.DictReader(open(os.path.join(D, 'Serving_size.csv'), encoding='utf-8', errors='replace', newline='')):
    try:
        if r['Serving_Size_UOM'] == 'g' and float(r['Serving_Size']) > 0: serv[r['NDB_No']] = float(r['Serving_Size'])
    except ValueError: pass
CODE = {'208': 'E', '203': 'P', '204': 'F', '205': 'C', '291': 'fib', '297': 'ins', '295': 'sol', '299': 'pol'}; val = {}
for r in csv.DictReader(open(os.path.join(D, 'Nutrients.csv'), encoding='utf-8', errors='replace', newline='')):
    k = CODE.get(r['Nutrient_Code'])
    if k is None or r['NDB_No'] not in serv or r['Derivation_Code'][:3] not in ('LCC', 'LCS'): continue
    if k == 'E' and r['Output_uom'].lower() != 'kcal': continue
    try: val.setdefault(r['NDB_No'], {})[k] = round(float(r['Output_value']) * serv[r['NDB_No']] / 100, 2)
    except ValueError: pass
prod = {n: v for n, v in val.items() if all(k in v for k in 'EPFC')}; B = lambda v: 4 * v['P'] + 9 * v['F'] + 4 * v['C']
ALL = sorted(n for n, v in prod.items() if v['E'] >= 100 and B(v) > 0); H = [n for n in ALL if prod[n].get('fib', 0) >= 6]
def nearest(E, sums):                                   # the name of the sum nearest the label's energy; the plain sum wins a tie, other ties are 'tie'
    d = {k: abs(E - s) for k, s in sums.items()}; m = min(d.values())
    if d['plain'] <= m + 1e-9: return 'plain'
    best = [k for k in d if d[k] <= m + 1e-9]; return best[0] if len(best) == 1 else 'tie'
pc = lambda a, b: '%.1f' % (100 * a / b) if b else '-'
print('LOOK 18. Labels that state their insoluble fibre. Of %d labels counted, %d state it; of the %d high in fibre (6 g or more a serving), %d.' % (len(ALL), sum(1 for n in ALL if 'ins' in prod[n]), len(H), sum(1 for n in H if 'ins' in prod[n])))
for floor in (0.01, 3.0):
    L = [n for n in H if prod[n].get('ins', 0) >= floor and prod[n]['ins'] <= prod[n]['fib'] + 0.5]
    two = collections.Counter(nearest(prod[n]['E'], {'plain': B(prod[n]), 'ins out': B(prod[n]) - 4 * prod[n]['ins']}) for n in L)
    three = collections.Counter(nearest(prod[n]['E'], {'plain': B(prod[n]), 'ins out': B(prod[n]) - 4 * prod[n]['ins'], 'all out': B(prod[n]) - 4 * prod[n]['fib']}) for n in L)
    four = collections.Counter(nearest(prod[n]['E'], {'plain': B(prod[n]), 'ins out': B(prod[n]) - 4 * prod[n]['ins'], 'at 2': B(prod[n]) - 2 * prod[n]['fib'], 'all out': B(prod[n]) - 4 * prod[n]['fib']}) for n in L)
    share = sorted(prod[n]['ins'] / prod[n]['fib'] for n in L)
    print('  high in fibre, insoluble fibre of %.2f g or more a serving (and not more than the fibre): %d labels; in the middle %.0f in 100 of their fibre is insoluble' % (floor, len(L), 100 * share[len(share) // 2] if share else 0))
    print('    of two sums, nearest the plain sum: %d (%s in 100); the sum with the insoluble fibre left out: %d (%s)' % (two['plain'], pc(two['plain'], len(L)), two['ins out'], pc(two['ins out'], len(L))))
    print('    of three sums, nearest the plain sum: %d (%s in 100); insoluble left out: %d (%s); all fibre left out: %d (%s); a tie of the last two: %d' % (three['plain'], pc(three['plain'], len(L)), three['ins out'], pc(three['ins out'], len(L)), three['all out'], pc(three['all out'], len(L)), three['tie']))
    print('    of four sums, nearest the plain sum: %d (%s in 100); insoluble left out: %d (%s); all fibre at 2: %d (%s); all fibre left out: %d (%s); ties: %d' % (four['plain'], pc(four['plain'], len(L)), four['ins out'], pc(four['ins out'], len(L)), four['at 2'], pc(four['at 2'], len(L)), four['all out'], pc(four['all out'], len(L)), four['tie']))
Hn = [n for n in H if 'ins' not in prod[n]]
def look17(L):
    c = collections.Counter(nearest(prod[n]['E'], {'plain': B(prod[n]), 'at 2': B(prod[n]) - 2 * prod[n]['fib'], 'all out': B(prod[n]) - 4 * prod[n]['fib']}) for n in L)
    return 'nearest the plain sum %d (%s in 100); the fibre at 2: %d (%s); the fibre left out: %d (%s); a tie of the last two: %d' % (c['plain'], pc(c['plain'], len(L)), c['at 2'], pc(c['at 2'], len(L)), c['all out'], pc(c['all out'], len(L)), c['tie'])
print('  for comparison, the %d labels high in fibre that do not state their insoluble fibre: %s' % (len(Hn), look17(Hn)))
print('  and the %d that state it: %s' % (len(H) - len(Hn), look17([n for n in H if 'ins' in prod[n]])))
print()
P = [n for n in ALL if prod[n].get('pol', 0) > 0]; HP = [n for n in H if prod[n].get('pol', 0) > 0]; Hq = [n for n in H if not prod[n].get('pol', 0) > 0]
print('LOOK 19. Labels that state sugar alcohols (more than none). Of %d labels counted: %d; of the %d high in fibre: %d (%s in 100).' % (len(ALL), len(P), len(H), len(HP), pc(len(HP), len(H))))
print('  the %d high in fibre: %s' % (len(H), look17(H)))
print('  the %d of them that state sugar alcohols: %s' % (len(HP), look17(HP)))
print('  the %d that state none: %s' % (len(Hq), look17(Hq)))
