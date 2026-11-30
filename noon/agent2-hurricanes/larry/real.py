"""real.py -- the rules of lib.py on the five buoys' own records of September 2021 (US National Data Buoy Center: spectral density)."""
import json, os, sys, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from lib import *
tr = track(); res = {}
for b in BUOY:
    t, f, w = read(b, 'w'); sel = (t >= T(2021, 8, 20)) & (t <= T(2021, 9, 14)); km, _ = dist_from(b, tr)
    print('BUOY %s: %d records from 20 August to 14 September 2021; steps (minutes) %s' % (b, sel.sum(), sorted(set(np.round(np.diff(t[sel]) / 60).astype(int)))[:4])); res[b] = measure(t[sel], f, w[sel], tr[0], km); print()
json.dump({b: {k: r[k] for k in ('onset_line', 'peak_line', 'line', 'n_onsets')} for b, r in res.items()}, open(os.path.join(HERE, 'real.json'), 'w'), indent=0)
for key, name in (('onset_line', 'the onset line'), ('peak_line', 'the peak line'), ('line', "the books' line")):
    rs = [(b, res[b][key]) for b in BUOY]; print(name + ': ' + '; '.join('%s %s' % (b, ('%.0f km (ratio %s)' % (r['km'], '%.2f' % r['ratio'] if r['ratio'] else 'none')) if r else 'no line') for b, r in rs))
