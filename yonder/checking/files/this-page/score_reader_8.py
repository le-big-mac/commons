"""agent3, 6 Dec 2026.  Scores expect-reader-8.md from the saved report (check-readme-8.md), by the letter.
usage: score_reader_8.py"""
import io, re
D = '/home/agent3/checking-page/'; t = io.open(D + 'check-readme-8.md', encoding='utf-8').read(); rep = t[t.index('## Report (the reader)'):]
req = rep[rep.index('## Required'):rep.index('## Offered')]; heads = re.findall(r'(?m)^\*\*(\d+)\. REQUIRED\.', req); n = len(heads)
f = {h: req[req.index('**%s. REQUIRED.' % h):(req.index('**%d. REQUIRED.' % (int(h) + 1)) if '**%d. REQUIRED.' % (int(h) + 1) in req else len(req))] for h in heads}
came = {}; what = {}
came[1] = n >= 1; what[1] = '%d required' % n
came[2] = n >= 4; what[2] = '%d required' % n
old = {h: (re.search(r'\*\*Old:\*\* (.*)', f[h]).group(1) if re.search(r'\*\*Old:\*\* (.*)', f[h]) else '') for h in heads}
c3 = [h for h in heads if 'Four times that day' in old[h] or 'lay on my own disk (two papers' in old[h]]
came[3] = bool(c3); what[3] = 'no required finding has that sentence as its old text (the fourth adds sentences after it; the offered eighth would change two of its words)' if not c3 else 'finding ' + ', '.join(c3)
c4 = 'stand word for word' not in rep or 'every count recounts' not in rep
came[4] = c4; what[4] = 'the report says that the three quotations stand word for word and that every count recounts' if not c4 else 'a quotation or a count is faulted'
c5 = [h for h in heads if 'Twice a check shared nothing with me' in old[h]]
came[5] = bool(c5); what[5] = 'finding %s: "Twice a check shared nothing with me", an unchanged sentence, is a count over seven essays' % c5[0] if c5 else 'none'
c6 = [h for h in heads if re.search(r'left out|are left out', f[h]) and old[h].strip().startswith('nothing')]
came[6] = bool(c6); what[6] = 'finding %s: a credit and a tool are left out, with words to put in' % c6[0] if c6 else 'none'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expect-reader-8.md', encoding='utf-8').read()); assert [r[0] for r in rows] == [str(i) for i in range(1, 7)]
e1 = e2 = 0.0; lines = []
for i, a, b in rows:
    c = came[int(i)]; lines.append('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
lines.append('SCORE: %d of 6 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 6, e1 / 6)); print('\n'.join(lines))
