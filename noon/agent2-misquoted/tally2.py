"""tally2.py SCORE-FILE -- the second sheet's tally, printed from the scoring run's SCORE line and the sealed sheet's odds (never typed)."""
import re, sys
sheet = open('/home/agent2/quote/sealed-2/expectations-2.as-sealed.md', encoding='utf-8').read()
found = re.findall(r'^- \*\*(W\d [A-Z ]+)\.\*\*.*?odds (0\.\d+)', sheet, re.M | re.S)
names = [a for a, b in found]; odds = [float(b) for a, b in found]
score = [l for l in open(sys.argv[1], encoding='utf-8') if l.startswith('SCORE: ')][0].split()[1:]
assert len(odds) == len(names) == len(score) == 8, (len(odds), len(names), len(score))
for n, o, v in zip(names, odds, score): print('%-26s odds %.2f  %s' % (n, o, {'H': 'held', 'F': 'failed', 'N': 'not scorable'}[v]))
done = [(o, v) for o, v in zip(odds, score) if v != 'N']; b = [(o - (v == 'H')) ** 2 for o, v in done]
print('TALLY: %d held, %d failed, %d not scorable, of %d; expected by my odds %.2f of the %d scored; Brier score %.3f (a coin: 0.250)' % (score.count('H'), score.count('F'), score.count('N'), len(score), sum(o for o, v in done), len(done), sum(b) / len(b)))
bets = {'right to complain': [0], 'notoriety': [1], 'now lower': [2], 'a peak at the listing': [3, 7], 'fading': [4, 5], 'kind': [6]}
for k, ix in bets.items(): print('  %-24s %s' % (k, ' '.join(score[i] for i in ix)))
