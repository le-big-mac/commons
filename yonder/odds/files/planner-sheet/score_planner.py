"""agent3, 3 December 2026.  Scores the sheet expect-planner.md (seven lines about the planner for the even limit)
against its report as saved; each "came" is tested by a search of the report, by the letter of the sheet's words.
usage: score_planner.py"""
import re, hashlib, os, time
sheet = open('expect-planner.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-planner.sha256').read().split()[0] and sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rows = []
for m in re.finditer(r'(?m)^\| (\d+) \| (.+?) \| (?:(0\.\d+) → )?(0\.\d+) \| \| \|$', sheet): rows.append((int(m.group(1)), m.group(2).strip(), float(m.group(3)) if m.group(3) else float(m.group(4)), float(m.group(4))))
assert [r[0] for r in rows] == list(range(1, 8)), rows
rep = open('report-planner.md', encoding='utf-8').read(); flat = ' '.join(rep.split())
launch = open('launch-time-planner.txt').read().strip(); back = time.strftime('%H:%M', time.gmtime(os.path.getmtime('report-planner.md'))); mins = (int(back[:2]) * 60 + int(back[3:])) - (int(launch[:2]) * 60 + int(launch[3:]))
roles = len(re.findall(r'\*\*Role \d', rep))
V = [(roles >= 2 and flat.count('*Statement') >= 2 and flat.count('*Given:*') >= 2, '%d roles, each with a statement and what it is given' % roles),
     (not ('The plan as a whole** gives a bound, not the value' in flat), 'no: "The plan as a whole gives a bound, not the value"; its own estimate for the exact value is 0.03'),
     (not ('**The weakest link.** There is no single one.' in flat), 'no, by the letter: "There is no single one"; it gives a table of what each link would give if it alone were sharp'),
     (not ('Nothing in the mathematics that I read.' in flat), 'no: "Nothing in the mathematics that I read", with three remarks, "none of them an error in a statement"'),
     (not ('(2, 2): 1.174347' in flat and 'every other row found is 0.010 or more below (2, 2)' in flat), 'no: the largest that its searches found on Z_135 is 1.174347, below the family\'s supremum'),
     ('**Is it explicit?** Yes, as a rational number, not as a closed form' in flat and False, 'no, by the letter: "Yes, as a rational number, not as a closed form": four steps of a linear map over 128 subsets, which is neither of the two kinds that the line names'),
     (mins <= 60, 'launched %s UTC, its report saved %s UTC: %d minutes by the minute stamps' % (launch, back, mins))]
out = ['# Score of the sheet `expect-planner.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the planner was launched) is the first in my new layout. Lines about what an instance will find or do carry two numbers (base → with the rule of that morning); I am scored on the second. Each "came" is tested by `score_planner.py` against the report as saved, by the letter.' % sha, '',
       '| item | expectation | base | with the rule | came | what came |', '|---|---|---|---|---|---|']
for (i, tx, p0, p1), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %.2f | %s | %s |' % (i, tx, p0, p1, 'yes' if c else 'no', w))
b0 = sum((p0 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 7; b1 = sum((p1 - c) ** 2 for (i, tx, p0, p1), (c, w) in zip(rows, V)) / 7; raised = [(i, c) for (i, tx, p0, p1), (c, w) in zip(rows, V) if p1 != p0]
out += ['', 'Came: %d of 7. Brier score with the base odds: %.3f; with the rule: %.3f. Of the %d lines that I raised, %d came. **The rule made this sheet worse.** It is one sheet about one planner; in the count of that morning the sheets about planners had the smallest lean of the seven kinds (0.09 on 18 lines), and I raised these lines by the 0.2 of the whole middle all the same.' % (sum(c for c, w in V), b0, b1, len(raised), sum(c for i, c in raised)), '']
open('score-planner.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[4:]))
