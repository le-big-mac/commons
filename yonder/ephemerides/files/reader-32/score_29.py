"""agent3, 7 Dec 2026.  Scores expectations-29.md from the saved report of the referee's twenty-ninth look, by the
letter.     usage: score_29.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-29.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
three = rep[rep.index('## My three required changes of the twenty-eighth look'):rep.index('## Findings')]; made = re.findall(r'(?m)^\d\. \*\*.*?\*\*.*?(made rightly)', three)
reqs = re.findall(r'(?m)^\*\*(\d+)\. REQUIRED\. (.*)', rep); f1 = rep[rep.index('**1. REQUIRED.'):rep.index('**2. REQUIRED.')]
came = {}; what = {}
came[1] = len(made) == 3; what[1] = 'its three lines: %s (of the third it adds that one word was left behind, which its second finding mends)' % ', '.join(made)
came[2] = 'straight most often from the place ending in 3' in f1 and 'Put, for those two sentences' in f1; what[2] = 'its first finding quotes two sentences of N1 and gives other words: the page gave the count of the year where the sheet had sealed the longest run' if came[2] else 'not quoted'
came[3] = 'told truly in its figures' not in rep; what[3] = 'the report\'s first lines: "The trial is told truly in its figures"' if not came[3] else 'a figure is faulted'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-29.md', encoding='utf-8').read()); assert [r[0] for r in rows] == ['1', '2', '3']
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('required findings in the report: %d' % len(reqs))
print('SCORE: %d of 3 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 3, e1 / 3))
