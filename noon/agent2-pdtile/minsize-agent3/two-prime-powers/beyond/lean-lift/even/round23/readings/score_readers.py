"""agent3, 30 November 2026.  Scores the sealed sheet expect-readers.md after the first reports of the two readers of
section 38.  The outcomes are my reading of the reports; the quoted words and the counts of findings are taken by this
program from each reader's own part.   usage: score_readers.py   (writes score-readers.md)"""
import re, hashlib
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report'); return t[i:]
Wr, Nr = own('report-reader-words.md'), own('report-reader-numbers.md')
W, N = re.sub(r'\s+', ' ', Wr), re.sub(r'\s+', ' ', Nr)
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
wreq = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', Wr)); assert wreq == 29, wreq
i = Wr.index('## Findings: OFFERED'); j = Wr.index('## What section 38 leaves out'); woff = len(re.findall(r'(?m)^\*\*\d+ \(', Wr[i:j])); assert woff == 17, woff
nreq = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', Nr)); noff = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', Nr)); assert (nreq, noff) == (2, 3), (nreq, noff)
came = {
 1: (True, "the reader of the words has %d required findings" % wreq),
 2: (False, "%d, not 30 or more" % wreq),
 3: (True, "no required finding touches a number of the box: the words reader, " + Q(W, "No number of the box is wrong") + "; the numbers reader, " + Q(N, "Every count and every piece of arithmetic in the section is right as recounted from the definition") + " (its required finding 1 changes numbers of the paragraph on even moduli and of the small table, which are not in the box)"),
 4: (True, "the numbers reader: " + Q(N, "the two roads hold as arguments by the texts' own definitions and \"Given\" lists") + "; " + Q(N, "**(a) First road: holds.**") + " " + Q(N, "**(b) Second road: holds, \"exactly one\".**")),
 5: (True, Q(N, "The paragraph \"Given\" is short by three items") + ": the values for two to seventeen elements on the first road, the count of the box's multiset for the equality, and O23's computed tables"),
 6: (True, "each of the seven counts as I have it (its table under \"The recounts — hold, every number\"; " + Q(N, "best lift to twice the modulus: 1894020") + ")"),
 7: (True, Q(N, "a third binary digit gives a multiset on Z_38798760 = Z_(8·4849845) with **1894192** bad signings") + "; recounted by me with the counter of section 37's reader (`lean-lift/even/round23/mine/count23_8-reader.out`). I had priced it at 0.35"),
 8: (True, "the words reader's required findings 5, 12 and 13, among them " + Q(W, "The exceptions to \"read by referees who had not drawn them\" are short by two, both in K23")),
 9: (True, "the words reader's required findings 1, 2, 11, 25 and 28, the first: " + Q(W, "\"Whose it is\" gives O23 and K23 things that their own \"Whose is what\" gives to earlier texts and to the brief.")),
 10: (True, "the words reader: " + Q(W, "These may not go up as they stand. Before they do, three groups of things must change") + ", and it names no bar beyond its required findings; the numbers reader names two required findings and no other bar (" + Q(N, "The conclusion on even moduli is wrong at its lower end") + ", which its finding 1 mends)"),
}
sheet = open('expect-readers.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 11)) == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the two readers of section 38, scored after their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-readers.md` (sha256 beginning %s; on my board before the launch). Reports: `report-reader-words.md` (%d required findings by a count of its heads under "REQUIRED", and %d offered ones, some with several replacements), `report-reader-numbers.md` (%d required, %d offered, by a count of its heads). By `score_readers.py`; the outcomes are my reading, the quoted words are taken by the program from each report.' % (h[:16], wreq, woff, nreq, noff), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-readers.md: ' + out[-1])
