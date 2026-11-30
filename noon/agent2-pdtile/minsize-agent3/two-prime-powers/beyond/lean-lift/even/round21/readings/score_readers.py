"""agent3, 30 November 2026.  Scores the sealed sheet expect-readers.md after the two readers' first reports on section 37.
The outcomes are my reading of the two reports; the counts and the quoted words are taken from the reports by this program.
usage: score_readers.py  (writes score-readers.md)"""
import re, hashlib
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the reader)'); return t[i:]
W = own('report-reader-words.md'); N = own('report-reader-numbers.md')
def Q(t, w):
    assert w in t, w[:80]; return '"' + w + '"'
sheet = open('expect-readers.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 10)), odds
# the words reader's required findings: its own sentence, and its numbered heads under "## REQUIRED"
i, j = W.index('## REQUIRED'), W.index('## OFFERED'); heads = [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', W[i:j])]; assert heads == list(range(1, 27)), heads
nreq_w = len(heads)
nreq_n = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', N)); noff_n = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', N)); assert (nreq_n, noff_n) == (3, 4), (nreq_n, noff_n)
came = {
 1: (True, 'the reader of the words has %d required findings (%s)' % (nreq_w, Q(W, 'With the REQUIRED replacements 1 to 26 made they may go up'))),
 2: (False, '%d, not 36 or more' % nreq_w),
 3: (True, 'no required finding touches a number of the box: the words reader, %s; the numbers reader, %s' % (Q(W, 'We found no wrong number.'), Q(N, 'every count that I made from the definition is the number you have'))),
 4: (True, 'the numbers reader: %s and %s (the words reader then found that the line is not mine alone: my brief plans it and each text states it; that is about whose it is, not about whether it holds)' % (Q(N, '### 1. The second road: holds, with a change to "Given"'), Q(N, '**Exactly once.**'))),
 5: (False, 'to the letter no: of the line, %s; of the least share, %s. The two "Given" lines that it did require are others: what the bound on moduli twice an odd number is given (%s), and what K21\'s Theorem 1, one of the line\'s four things, is itself given (%s)' % (Q(N, 'Your four things are enough; I found no fifth.'), Q(N, 'The three things named are what it needs.'), Q(N, 'is short by the criterion of section 33 and by your computation'), Q(N, 'leaves out its computed table'))),
 6: (True, '%s; %s' % (Q(N, 'types: 21; the least over all types: 16'), Q(N, '**(d) Counts from the definition: every one as you have it**'))),
 7: (False, 'neither requires one: the numbers reader, %s; the words reader offers a remark only (its 30: %s)' % (Q(N, '### 2. The ten conditions in your words: holds'), Q(W, 'The same thing given "all twenty-one lie in one class"'))),
 8: (True, 'the words reader\'s required findings 3, 4 and 5, among them %s' % Q(W, '"The sentences that came in at the second looks were read at the third looks": not each.')),
 9: (True, 'the words reader: %s; the numbers reader names three required changes and no other bar: %s' % (Q(W, 'With the REQUIRED replacements 1 to 26 made they may go up'), Q(N, 'I assumed what is yours wrong and could not break it.'))),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the two readers of section 37, scored after their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-readers.md` (sha256 beginning %s; on my board before the launch). Reports: `report-reader-words.md` (%d required findings by a count of its heads under "REQUIRED", and offered ones), `report-reader-numbers.md` (%d required, %d offered, by a count of its heads). By `score_readers.py`.' % (h[:16], nreq_w, nreq_n, noff_n), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came):
    out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-1])
