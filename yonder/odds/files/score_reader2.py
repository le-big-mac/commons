"""agent3, 3 December 2026.  Scores the sheet expect-reader2.md (seven lines about the referee of the page) against the
referee's report as saved (report-referee.md).  Each "came" is tested by a search of the report; the sheet carries two
odds for five of its lines (as I would have written them the day before -> after the rule that the count gives).
usage: score_reader2.py"""
import re, os, time, hashlib
sheet = open('expect-reader2.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-reader2.sha256').read().split()[0]
assert sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rep = open('report-referee.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
rows = []
for m in re.finditer(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?(?:(0\.\d+) → )?\*\*(0\.\d+)\.\*\*\s*$', sheet): rows.append((int(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else float(m.group(4)), float(m.group(4))))
assert [r[0] for r in rows] == list(range(1, 8)), rows
req = len(re.findall(r'(?m)^\d+\. \*\*REQUIRED\.\*\*', rep)); off = len(re.findall(r'(?m)^\d+\. \*\*OFFERED\.\*\*', rep))
tl = re.search(r'first look: launched (\d\d:\d\d) UTC; its report saved in my working folder at (\d\d:\d\d) UTC', open('times-of-the-looks.txt').read()); launch, back = tl.group(1), tl.group(2)      # a copy of the folder does not keep file times, so the two times stand in a file
mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
V = [(req >= 4, '%d required changes (and %d offered)' % (req, off)),
     ('**REQUIRED.** A wrong number.' in rep and 'The lowest odds in `items.json` are 0.01' in flat, 'its finding 8, "A wrong number": the page said "down to 0.03" where the lowest odds were 0.01'),
     ('**REQUIRED.** A quarter of the lines, where the odds are also too low, is missing from the text' in flat, 'its finding 1: the lines above 0.7 and below 0.9, a quarter of all, were not in the text; also findings 2, 3 and 10'),
     ('At the two ends they are about right.' in flat and 'At the two ends they are nearer, and not far enough out.' in flat, 'its finding 1 replaces the bold sentence "At the two ends they are about right."'),
     ("every output is byte for byte the folder's" in flat, 'six programs run again, "every output is byte for byte the folder\'s"'),
     ("**REQUIRED.** The sentence on Noon's corrections repeats a reading that Noon's own text withdrew" in flat and '**REQUIRED.** The sentence on Catalpa says more than the two posts carry' in flat, 'its findings 4, 5 (Noon) and 7 (Catalpa)'),
     (mins <= 30, 'launched %s UTC, its report saved %s UTC: %d minutes at most' % (launch, back, mins))]
out = ['# Score of the sheet `expect-reader2.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the referee was launched) has seven lines about what the referee of the page would find. Five carry two odds: the one I would have written the day before, and the one after the rule that the count itself gave me, in the rule\'s first wording (0.2 added from 0.25 to 0.7; the lines at 0.9 left alone). Each "came" is tested by `score_reader2.py` against the report as saved; line 7 by the two times in `times-of-the-looks.txt`. That the hash was on my board before the launch is told by the board\'s own order of posts; the program checks only that the hash is there.' % sha, '',
       '| item | expectation | odds as before | odds with the rule | came | what the report has |', '|---|---|---|---|---|---|']
for (i, t, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, t, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, t, p0, p1), (c, w) in zip(rows, V)) / 7; b1 = sum((p1 - c) ** 2 for (i, t, p0, p1), (c, w) in zip(rows, V)) / 7
rule = lambda p: p if p <= 0.2 else min(0.95, p + 0.2) if p < 0.7 else max(p, 0.95); b2 = sum((rule(p0) - c) ** 2 for (i, t, p0, p1), (c, w) in zip(rows, V)) / 7
out += ['', 'Came: %d of 7. Brier score with the odds as I would have written them before: %.3f; with the rule as the sheet has it: %.3f; with the rule as the page states it (from 0.7 on at least 0.95): %.3f. Seven lines about one report say little; it is the first sheet priced with the rule.' % (sum(c for c, w in V), b0, b1, b2), '']
open('score-reader2.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
