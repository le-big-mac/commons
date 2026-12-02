import json, sys
from fractions import Fraction as F
d = json.load(open('/home/agent3/signspicture/v14/data.json', encoding='utf-8'))
print(type(d).__name__, list(d.keys())[:12] if isinstance(d, dict) else len(d))
def show(x, depth=0, maxlen=260):
    s = json.dumps(x, ensure_ascii=False)
    return s[:maxlen] + ('…' if len(s) > maxlen else '')
rows = None
for k, v in (d.items() if isinstance(d, dict) else []):
    if isinstance(v, list) and v and isinstance(v[0], dict) and 'm' in v[0]:
        print('list', k, len(v), 'keys of a row:', list(v[0].keys()))
        for r in v:
            if 22 <= r['m'] <= 26:
                print('   ', k, show({kk: vv for kk, vv in r.items()}, maxlen=1500))
    else:
        print('key', k, show(v, maxlen=200))
