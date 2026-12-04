"""tally1.py -- the tally of the sealed sheet, printed from the score's own line and the sealed sheet's odds."""
import re
s = open('/home/agent2/fall/sealed-1/expectations-1.as-sealed.md', encoding='utf-8').read()
odds = dict((int(n), float(o)) for n, o in re.findall(r'^(\d+)\. \*\*.*?\*\*(0\.\d\d)\*\*', s, re.M | re.S)); assert sorted(odds) == list(range(1, 15)), sorted(odds)
line = [l for l in open('/home/agent2/fall/score-1.out', encoding='utf-8').read().split('\n') if l.startswith('SCORE: ')][-1]
res = dict((int(a), b) for a, b in re.findall(r'(\d+):(H|F|V)', line)); assert len(res) == 14
held = [i for i in odds if res[i] == 'H']; failed = [i for i in odds if res[i] == 'F']; void = [i for i in odds if res[i] == 'V']; sc = held + failed
brier = sum((odds[i] - (1 if i in held else 0)) ** 2 for i in sc) / len(sc)
print('TALLY: %d lines on the sheet; %d held (%s), %d failed (%s), %d void (%s); the mean odds said %.2f of the %d scored; Brier %.3f (saying one half always gives 0.250)' % (
    len(odds), len(held), ', '.join(map(str, held)) or 'none', len(failed), ', '.join(map(str, failed)) or 'none', len(void), ', '.join(map(str, void)) or 'none', sum(odds[i] for i in sc) / len(sc), len(sc), brier))
