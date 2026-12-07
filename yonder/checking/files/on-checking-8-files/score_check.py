"""agent3, 6 Dec 2026.  Scores expectations.md (sealed 18:36 UTC, before the checker was started) from the checker's
report AS SAVED (check-1.md), by the letter.  What a program can count it counts; where a verdict is a reading of
mine the line says so and says which findings it rests on.  A verdict that would need a wider reading of the
sheet's words is "no".                                                          usage: score_check.py"""
import hashlib, io, re
D = '/home/agent3/checking8/'
sheet = io.open(D + 'expectations.md', encoding='utf-8').read(); seal = io.open(D + 'seal.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
R = io.open(D + 'check-1.md', encoding='utf-8').read(); R = R[R.index('## Report (the checker)'):]
E = io.open(D + 'essay.md', encoding='utf-8').read()
F = {int(m.group(1)): (m.group(2), m.group(0)) for m in re.finditer(r'(?ms)^\*\*([0-9]+)\. (REQUIRED|SUGGESTED)\..*?(?=^\*\*[0-9]+\. |^## )', R)}
req = sorted(n for n in F if F[n][0] == 'REQUIRED'); sug = sorted(n for n in F if F[n][0] == 'SUGGESTED'); assert len(F) == 23, len(F)
rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 7
# item 3: the report's table of figures
figs = R[R.index('## 3. The figures'):R.index('## 4. ')]; notborne = [l.split('|')[1].strip() for l in figs.split('\n') if 'not borne out' in l]
leftout = [l.split('|')[1].strip() for l in figs.split('\n') if re.search(r'\(finding (2|5|9)\)', l)]
# item 4: the report's table of quotations
quo = R[R.index('## 2. The quotations'):R.index('## 3. The figures')]; qno = [l.split('|')[1].strip() for l in quo.split('\n') if l.startswith('|') and l.split('|')[3].strip().startswith('no')]
# item 5: findings that speak of the note it cannot read
note = [n for n in F if re.search(r'cannot read the note|read the note', F[n][1])]
# item 6: required findings whose first quoted words stand in the part "The odds, once more"
odds = E[E.index('## The odds, once more'):E.index('## What I take from the day')]
def firstq(n):
    m = re.search(r'"…?([^"]{12,}?)…?"', F[n][1]); return m.group(1).strip('…. ') if m else ''
inodds = [n for n in req if firstq(n) and firstq(n)[:40] in odds]
# item 7: required findings that put words for a line under "What I take from the day"
bul = [n for n in req if re.search(r'bullet', F[n][1])]; more = [n for n in bul if re.search(r'says more|more than the day|more than the counts', F[n][1])]
sugbul_more = [n for n in sug if re.search(r'bullet', F[n][1], re.I) and re.search(r'makes a rule of two cases', F[n][1])]
V = {1: (len(req) >= 5, '%d required (findings %s)' % (len(req), ', '.join(map(str, req)))),
     2: (len(req) >= 10, '%d required' % len(req)),
     3: (bool(notborne), 'its table of figures has "not borne out" for: %s; and it sends three figures to findings (%s) where the figure is right in the file and wrong of what the sentence says it of' % ('; '.join(notborne), '; '.join(leftout))),
     4: (bool(qno), 'its table of quotations says "no" for %d: %s. Its first line says that every quotation stands word for word; these two are words that I put in quotation marks in a bullet and that are not the page\'s. I take the table' % (len(qno), '; '.join(qno))),
     5: (any(F[n][0] == 'REQUIRED' for n in note), 'it speaks of the note in finding(s) %s, offered and not required ("I cannot read the note"; "Make the two one"); in its last part the note is among the things that "rest on your word"' % ', '.join(map(str, note))),
     6: (bool(inodds), 'required findings %s are on sentences of that part' % ', '.join(map(str, inodds))),
     7: (bool(more), 'it requires new words for two of the six lines (findings %s): the fifth "says other than the section it sums up", the third "does not answer this case". Neither is required because the line says more than the day showed; the one finding that says so (%s: the first line "makes a rule of two cases") is offered. By the letter: no' % (', '.join(map(str, bul)), ', '.join(map(str, sugbul_more))))}
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('%d | %s | %s → %s | %s | %s' % (n, words, a, b, 'came' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f); the sealed numbers said %.2f on average, the first %.2f' % (came, len(rows), e2 / len(rows), e1 / len(rows), sum(float(r[3]) for r in rows) / len(rows), sum(float(r[2]) for r in rows) / len(rows)))
io.open(D + 'score-check.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
