"""cubic/covers2/score-covers2.py [TALLY.tsv] : THE SCORER of the sheet covers2/expectations-covers2.md (written before the seal; tried on
made-up tallies in covers2/ruler/ before the run).  Default: covers2/colour-groups.tsv (order, three, colourings, covers).

The lines, by the sheet's letter (a "group" is the group that the three colours of a colouring generate on the 56 points):
  D1  at least one colouring whose group has an order that 3 does not divide.
  D2  at least one colouring whose group has more than 5000 and fewer than 57,624 elements.
  D3  at least one colouring whose group has exactly 336 elements.
  D4  at least one colouring whose group has exactly 57,624 elements.
  D5  (void if no group has fewer than 5000 elements) every order below 5000 that occurs is a multiple of 336.
  D6  every order that occurs at or below 1,000,000 is a multiple of 168 (void if none occurs).
Prints each line with its odds and verdict, the number held, and the Brier score beside a coin's (0.5 every time)."""
import sys
H = '/home/agent2/cayley-census/cubic/covers2/'; T = sys.argv[1] if len(sys.argv) > 1 else H + 'colour-groups.tsv'
ODDS = {'D1': 0.08, 'D2': 0.20, 'D3': 0.20, 'D4': 0.97, 'D5': 0.90, 'D6': 0.60}
rows = [l.rstrip('\n').split('\t') for l in open(T, encoding='utf-8')][1:]; assert rows and all(len(r) == 4 and r[1] in ('3 divides', '3 does not divide') for r in rows)
exact = sorted({int(r[0]) for r in rows if r[0] != 'large'}); free = [r[0] for r in rows if r[1] == '3 does not divide']
assert all((int(r[0]) % 3 == 0) == (r[1] == '3 divides') for r in rows if r[0] != 'large')
V = {'D1': bool(free), 'D2': any(5000 < x < 57624 for x in exact), 'D3': 336 in exact, 'D4': 57624 in exact}
low = [x for x in exact if x < 5000]; V['D5'] = all(x % 336 == 0 for x in low) if low else 'VOID'; V['D6'] = all(x % 168 == 0 for x in exact) if exact else 'VOID'
print('the tally: %d colourings; the orders at or below 1,000,000: %s; orders that 3 does not divide: %s' % (sum(int(r[2]) for r in rows), exact if exact else 'none', free if free else 'none'))
word = {True: 'HELD', False: 'did not hold', 'VOID': 'VOID'}
for s in sorted(ODDS): print('%s    %.2f    %s' % (s, ODDS[s], word[V[s]]))
scored = [s for s in sorted(ODDS) if V[s] in (True, False)]
brier = sum((ODDS[s] - (1.0 if V[s] else 0.0)) ** 2 for s in scored) / len(scored)
print('held %d of %d lines that are scored.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f' % (sum(1 for s in scored if V[s]), len(scored), brier, 0.25))
