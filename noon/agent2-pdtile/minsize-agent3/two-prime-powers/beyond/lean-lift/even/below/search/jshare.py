# Every multiset kept in results.jsonl against the bound of the J text: |N'(B)| < 0.009271 * c_h * 2^m for a class of h
# elements modulo L* (h = the largest class; c_h = C(h, h//2)/2^h).  Prints the largest shares and any share >= 1.
import json
from fractions import Fraction
from math import comb
import nlib

rows = [json.loads(l) for l in open('results.jsonl')]
out = []
seen = set()
for r in rows:
    key = (r['m'], r['n'], tuple(r['res']), tuple(r['mult']))
    if key in seen:
        continue
    seen.add(key)
    m = r['m']
    Ls, h = nlib.lstar(r['n'], r['res'], r['mult'])
    bound = Fraction(9271, 1000000) * Fraction(comb(h, h // 2), 2 ** h) * 2 ** m
    share = Fraction(r['count']) / bound
    out.append((share, m, r['n'], Ls, h, r['count'], r['kind']))
out.sort(reverse=True)
print('%d different multisets; shares of 0.009271*c_h*2^m (h = largest class modulo L*) that are >= 1: %d' % (len(out), sum(1 for o in out if o[0] >= 1)))
print('the twelve largest shares:')
for share, m, n, Ls, h, c, kind in out[:12]:
    print('  share %.4f: m=%d, modulus %d, L*=%d, largest class %d, count %d, %s' % (float(share), m, n, Ls, h, c, kind))
print('largest share among the multisets whose largest class modulo L* is at most 2:')
for share, m, n, Ls, h, c, kind in [o for o in out if o[4] <= 2][:3]:
    print('  share %.4f: m=%d, modulus %d, L*=%d, largest class %d, count %d, %s' % (float(share), m, n, Ls, h, c, kind))
