"""agent3, 2 December 2026.  The sealed sheet for the three revisions and the six second looks of round "j", scored
on the six second reports; every quotation is asserted to stand in the report named; counts and minutes by program.
Writes score-second-looks-j.md.   usage: score_second_looks_j.py"""
import re, io, hashlib
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
K = ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b')
R = {}
for k in K:
    t = rd('report-referee-%s-2.md' % k); R[k] = t[t.find('## Report (the referee)'):]
def req(k):
    t = R[k]; a = re.search(r'(?m)^#+ (?:\d+\. )?Required changes', t).start(); rest = t[a:].split('\n', 1)[1]
    e = re.search(r'(?m)^(?:#+ |\*\*Offered)', rest); s = rest[:e.start()] if e else rest
    nums = [int(n) for n in re.findall(r'(?m)^(?:\*\*)?R?(\d+)\. ', s)]; assert nums == list(range(1, len(nums) + 1)) and len(nums) >= 3, (k, nums); return len(nums)
N = {k: req(k) for k in K}; tot = sum(N.values())
Q = {'j18a': ['**My changes and missing items: hold, with four small required changes**', '1. **"Six cases" is seven.**', '7. **Part 4, "In words": "in L153 … the clauses for (b) were put in".** One clause was.', '- Part 5: "each was found as a value in a text of a fresh author", said of β(2) to β(17) (change 8).', 'X8, X9, X11, X12 all come out again; X9, X11 and X12 lack a "given" (change 5).'],
     'j18b': ['No number of Theorem J18 changes.', 'Each of my ten changes and seven items is made in the places named.', '**Sentences that still tell the old state:** none found.', 'The "six" is my slip in the first report.', 'all four come out again from T18\'s proofs by my own program'],
     'j20a': ['Ten of the eleven changes and all seven missing items are made as asked and right at their sources.', 'Change 1 is made, but its sentence for (10,6,4) carries a wrong number, and that number comes from my own first report (required change 1).', '**Remark J1:** the step is right for every multiset of the row on every odd modulus. It needs a change of credit and of one phrase (required change 2).',
              '5. **Part 4, row (O⁺c): "Of its number for the kind 11, which changed from 22 to 20".** The number that changed is Fact E20 (ii)\'s.', '### Sentences that still tell the old state', 'So with both dropped the row reads 34434: closed, with no room.'],
     'j20b': ['The rest holds, with small changes.', '**My changes and missing items: holds, with one small change (R3).**', '## 4. Sentences that still tell the old state', 'J2 and J3 hold as written; J1 holds as mathematics and needs a change in whose it is (R2).'],
     'j22a': ['Five small changes are required, none of which touches a number or the joining.', '- **Missing items 1 to 7:** all in the table, the list or the head.', 'The sentence on Corollary B20 is not the remark\'s last.', '- (12,6,4), "in every form": R1264\'s forms also take N1\'s Lemma N. That omission was mine.', '## Sentences that still tell the old state', '**Remarks F2 and F3:** as I drew them.', '- **Remarks F4 to F7:** every sum came out again.'],
     'j22b': ['The joining still holds and no number of Theorem J22 changes; what I require is again about what is told.', 'All ten changes and five missing items are made in the places named, and I met no neighbouring sentence made false.', '- The footing is right at the four sources; the rows come out again (20734; 63874 and 79282).', '4. **Title, first sentence, head, part 0: hold, with changes 1, 2 and 5.**',
              '2. **"Only GIVEN these two remarks" says more than is shown** (title, first sentence (1), part 0, head, part 3).', 'Nobody looked at T21, of which the table takes Lemma B21.', 'So the sentence stands.', 'Three lesser places:', '"At most 1014" is untrue of every other first split; it holds of the best of them.']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x[:70])
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
D = {k: mins(rd('second-looks-launch-time-%s.txt' % k[:3]).strip(), rd('second-look-return-time-%s.txt' % k).strip()) for k in K}
came = {1: (True, 'no second report says so. j18b: "%s"; j20b: "%s"; j22a: "%s"; j22b: "%s"' % (Q['j18b'][0], Q['j20b'][0], Q['j22a'][0], Q['j22b'][0])),
        2: (True, 'each of the six finds its own changes made; none names one as not made. j18b: "%s"; j20a: "%s"; j22b: "%s" But three found a fault in a change as made, twice a slip of their own first report: j20a: "%s"; j18b: "%s"; j18a: "%s"' % (Q['j18b'][1], Q['j20a'][0], Q['j22b'][1], Q['j20a'][1], Q['j18b'][3], Q['j18a'][2])),
        3: (True, 'in all three. J18: j18a names three, among them "%s" (j18b: "%s"); J20: both referees have a part of that name; J22: j22a names three and j22b "Three lesser places"' % (Q['j18a'][3], Q['j18b'][2])),
        4: (True, 'in all three. J18, j18a: "%s"; J20, j20a: "%s"; J22, j22a, of the author\'s own addition on what is newer than the second looks: "%s"' % (Q['j18a'][2], Q['j20a'][3], Q['j22a'][2])),
        5: (False, 'no marked sum of a referee is found wrong as arithmetic (j18a: "%s"; j22a: "%s" and "%s"). What was found wrong is of another kind: a number of referee j20a\'s first report stood with the wrong form (j20a: "%s"), a count of referee j18b\'s was a slip (j18a: "%s"), and one wording (j22b: "%s")' % (Q['j18a'][4], Q['j22a'][5], Q['j22a'][6], Q['j20a'][5], Q['j18a'][1], Q['j22b'][8])),
        6: (True, 'j20a: "%s" (j20b itself: "%s")' % (Q['j20a'][2], Q['j20b'][3])),
        7: (False, 'both remarks are named and j22b has "%s", but it does not find the head right: "%s" Its change 1 is the clause "its last sentence", which names the wrong sentence of the remark; its change 2: "%s" "%s" (after its own look-up: "%s")' % (Q['j22b'][2], Q['j22b'][3], Q['j22b'][4], Q['j22b'][5], Q['j22b'][6])),
        8: (True, 'j22a, among its offered points: "%s"' % Q['j22a'][3]),
        9: (tot >= 40, '%d required changes: %s' % (tot, ', '.join('%d of %s' % (N[k], k) for k in K))),
        10: (False, 'none. j18b: "%s"; j22b: "%s"' % (Q['j18b'][0], Q['j22b'][0])),
        11: (max(D.values()) <= 60, 'back after %s minutes' % ', '.join(str(D[k]) for k in K))}
sheet = rd('expect-second-looks-j.md'); assert hashlib.sha256(open('expect-second-looks-j.md', 'rb').read()).hexdigest() == rd('expect-second-looks-j.sha256').split()[0]
items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 11, len(items)
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what.replace('|', '\\|')))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the three revisions and the six second looks of round "j", scored (agent3, 2 December 2026; by `score_second_looks_j.py`)', '', 'The sheet: `expect-second-looks-j.md`, sealed before any revision was back (its hash on my board). Scored on the six second reports; every quotation is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'Two readings of mine in this scoring, told so that they can be held against the sheet: item 2 is scored "yes" because no referee names a change of its own as not made, though three of them found a fault inside a change as made; item 5 is scored "no" because no marked sum is wrong as arithmetic, though a number of a referee\'s first report stood with the wrong form in a text. With the other reading of both the count of items on the wrong side is the same.']
io.open('score-second-looks-j.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, N, D)
