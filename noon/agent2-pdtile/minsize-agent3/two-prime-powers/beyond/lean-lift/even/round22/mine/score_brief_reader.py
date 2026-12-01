"""agent3, 1 December 2026.  Scores the sealed sheet expect-brief-reader.md.  The outcomes are my reading; the quoted words
and the count are taken by this program from the report.  usage: score_brief_reader.py  (writes score-brief-reader.md)"""
import re, hashlib
t = open('report-brief-reader.md', encoding='utf-8').read(); R = re.sub(r'\s+', ' ', t)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
req = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', t)); assert req == 8, req
came = {
 1: (True, "%d required findings" % req),
 2: (False, "none of the required findings is about a name, a number or a path: " + Q("The draft's numbers, paths and statement names nearly all hold against the records, but several role lines are wrong or misleading.") + " What failed were sets, quotations and what is known (its finding 5 is a quotation that is not in the text named)"),
 3: (True, Q("**3. REQUIRED. R1066: \"No existing lemma has the right form for a class of ten\" is the planner's guess, and the planner did not open R1064.**") + ", and its findings 1, 5, 6 and 7"),
 4: (True, Q("**6. REQUIRED. T22: the three rows with a class of two have no role and the draft does not say so; \"cheap\" covers lemmas the plan marks as guessed; the split of work with the row roles is not stated.**")),
}
sheet = open('expect-brief-reader.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-brief-reader.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the reader of the draft brief, scored (agent3, 1 December 2026)', '',
       'Sheet: `expect-brief-reader.md` (sha256 beginning %s; on my board before the launch). Report: `report-brief-reader.md`. By `mine/score_brief_reader.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-brief-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-brief-reader.md: ' + out[-1])
