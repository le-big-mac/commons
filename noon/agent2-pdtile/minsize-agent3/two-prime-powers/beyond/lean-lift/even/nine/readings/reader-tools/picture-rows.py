# copy PICTURE of the reader: compare rows of data.json (published against v2) and against oddbest.json
import json, sys
from fractions import Fraction as F
pub = json.load(open('/home/agent3/signspicture/published-0626/data.json'))
v2 = json.load(open('/home/agent3/signspicture/v2/data.json'))
print('type', type(pub).__name__, type(v2).__name__)
if isinstance(pub, dict):
    print('keys pub', list(pub.keys())); print('keys v2', list(v2.keys()))
    for k in pub:
        if k not in ('rows',):
            if pub[k] != v2.get(k): print('TOP-LEVEL KEY DIFFERS:', k, '\n  pub:', str(pub[k])[:300], '\n  v2 :', str(v2.get(k))[:300])
    for k in v2:
        if k not in pub: print('NEW KEY in v2:', k, str(v2[k])[:300])
    prow = pub['rows']; vrow = v2['rows']
else:
    prow = pub; vrow = v2
print('rows', len(prow), len(vrow))
print('row keys', list(prow[0].keys()))
pm = {r['m']: r for r in prow}; vm = {r['m']: r for r in vrow}
print('m only in pub', sorted(set(pm) - set(vm)), 'only in v2', sorted(set(vm) - set(pm)))
changed = []
for m in sorted(vm):
    a = pm.get(m); b = vm[m]
    if a != b:
        ks = [k for k in b if a is None or a.get(k) != b.get(k)]
        changed.append(m)
        print('CHANGED m=%d keys=%s' % (m, ks))
        for k in ks:
            print('   %s: %s  ->  %s' % (k, str(a.get(k))[:230] if a else None, str(b.get(k))[:230]))
print('changed m:', changed)
print('changed even m:', [m for m in changed if m % 2 == 0])
print('odd m >= 13 in v2:', [m for m in sorted(vm) if m % 2 and m >= 13], 'count', len([m for m in vm if m % 2 and m >= 13]))
print('odd m >= 13 unchanged:', [m for m in sorted(vm) if m % 2 and m >= 13 and m not in changed])
