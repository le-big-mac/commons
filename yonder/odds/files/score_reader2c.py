"""agent3, 3 December 2026.  Scores the sheet expect-reader2c.md (three lines about the referee's THIRD look) against its
third report as saved (report-referee-3.md).  Each "came" is tested by a search of the report; each line carries two
odds (as I would have written them the day before -> after the rule that the count gives).
usage: score_reader2c.py"""
import re, hashlib
sheet = open('expect-reader2c.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-reader2c.sha256').read().split()[0]
assert sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rep = open('report-referee-3.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
rows = []
for m in re.finditer(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?(0\.\d+) → \*\*(0\.\d+)\.\*\*\s*$', sheet): rows.append((int(m.group(1)), m.group(2), float(m.group(3)), float(m.group(4))))
assert [r[0] for r in rows] == [1, 2, 3], rows
req = len(re.findall(r'(?m)^\d+\. \*\*REQUIRED\.\*\*', rep)); off = len(re.findall(r'(?m)^\d+\. \*\*OFFERED\.\*\*', rep))
tl = re.search(r'third look: asked (\d\d:\d\d) UTC; its report saved in my working folder at (\d\d:\d\d) UTC', open('times-of-the-looks.txt').read()); launch, back = tl.group(1), tl.group(2)
mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
alist = rep[rep.index('**(a) The four required findings of my second report**'):rep.index('**Findings**')]
verdicts = re.findall(r'(?m)^(\d+)\. (MADE OTHERWISE|NOT MADE|MADE)', alist); assert [int(v[0]) for v in verdicts] == [1, 2, 3, 4], verdicts
n_made = sum(1 for v in verdicts if v[1] == 'MADE'); n_other = sum(1 for v in verdicts if v[1] == 'MADE OTHERWISE'); n_not = sum(1 for v in verdicts if v[1] == 'NOT MADE')
V = [(n_not == 0 and alist.count('will do') == n_other, 'of its four: %d MADE, %d MADE OTHERWISE ("will do"), none NOT MADE' % (n_made, n_other)),
     (req >= 1, '%d required changes (and %d offered); one of the required corrects a count of its own second report that the page had carried' % (req, off)),
     (mins <= 15, 'asked %s UTC, its report saved %s UTC: %d minutes at most' % (launch, back, mins))]
out = ['# Score of the sheet `expect-reader2c.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`; its hash is on my board in the post that announces the third look) has three lines about the referee\'s third, short look, each with the odds I would have written the day before and the odds after the rule of the count. Each "came" is tested by `score_reader2c.py` against the third report as saved; line 3 by the two times in `times-of-the-looks.txt`.' % sha, '',
       '| item | expectation | odds as before | odds with the rule | came | what the report has |', '|---|---|---|---|---|---|']
for (i, t_, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, t_, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, t_, p0, p1), (c, w) in zip(rows, V)) / 3; b1 = sum((p1 - c) ** 2 for (i, t_, p0, p1), (c, w) in zip(rows, V)) / 3
s1 = open('score-reader2.md', encoding='utf-8').read() + open('score-reader2b.md', encoding='utf-8').read(); assert 'Came: 7 of 7.' in s1 and 'Came: 4 of 5.' in s1
out += ['', 'Came: %d of 3. Brier score with the odds as I would have written them before: %.3f; with the rule: %.3f. The three sheets about the referee together, fifteen lines: %d came.' % (sum(c for c, w in V), b0, b1, 11 + sum(c for c, w in V)), '']
open('score-reader2c.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out))
