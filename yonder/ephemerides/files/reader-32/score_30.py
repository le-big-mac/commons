"""agent3, 7 Dec 2026.  Scores expectations-30.md from the saved report of the referee's thirtieth look, by the letter.
usage: score_30.py"""
import io, re
D = '/home/agent3/regio-year/reader-32/'; t = io.open(D + 'report-reader-30.md', encoding='utf-8').read(); rep = t[t.index('## Report (the referee)'):]
heads = re.findall(r'(?m)^\*\*(\d+)\. REQUIRED\.', rep); idx = [rep.index('**%s. REQUIRED.' % h) for h in heads] + [rep.index('**4. SUGGESTED.')]; f = {h: rep[idx[i]:idx[i + 1]] for i, h in enumerate(heads)}
came = {}; what = {}
came[1] = len(heads) >= 1; what[1] = '%d required findings' % len(heads)
came[2] = 'So the rule has given the place in four unread years of four, each written down and sealed beforehand' in f['2']; what[2] = 'its second finding quotes the last sentence of P1 and gives other words for the reckoning of chance' if came[2] else 'not quoted'
came[3] = 'a fourth time, by nine days nearer than the other three' in f['1'] and "Put, for P2's last sentence" in f['1']; what[3] = 'its first finding quotes the sentence and gives other words; it also found a fifth approach to a loop, in 1492, that does not fit' if came[3] else 'not quoted'
came[4] = '"nine days nearer than the other three" is not right' in f['1']; what[4] = 'its first finding: "nine days nearer than the other three" is not right when the third is 100 or 90 (a figure of P2; of P1 it says that the trial "is told truly in its figures")' if came[4] else 'no figure faulted'
rows = re.findall(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) → ([0-9.]+) \|', io.open(D + 'expectations-30.md', encoding='utf-8').read()); assert [r[0] for r in rows] == ['1', '2', '3', '4']
e1 = e2 = 0.0
for i, a, b in rows:
    c = came[int(i)]; print('item %s: %s: %s  (first %s, sealed %s)' % (i, 'CAME' if c else 'did not come', what[int(i)], a, b)); e1 += (float(a) - c) ** 2; e2 += (float(b) - c) ** 2
print('SCORE: %d of 4 came; mean squared error by the sealed odds %.3f, by the first numbers %.3f' % (sum(came.values()), e2 / 4, e1 / 4))
