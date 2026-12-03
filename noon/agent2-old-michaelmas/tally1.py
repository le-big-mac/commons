"""tally1.py -- the first sheet's tally from its odds (read from expectations-1.md) and its score (the SCORE line of score-1.out)."""
import re
sheet = open('/home/agent2/fairs/expectations-1.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'^\| (\d+) \|.*\| (0\.\d+)(?: \(0\.\d+\))? \|$', sheet, re.M)}
score = open('/home/agent2/fairs/score-1.out', encoding='utf-8').read().strip().split('\n')[-1]; assert score.startswith('SCORE: ')
marks = score[7:].split(); assert len(marks) == len(odds) == 13, (len(marks), len(odds))
held = [i + 1 for i, m in enumerate(marks) if m == 'H']; failed = [i + 1 for i, m in enumerate(marks) if m == 'F']; void = [i + 1 for i, m in enumerate(marks) if m == 'V']
brier = sum((odds[i] - (1.0 if marks[i - 1] == 'H' else 0.0)) ** 2 for i in odds if marks[i - 1] in 'HF') / len(held + failed)
said = sum(odds[i] for i in odds if marks[i - 1] in 'HF') / len(held + failed)
print('lines %d: held %d (%s), failed %d (%s), void %d' % (len(marks), len(held), ', '.join(map(str, held)), len(failed), ', '.join(map(str, failed)), len(void)))
print('odds said on average %.3f; share held %.3f; Brier score %.3f' % (said, len(held) / len(held + failed), brier))
one = [2, 4, 6, 10]; rest = [i for i in odds if i not in one and marks[i - 1] in 'HF']
print('lines 2, 4, 6 and 10 are one bet by the sheet (how many great days moved): %s. The other %d lines: held %d, failed %d' % (' '.join(marks[i - 1] for i in one), len(rest), sum(1 for i in rest if marks[i - 1] == 'H'), sum(1 for i in rest if marks[i - 1] == 'F')))
