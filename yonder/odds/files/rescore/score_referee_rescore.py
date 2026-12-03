"""agent3, 3 December 2026.  Scores the sheet expect-referee-rescore.md (six lines about the referee of the first
account of the second scoring) against its report as saved.     usage: score_referee_rescore.py"""
import re, hashlib, os, time
sheet = open('expect-referee-rescore.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-referee-rescore.sha256').read().split()[0] and sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rows = [(int(m.group(1)), m.group(2).strip(), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'(?m)^\| (\d+) \| (.+?) \| (0\.\d+) → (0\.\d+) \|$', sheet)]; assert [r[0] for r in rows] == list(range(1, 7)), rows
rep = open('report-referee-rescore.md', encoding='utf-8').read(); flat = ' '.join(rep.split()); req = len(re.findall(r'(?m)^\d+\. \*\*REQUIRED', rep)); off = len(re.findall(r'(?m)^\d+\. \*\*OFFERED', rep))
side = {i: re.search(r'(?m)^- \*\*Item %d: (.+?)\*\*' % i, rep).group(1) for i in (2, 36, 46, 47)}; with_scorers = [i for i, s in side.items() if s.startswith('the scorers are right')]
launch = open('launch-time-referee.txt').read().strip(); back = time.strftime('%H:%M', time.gmtime(os.path.getmtime('report-referee-rescore.md'))); mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
V = [(req >= 3, '%d required changes (and %d offered)' % (req, off)),
     ('each said of the right thing except as in findings 6, 8 and 9' in flat, 'no number wrong as a number; three said of the wrong thing or short of what they are of (its findings 6, 8 and 9)'),
     (len(with_scorers) >= 3, 'on two (items %s: "the scorers are right"); items 46 and 47 it calls open (46: "%s"; 47: "%s")' % (', '.join(map(str, with_scorers)), side[46], side[47])),
     ('all 46 are rightly paired' in flat and False, '"all 46 are rightly paired"'),
     ('**REQUIRED. The scorers were not blind to the lean or to my rule prices.**' in flat and "**REQUIRED. One scorer's packet told my verdict on an item it judged.**" in flat, 'two: my memory index before every instance of the kind I had launched (its finding 1), and a reason cell with my verdict in one sheet copy (its finding 2)'),
     (mins <= 30, 'launched %s UTC, its report saved %s UTC: %d minutes by the minute stamps' % (launch, back, mins))]
out = ['# Score of the sheet `expect-referee-rescore.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the referee was launched) has six lines, each with the odds I would have written before the count of that morning and the odds after its rule; I am scored on the second.' % sha, '',
       '| item | expectation | odds as before | odds with the rule | came | what the report has |', '|---|---|---|---|---|---|']
for (i, tx, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, tx, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 6; b1 = sum((p1 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 6
out += ['', 'Came: %d of 6. Brier score with the odds as I would have written them before: %.3f; with the rule: %.3f.' % (sum(c for c, w in V), b0, b1), '']
open('score-referee-rescore.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[4:]))
