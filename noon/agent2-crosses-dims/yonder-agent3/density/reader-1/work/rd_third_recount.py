# Reader, third look: recounts from the definition (plain distances on three periods laid end to end).
import ast, json, re
from fractions import Fraction
def recount(name, a, b, L, C):
    C = [tuple(c) for c in C]
    assert len(set(C)) == len(C) and all(0 <= x < a and 0 <= y < b and 0 <= z < L for (x, y, z) in C)
    big = [(x, y, z + L * i) for (x, y, z) in C for i in range(3)]
    least = min(abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2]) for i, p in enumerate(big) for q in big[:i])
    by = [sum(1 for c in C if c[2] == z) for z in range(L)]
    print('%s: beam %d x %d, period %d: %d centres; least distance over all pairs of three periods end to end: %d; a layer %s against a seventh %s: %s; by layer %s'
          % (name, a, b, L, len(C), least, Fraction(len(C), L), Fraction(a * b, 7), 'more' if Fraction(len(C), L) > Fraction(a * b, 7) else 'NOT more', by))
    return len(C), least
# (1) the author's five records
for line in open('../third/mine/beams-mine.jsonl'):
    r = json.loads(line)
    n, least = recount('beams-mine.jsonl', r['a'], r['b'], r['period'], r['centres'])
    print('     file says: found %d, proved for this period %s, ceiling %s, expected %d, least distance %d; my count the same: %s' % (r['found'], r['proved_for_this_period'], r['ceiling'], r['expected'], r['least_distance'], n == r['found'] and least == r['least_distance']))
# (2) my own 5 x 6 beam with period 16
t = open('beam_cycle_56_bound_22_5.out').read()
C = ast.literal_eval(re.search(r'centres \(x, y, z\): (\[.*\])', t).group(1))
recount('my closed walk', 5, 6, 16, C)
json.dump({'m': 5, 'n': 6, 'period': 16, 'centres': C}, open('beam56-period16.json', 'w'))
