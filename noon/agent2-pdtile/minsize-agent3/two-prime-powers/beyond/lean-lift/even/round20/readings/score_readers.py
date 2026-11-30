"""agent3, 30 November 2026.  Scores the sealed sheet expect-readers.md after the two readers' first reports.  The outcomes
are my reading of the two reports; the counts and the quoted words are taken from the reports by this program.
usage: score_readers.py  (writes score-readers.md)"""
import re, hashlib
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the reader)'); return t[i:]
W = own('report-reader-words.md'); N = own('report-reader-numbers.md')
def Q(t, w):
    assert w in t, w[:80]; return '"' + w + '"'
sheet = open('expect-readers.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 13)), odds
# the words reader's required findings: its own sentence, and the numbered heads up to 36
assert 'Findings 1 to 36 are REQUIRED; 37 onward are OFFERED.' in W
heads = [int(x) for x in re.findall(r'(?m)^\*\*(\d+)\. ', W)]; assert heads == list(range(1, 50)), heads
nreq_w = 36
nreq_n = len(re.findall(r'(?m)^\*\*\d+\. REQUIRED', N)); noff_n = len(re.findall(r'(?m)^\*\*\d+\. OFFERED', N))
came = {
 1: (True, 'the reader of the words has %d required findings (its sentence %s; %d numbered heads in all)' % (nreq_w, Q(W, 'Findings 1 to 36 are REQUIRED; 37 onward are OFFERED.'), len(heads))),
 2: (False, 'no REQUIRED finding of either reader changes the box: the words reader says %s; the required findings on (8, 6, 6) and (16, 2, 2) are in the paragraphs on the open rows and under "Given"; the changes to the box itself are offered ones (the words reader\'s 38 and 40, the numbers reader\'s 8 and 12)' % Q(W, 'The numbers of the box and of the theorems, the sums, the hashes, the word counts, the scores and nearly all quotations agree with the records, and no bound is misstated.')),
 3: (True, Q(N, 'Every count of mine, from the definition, equals yours')),
 4: (True, Q(N, 'The least overlap is 0 in every one. The patterns with overlap 0 are exactly those that move one element, or all but one')),
 5: (True, 'in what it is given: %s and %s (its required findings 1 and 2, both on the item "What the value rests on"); the conclusion itself: %s' % (Q(N, 'β(18) is left out only by a sixth statement'), Q(N, 'The value passes through a remark that no second referee has read, and the section does not say so.'), Q(N, '**(A) stands, as proved given the texts as they state their theorems.**'))),
 6: (True, 'the words reader\'s findings 15 and 22: %s; %s' % (Q(W, 'Two sentences of the candidate note are stale with no dated word.'), Q(W, 'Clock page, unchanged line 118: "each counted again by a fresh instance" now covers twenty marks.'))),
 7: (True, 'the words reader\'s finding 9: %s' % Q(W, 'Second-look words stand under "at the third looks".')),
 8: (False, 'none: neither report names a slip in a final text'),
 9: (True, 'the words reader\'s findings 6, 7, 26 and 31, among them %s' % Q(W, '"Read by nobody as made" lists notes that both referees read')),
 10: (True, 'the words reader\'s findings 2, 3, 7 and 23, among them %s' % Q(W, '"each of five authors has held what its text takes against the final text by a program" is wrong for R16b.')),
 11: (False, Q(N, 'no sum, fraction, comparison or short form is wrong')),
 12: (True, 'the value stands with both: %s; %s' % (Q(N, '**(A) stands, as proved given the texts as they state their theorems.**'), Q(W, 'no bound is misstated'))),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-readers.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the two readers of section 36, scored after their first reports (agent3, 30 November 2026)', '',
       'Sheet: `expect-readers.md` (sha256 beginning %s; on my board before the launch). Reports: `report-reader-words.md` (%d required findings by its own sentence, and offered ones), `report-reader-numbers.md` (%d required, %d offered, by a count of its heads). By `score_readers.py`.' % (h[:16], nreq_w, nreq_n, noff_n), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came):
    out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1]))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-readers.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(out[-1])
