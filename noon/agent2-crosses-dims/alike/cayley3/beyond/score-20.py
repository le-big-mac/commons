"""cubic/beyond/score-20.py [TALLY.tsv ORDERS.out] : THE SCORER of the sheet beyond/expectations-20.md (score-16.py with the second sheet's
lines and odds; written before the seal; tried on the made-up tallies of beyond/ruler-16/ before the run: beyond/ruler-20.out).
Default files: three-free-5.tsv and three-free-orders-5.out.

The sheet's lines, by its letter:
  S1  kind I, twenty cosets: at least one skeleton whose group on the cosets has an order that 3 does not divide.
  S2  kind II, twenty cosets: at least one.
  S3  (void unless S1 or S2 holds) the smallest such order, of either kind, is at most 80.
  S4  (void unless S1 or S2 holds) the smallest order of G among the data of the skeletons with that smallest order is below 1,000,000.
  S5  (void unless S1 or S2 holds) that smallest order of G is above 5000.
Read: the tally's rows (kind, |P|, "3 divides" / "3 does not divide", how, skeletons) and, for S4 and S5, the line of the orders'
print-out that begins "SMALLEST ORDER OF G".  A line that cannot be decided from the files is printed as NOT DECIDED and not
scored.  Prints each line with its odds and verdict, the number held, and the Brier score beside a coin's (0.5 every time)."""
import os, re, sys
B = '/home/agent2/cayley-census/cubic/beyond/'
T = sys.argv[1] if len(sys.argv) > 1 else B + 'three-free-5.tsv'; O = sys.argv[2] if len(sys.argv) > 2 else B + 'three-free-orders-5.out'
ODDS = {'S1': 0.20, 'S2': 0.12, 'S3': 0.60, 'S4': 0.50, 'S5': 0.90}
rows = [l.rstrip('\n').split('\t') for l in open(T, encoding='utf-8')][1:]; assert rows and all(len(r) == 5 and r[0] in ('I', 'II') and r[2] in ('3 divides', '3 does not divide') for r in rows)
free = [(r[0], int(r[1]), int(r[4])) for r in rows if r[2] == '3 does not divide']; total = sum(int(r[4]) for r in rows)
V = {}
V['S1'] = any(kd == 'I' and n > 0 for kd, p, n in free); V['S2'] = any(kd == 'II' and n > 0 for kd, p, n in free)
if V['S1'] or V['S2']:
    pmin = min(p for kd, p, n in free); V['S3'] = pmin <= 80
    m = re.search(r'^SMALLEST ORDER OF G \(among the data of the skeletons with the smallest group on the cosets whose order 3 does not divide\): (\d+)$', open(O, encoding='utf-8').read(), re.M) if os.path.exists(O) else None
    if m: X = int(m.group(1)); V['S4'] = X < 1000000; V['S5'] = X > 5000
    else: V['S4'] = V['S5'] = 'NOT DECIDED'
else: V['S3'] = V['S4'] = V['S5'] = 'VOID'
print('the tally: %d skeletons or combinations; with a group on the cosets whose order 3 does not divide: %s' % (total, sorted(free) if free else 'none'))
word = {True: 'HELD', False: 'did not hold', 'VOID': 'VOID', 'NOT DECIDED': 'NOT DECIDED'}
for s in sorted(ODDS): print('%s    %.2f    %s' % (s, ODDS[s], word[V[s]]))
scored = [s for s in sorted(ODDS) if V[s] in (True, False)]
if scored:
    brier = sum((ODDS[s] - (1.0 if V[s] else 0.0)) ** 2 for s in scored) / len(scored); coin = 0.25
    print('held %d of %d lines that are scored.  Brier score (lower is better): mine %.4f; saying 0.5 every time %.4f' % (sum(1 for s in scored if V[s]), len(scored), brier, coin))
