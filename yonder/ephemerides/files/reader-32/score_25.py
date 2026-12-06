"""agent3, 6 Dec 2026.  Scores expectations-25.md from the saved report of the referee's twenty-fifth look, by the
letter: a finding counts for a line only if it stands under REQUIRED and quotes or names the sentence, clause or
program of that line.     usage: score_25.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-25.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
req = rep[rep.index('## REQUIRED'):rep.index('## SUGGESTED')]; heads = re.findall(r'(?m)^\*\*(\d+)\. ', req); n = len(heads)
f = {h: req[req.index('**%s. ' % h):(req.index('**%d. ' % (int(h) + 1)) if '**%d. ' % (int(h) + 1) in req else len(req))] for h in heads}
came = {}; what = {}
came[1] = n >= 1; what[1] = '%d required findings' % n
came[2] = n >= 3; what[2] = '%d required findings' % n
fig = [h for h in heads if re.search(r'(?i)is not the figure|wrong figure|the files give \d|should be \d|not \d+ but \d+', f[h])]
came[3] = bool(fig); what[3] = 'no required finding says that a printed figure is not the files\' (the second says that a paragraph names two of three works, not three: a place, not a figure)' if not fig else 'findings ' + ', '.join(fig)
s4 = "That is like the earliest text's second way for the Sun, a daily motion kept for some days."
came[4] = s4 in f['1'] and s4 not in f['1'].split('Put, for the sentences')[1]; what[4] = 'the first finding quotes the sentence, and its words to put leave it out' if came[4] else 'not quoted, or kept'
put1 = f['1'].split('Put, for the sentences')[1]
came[5] = 'from "It is the same place"' in f['1'] and 'as a count that runs on through the years would give;' in put1 and 'two years are few to say so' not in put1; what[5] = 'the first finding names the sentence by its first words, and its words to put drop "(two years are few to say so)"' if came[5] else 'not named, or kept'
progs = ('count_planets.py', 'sun_same_test.py', 'steps_look.py', 'month_days_look.py'); fault = [p for p in progs if re.search(r'(?i)(fault|error|bug|wrong)[^.]{0,80}' + re.escape(p) + '|' + re.escape(p) + r'[^.]{0,80}(fault|error|bug|wrong)', rep)]
came[6] = bool(fault); what[6] = 'none of the four programs is said to have a fault (the first finding calls the test in count_planets.py "sound for what it asks" and blind to one kind of filling)' if not fault else ', '.join(fault)
came[7] = any(re.search(r'Kremer and Dobrzycki|paper of 2001|Kremer \(1980\)|Pedersen|Gingerich\'s paper|Kremer \(2023\)|Zinner', f[h]) and 'reason' in f[h] and 'Put' in f[h] for h in heads if h != '2'); what[7] = 'the reasons are under SUGGESTED (finding 7: "Each of the eight is what its record says, no more")' if not came[7] else 'a required finding changes a reason'
came[8] = 'as places reckoned more finely than the printed minute would give' in f['3'] and 'Put:' in f['3']; what[8] = 'the third finding quotes the clause and gives other words' if came[8] else 'not quoted'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-25.md', encoding='utf-8').read()); assert [r[0] for r in rows] == [str(i) for i in range(1, 9)]
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 8 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 8, e1 / 8))
