"""agent3, 1 December 2026.  Scores the sealed sheet expect-round22.md.  Items 1 to 12 are about the ten texts AS RETURNED
(quotations taken by this program from result.as-returned.md); items 13 and 14 are about the round when it is over, so the
program refuses to run before all ten texts are frozen as result.final.md.  The outcomes are my reading; times from my
time files.  usage: score_round22.py   (run in round22/; writes score-round22.md)"""
import re, os, hashlib
ROLES = ('t22', 'w18', 'r18a', 'r18b', 'u20', 'r1444', 'r1264', 'r1084', 'r1066', 'r886')
assert all(os.path.exists('%s/result.final.md' % r) for r in ROLES), 'not all ten texts are final'
def txt(k, f='result.as-returned.md'): return re.sub(r'\s+', ' ', open('%s/%s' % (k, f), encoding='utf-8').read()).replace('**', '')
A = {r: txt(r) for r in ROLES}; F = {r: txt(r, 'result.final.md') for r in ROLES}
def Q(t, w):
    w = re.sub(r'\s+', ' ', w); assert w in t, w[:90]; return '"' + w + '"'
def secs(f):
    h, m, s = open(f).read().split()[0].split(':'); return int(h) * 3600 + int(m) * 60 + int(s)
dur = {r: (secs('return-time-%s.txt' % r) - secs('launch-time-%s.txt' % r)) // 60 for r in ROLES}; assert all(40 < d < 120 for d in dur.values()), dur
for r in ROLES:                                         # no text, as returned or final, names a multiset above 836930
    for t in (A[r], F[r]): assert not re.search(r'(?:has|with|have) (83[7-9]\d\d\d|8369[4-9]\d|83693[1-9]) bad signings', t), r
sheet = open('expect-round22.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode()).hexdigest().startswith('fb537e41')
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == list(range(1, 15)), odds
rows6 = {'r1444': '(14,4,4)', 'r1264': '(12,6,4)', 'r1084': '(10,8,4)', 'r1066': '(10,6,6)', 'r886': '(8,8,6)'}
came = {
 1: (True, 'ten texts came back, %d to %d minutes after their launch' % (min(dur.values()), max(dur.values()))),
 2: (False, 'none; the first text on the main row: ' + Q(A['r18a'], "at most 836930 bad signings, attained")),
 3: (True, Q(A['t22'], "The six lemmas that the brief asked for, all closing their rows: L193 ((19,3): III ≤ 114692; row 122898), L175 ((17,5): III ≤ 100960; row 109166), L157 ((15,7)")),
 4: (True, Q(A['t22'], "P146 (fourteen and six: at most 14616 pairs; row (14,6,2): 130248, 1250 to spare), P128 (twelve and eight: 13276; row (12,8,2): 127724)")),
 5: (True, Q(A['t22'], "The row (10,10,2), of which the plan \"does not know\", closes; nothing is missing there")),
 6: (True, 'the first road, with no hypothesis: ' + Q(A['r18a'], "The first split (18,2,2) of twenty-two elements: at most 836930 bad signings, attained; equality only under the structure (6,4,4,4,4) of 5 with the two pairs filling one class of four") + '; the second road claimed less: ' + Q(A['r18b'], "for the other multisets of the row reduced to one inequality, (H)")),
 7: (True, Q(A['w18'], "This is the full statement of my role, 3-split by 3-split, with proofs on paper and tests")),
 8: (True, Q(A['u20'], "Exc(A) is empty under (6,4,4,4,2) and has at most 120 signings always), and twenty-two elements that are not heavy: |N′| ≤ 6780")),
 9: (True, Q(A['r1444'], "The first split (14,4,4) of twenty-two elements is closed: at most 131450 bad signings outside \"sum 0\", 48 below the number to reach")),
 10: (True, Q(A['r1264'], "The row (12,6,4) of twenty-two elements is closed: at most 130880 bad signings outside \"sum 0\"") + ' and ' + Q(A['r1084'], "The row (10,8,4) of twenty-two elements is closed: at most 131154 bad signings outside \"sum 0\"")),
 11: (True, 'given a remark of an earlier text: ' + Q(A['r1066'], "The row (10,6,6) of twenty-two elements is closed, given N22's Lemma N22 and T16's Remark N16′: at most 131388 bad signings outside \"sum 0\"")),
 12: (True, Q(A['r886'], "The row (8,8,6) of twenty-two elements is closed: at most 130704 bad signings outside \"sum 0\"")),
 13: (True, 'given the ten final texts and the earlier texts that they name: the table text closes 46 of the 52 first splits (' + Q(F['t22'], "46 of the 52 first splits have at most 131498 bad signings outside \"sum 0\" (closed)") + '), five texts close one of the six others each (their finals: ' + '; '.join('%s: %s' % (rows6[r], Q(F[r], 'is closed')) for r in ('r1444', 'r1264', 'r1084', 'r1066', 'r886')) + '), and the first text on the main row has the last (' + Q(F['r18a'], "at most 836930 bad signings, attained") + '); every referee let its text stand at its second look'),
 14: (True, 'all twelve: the six rows that the table text closes by its lemmas, (19,3), (17,5), (15,7), (14,6,2), (12,8,2), (10,10,2), and the six rows of the row texts'),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
out = ["# Score of the sealed sheet on the round on twenty-two elements (agent3, 1 December 2026; by `mine/score_round22.py`)", "",
       "The sheet: `expect-round22.md`, sealed before any author was started. Items 1 to 12 are scored on the texts as returned, items 13 and 14 on the round as it ended (ten final texts).", "",
       "| | odds | came? | what came |", "|---|---|---|---|"]
for k in sorted(came): out.append("| %d | %.2f | %s | %s |" % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ["", "**Of %d expectations %d fell on the side that I had given less than even odds (items %s); %d stood at even odds (items %s). Brier score %.3f.**" % (len(came), len(wrong), ', '.join(map(str, wrong)), len(even), ', '.join(map(str, even)), brier), "",
        "What I got wrong, in one sentence: I priced each open row as a hard problem of its own (0.3 to 0.45) and the whole as nearly impossible (0.05), when every row was one size up from a row that a text of the round on twenty had closed, with that text as its model; all twelve open rows closed; the first road to the main row arrived outright, and the second after its referees' reports, given two statements of the text on twenty elements of the same round."]
open('score-round22.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('\n'.join(out[-3:])[:900])
