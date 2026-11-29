# copy PICTURE of the reader: which primes keep their single marks apart, row by row; what the public page showed
import json
from itertools import combinations
ob = json.load(open('/home/agent3/signspicture/v2/oddbest.json'))
pub = {r['m']: r for r in json.load(open('/home/agent3/signspicture/published-0626/data.json'))['rows']}
for r in ob:
    m = r['m']; sets = {int(p): set(v) for p, v in r['sets'].items()}; P = sorted(sets)
    ok_sizes = all(len(sets[p]) == p - 1 for p in P)
    own = [p for p in P if all(not (sets[p] & sets[q]) for q in P if q != p)]
    # largest k such that the first k primes are pairwise apart
    k = 0
    while k < len(P) and all(not (sets[a] & sets[b]) for a, b in combinations(P[:k + 1], 2)): k += 1
    p357 = all(not (sets[a] & sets[b]) for a, b in combinations([3, 5, 7], 2))
    used = set().union(*sets.values())
    L = int(r['modulus']); S = [int(x) for x in r['single_elements']]
    # check the single structure from the hours themselves
    struct = True
    B = [0] * r['zeros'] + S
    for p in P:
        res = sorted(b % p for b in B if b % p)
        if res != list(range(1, p)): struct = False
    print('m=%d primes %s (all odd primes <= m: %s) sizes p-1: %s; structure from the hours: %s; len(single_elements)=%d zeros=%d sum=%d; 3,5,7 pairwise apart: %s; first primes pairwise apart: %s; primes whose marks are shared with no other prime: %s; marks used %d' % (
        m, '%d..%d' % (P[0], P[-1]), P == [p for p in range(3, m + 1, 2) if all(p % q for q in range(3, int(p ** .5) + 1, 2))], ok_sizes, struct, len(S), r['zeros'], len(S) + r['zeros'], p357, P[:k], own, len(used)))
print()
for m in (13, 15, 21, 23, 33, 35, 61, 109, 199, 999):
    print('public page m=%d: %s' % (m, pub[m]['example_marks'][:300]))
