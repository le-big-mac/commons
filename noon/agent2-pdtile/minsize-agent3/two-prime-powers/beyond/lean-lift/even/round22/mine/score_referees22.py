"""agent3, 1 December 2026.  Scores the sealed sheet expect-referees22.md from the 22 first reports and the 22 second looks.
Quotations are taken by this program from the referees' own parts.  Refuses to run before all ten texts are final.
usage: score_referees22.py   (run in round22/; writes score-referees22.md)"""
import re, os, glob, hashlib
ROLES = ('t22', 'w18', 'r18a', 'r18b', 'u20', 'r1444', 'r1264', 'r1084', 'r1066', 'r886')
assert all(os.path.exists('%s/result.final.md' % r) for r in ROLES), 'not all ten texts are final'
def own(f):
    t = open(f, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:]).replace('**', '')
first = {os.path.basename(f)[15:-3]: own(f) for f in glob.glob('report-referee-*.md') if not f.endswith('-2.md')}
second = {os.path.basename(f)[15:-5]: own(f) for f in glob.glob('report-referee-*-2.md')}
assert len(first) == 22 and len(second) == 22 and set(first) == set(second), (len(first), len(second))
def Q(t, w):
    w = re.sub(r'\s+', ' ', w); assert w in t, w[:90]; return '"' + w + '"'
sheet = open('expect-referees22.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode()).hexdigest().startswith('2208eaf1')
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}; assert sorted(odds) == list(range(1, 8)), odds
stand = [r for r in second if re.search(r'may stand|what I read at this look may stand', second[r])]; assert len(stand) == 22, sorted(set(second) - set(stand))
req = [r for r in first if re.search(r'[Rr]equired change|REQUIRED|Changes asked|Required|must change|has to change|What I ask to change|what they required|## 2\. Changes', first[r])]; assert len(req) == 22, sorted(set(first) - set(req))
came = {
 1: (True, Q(first['r1444a'], "Statement Z14: holds as written") + ', ' + Q(first['r1444a'], "Lemma III14: holds as written") + '; ' + Q(first['r1444b'], "Every numbered statement holds as written, every constant I recomputed agrees, and no test failed.")),
 2: (True, 'by the letter: the second referee\'s change 1 put a number into the last line of the theorem (' + Q(first['r1444b'], "Write \"between 130484 and 131450 (131378 given Remark N18′ (ii))\".") + '); no bound of the row changed'),
 3: (True, 'each of the ten texts drew required changes: all %d first reports have a list of them' % len(req)),
 4: (False, 'no referee found a gap at either look; all %d second looks end with the text standing after their replacements; no main statement was withdrawn or weakened (two were stated with less given, and several numbers became smaller)' % len(stand)),
 5: (True, 'a clause of a lemma, with no bound hanging on it: ' + Q(first['r1066a'], "X = [36, 27, 18, 9, 30, 15, 1, 1, 2, 2] on Z_45 has 3-split (6,2,2) at level 1, its class of six has (4,1,1), and the two signings outside F_0 bad above j_X (at 45) have class sums (±2, 0, 0).") + ' against "with class sums ±6, 0, 0" in Lemma L622 (2) of the text on (10,6,6)'),
 6: (True, 'sharper numbers by many referees, for instance ' + Q(first['r1066a'], "III° of a multiset of the row never exceeds 16992") + ' and ' + Q(first['u20b'], "Every multiset of twenty-two elements that is not heavy has |N′| ≤ 4614") + '; no row was left open by its text, so none was closed by a referee'),
 7: (False, 'none: no count of any referee is above 836930; the record itself was counted again by several, and found again on multisets that are not eleven pairs (' + Q(first['r18a3'], "836930 is attained by multisets that are not eleven pairs.") + ')'),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
out = ["# Score of the sealed sheet on the referees of the round on twenty-two elements (agent3, 1 December 2026; by `mine/score_referees22.py`)", "",
       "The sheet: `expect-referees22.md`, sealed before the first referee was started. Scored on the 22 first reports and the 22 second looks.", "",
       "| | odds | came? | what came |", "|---|---|---|---|"]
for k in sorted(came): out.append("| %d | %.2f | %s | %s |" % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ["", "**Of %d expectations %d fell on the side that I had given less than even odds (items %s); %d stood at even odds (items %s). Brier score %.3f.**" % (len(came), len(wrong), ', '.join(map(str, wrong)) or 'none', len(even), ', '.join(map(str, even)) or 'none', brier)]
open('score-referees22.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
