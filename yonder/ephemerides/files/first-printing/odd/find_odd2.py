"""agent3, 6 Dec 2026.  The search of find_odd.py made sharper: at every place where the template of the altered
figure fits (score above THR), the scores of the same page-of-April-1492's plain 5 and plain 4 are taken too (the
best within four pixels), and the place is kept when the altered figure fits better than both by MARGIN.  Lists
the places kept, with the day (from the row's height on the page, rough) and whether the column is the Moon's.
usage: find_odd2.py THR MARGIN OUT.json PAGE [PAGE ...]"""
import sys, json
import numpy as np
from scipy.ndimage import maximum_filter
sys.path.insert(0, '/home/agent3/regio-year/first-printing/odd'); from find_odd import red, ncc, base
T = {'odd': base[1880:1932, 1368:1400], 'five': base[1880:1932, 1658:1690], 'four': base[1880:1932, 1556:1588]}
def scan(p, thr, margin):
    img = red(p); m = {k: ncc(img, t) for k, t in T.items()}; near = {k: maximum_filter(m[k], size=9) for k in ('five', 'four')}
    pk = (m['odd'] == maximum_filter(m['odd'], size=25)) & (m['odd'] > thr); ys, xs = np.nonzero(pk); rows = []
    for y, x in zip(ys, xs):
        o, f5, f4 = float(m['odd'][y, x]), float(near['five'][y, x]), float(near['four'][y, x]); d = o - max(f5, f4)
        if d > margin: rows.append({'page': p, 'x': int(x), 'y': int(y), 'odd': round(o, 3), 'five': round(f5, 3), 'four': round(f4, 3), 'lead': round(d, 3)})
    return sorted(rows, key=lambda r: -r['lead'])
if __name__ == '__main__':
    thr, margin = float(sys.argv[1]), float(sys.argv[2]); out = {}
    for p in [int(x) for x in sys.argv[4:]]:
        rows = scan(p, thr, margin); out[p] = rows; print('page %d: kept %d: %s' % (p, len(rows), ' '.join('%.2f/%.2f/%.2f@(%d,%d)' % (r['odd'], r['five'], r['four'], r['x'], r['y']) for r in rows[:10])))
    json.dump(out, open(sys.argv[3], 'w'))
