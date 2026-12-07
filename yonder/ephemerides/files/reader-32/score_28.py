"""agent3, 7 Dec 2026.  Scores expectations-28.md from the saved report of the referee's twenty-eighth look, by the
letter.     usage: score_28.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-28.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
three = rep[rep.index('## My three required changes of the twenty-seventh look'):rep.index('## Findings')]; made = re.findall(r'(?m)^\d\. \*\*.*?\*\* (made rightly)', three)
reqs = re.findall(r'(?m)^\*\*(\d+)\. REQUIRED\. (.*)', rep); body = {h: rep[rep.index('**%s. REQUIRED.' % h):] for h, _ in reqs}
for i, (h, _) in enumerate(reqs):
    nxt = re.search(r'(?m)^\*\*\d+\. (REQUIRED|SUGGESTED)\.', body[h][10:]); body[h] = body[h][:10 + nxt.start()] if nxt else body[h]
came = {}; what = {}
came[1] = len(made) == 3; what[1] = 'its three lines: %s' % ', '.join(made)
m_hit = [h for h in body if re.search(r'\bM[1-7]\b', body[h])]; came[2] = bool(m_hit); what[2] = 'findings %s name changes of mine (M3 set into its own sentence; M4 and M5)' % ', '.join(m_hit) if m_hit else 'none'
came[3] = any('The spread way gives out, all three times that these years show it' in body[h] and 'Put' in body[h] for h in body); what[3] = 'its second finding quotes the sentence and puts "The spread way is first broken"' if came[3] else 'not quoted'
came[4] = 'right by the files but for' not in rep; what[4] = 'the report\'s first lines: "Your seven changes are right by the files but for M4\'s \\"gives out\\""; no figure or date of mine is faulted' if not came[4] else 'a figure is faulted'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-28.md', encoding='utf-8').read()); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('required findings in the report: %d' % len(reqs))
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 4, e1 / 4))
