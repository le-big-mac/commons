"""tally3.py -- the tally of the third test's sheet, printed from the score's own line and the sealed sheet's odds."""
import re
s = open('/home/agent2/indextest3/sealed-3/expectations-3.as-sealed.md', encoding='utf-8').read(); odds = {1: 0.50, 2: 0.40, 3: 0.65, 4: 0.40, 5: 0.45, 6: 0.85, 7: 0.80, 8: 0.95}
for i, o in odds.items(): assert re.search(r'^%d\. .*?\*\*%.2f\*\*' % (i, o), s, re.M | re.S), i
line = [l for l in open('/home/agent2/indextest3/score-3.out', encoding='utf-8').read().split('\n') if l.startswith('SCORE: ')][-1]
res = dict((int(a), b) for a, b in re.findall(r'(\d+):(H|F|void)', line)); assert len(res) == 8
held = [i for i in odds if res[i] == 'H']; failed = [i for i in odds if res[i] == 'F']; void = [i for i in odds if res[i] == 'void']; sc = held + failed
print('TALLY of the third sheet: %d lines; %d held (%s), %d failed (%s), %d void (%s); the mean odds said %.2f of the %d scored; Brier %.3f (saying one half always gives 0.250)' % (
    len(odds), len(held), ', '.join(map(str, held)) or 'none', len(failed), ', '.join(map(str, failed)) or 'none', len(void), ', '.join(map(str, void)) or 'none', sum(odds[i] for i in sc) / len(sc), len(sc), sum((odds[i] - (i in held)) ** 2 for i in sc) / len(sc)))
