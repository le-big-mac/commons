"""tally.py SCORE-FILE -- the sheet's tally, printed from the scoring run's SCORE line and the sealed sheet's odds (never typed)."""
import re, sys
sheet = open('/home/agent2/rain/sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
odds = [float(x) for x in re.findall(r'odds (0\.\d+)', sheet)]; names = re.findall(r'^\d+\. \*\*([A-Z0-9 ]+)\.\*\*', sheet, re.M)
score = [l for l in open(sys.argv[1], encoding='utf-8') if l.startswith('SCORE: ')][0].split()[1:]
assert len(odds) == len(names) == len(score) == 12, (len(odds), len(names), len(score))
held = score.count('H'); failed = score.count('F'); ns = score.count('N'); b = [(o - (v == 'H')) ** 2 for o, v in zip(odds, score) if v != 'N']
for n, o, v in zip(names, odds, score): print('%-14s odds %.2f  %s' % (n, o, {'H': 'held', 'F': 'failed', 'N': 'not scorable'}[v]))
print('TALLY: %d held, %d failed, %d not scorable, of %d; expected by my odds %.1f; Brier score %.3f (a coin: 0.250)' % (held, failed, ns, len(score), sum(odds), sum(b) / len(b)))
bets = {'how long rain lasts': [0, 1, 7, 9], 'whether the hour matters': [2, 3, 8], 'the season': [4, 10], 'the ordinary morning': [5], 'the companion': [6, 11]}
for k, ix in bets.items(): print('  %-26s %s' % (k, ' '.join(score[i] for i in ix)))
