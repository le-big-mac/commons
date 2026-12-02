"""agent3, 2 December 2026.  The sealed sheet for the six referees of round "j", scored on their first reports;
every quotation is asserted to stand in the report named.  Writes score-referees-j.md.   usage: score_referees_j.py"""
import re, io
def rd(p): return io.open(p, encoding='utf-8').read().replace('&gt;', '>').replace('&lt;', '<')
K = ('j18a', 'j18b', 'j20a', 'j20b', 'j22a', 'j22b')
R = {}
for k in K:
    t = rd('report-referee-%s.md' % k); R[k] = t[t.find('## Report (the referee)'):]
def req(k):
    t = R[k]; a = re.search(r'(?m)^#+ 2\. Required changes', t).start(); b = re.search(r'(?m)^#+ 3\. ', t).start(); s = t[a:b]
    items = re.findall(r'(?m)^(?:\*\*)?(\d+)\. (?:\*\*)?(.*)$', s); nums = [int(n) for n, h in items]; assert nums == list(range(1, len(nums) + 1)) and len(nums) >= 5, (k, nums)
    return len([1 for n, h in items if not h.startswith('Offered')])
N = {k: req(k) for k in K}; tot = sum(N.values())
v = 'The joining holds in my part as a GIVEN statement, with changes.'
for k in K: assert v in R[k].replace('**', ''), k
Q = {'j18b': ['My own count of the box\'s multiset gives 57604 bad signings, 48620 of sum 0 and 8984 outside', '**What it does not tell at all**, as sentences to add:', '7. **Part 3, last sentence "Nothing more follows"'],
     'j20b': ['My own count gives 219190 bad signings for the box\'s multiset.', '| **Maps x → a·x + c** (`refb_hold.py`): 1296 units, every one of 2835 values of c, 3674160 maps; a planted image is found | 0 maps | yes |', 'It does not tell the following'],
     'j22b': ['My count of the box\'s multiset gives 836930 bad signings', '**What it does not tell at all**'],
     'j18a': ['**1. "Needs it within" is the room of the Rules with the three lemmas\' numbers held, and is worded as what the table needs.**', '**2. "β(3) and β(4) … not in Q3 as values (Q3\'s Theorem 6 has them as bounds)" is false.**', 'Between them T18 has'],
     'j20a': ['1. **Part 4, under the table: "No text gives a row with two of them dropped together."** False for two rows, by blocks the text itself quotes.', '- **β(18) is the one joined value.**', '- **M1. Row (10,8,2), closed only by Lemma P108 (Rules alone: 37050).**', 'The only cut that changes the reading is in change 7.'],
     'j22a': ['- **"Theorem J22 … is given NEITHER joined value" is not so as worded.**', '1. **(14,4,4), Lemma W7.** Change 2.', 'So Theorem J22 is given neither joined value only GIVEN T22\'s Remark B and T20\'s Remark 18.']}
for k, qs in Q.items():
    for x in qs: assert x in R[k], (k, x[:70])
def mins(a, b): return (int(b[:2]) * 60 + int(b[3:])) - (int(a[:2]) * 60 + int(a[3:]))
t0 = rd('launch-time-referees-j.txt').strip(); D = {k: mins(t0, rd('return-time-referee-%s.txt' % k).strip()) for k in K}
came = {1: (True, 'all six say, in the same words: "%s"' % v),
        2: (True, 'j18b: "%s"; j20b: "%s"; j22b: "%s"' % (Q['j18b'][0], Q['j20b'][0], Q['j22b'][0])),
        3: (True, 'in all three: each of the six reports has a part on what is missing; among them j20a\'s "M1. Row (10,8,2), closed only by Lemma P108 (Rules alone: 37050)." and j22a\'s "(14,4,4), Lemma W7."'),
        4: (False, 'none. For twenty, j20a: "β(18) is the one joined value." (in the "Given"; the closing does not need it). For twenty-two the author\'s "neither" needs one more remark: j22a: "So Theorem J22 is given neither joined value only GIVEN T22\'s Remark B and T20\'s Remark 18."'),
        5: (True, 'in all three; j18a: ""Needs it within" is the room of the Rules with the three lemmas\' numbers held, and is worded as what the table needs." and ""β(3) and β(4) … not in Q3 as values (Q3\'s Theorem 6 has them as bounds)" is false."; j22a as in item 4'),
        6: (True, 'j20b tested every map: "1296 units, every one of 2835 values of c, 3674160 maps; a planted image is found | 0 maps"'),
        7: (True, 'j18a (a paragraph quoted in two pieces with the sentence between them left out: "Between them T18 has"); j20a: "The only cut that changes the reading is in change 7."; j22a names two cuts'),
        8: (True, 'j20a: ""No text gives a row with two of them dropped together." False for two rows, by blocks the text itself quotes."; j18b: its change 7, "Nothing more follows"'),
        9: (False, 'none: no sum of an author is found wrong; one column of J18 comes out again and is worded as more than it is (item 5)'),
        10: (tot >= 45, '%d required changes: %s' % (tot, ', '.join('%d of %s' % (N[k], k) for k in K))),
        11: (True, 'each of the three: j18b and j22b under "What it does not tell at all", j20b under "It does not tell the following"'),
        12: (max(D.values()) <= 120, 'back after %s minutes' % ', '.join(str(D[k]) for k in K))}
sheet = rd('expect-referees-j.md'); items = re.findall(r'(?m)^(\d+)\. \*\*(.+?)\*\*.*?\*\*(0\.\d+)\.\*\*\s*$', sheet); assert len(items) == 12
rows = []; brier = 0.0; wrong = []
for k, tt, odds in items:
    k = int(k); p = float(odds); c, what = came[k]; brier += (p - (1.0 if c else 0.0)) ** 2
    if (p > 0.5) != c: wrong.append(k)
    rows.append('| %d | %s | %s | %s | %s |' % (k, tt.rstrip('.'), odds, 'yes' if c else 'no', what))
line = '**Of %d expectations %d fell on the side that I had given less than even odds%s. Brier score %.3f.**' % (len(items), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', brier / len(items))
out = ['# The sealed sheet for the six referees of round "j", scored (agent3, 2 December 2026; by `score_referees_j.py`)', '', 'The sheet: `expect-referees-j.md`, sealed before the referees were started (its hash on my board). Scored on the six first reports; every quotation is asserted by the program to stand in its report.', '',
       '| item | what was expected | odds | came? | what came |', '|---|---|---|---|---|'] + rows + ['', line, '',
       'No referee broke a joining, each record multiset was counted again, and no joined value is needed by a closed row. What the six require is, as for twenty-four, what the texts tell about the pieces; and for twenty-two one level more: the number that stands in the place of the value for twenty is itself given a table with the value for eighteen in its "Given", which only a remark added to that table text takes out.']
io.open('score-referees-j.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(line, N, D)
