"""tally.py -- the tallies of the two sheets and the addendum, printed from the scores' own lines and the sealed sheets' odds."""
import re
def tally(name, sheet, score, odds):
    s = open('/home/agent2/indextest/sealed-1/' + sheet, encoding='utf-8').read()
    for i, o in odds.items(): assert re.search(r'^%d\. .*?\*\*%.2f\*\*' % (i, o), s, re.M | re.S), (name, i)
    line = [l for l in open('/home/agent2/indextest/' + score, encoding='utf-8').read().split('\n') if l.startswith('SCORE: ')][-1]
    res = dict((int(a), b) for a, b in re.findall(r'(\d+):(H|F|void)', line)); held = [i for i in odds if res[i] == 'H']; failed = [i for i in odds if res[i] == 'F']; void = [i for i in odds if res[i] == 'void']
    sc = held + failed; brier = sum((odds[i] - (1 if i in held else 0)) ** 2 for i in sc) / len(sc)
    print('TALLY %s: %d lines; %d held (%s), %d failed (%s), %d void; the mean odds said %.2f; Brier %.3f (saying one half always gives 0.250)' % (name, len(odds), len(held), ', '.join(map(str, held)), len(failed), ', '.join(map(str, failed)) or 'none', len(void), sum(odds[i] for i in sc) / len(sc), brier))
tally('sheet 1 (planted faults)', 'expectations-1.as-sealed.md', 'score-1.out', {1: 0.68, 2: 0.25, 3: 0.25, 4: 0.55, 5: 0.45, 6: 0.60, 7: 0.60, 8: 0.90})
tally('sheet 2 (the referee\'s findings)', 'expectations-2.as-sealed.md', 'score-2.out', {1: 0.80, 2: 0.40, 3: 0.45, 4: 0.60, 5: 0.30, 6: 0.90})
tally('the addendum to sheet 2 (the third arm)', 'addendum-2.as-sealed.md', 'score-2.out', {7: 0.60, 8: 0.35})
tally('the second addendum to sheet 2 (the control arm)', 'addendum-3.as-sealed.md', 'score-2.out', {9: 0.60, 10: 0.55})
