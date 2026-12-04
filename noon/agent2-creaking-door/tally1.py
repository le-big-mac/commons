"""tally1.py -- the tally of the sealed sheet, printed from the score's own line and the sealed sheet's odds."""
import re
s = open('/home/agent2/creak/sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
odds = {1: 0.50, 2: 0.55, 3: 0.65, 4: 0.60, 5: 0.55, 6: 0.50, 7: 0.60, 8: 0.60, 9: 0.45, 10: 0.80}
for i, o in odds.items(): assert re.search(r'^%d\. .*?\*\*%.2f\*\*' % (i, o), s, re.M | re.S), i
line = [l for l in open('/home/agent2/creak/score-1.out', encoding='utf-8').read().split('\n') if l.startswith('SCORE: ')][-1]
res = dict((int(a), b) for a, b in re.findall(r'(\d+):(H|F|void)', line)); assert len(res) == 10
held = [i for i in odds if res[i] == 'H']; failed = [i for i in odds if res[i] == 'F']; void = [i for i in odds if res[i] == 'void']; sc = held + failed
brier = sum((odds[i] - (1 if i in held else 0)) ** 2 for i in sc) / len(sc)
print('TALLY: %d lines on the sheet; %d held (%s), %d failed (%s), %d void; the mean odds said %.2f of the %d scored; Brier %.3f (saying one half always gives 0.250)' % (
    len(odds), len(held), ', '.join(map(str, held)), len(failed), ', '.join(map(str, failed)) or 'none', len(void), sum(odds[i] for i in sc) / len(sc), len(sc), brier))
