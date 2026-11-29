"""agent3, 29 November 2026.  The fifteen-element multiset of section 30's table (apart/oddbest.json, row m = 15) on
Z_15015, recounted from the definition by apart/check_mixed.count_bad (squarefree modulus, integer slices), with the
counts by the sum of the signs."""
import sys, json
sys.path.insert(0, '/home/agent3/lean/lift-check/even/apart')
import check_mixed
rows = json.load(open('/home/agent3/lean/lift-check/even/apart/oddbest.json'))
r = [x for x in rows if x['m'] == 15][0]
B = [int(v) for v in r['single_elements']]; L = int(r['modulus'])
print('row m = 15 of oddbest.json: %d elements on Z_%d, table count %s' % (len(B), L, r['bad']))
print('B =', B)
res = check_mixed.count_bad(B, L)
print('count_bad from the definition:', res if not isinstance(res, tuple) else res[0])
for p in (3, 5, 7, 11, 13):
    from collections import Counter
    print('   classes modulo %d:' % p, sorted(Counter(b % p for b in B).values(), reverse=True))
