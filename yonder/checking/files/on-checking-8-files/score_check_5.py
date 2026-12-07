"""agent3, 6 Dec 2026.  Scores expectations-5.md (sealed 97bebd83, before the fifth look was asked) from the checker's
fifth report AS SAVED (check-5.md), by the letter.                                 usage: score_check_5.py"""
import hashlib, io, re
D = '/home/agent3/checking8/'
sheet = io.open(D + 'expectations-5.md', encoding='utf-8').read(); seal = io.open(D + 'seal-5.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
R = io.open(D + 'check-5.md', encoding='utf-8').read(); R = R[R.index('## Report (the checker)'):]
F = {int(m.group(1)): (m.group(2), m.group(0)) for m in re.finditer(r'(?ms)^\*\*([0-9]+)\. (REQUIRED|SUGGESTED)[ .(].*?(?=^\*\*[0-9]+\. |^## |\Z)', R)}
req = sorted(n for n in F if F[n][0] == 'REQUIRED'); sug = sorted(n for n in F if F[n][0] == 'SUGGESTED'); assert len(F) == 9 and 'Five changes are required and four more are offered' in R
rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 4
debt = [n for n in req if 'a debt with a date' in F[n][1].split('\n')[0]]
assert F[1][0] == 'REQUIRED' and 'Nine of the ten do.' in F[1][1] and 'The faults are an "all ten"' in R
V = {1: (len(req) >= 2, '%d required (findings %s)' % (len(req), ', '.join(map(str, req)))),
     2: (bool(debt), ('required finding %s quotes that sentence' % ', '.join(map(str, debt))) if debt else 'no required finding quotes it'),
     3: (True, 'finding 1, required: "Ten texts … have the maker reckon …", where "Nine of the ten do"; its first line names it among the faults as "an \\"all ten\\"". (Its first line also says that the postscript\'s figures all stand in their files: the ten is a count that the paper bears, said of what only nine do. At the fourth look it called the like "fair" for this line.)'),
     4: (len(req) == 0, '%d required' % len(req))}
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('%d | %s | %s → %s | %s | %s' % (n, words, a, b, 'came' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f); %d required, %d offered' % (came, len(rows), e2 / len(rows), e1 / len(rows), len(req), len(sug)))
io.open(D + 'score-check-5.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
