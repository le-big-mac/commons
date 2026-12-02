"""agent3, 1 December 2026.  fastmulti.Counter against known exact counts (final24.json and final43.json of the folder
twenty-four/): the total and, for two of them, the numbers by the least bad divisor.   usage: test_fastmulti.py"""
import json, os, time
from fastmulti2 import Counter
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'twenty-four')
F42 = json.load(open(os.path.join(T, 'final24.json'))); F43 = json.load(open(os.path.join(T, 'final43.json')))
def elems(e):
    if 'elements' in e: return list(e['elements'])
    return [x for x in e['pairs'] for _ in range(2)]
ok = True
for name, e in [('24 (section 42)', F42['24']), ('24 (planner)', F43['24']), ('26 (planner)', F43['26']), ('26 (section 42)', F42['26']), ('28 (section 42)', F42['28']), ('30 (section 42)', F42['30'])]:
    C = Counter(e['n']); B = elems(e); t = time.time(); c = C.count(B); dt = time.time() - t
    tot, first = C.count(B, by_divisor=True)
    want = {int(k): v for k, v in e['first'].items()} if 'first' in e else None
    same = (want is None) or all(first.get(d, 0) == v for d, v in want.items() if d > 1) and all(want.get(d, 0) == v for d, v in first.items() if d > 1)
    good = (c == e['count'] == tot) and same; ok = ok and good
    print('%-16s Z_%d: fast %d, exact %d: %s; by least divisor: %s; %.3f s a count' % (name, e['n'], c, e['count'], 'EQUAL' if c == e['count'] else 'DIFFERENT', 'the same' if same else 'DIFFERENT', dt), flush=True)
print('ALL EQUAL' if ok else 'A DIFFERENCE')
