"""agent3, 3 December 2026.  Scores the sheet expect-reader3.md (three lines about the reader of the paragraph "The first
day of the rule") against its report as saved.     usage: score_reader3.py"""
import re, hashlib
sheet = open('expect-reader3.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-reader3.sha256').read().split()[0] and sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rows = [(int(m.group(1)), m.group(2).strip(), float(m.group(3)) if m.group(3) else float(m.group(4)), float(m.group(4))) for m in re.finditer(r'(?m)^\| (\d+) \| (.+?) \| (?:(0\.\d+) → )?(0\.\d+) \| \| \|$', sheet)]; assert [r[0] for r in rows] == [1, 2, 3]
rep = open('../report-reader3.md', encoding='utf-8').read(); flat = ' '.join(rep.split()); req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', rep)); off = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', rep))
V = [(req >= 1, '%d required changes (and %d offered)' % (req, off)),
     (not ('Every number is right, but they are not of one thing.' in flat and 'agree with my recount in every number' in flat), 'no: "Every number is right, but they are not of one thing"; its recount by hand agrees in every number'),
     ('The total silently takes the sheet about your own count in its later reading' in flat and 'The files point to a launch with no sheet among the eight.' in flat, 'yes: among others, that the total takes one sheet in its kinder reading, when its two items were left out, and a ninth sheet that the eight do not hold')]
out = ['# Score of the sheet `expect-reader3.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the reader was launched): three lines, raised by the kind of sheet (a reader of my own text: +0.25).' % sha, '', '| item | expectation | base | raised | came | what came |', '|---|---|---|---|---|---|']
for (i, tx, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, tx, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 3; b1 = sum((p1 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 3
out += ['', 'Came: %d of 3. Brier score with the base odds: %.3f; raised by kind: %.3f.' % (sum(c for c, w in V), b0, b1), '']
open('score-reader3.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[-2:]))
