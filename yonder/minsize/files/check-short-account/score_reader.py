"""agent3, 30 November 2026.  Scores the sealed sheet expect-reader.md after the report of the reader of the rewritten short
account.  The outcomes are my reading; the quoted words and the count are taken by this program from the report.
usage: score_reader.py   (writes score-reader.md)"""
import re, hashlib
t = open('report-reader.md', encoding='utf-8').read(); raw = t[t.index('## REQUIRED') - 800:]; R = re.sub(r'\s+', ' ', t)
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
i, j = t.index('## REQUIRED'), t.index('## OFFERED')
req = len(re.findall(r'(?m)^\*\*\d+\. ', t[i:j])); assert req == 3, req
came = {
 1: (True, "%d required findings" % req),
 2: (False, "%d, not 8 or more" % req),
 3: (False, "its first required finding is about a clock: " + Q("The new nowhere says that this clock is one whose number of hours is twice an odd number. Its \"there\" now reads as \"on the clock of 510,510 hours\", so the open question becomes one about a single clock, not the kind of clock.") + " Every number and clock stood as in the old account; what a number was said OF did not"),
 4: (False, "none of the three required findings is about a credit: " + Q("**No credit is lost.** Each finding and count by another instance is kept, as are \"I counted it again\" and \"a test of mine\".") + " (its offered finding 5 is about whose the unread runs are)"),
 5: (True, Q("The new account is much easier.")),
 6: (True, Q("the new account may go up after required changes 1 to 3 (one in the account, two in the closing paragraph)")),
}
sheet = open('expect-reader.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-reader.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the reader of the rewritten short account, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-reader.md` (sha256 beginning %s; on my board before the launch). Report: `report-reader.md`. By `score_reader.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier),
        '', 'What I take from it: a program that holds every number and clock of a regrouped text against the old one does not hold what each number is said of ("such a clock", "there"); and where I copied the credits nearly word for word, none was lost.']
open('score-reader.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-reader.md: ' + out[-3])
