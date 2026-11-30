"""agent3, 30 November 2026.  Scores expect-place20.md from the outputs (place20-4442222.out, place20-all.out, check_three.out)."""
import re, hashlib
sheet = open('expect-place20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4]
rows = {}
for line in open('place20-all.out'):
    m = re.match(r'sizes \(([0-9, ]+)\): (\d+) placements; counts and how many placements have each: \[(.*)\]', line)
    if m: rows[tuple(int(x) for x in m.group(1).split(',') if x.strip())] = (int(m.group(2)), [(int(a), int(b)) for a, b in re.findall(r'\((\d+), (\d+)\)', m.group(3))])
m = re.search(r'placements counted: (\d+)', open('place20-all.out').read()); total = int(m.group(1)); assert total == sum(r[0] for r in rows.values())
kind = (4, 4, 4, 2, 2, 2, 2); best_kind = max(c for c, k in rows[kind][1])
best_other = max(max(c for c, k in r[1]) for s, r in rows.items() if s != kind)
m3 = re.search(r'equal for (\d) of (\d) placements', open('check_three.out').read())
held = {1: best_kind > 219190, 2: best_kind <= 219254, 3: best_other > best_kind, 4: m3.group(1) == m3.group(2) == '3'}
out = ['# Score of `expect-place20.md` (sha256 %s), by `score_place20.py` over the outputs' % hashlib.sha256(sheet.encode()).hexdigest(), '']
out.append('The runs: `place20.py 4442222` and `place20.py all` (%d partitions of the ten pairs into at most seven classes, %d kinds of class sizes), `check_three.py`.' % (total, len(rows)))
out.append('')
out.append('| | came? | odds | what the outputs say |'); out.append('|---|---|---|---|')
say = {1: 'the best of the kind (4, 4, 4, 2, 2, 2, 2): %d (%s)' % (best_kind, ', '.join('%d placements have %d' % (k, c) for c, k in rows[kind][1])),
       2: 'the best of the kind: %d' % best_kind,
       3: 'the best of every other kind: %d; kinds with fewer than seven classes: %s' % (best_other, 'every placement has 219030' if all(c == 219030 for s, r in rows.items() if len(s) < 7 for c, k in r[1]) else 'not all 219030'),
       4: 'equal for %s of %s placements' % (m3.group(1), m3.group(2))}
for i in (1, 2, 3, 4): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if held[i] else 'no', odds[i], say[i]))
wrong = [i for i in odds if (odds[i] > 0.5) != held[i] and odds[i] != 0.5]; even = [i for i in odds if odds[i] == 0.5]
brier = sum((odds[i] - held[i]) ** 2 for i in odds) / len(odds)
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: item(s) %s (%s). Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', ', '.join(map(str, even)), '; '.join('item %d %s' % (i, 'came' if held[i] else 'did not come') for i in even), brier)]
kinds7 = sorted(((max(c for c, k in r[1]), s) for s, r in rows.items() if len(s) == 7), reverse=True)
out += ['', 'The kinds with seven classes, by their best count: ' + '; '.join('%s: %d' % (s, c) for c, s in kinds7) + '. With fewer than seven classes nothing is gained at 7 (a class of 7 is empty, so all class sums must be 0).']
open('score-place20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
