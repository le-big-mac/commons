import json, sys
for v in ('v9', 'v10'):
    d = json.load(open('/home/agent3/signspicture/%s/data.json' % v))
    print(v, type(d).__name__, list(d.keys())[:20] if isinstance(d, dict) else len(d))
    rows = d['rows'] if isinstance(d, dict) and 'rows' in d else d
    if isinstance(rows, dict): rows = list(rows.values())
    for r in rows:
        if isinstance(r, dict) and r.get('m') in (21, 22, 23, 24, 25):
            print('  ', {k: (str(x)[:150]) for k, x in r.items() if k not in ('hours', 'marks', 'multiset')})
