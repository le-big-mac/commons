"""tally1.py SCORE-FILE [SCORE-FILE ...] -- the first sheet's tally, printed from the scoring runs' SCORE lines and the sealed sheet's odds
(never typed).  With several score files (the sheet scored on my fragments, on the second chooser's, and mended) a line is HELD only
if it holds in every one."""
import re, sys
sheet = open('/home/agent2/quote/sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
found = re.findall(r'^- \*\*([BN]\d [A-Z ]+)\.\*\*.*?odds (0\.\d+)', sheet, re.M | re.S)
names = [a for a, b in found]; odds = [float(b) for a, b in found]
runs = [[l for l in open(f, encoding='utf-8') if l.startswith('SCORE: ')][0].split()[1:] for f in sys.argv[1:]]
assert len(odds) == len(names) == 11 and all(len(r) == 11 for r in runs), (len(odds), len(names), [len(r) for r in runs])
score = ['-' if any(r[i] == '-' for r in runs) else 'H' if all(r[i] == 'H' for r in runs) else 'F' for i in range(11)]
for i, (n, o, v) in enumerate(zip(names, odds, score)):
    print('%-24s odds %.2f  %-10s %s' % (n, o, {'H': 'held', 'F': 'failed', '-': 'not scored'}[v], ' '.join(r[i] for r in runs) if len(runs) > 1 else ''))
done = [(o, v) for o, v in zip(odds, score) if v != '-']
b = [(o - (v == 'H')) ** 2 for o, v in done]
print('TALLY: %d held, %d failed, %d not scored, of %d; expected by my odds %.2f of the %d scored; Brier score %.3f (a coin: 0.250)' % (score.count('H'), score.count('F'), score.count('-'), len(score), sum(o for o, v in done), len(done), sum(b) / len(b) if b else float('nan')))
bets = {'did the wrong forms lead then': [0, 1, 8], 'even now': [2], 'the direction': [3], 'fading': [4, 5], 'the lily now': [6], 'the lily then': [7], 'the newspapers': [9, 10]}
for k, ix in bets.items(): print('  %-30s %s' % (k, ' '.join(score[i] for i in ix)))
