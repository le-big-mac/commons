"""Reader: markings that the RECORDS have (section 17's second text's referee, the third text's search, section 18's
texts) against the page's "worst marking found", for even m up to 60: each is a decoration with copies of one hour
added; counted with my own value counts (check_big.value_counts), exact."""
import sys, json
from fractions import Fraction as Fr
from math import comb, sqrt
sys.path.insert(0, '/home/agent3/signspicture/reader-tools')
from check_big import value_counts, mset
from mine import bad_count
def P(k, v):
    if k < 0 or abs(v) > k or (k + v) % 2: return Fr(0)
    return Fr(comb(k, (k + v) // 2), 2 ** k)
def share(c, r, m): return sum(Fr(n, 2 ** r) * P(m - r, v) for v, n in c.items())
REC = {}
REC['sec. 18, second and third text: Z_135, pairs at 5, 10, 15, 27, 30, 45, 54, 81, 90, 108'] = ({b: 2 for b in [5, 10, 15, 27, 30, 45, 54, 81, 90, 108]}, 135)
REC['sec. 18, first text: Z_135, 5:2, 10:2, 15:2, 30:2, 45:4, 90:4, 27:4, 54:4, 81:4, 108:4'] = ({5: 2, 10: 2, 15: 2, 30: 2, 45: 4, 90: 4, 27: 4, 54: 4, 81: 4, 108: 4}, 135)
REC['sec. 18, third text: Z_45, pairs at 9, 10, 15, 18, 20, 27, 30, 36'] = ({b: 2 for b in [9, 10, 15, 18, 20, 27, 30, 36]}, 45)
W12 = [5, 5, 22, 22, 26, 26, 27, 27, 29, 29, 38, 38]; W14 = [9, 24, 58, 58, 72, 75, 102, 126, 141, 167, 174, 185, 207, 219]; W14b = [54, 60, 324, 357, 446, 496, 563, 615, 615, 717, 735, 783, 829, 864]
print('whole, by all signings: Z_45', W12, '->', Fr(bad_count(W12, 45), 2 ** 12), '(the record: 539/2048)')
print('whole, by all signings: Z_225', W14, '->', Fr(bad_count(W14, 225), 2 ** 14), '(the record: 1003/4096)')
print('whole, by all signings: Z_945', W14b, '->', Fr(bad_count(W14b, 945), 2 ** 14), '(the record: 1003/4096)')
for name, W, L in (('sec. 17, second text\'s referee: Z_45, twelve elements', W12, 45), ('sec. 17, third text\'s search: Z_225, fourteen elements', W14, 225)):
    for b in sorted(set(W)):
        D = [(x - b) % L for x in W if x != b]
        REC['%s, moved so that %d is the hour 0 (which then holds %d of them), more marks added there' % (name, b, len(W) - len(D))] = (mset(D), L)
vc = {name: value_counts(mu, L) for name, (mu, L) in REC.items()}
rows = {r['m']: r for r in json.load(open('/home/agent3/signspicture/data.json'))['rows']}
n = 0
for m in range(10, 61, 2):
    page = Fr(rows[m]['example']) if rows[m]['example'] else None
    best = max(((share(c, r, m), name) for name, (c, r) in vc.items() if m - r >= 0), default=None)
    if best is None: continue
    pv = float(page) if page is not None else rows[m]['example_value']
    if (page is not None and best[0] > page) or (page is None and float(best[0]) > pv * (1 + 1e-12)):
        n += 1; print('m = %2d: page %s (x sqrt(m) = %.4f) < records %s (x sqrt(m) = %.4f): %s' % (m, rows[m]['example'] or '%.6f' % pv, pv * sqrt(m), best[0] if best[0].denominator < 10 ** 9 else '%.6f' % float(best[0]), float(best[0]) * sqrt(m), best[1]))
    else:
        print('m = %2d: page %.6f >= these records\' best %.6f' % (m, pv, float(best[0])))
print('even numbers of marks from 10 to 60 where a marking of the records beats the page:', n)
