"""score-hall49.py [TALLY] -- the scorer of the sheet expectations-hall49.md, from the print-out of `hall49.py tally` (default hall49.tally.out).
Written before the seal; tried on two made-up print-outs (ruler-hall49.out).
  U1  no case on the ring Z_49 has the roots (and moves any point to any other).
  U2  some case on the plane has them.
  U3  (void unless some case has them) in every such case 3 divides the order of the group of the linear parts.
  U4  (void unless some case has them) in every such case 4 divides that order."""
import re, sys
T = sys.argv[1] if len(sys.argv) > 1 else '/home/agent2/cayley-census/cubic/suzuki/hall49.tally.out'; t = open(T, encoding='utf-8').read()
rows = [(a, b, int(c), int(d)) for a, b, c, d in re.findall(r'(?m)^   (ring|plane), kind (I|II), order (\d+) \(3 (?:divides it|DOES NOT DIVIDE IT)\): (\d+) cases$', t)]
m = re.search(r'in all (\d+) such cases; with an order that 3 does not divide: (\d+); on the ring: (\d+); on the plane: (\d+)', t); assert m and sum(r[3] for r in rows) == int(m.group(1)) and 'cases on which the two primes disagree: 0' in t
ODDS = {'U1': 0.70, 'U2': 0.95, 'U3': 0.60, 'U4': 0.60}; any_ = int(m.group(1)) > 0
V = {'U1': int(m.group(3)) == 0, 'U2': int(m.group(4)) > 0, 'U3': (int(m.group(2)) == 0) if any_ else 'VOID', 'U4': all(r[2] % 4 == 0 for r in rows) if any_ else 'VOID'}
print('cases with the roots: %s in all; on the ring %s, on the plane %s; with an order that 3 does not divide: %s; the orders met: %s' % (m.group(1), m.group(3), m.group(4), m.group(2), sorted({r[2] for r in rows})))
word = {True: 'HELD', False: 'did not hold', 'VOID': 'VOID'}
for s in sorted(ODDS): print('%s    %.2f    %s' % (s, ODDS[s], word[V[s]]))
sc = [s for s in sorted(ODDS) if V[s] in (True, False)]
print('held %d of %d lines that are scored.  Brier score (lower is better): mine %.4f; saying 0.5 every time 0.2500' % (sum(1 for s in sc if V[s]), len(sc), sum((ODDS[s] - (1.0 if V[s] else 0.0)) ** 2 for s in sc) / len(sc)))
