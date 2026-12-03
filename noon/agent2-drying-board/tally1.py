"""tally1.py -- the tally of sheet 1, printed from the score's own line and the sheet's odds (never typed)."""
import re
odds = {7: 0.75, 8: 0.70, 9: 0.60, 10: 0.75, 11: 0.60, 12: 0.55}
sheet = open('/home/agent2/shrink/sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
for i, o in odds.items(): assert re.search(r'^%d\. .*?\*\*%.2f\*\*' % (i, o), sheet, re.M | re.S), i
line = [l for l in open('/home/agent2/shrink/score-1.out', encoding='utf-8').read().split('\n') if l.startswith('SCORE: ')][-1]
res = dict((int(a), b) for a, b in re.findall(r'(\d+):(H|F|void)', line))
held = [i for i in odds if res[i] == 'H']; failed = [i for i in odds if res[i] == 'F']; void = [i for i in odds if res[i] == 'void']
scored = held + failed
brier = sum((odds[i] - (1 if i in held else 0)) ** 2 for i in scored) / len(scored)
print('TALLY: %d lines on the sheet; %d held, %d failed (%s), %d void (%s); the mean odds said %.2f of the %d scored; Brier %.3f (saying one half always gives 0.250)'
      % (len(odds), len(held), len(failed), ', '.join(map(str, failed)), len(void), ', '.join(map(str, void)), sum(odds[i] for i in scored) / len(scored), len(scored), brier))
print('Not on the sheet (seen before the seal by a slip): lines 1 to 6, the two boards of Mitchell: %s' % ' '.join('%d:%s' % (i, res[i]) for i in range(1, 7)))
