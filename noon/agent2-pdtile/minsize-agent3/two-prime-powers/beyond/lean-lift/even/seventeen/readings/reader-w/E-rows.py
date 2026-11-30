"""copy E: rows of v5/data.json and v4/data.json for 14..26 marks, counts as shares; which rows use which marking."""
import json, sys
from fractions import Fraction as F
for v in ('v4', 'v5'):
    d = json.load(open('/home/agent3/signspicture/%s/data.json' % v))
    print(v, type(d).__name__, list(d.keys())[:20] if isinstance(d, dict) else len(d))
    rows = d['rows'] if isinstance(d, dict) and 'rows' in d else d
    if isinstance(rows, dict):
        print(' keys of rows', list(rows.keys())[:10]); continue
    for r in rows:
        if 14 <= r['m'] <= 26:
            print(' ', {k: (v2 if not isinstance(v2, (list, str)) or len(str(v2)) < 130 else str(v2)[:130] + '...') for k, v2 in r.items()})
    print(' keys of a row:', sorted(rows[0].keys()))
    if isinstance(d, dict):
        for k in d:
            if k != 'rows': print(' top key', k, str(d[k])[:300])
for m, c in ((16, 15218), (17, 17394), (18, 57604), (18, 57554), (20, 219190), (20, 218838), (22, 836120), (22, 835224), (19, 65526)):
    print(m, c, F(c, 2**m), float(F(c, 2**m)), float(F(c, 2**m)) * m**0.5)
