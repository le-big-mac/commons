"""agent3, 1 December 2026.  The two multisets that the planner for twenty-four elements built on 1 December
(round24/report-plan24.md and report-plan24-more.md), each recounted exactly here by exactmulti.count_multi, with the
count by the least bad divisor and what section 42 had.  Writes final43.json.   usage: collect43.py"""
import json, collections
from math import sqrt
from exactmulti import count_multi
F42 = json.load(open('final24.json'))
M = {24: (467775, [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867]),
     26: (18243225, [b for b in [1315143, 3291210, 3305457, 4998078, 5358888, 5615489, 6064557, 7412733, 8545339, 8689698, 9788286, 14477211, 17973585] for _ in (0, 1)])}
out = {}
for m, (n, B) in M.items():
    assert len(B) == m; items = sorted(collections.Counter(B).items()); tot, first = count_multi(items, n)
    out[str(m)] = dict(m=m, n=n, elements=sorted(B), items=[[b, mu] for b, mu in items], different_values=len(items), count=tot, of=2 ** m, scaled=tot / 2 ** m * sqrt(m), first={str(d): v for d, v in sorted(first.items())}, section42=F42[str(m)]['count'], more=tot - F42[str(m)]['count'])
    print(m, n, tot, 'section 42 had', F42[str(m)]['count'], '; more:', tot - F42[str(m)]['count'], '; different values', len(items), '; x sqrt(m)/2^m = %.6f' % out[str(m)]['scaled'], '; first:', {d: v for d, v in sorted(first.items()) if str(d) not in F42[str(m)]['first'] or F42[str(m)]['first'][str(d)] != v})
assert out['24']['count'] == 3206110 and out['26']['count'] == 12326382
json.dump(out, open('final43.json', 'w'), indent=1)
