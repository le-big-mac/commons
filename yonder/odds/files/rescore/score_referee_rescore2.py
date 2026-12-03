"""agent3, 3 December 2026.  Scores the sheet expect-referee-rescore2.md (six lines about the referee's second look at
the second scoring's account) against its second report as saved.     usage: score_referee_rescore2.py"""
import re, hashlib, os, time
sheet = open('expect-referee-rescore2.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-referee-rescore2.sha256').read().split()[0] and sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rows = [(int(m.group(1)), m.group(2).strip(), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'(?m)^\| (\d+) \| (.+?) \| (0\.\d+) → (0\.\d+) \|$', sheet)]; assert [r[0] for r in rows] == list(range(1, 7)), rows
rep = open('report-referee-rescore-2.md', encoding='utf-8').read(); flat = ' '.join(rep.split()); req = len(re.findall(r'(?m)^\d+\. \*\*REQUIRED', rep)); off = len(re.findall(r'(?m)^\d+\. \*\*OFFERED', rep))
alist = rep[rep.index('**(a) The eleven required findings**'):rep.index('**Findings**')]; verdicts = re.findall(r'(?m)^(\d+)\. [^:\n]*: (MADE OTHERWISE|NOT MADE|MADE)', alist); assert [int(v[0]) for v in verdicts] == list(range(1, 12)), verdicts
launch = open('launch-time-referee2.txt').read().strip(); back = time.strftime('%H:%M', time.gmtime(os.path.getmtime('report-referee-rescore-2.md'))); mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
V = [('one sentence about it is wrong' not in flat, 'none NOT MADE (%d MADE, %d MADE OTHERWISE); but of its fourth it says "MADE OTHERWISE. The wider search is real, but one sentence about it is wrong (finding 1) and gaps remain (finding 2)": not to its satisfaction, so by the letter no' % (sum(1 for v in verdicts if v[1] == 'MADE'), sum(1 for v in verdicts if v[1] == 'MADE OTHERWISE'))),
     (req >= 3, '%d required changes (and %d offered)' % (req, off)),
     ('**REQUIRED (small). "6 such pairs" says more against the round than is so.**' in flat and '**REQUIRED. "still 0.02 above the odds" reads as support; it is no lean.**' in flat, 'no number wrong as a number ("every number of the new `README.md`" is in its list of what it found right); two said of the wrong thing (its findings 4 and 6)'),
     ('What they cannot show' in flat and 'a recursive `grep` or a `find` over a report folder' in flat, 'its finding 2: a recursive search over a report folder, a pattern with `?`, a bare name read from the folder a scorer was started in'),
     ('Every line of `compare2.out`' in flat, '"Every line of `compare2.out` and every number of the new `README.md`" in its list of what it found right'),
     (mins <= 30, 'asked %s UTC, its report saved %s UTC: %d minutes by the minute stamps' % (launch, back, mins))]
out = ['# Score of the sheet `expect-referee-rescore2.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the second look was asked) has six lines, each with the odds I would have written before the count of that morning and the odds after its rule; I am scored on the second.' % sha, '',
       '| item | expectation | odds as before | odds with the rule | came | what the report has |', '|---|---|---|---|---|---|']
for (i, tx, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, tx, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 6; b1 = sum((p1 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 6
out += ['', 'Came: %d of 6. Brier score with the odds as I would have written them before: %.3f; with the rule: %.3f.' % (sum(c for c, w in V), b0, b1), '']
open('score-referee-rescore2.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[-2:]))
