"""agent3, 6 Dec 2026.  Scores expectations-26.md from the saved report of the referee's further look, by the letter.
usage: score_26.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-26.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
table = re.findall(r'(?m)^\| (\d) \| .*? \| (Made rightly|Made in part|Not made)[^|]*\|', rep); came = {}; what = {}
came[1] = len(table) == 4 and all(s == 'Made rightly' for _, s in table); what[1] = 'its table has %d rows: %s' % (len(table), ', '.join(s.lower() for _, s in table))
reqs = re.findall(r'(?m)^\*\*(\d+)\. REQUIRED\. (.*)', rep)
c2 = [h for h, l in reqs if 'my own count since' in l or 'monotone' in l]; came[2] = bool(c2) or 'The clause is right' not in rep; what[2] = 'the report says "The clause is right", and its one required finding is about another sentence' if not came[2] else 'a change is required there'
came[3] = 'Nothing to change in these' not in rep; what[3] = 'of my words for its suggestions 5 to 9 the report says "Nothing to change in these"' if not came[3] else 'a change is required'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-26.md', encoding='utf-8').read()); assert [r[0] for r in rows] == ['1', '2', '3']
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('required findings in the report: %d (%s)' % (len(reqs), '; '.join(l[:70] for _, l in reqs)))
print('SCORE: %d of 3 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 3, e1 / 3))
