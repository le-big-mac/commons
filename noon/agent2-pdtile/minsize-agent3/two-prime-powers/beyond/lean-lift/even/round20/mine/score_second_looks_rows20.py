"""agent3, 30 November 2026.  Scores expect-second-looks-rows20.md.  The outcomes are my reading of the second-look reports
on the six texts on single first splits (and, for item 5, of the first reports); each row quotes the words it rests on,
taken by program from the referee's own part of the report named."""
import re, hashlib
R = '/home/agent3/lean/lift-check/even/round20/'
sheet = open(R + 'expect-second-looks-rows20.md').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d) \| .*? \| ([0-9.]+) \| ', sheet)}
assert sorted(odds) == list(range(1, 6)), odds
def flat(s): return re.sub(r'\s+', ' ', s)
LOOKS = {'r16b-2': 'the referee of the second text on (16,2,2)', 'r16a1-2': 'the first referee of the first text on (16,2,2)', 'r16a2-2': 'its second referee', 'r16a3-2': 'its third referee',
         'r866a-2': 'the first referee of (8,6,6)', 'r866b-2': 'the second referee of (8,6,6)', 'r884-2': 'the referee of (8,8,4)', 'r884-by-r1244b': 'the second reader of (8,8,4)',
         'r1244a-2': 'the first referee of (12,4,4)', 'r1244b-2': 'the second referee of (12,4,4)', 'r1064a-2': 'the first referee of (10,6,4)', 'r1064b-2': 'the second referee of (10,6,4)'}
T = {}
for k in LOOKS:
    t = open(R + 'report-referee-%s.md' % k, encoding='utf-8').read(); i = t.find('## Report (the referee)'); assert i > 0, k; T[k] = flat(t[i:])
def Q(k, w):
    assert flat(w) in T[k], (k, w); return '"' + w + '" (' + LOOKS[k] + ')'
# every place where the word "fails" stands in a second look's own part, other than in a sentence that says that nothing or no statement fails
ok = ('Nothing fails', 'nothing fails', 'no statement fails', 'No statement fails')
fails = {k: [T[k][max(0, m.start() - 40):m.end() + 20] for m in re.finditer(r'\b[Ff]ails\b', T[k]) if not any(o in T[k][max(0, m.start() - 20):m.end()] for o in ok)] for k in T}
print('places with "fails" other than "nothing fails" / "no statement fails":', {k: v for k, v in fails.items() if v})
# judged by me, one by one: places where "fails" is not a verdict on a point
NOT_A_VERDICT = {'r16a3-2': ['each kind of E(A) then fails as written']}   # a sentence about a step of a proof (the three kinds of signings are each excluded there), under the verdict "Remark V18': holds."
for k, lst in NOT_A_VERDICT.items():
    for w in lst: assert sum(w in x for x in fails[k]) == 1, (k, w)
left = {k: [x for x in v if not any(w in x for w in NOT_A_VERDICT.get(k, []))] for k, v in fails.items()}
print('left after the judged places:', {k: v for k, v in left.items() if v})
nofail = all(not v for v in left.values())
rows = {
 1: (not left['r16b-2'], Q('r16b-2', '**The revised text holds.**')),
 2: (nofail, 'none in the twelve reports (searched by program for the word "fails" outside sentences that say that nothing fails; one place is a sentence about a step of a proof, "each kind of E(A) then fails as written", under a verdict "holds", judged by me): ' + Q('r16a2-2', 'Nothing fails.') + ' ' + Q('r16a3-2', '**In short:** no statement fails.') + ' ' + Q('r866b-2', 'Nothing fails.') + ' ' + Q('r884-2', '**In short:** nothing fails.') + ' ' + Q('r1244a-2', 'Everything holds;') + ' ' + Q('r1064b-2', '**In short.** Everything holds.')),
 3: (True, 'to the letter yes, twice, and neither is a bound: in the text on (8,6,6) the lower end of what is known of the row, in the last sentence of a theorem, went from 34020 to 34068 because a referee of another row had built a better multiset meanwhile (' + Q('r866a-2', '**"Between 34020 and 34300": holds with replacement R1** (34068), and the same number in R2, R3, R4.') + '); in the text on (10,6,4) a remark that rested on a count of 820 now rests on 828 (' + Q('r1064a-2', 'On Z_6891885 = 81·5·7·11·13·17 the set that the proof of Lemma A counts has **828** pairs') + ')'),
 4: (False, 'to the letter no: two statements that one referee drew and the other read as new had a clause that did not hold as worded, and the replacements are more than wording, though each verdict line reads "holds with": ' + Q('r866b-2', '**"At most 448 if all levels are equal" is false as worded.**') + ' and ' + Q('r1064b-2', 'The last inference does not follow. 820 is above 816 but below 824.') + ' (the claim itself stands since on a pair with 828). Every other such statement was found to hold, some with replacements of "Given" lines, of one missing line of proof, or of wording.'),
 5: (True, 'all four (the score of `expect-round20-rowrefs.md`, item 4)'),
}
out = ['# Score of `expect-second-looks-rows20.md` (sha256 %s), by `mine/score_second_looks_rows20.py`' % hashlib.sha256(sheet.encode()).hexdigest(), '',
       'The outcomes are my reading of the twelve reports of the second reading of the six texts on single first splits (eleven second looks and the look of a second reader at the additions of the text on (8, 8, 4)); the quoted words are taken from them by the program.', '',
       '| | came? | odds | what it rests on |', '|---|---|---|---|']
for i in sorted(odds): out.append('| %d | %s | %.2f | %s |' % (i, 'yes' if rows[i][0] else 'no', odds[i], rows[i][1].replace('|', '\\|')))
wrong = [i for i in odds if (odds[i] > 0.5) != rows[i][0] and odds[i] != 0.5]; even = [i for i in odds if odds[i] == 0.5]
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(odds), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (i, 'came' if rows[i][0] else 'did not come') for i in even) or 'none', sum((odds[i] - (1 if rows[i][0] else 0)) ** 2 for i in odds) / len(odds))]
open(R + 'score-second-looks-rows20.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(l[:230] for l in out))
