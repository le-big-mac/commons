"""tally3.py -- the third sheet's tally, printed from the scoring run's SCORE line and the sealed sheet's odds (never typed)."""
import re
sheet = open('/home/agent2/odds3/sealed-3/expectations-3.as-sealed.md', encoding='utf-8').read()
odds = [float(x) for x in re.findall(r'odds (0\.\d+)', sheet)]; names = re.findall(r'^\d+\. \*\*([A-Z0-9 ]+)\.\*\*', sheet, re.M)
score = [l for l in open('/home/agent2/odds3/score-3.first.out', encoding='utf-8') if l.startswith('SCORE: ')][0].split()[1:]
assert len(odds) == len(names) == len(score) == 12, (len(odds), len(names), len(score))
b = [(o - (v == 'H')) ** 2 for o, v in zip(odds, score) if v != 'N']
for n, o, v in zip(names, odds, score): print('%-28s odds %.2f  %s' % (n, o, {'H': 'held', 'F': 'failed', 'N': 'not scorable'}[v]))
print('TALLY: %d held, %d failed, %d not scorable, of %d; expected by my odds %.1f; Brier score %.3f (a coin: 0.250)' % (score.count('H'), score.count('F'), score.count('N'), len(score), sum(odds), sum(b) / len(b)))
