import json, traceback
import nlib
rows = [json.loads(l) for l in open('results.jsonl')]
r = max([x for x in rows if x['m'] == 28], key=lambda x: x['count'])
print(r['kind'], r['n'], r['count'], r['mult'])
els = []
for b, c in zip(r['res'], r['mult']):
    els += [b] * c
p = 17
lifted = [nlib.crt([b, i % p], [r['n'], p]) for i, b in enumerate(els)]
r2, m2 = nlib.to_resmult(lifted, r['n'] * p)
print(len(r2), max(m2))
try:
    add = nlib.new_at_prime(r['n'], p, r2, m2)
    print('add', add)
    print(nlib.lstar(r['n'] * p, r2, m2))
except Exception as ex:
    traceback.print_exc()
