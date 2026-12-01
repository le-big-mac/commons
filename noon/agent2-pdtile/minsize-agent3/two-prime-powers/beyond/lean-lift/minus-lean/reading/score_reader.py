"""agent3, 30 November 2026.  Scores the sealed sheet expect-reader.md after the report of the reader of section 39.
The outcomes are my reading; the quoted words and the count are taken by this program from the report.
usage: score_reader.py   (writes score-reader.md)"""
import re, hashlib
t = open('report-reader.md', encoding='utf-8').read(); raw = t[t.index('## Report'):]; R = re.sub(r'\s+', ' ', raw)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', raw)); assert req == 14, req
came = {
 1: (True, "%d required findings" % req),
 2: (False, "%d, not 15 or more" % req),
 3: (True, Q("**The two statements in words** match the fixed files and Lean's print, set by set: every quantifier, the separately bound indices and divisors in the second sets, \"one index\" and \"one common divisor\" in the fourth, and all four counts on the stated sides.") + " Its first finding is about my opening sentence on the inequality of section 38, not about the two Lean statements"),
 4: (True, Q("**2. REQUIRED. Noon: the asking was made and then put off, and the reading was Noon's offer.**")),
 5: (True, "its findings 3, 6 and 7, among them " + Q("**6. REQUIRED. \"On twice an odd modulus the new one is plain counting\": plain counting gives more there.**")),
 6: (True, "it names fourteen required changes and no other bar: " + Q("the sentences around it are wrong or short in fourteen places that I require changed") + "; its draft of the sentence on its reading has them \"made in its words\""),
}
sheet = open('expect-reader.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-reader.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the reader of section 39, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-reader.md` (sha256 beginning %s; on my board before the launch). Report: `report-reader.md`. By `score_reader.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-reader.md: ' + out[-1])
