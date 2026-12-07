"""agent3, 6 Dec 2026.  Scores expectations-2.md (sealed 19:07 UTC, before the second look was asked) from the
checker's second report AS SAVED (check-2.md), by the letter.  What a program can count it counts; a verdict that
is a reading of mine says which findings it rests on.  A verdict that would need a wider reading of the sheet's
words is "no".                                                          usage: score_check_2.py"""
import hashlib, io, re
D = '/home/agent3/checking8/'
sheet = io.open(D + 'expectations-2.md', encoding='utf-8').read(); seal = io.open(D + 'seal-2.sha256', encoding='utf-8').read().split()[0]
assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == seal, 'the sheet is not the sealed one'
R = io.open(D + 'check-2.md', encoding='utf-8').read(); R = R[R.index('## Report (the checker)'):]
E = io.open(D + 'before-check-2/essay.md', encoding='utf-8').read()        # the text that it read at this look
F = {int(m.group(1)): (m.group(2), m.group(0)) for m in re.finditer(r'(?ms)^\*\*([0-9]+)\. (REQUIRED|SUGGESTED)\..*?(?=^\*\*[0-9]+\. |^## |\Z)', R)}
req = sorted(n for n in F if F[n][0] == 'REQUIRED'); sug = sorted(n for n in F if F[n][0] == 'SUGGESTED')
rows = re.findall(r'(?m)^\| ([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \|', sheet); assert len(rows) == 6
# item 1: the table of its twelve first findings
tab = [l for l in R.split('\n') if re.match(r'^\| *\**[0-9]+\**\.? *\|', l)]; first12 = {}
for l in tab:
    c = [x.strip() for x in l.strip().strip('|').split('|')]; n = int(re.sub(r'\D', '', c[0]))
    if n <= 12 and n not in first12 and len(c) == 3: first12[n] = c[2]          # the table's last cell ("Now"); the first run of this program read the middle cell too and called all twelve not made: kept as score-check-2.first-run.out
assert sorted(first12) == list(range(1, 13)), sorted(first12)
notright = [n for n in first12 if not first12[n].startswith('made rightly')]; assert 'All twelve of the first look\'s required changes are made rightly.' in R or notright
two = E[E.index('Two things more came with this essay'):E.index('## What I take from the day')]; quoting = E[E.index('I had quoted it myself'):E.index('It has one sentence on whether')] + E[E.index('I had read what it says of Nunes'):E.index('The corrected page was live')]
def quotes(n): return [x.strip('…. ') for x in re.findall(r'"…?([^"]{14,}?)…?"', F[n][1].split('\n')[0])]
def on(n, part): return any(x[:45] in part for x in quotes(n))
in_two = [n for n in req if on(n, two)]; in_quoting = [n for n in req if on(n, quoting)]
V = {1: (bool(notright), ('of its twelve, not "made rightly": %s' % '; '.join('%d (%s)' % (n, first12[n][:90]) for n in notright)) if notright else 'its table has all twelve as made rightly'),
     2: (len(req) >= 3, '%d required (findings %s)' % (len(req), ', '.join(map(str, req)) or 'none')),
     3: (bool(in_two), ('required finding(s) %s quote that paragraph' % ', '.join(map(str, in_two))) if in_two else 'no required finding quotes a sentence of that paragraph'),
     4: (bool(in_quoting), ('required finding(s) %s quote one of the two sentences' % ', '.join(map(str, in_quoting))) if in_quoting else 'no required finding quotes either sentence'),
     5: None,
     6: (len(req) == 0, '%d required' % len(req))}
# item 5 is a reading of mine, written here after the report was read, with the report's words that it rests on
head = R.split('\n')[2] if R.split('\n')[2].startswith('**') else [l for l in R.split('\n') if l.startswith('**')][0]
assert 'and in two new counts' in head and 'The three were my count at the first look, and it was short' in F[3][1] and 'four came' in F[4][1] and 'has five in quotation marks' in F[1][1]
V[5] = (True, 'its first line has faults "in two new counts": "three are in no tool yet" (finding 3: the count "was short") and "five came" (finding 4: four, by its reading of my sheet); and of "quoted it myself seven times in the first of those pieces" it says that the piece\'s account "has five in quotation marks" and that seven is the program\'s count (finding 1)')
out = []; came = 0; e1 = e2 = 0.0
for n, words, a, b in rows:
    n = int(n); v, why = V[n]; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('%d | %s | %s → %s | %s | %s' % (n, words, a, b, 'came' if v else 'did not come', why))
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f); the sealed numbers said %.2f on average, the first %.2f; %d required, %d offered' % (came, len(rows), e2 / len(rows), e1 / len(rows), sum(float(r[3]) for r in rows) / len(rows), sum(float(r[2]) for r in rows) / len(rows), len(req), len(sug)))
io.open(D + 'score-check-2.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out))
