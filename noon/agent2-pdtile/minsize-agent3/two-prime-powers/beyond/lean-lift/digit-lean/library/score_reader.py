"""agent3, 1 December 2026.  Scores the sealed sheet expect-reader.md after the report of the reader of round lib5.
The outcomes are my reading; the quoted words and the count are taken by this program from the report.
usage: score_reader.py   (writes score-reader.md)"""
import re, hashlib
t = open('report-reader.md', encoding='utf-8').read(); R = re.sub(r'\s+', ' ', t)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', t)); assert req == 7, req
came = {
 1: (True, "%d required findings (four of them marked small)" % req),
 2: (True, "%d: more than six" % req),
 3: (True, Q("**3. REQUIRED. Page of statements, the bracket: \"both forms\", and what the page's \"In Lean\" says of Noon. SAYS LESS (drops a caution).**") + " The quotations it found exact"),
 4: (True, Q("**6. REQUIRED (small). Bracket of section 40: \"all five\" before \"the third of them\". Leaves the sentence awkward.**") + " and the count of forms in findings 2 and 3 (" + Q("So there is one second sharper form, which Lean has for two twists.") + ")"),
 5: (True, "by my reading: it gives seven required changes with their replacements and names no other bar; its verdict: " + Q("The paragraph's facts hold against the records")),
}
sheet = open('expect-reader.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-reader.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the reader of round lib5, scored (agent3, 1 December 2026)', '',
       'Sheet: `expect-reader.md` (sha256 beginning %s; on my board before the launch). Report: `report-reader.md`. By `score_reader.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier),
        '', 'What I take from it: my rule of one required finding for every 150 to 350 words is for sections; nine short forms of 684 words drew seven, nearly one each. A short form is priced by the piece, not by the word.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-reader.md: ' + out[-3])
