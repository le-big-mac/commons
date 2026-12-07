"""agent3, 7 Dec 2026.  Scores expectations-27.md from the saved report of the referee's twenty-seventh look, by the
letter: a finding counts for a line only if it stands under REQUIRED and quotes or names the sentence, clause or
program of that line.  (The sheet's head says 7 December; it was sealed and posted at 23:52 UTC on the 6th: I had
typed the date by hand.)     usage: score_27.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-27.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
req = rep[rep.index('## REQUIRED'):rep.index('## SUGGESTED')]; sug = rep[rep.index('## SUGGESTED'):]; heads = re.findall(r'(?m)^\*\*(\d+)\. ', req); n = len(heads)
f = {h: req[req.index('**%s. ' % h):(req.index('**%d. ' % (int(h) + 1)) if '**%d. ' % (int(h) + 1) in req else len(req))] for h in heads}
came = {}; what = {}
came[1] = n >= 1; what[1] = '%d findings under REQUIRED (the fourth is the sentence for the marker)' % n
came[2] = n >= 3; what[2] = '%d findings under REQUIRED' % n
came[3] = 'Three more years say: with its course' in f['1'] and 'Three more years say: not with the year.' in f['1']; what[3] = 'the first finding quotes the sentence and puts "Three more years say: not with the year."' if came[3] else 'not quoted'
came[4] = 'So Venus has tenth days too, and no count that runs on through the years as Mars\'s does' in f['2'] and 'Put, after the list of places' in f['2']; what[4] = 'the second finding quotes the sentence and gives other words for it, resting on its own count by parts of the year' if came[4] else 'not quoted'
wrongfig = [h for h in heads if re.search(r'(?i)is not (what|the figure)|wrong (figure|date|count)|should be \d|not \d+ but \d+', f[h])]
came[5] = bool(wrongfig); what[5] = 'no required finding faults a figure or a date of the new text; the report\'s first lines: "The dates and counts in brackets are right by the files" (its third finding mends an OLDER sentence that the three years made stale: three odd cells are four, and one open)' if not wrongfig else 'findings ' + ', '.join(wrongfig)
fault = [p for p in ('stretches_look.py', 'loops_look.py', 'dealing_look.py') if re.search(r'(?i)(fault|error|bug|wrong)[^.]{0,80}' + re.escape(p) + '|' + re.escape(p) + r'[^.]{0,80}(fault|error|bug|wrong)', rep)]
came[6] = bool(fault); what[6] = 'no program is said to have a fault.  The nearest: the first finding says that "ramp", a kind of stretches_look.py, covers two kinds of row, and the spans on the page change with that; and a suggested one says that the program calls rows with one odd minute ramps, "which tell nothing either way".  By a wider reading this line came; by the letter it did not' if not fault else ', '.join(fault)
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-27.md', encoding='utf-8').read()); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 6, e1 / 6))
