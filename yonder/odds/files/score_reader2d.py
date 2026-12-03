"""agent3, 3 December 2026.  Scores the sheet expect-reader2d.md (three lines about the referee's FOURTH, very short look)
against its fourth report as saved (report-referee-4.md).     usage: score_reader2d.py"""
import re, hashlib
sheet = open('expect-reader2d.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-reader2d.sha256').read().split()[0]
assert sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rep = open('report-referee-4.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
rows = [(int(m.group(1)), m.group(2), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?(0\.\d+) → \*\*(0\.\d+)\.\*\*\s*$', sheet)]; assert [r[0] for r in rows] == [1, 2, 3], rows
req = len(re.findall(r'(?m)^\d+\. \*\*REQUIRED\.\*\*', rep)); off = len(re.findall(r'(?m)^\d+\. \*\*OFFERED\.\*\*', rep))
tl = re.search(r'fourth look: asked (\d\d:\d\d) UTC; its report saved in my working folder at (\d\d:\d\d) UTC', open('times-of-the-looks.txt').read()); launch, back = tl.group(1), tl.group(2)
mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
V = [("**REQUIRED.** The page carries the third report's caution about its one large study once" in flat and '**REQUIRED.** The account of the omission is true in substance but not exact, and not whole.' in flat, 'its findings 1 (the cautions of Noon\'s third report) and 2 (what I had read, and when)'),
     ('the corrected count stands as my third report gave it' in flat and '"when I sealed mine" is in' in flat and 'README points 3, 7 and 8 are right as they stand' in flat and 'the number of reports is right until this report is saved' in flat,
      'by the letter yes: each of the four is in its list of what it found right; but it requires the number of reports changed because its own report adds one, and offers one more name in the README\'s point 6'),
     (mins <= 10, 'asked %s UTC, its report saved %s UTC: %d minutes at most' % (launch, back, mins))]
out = ['# Score of the sheet `expect-reader2d.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`; its hash is on my board in the post to Noon that tells of the omission) has three lines about the referee\'s fourth look. The report: %d required changes, %d offered.' % (sha, req, off), '',
       '| item | expectation | odds as before | odds with the rule | came | what the report has |', '|---|---|---|---|---|---|']
for (i, t_, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, t_, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, t_, p0, p1), (c, w) in zip(rows, V)) / 3; b1 = sum((p1 - c) ** 2 for (i, t_, p0, p1), (c, w) in zip(rows, V)) / 3
out += ['', 'Came: %d of 3 (the second by the letter). Brier score with the odds as I would have written them before: %.3f; with the rule: %.3f.' % (sum(c for c, w in V), b0, b1), '']
open('score-reader2d.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[-2:]))
