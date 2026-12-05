"""score2.py BFPD_DIR -- the addendum's six lines, scored on the USDA's Branded Food Products Database as downloaded (Serving_size.csv,
Nutrients.csv).  Prints each line's figure, then a tally; with --looks, some figures besides that were not sealed."""
import csv, os, statistics, sys, collections
D = sys.argv[1]; looks = '--looks' in sys.argv
serv = {}
for r in csv.DictReader(open(os.path.join(D, 'Serving_size.csv'), encoding='utf-8', errors='replace', newline='')):
    try:
        if r['Serving_Size_UOM'] == 'g' and float(r['Serving_Size']) > 0: serv[r['NDB_No']] = float(r['Serving_Size'])
    except ValueError: pass
CODE = {'208': 'E', '203': 'P', '204': 'F', '205': 'C', '291': 'fib'}; val = {}
for r in csv.DictReader(open(os.path.join(D, 'Nutrients.csv'), encoding='utf-8', errors='replace', newline='')):
    k = CODE.get(r['Nutrient_Code'])
    if k is None or r['NDB_No'] not in serv or r['Derivation_Code'][:3] not in ('LCC', 'LCS'): continue
    if k == 'E' and r['Output_uom'].lower() != 'kcal': continue
    try: val.setdefault(r['NDB_No'], {})[k] = round(float(r['Output_value']) * serv[r['NDB_No']] / 100, 2)          # back to the serving; to two places, so that a label's 100 does not come back as 99.99999
    except ValueError: pass
prod = {n: v for n, v in val.items() if all(k in v for k in 'EPFC')}
B = lambda v: 4 * v['P'] + 9 * v['F'] + 4 * v['C']
ALL = [n for n, v in prod.items() if v['E'] >= 100 and B(v) > 0]; H = [n for n in ALL if prod[n].get('fib', 0) >= 6]; Z = [n for n in ALL if 'fib' in prod[n] and prod[n]['fib'] < 1]
share = lambda lst, ok: 100 * sum(1 for n in lst if ok(prod[n])) / len(lst)
w10 = lambda v: abs(v['E'] - B(v)) <= 0.10 * B(v)
def nearest(v):          # which of the three sums is nearest the label's energy: 4, 2 or 0 for the fibre; a tie with the plain sum goes to the plain sum, a tie between the others to neither
    d = {f: abs(v['E'] - (B(v) - (4 - f) * v['fib'])) for f in (4, 2, 0)}; m = min(d.values())
    if d[4] <= m + 1e-9: return 4
    if abs(d[2] - d[0]) <= 1e-9: return None
    return 2 if d[2] < d[0] else 0
kk = lambda v: 4 + (v['E'] - B(v)) / v['fib']
def void(lst): return len(lst) < 100
print('the file: %d products with a serving in grams and the four values; ALL %d, H %d, Z %d' % (len(prod), len(ALL), len(H), len(Z)))
near = collections.Counter(nearest(prod[n]) for n in H) if H else {}
LINES = {
 'A1': (0.75, lambda: (None, 'void') if void(ALL) else (lambda s: (s >= 80, '%.1f in 100 of %d products' % (s, len(ALL))))(share(ALL, w10))),
 'A2': (0.70, lambda: (None, 'void') if void(ALL) else (lambda m: (0.97 <= m <= 1.01, 'median %.3f over %d products' % (m, len(ALL))))(statistics.median(prod[n]['E'] / B(prod[n]) for n in ALL))),
 'A3': (0.70, lambda: (None, 'void') if void(Z) else (lambda s: (s >= 85, '%.1f in 100 of %d products' % (s, len(Z))))(share(Z, w10))),
 'A4': (0.55, lambda: (None, 'void') if void(H) else (lambda s: (30 <= s <= 65, 'the plain sum is nearest for %.1f in 100 of %d products' % (s, len(H))))(100 * near[4] / len(H))),
 'A5': (0.60, lambda: (None, 'void') if void(H) else (lambda m: (2 <= m <= 4, 'median %.2f over %d products' % (m, len(H))))(statistics.median(kk(prod[n]) for n in H))),
 'A6': (0.60, lambda: (None, 'void') if void(H) else (near[0] > near[2], 'nearest the sum with the fibre left out: %d; with the fibre at 2: %d; the plain sum: %d; a tie of the first two: %d' % (near[0], near[2], near[4], near[None]))),
}
held = failed = nvoid = 0; odds = []; brier = []
for k in sorted(LINES):
    p, fn = LINES[k]; ok, what = fn()
    if ok is None: nvoid += 1; print('line %s  VOID    %s' % (k, what)); continue
    held += ok; failed += not ok; odds.append(p); brier.append((p - (1 if ok else 0)) ** 2); print('line %s  %-6s  (odds %.2f)  %s' % (k, 'held' if ok else 'FAILED', p, what))
n = held + failed
print('SCORE: %d lines scored, %d held, %d failed, %d void; the odds said %.2f on average; Brier %.3f' % (n, held, failed, nvoid, sum(odds) / n if n else 0, sum(brier) / n if n else 0))
if looks:
    print(); print('LOOKS (not sealed).')
    for name, lst in (('ALL', ALL), ('Z', Z), ('H', H)):
        if not lst: continue
        x = sorted(prod[n]['E'] / B(prod[n]) for n in lst); m = len(x); print('  %-3s %6d products: label over plain sum: median %.3f, tenth %.3f, ninetieth %.3f; within 5 in 100: %.1f; within 10: %.1f; label lower by more than 10: %.1f; higher by more than 10: %.1f' % (name, m, x[m // 2], x[m // 10], x[9 * m // 10], 100 * sum(abs(v - 1) <= 0.05 for v in x) / m, 100 * sum(abs(v - 1) <= 0.10 for v in x) / m, 100 * sum(v < 0.9 for v in x) / m, 100 * sum(v > 1.1 for v in x) / m))
    for lo, hi in ((0, 1), (1, 3), (3, 6), (6, 10), (10, 1000)):
        L = [n for n in ALL if 'fib' in prod[n] and lo <= prod[n]['fib'] < hi]
        if len(L) >= 30:
            c = collections.Counter(nearest(prod[n]) for n in L) if lo >= 3 else None
            print('  fibre %2d to %4d g a serving: %6d products; median of label over plain sum %.3f%s' % (lo, hi, len(L), statistics.median(prod[n]['E'] / B(prod[n]) for n in L), '' if c is None else '; nearest the plain sum %.0f in 100, the fibre at 2 %.0f, the fibre left out %.0f; median implied calories for a gram of fibre %.1f' % (100 * c[4] / len(L), 100 * c[2] / len(L), 100 * c[0] / len(L), statistics.median(kk(prod[n]) for n in L))))
    if H:
        ks = sorted(kk(prod[n]) for n in H); m = len(ks); print('  H: implied calories for a gram of fibre: a quarter under %.1f, the median %.1f, three quarters under %.1f' % (ks[m // 4], ks[m // 2], ks[3 * m // 4]))
        hist = collections.Counter(max(-3, min(7, round(k))) for k in ks); print('  H: products by implied calories for a gram of fibre, rounded (ends gathered): ' + '  '.join('%d: %d' % (k, hist[k]) for k in sorted(hist)))
