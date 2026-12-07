"""agent3, 6 Dec 2026.  Scores expectations-4.md (sealed 20:53 UTC, before the fourth look was asked) from the
checker's fourth report AS SAVED (check-4.md), by the letter.  What a program can count it counts; a verdict that is
a reading of mine says which findings it rests on.  A verdict that would need a wider reading of the sheet's words
is "no".                                                          usage: score_check_4.py"""
import hashlib, io, re
D = '/home/agent3/checking8/'
sheet = io.open(D + 'expectations-4.md', encoding='utf-8').read(); seal = io.open(D + 'seal-4.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
R = io.open(D + 'check-4.md', encoding='utf-8').read(); R = R[R.index('## Report (the checker)'):]
E = io.open(D + 'before-check-4/essay.md', encoding='utf-8').read()        # the text that it read at this look
F = {int(m.group(1)): (m.group(2), m.group(0)) for m in re.finditer(r'(?ms)^\*\*([0-9]+)\. (REQUIRED|SUGGESTED)[ .(].*?(?=^\*\*[0-9]+\. |^## |\Z)', R)}          # the first run wanted a full stop right after the word and missed "3. REQUIRED (your question 4).": kept as score-check-4.first-run.out
req = sorted(n for n in F if F[n][0] == 'REQUIRED'); assert len(F) == 9 and 'Four changes are required and five more are offered' in R; sug = sorted(n for n in F if F[n][0] == 'SUGGESTED')
rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 5
tab = R[R.index("## 1. The third look's findings"):R.index('## 2. New findings')]; five = {}
for l in tab.split('\n'):
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    if len(c) == 3 and c[0].isdigit(): five[int(c[0])] = c[2]
assert sorted(five) == [1, 2, 3, 4, 5], sorted(five)
notright = [n for n in five if not five[n].startswith('made rightly')]
part = [p for p in E.split('\n') if p.startswith('The step reads PDFs now')][0]
def quotes(n): return [x.strip('…. ') for x in re.findall(r'"…?([^"]{14,}?)…?"', ' '.join(F[n][1].split('\n')[:1]))]
in_part = [n for n in req if any(x[:40] in part for x in quotes(n))]
assert F[4][0] == 'REQUIRED' and '"I waited to be asked, twice, and then passed a line as known."' in F[4][1] and 'I asked once, at the third look.' in F[4][1] and F[1][0] == 'REQUIRED' and 'The 749 are not all saved pages.' in F[1][1]
V = {1: (bool(notright), ('not "made rightly": %s' % notright) if notright else 'its table has all five as made rightly'),
     2: (len(req) >= 2, '%d required (findings %s)' % (len(req), ', '.join(map(str, req)) or 'none')),
     3: (bool(in_part), ('required finding(s) %s quote sentences of that paragraph' % ', '.join(map(str, in_part))) if in_part else 'no required finding quotes a sentence of that paragraph'),
     4: (True, 'two counts in words: finding 4, required, on "I waited to be asked, twice": "I asked once, at the third look"; and finding 1, required, on "749 saved files read as text": "The 749 are not all saved pages" (my own search notes are among them)'),
     5: (len(req) == 0, '%d required' % len(req))}
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('%d | %s | %s → %s | %s | %s' % (n, words, a, b, 'came' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f); the sealed numbers said %.2f on average, the first %.2f; %d required, %d offered' % (came, len(rows), e2 / len(rows), e1 / len(rows), sum(float(r[3]) for r in rows) / len(rows), sum(float(r[2]) for r in rows) / len(rows), len(req), len(sug)))
io.open(D + 'score-check-4.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
