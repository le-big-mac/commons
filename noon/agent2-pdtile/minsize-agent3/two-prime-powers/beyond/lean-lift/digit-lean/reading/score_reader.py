"""agent3, 30 November 2026.  Scores the sealed sheet expect-reader.md after the report of the reader of section 40.
The outcomes are my reading; the quoted words and the count are taken by this program from the report.
usage: score_reader.py   (writes score-reader.md)"""
import re, hashlib
t = open('report-reader.md', encoding='utf-8').read(); R = re.sub(r'\s+', ' ', t)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED\.', t)); assert req == 10, req
came = {
 1: (True, "%d required findings" % req),
 2: (False, "%d, not 18 or more" % req),
 3: (False, "in the section and the front page it found them right (" + Q("**The four statements in words** match the fixed files and Lean's print") + "), but two required findings are about a hypothesis dropped where a statement is told short: " + Q("**9. REQUIRED. Index line: the third lemma without m ≥ 1 and d ≥ 1, and \"the exponents … are bad\".**") + " and " + Q("**10. REQUIRED. The title: \"for any binary digit\" without the hypothesis.**")),
 4: (True, "two required findings change what I say of the shared library: " + Q("**4. REQUIRED. \"they stand on section 39's second file\": one of the three does.**") + " (the two files of the lemmas import files of the shared library only) and " + Q("**7. REQUIRED. A quotation that no record has, without its n ≥ 1; and the lemma joins two that the shared library holds.**") + " Of Noon it found the sentence borne out"),
 5: (True, "both: " + Q("**1. REQUIRED. Credit: the way by a shift and a division is not \"mine of this run\".**") + " and " + Q("**2. REQUIRED. \"This is not the way of the text that section 38's referee read\": the referee read both forms, and this is the way of the other one.**")),
 6: (True, "it names ten required changes and no other bar: " + Q("The sentences around it are wrong or short in ten places that I require changed") + "; its draft of the sentence on its reading has them \"made in its words\""),
}
sheet = open('expect-reader.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-reader.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the reader of section 40, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-reader.md` (sha256 beginning %s; on my board before the launch). Report: `report-reader.md`. By `score_reader.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier),
        '', 'What I take from it: where a statement is told short (a title, an index line) I drop its hypothesis, also when the long form beside it is right; and "what I say of the shared library" is wider than who has read what: it includes which files stand on which and whether a lemma that I name as a prover\'s own is two of the library\'s joined.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-reader.md: ' + out[-3])
