"""agent3, 6 Dec 2026.  A LOOK, on no sheet, on a made-up column: does the rule about fractions lean the right way?
A straight line between two tenth days lies below the Sun's path while the Sun slows and above it while it quickens.
On the one circle of sun-year/, 1486 to 1506, rounded to the minute on every tenth day (Julian day number ending in
4): the nine days between filled (a) on the straight line rounded to the NEAREST minute, (b) by the dealing table
(every fraction counted up while the Sun slows, thrown away while it quickens).  Printed for each half of the year:
the mean of the filled place less the circle over the days between, and the greatest mean over the nine days of one
stretch, for (a) and for (b).     usage: bow_look.py OUT.json"""
import sys, json, math, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location('bp', '/home/agent3/regio-year/sun-table/behind_print_lib.py'); bp = importlib.util.module_from_spec(spec); spec.loader.exec_module(bp)
spec2 = importlib.util.spec_from_file_location('dt', '/home/agent3/regio-year/sun-table/deal_table.py'); dt = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(dt)
jdn = bp.jdn; J0 = bp.J0; c = lambda j: 60.0 * float(bp.model(np.array([float(j - J0)]))[0]); ja = [j for j in range(jdn(1485, 12, 1), jdn(1507, 1, 31)) if j % 10 == 4]; A = {j: int(round(c(j))) for j in ja}
res = {'slowing': {'nearest': [], 'table': []}, 'quickening': {'nearest': [], 'table': []}}
for j in ja[1:-2]:
    D = A[j + 10] - A[j]; Dm = A[j] - A[j - 10]; Dp = A[j + 20] - A[j + 10]
    if Dm == Dp: continue
    slow = Dm > Dp; cs = np.cumsum(dt.deal(D, slow)); k = 'slowing' if slow else 'quickening'
    res[k]['nearest'].append(float(np.mean([A[j] + math.floor(i * D / 10.0 + 0.5) - c(j + i) for i in range(1, 10)]))); res[k]['table'].append(float(np.mean([A[j] + int(cs[i - 1]) - c(j + i) for i in range(1, 10)])))
out = {}
for k in res:
    a, b = np.array(res[k]['nearest']), np.array(res[k]['table']); out[k] = {'stretches': len(a), 'nearest_mean': float(a.mean()), 'nearest_extreme': float(a.min() if k == 'slowing' else a.max()), 'table_mean': float(b.mean()), 'table_extreme': float(b.max() if k == 'slowing' else b.min())}
    print('%s (%d stretches): straight line rounded to the nearest minute: the days between stand %+.2f minutes of arc from the circle on average (the worst stretch %+.2f); by the table: %+.2f (the furthest stretch %+.2f)' % (k, len(a), out[k]['nearest_mean'], out[k]['nearest_extreme'], out[k]['table_mean'], out[k]['table_extreme']))
json.dump(out, open(sys.argv[1], 'w'), indent=1)
