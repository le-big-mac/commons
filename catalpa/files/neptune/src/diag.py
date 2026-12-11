# diag.py: the search's own checks in the runs' tables. usage: diag.py TABLE.tsv [...]
import csv, sys, numpy as np
from collections import defaultdict
for path in sys.argv[1:]:
    d = defaultdict(list); t = defaultdict(list); tot = fail = stuck = 0; cells = set(); twelve = set(); stuckcell = defaultdict(int)
    for r in csv.DictReader(open(path), delimiter='\t'):
        if int(r['draw']) < 0: continue
        key = (r['label'], r['shift'], r['family']); cells.add(key)
        tot += 1; fail += int(r['failed']); stuck += int(r['status']) == 0; stuckcell[key] += int(r['status']) == 0
        if int(r['nstart']) == 12 and r['family'] not in ('w36c', 'bode', 'truec'): twelve.add(key)
        if r['chi2_all_sectors'] != 'nan': d[key].append(float(r['chi2_all_sectors']) < float(r['chi2']) - 0.5)
        if r['chi2_from_truth'] != 'nan': t[key].append(float(r['chi2_from_truth']) < float(r['chi2']) - 0.5)
    print(f'{path}: {len(cells)} cells, {tot} fits; failed {fail}; stopped at the limit of evaluations {stuck} (the most in one cell {max(stuckcell.values())});')
    print(f'   refining all twelve sectors ended lower by more than 0.5: {int(sum(map(sum, d.values())))} of {sum(map(len, d.values()))} checked fits (the most in one cell {max(map(sum, d.values()))} of 10); cells done again with all sectors: {len(twelve)}')
    if t:
        worst = sorted(((np.mean(v), k) for k, v in t.items()), reverse=True)[:5]
        byfam = defaultdict(list)
        for k, v in t.items(): byfam[k[2]].extend(v)
        print(f'   a start from the real orbit ended lower by more than 0.5: {int(sum(map(sum, t.values())))} of {sum(map(len, t.values()))} fits; by family: ' + ', '.join(f'{f} {np.mean(v):.4f}' for f, v in sorted(byfam.items())) + '; the worst cells: ' + ', '.join(f'{k[0]} {k[1]} {k[2]} {m:.2f}' for m, k in worst))
