"""score-hall7.py -- the scorer of the small sheet expectations-hall7.md, from hall7.out (written before the seal)."""
import re
t = open('/home/agent2/cayley-census/cubic/suzuki/hall7.out', encoding='utf-8').read()
a = re.search(r'kind I: (\d+) choices .*?with det\(M\^2 \+ 2M - I\) = 0: (\d+)', t); b = re.search(r'kind II: (\d+) choices .*?with det = 0: (\d+)', t); c = re.search(r'det = 0 \(0 is wanted\); the identity matrix: det = 128 ', t); assert a and b and c, 'the print-out is not whole, or the control failed'
ODDS = {'H1': 0.95, 'H2': 0.70}; V = {'H1': a.group(2) == '0', 'H2': b.group(2) == '0'}
print('kind I: %s choices, %s with the roots; kind II: %s choices, %s with the roots; the control did as it should' % (a.group(1), a.group(2), b.group(1), b.group(2)))
for s in sorted(ODDS): print('%s    %.2f    %s' % (s, ODDS[s], 'HELD' if V[s] else 'did not hold'))
print('held %d of 2.  Brier score (lower is better): mine %.4f; saying 0.5 every time 0.2500' % (sum(V.values()), sum((ODDS[s] - (1.0 if V[s] else 0.0)) ** 2 for s in ODDS) / 2))
