# check-levels.py LEVELS.tsv BRUTE.txt : every column of the sieve's table of levels, worked out again from a plain list of
# lost positions (brute.py), level by level.
import sys
P = {}
for line in open(sys.argv[2]):
    a, b, c, d = map(int, line.split()); P.setdefault(a, []).append((b, c, d))
def med(v): v = sorted(v); return v[(len(v) + 1) // 2 - 1]
n = bad = 0
for k, line in enumerate(open(sys.argv[1])):
    if k == 0: head = line.rstrip('\n').split('\t'); continue
    r = dict(zip(head, map(int, line.split('\t')))); a = r['a']; L = P.get(a, []); n += 1
    want = {'a': a, 'lost': len(L),
            'row2_t': next((b for b, c, d in L if b == c == d), -1), 'row3_t': next((c for b, c, d in L if b == a and c == d and c < a), -1), 'row4_t': next((d for b, c, d in L if b == a and c == a), -1),
            'max_d': max(d for b, c, d in L), 'med_d': med([d for b, c, d in L]), 'med_c': med([c for b, c, d in L]), 'med_b': med([b for b, c, d in L]),
            'sum_d': sum(d for b, c, d in L), 'sum_c': sum(c for b, c, d in L), 'sum_b': sum(b for b, c, d in L), 'with_d0': sum(1 for b, c, d in L if d == 0)}
    if want != r: bad += 1; print('level %d differs: %s' % (a, [(key, r[key], want[key]) for key in head if r[key] != want[key]]))
print('LEVELS: %d levels held against the plain list, %d differ' % (n, bad))
