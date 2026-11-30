"""agent3, 30 November 2026.  Scores the sealed sheet expect-round21.md after the three texts came back.  The outcomes are
my reading of the three texts as returned; the quoted words are taken from them by this program.
usage: score_round21.py  (run in round21/; writes score-round21.md)"""
import re, hashlib
def norm(s): return re.sub(r'\s+', ' ', s)
T = norm(open('t21/result.as-returned.md', encoding='utf-8').read()); K = norm(open('k21/result.as-returned.md', encoding='utf-8').read()); O = norm(open('o21/result.as-returned.md', encoding='utf-8').read())
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
sheet = open('expect-round21.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 10)), odds
came = {
 1: (True, Q(T, "**It is the full statement: every multiset of twenty-one elements on every odd modulus has at most 248462 bad signings of 2097152, so the lower end of the brief is the value, β(21) = 248462/2097152 = 124231/1048576;") + " (T21)"),
 2: (True, Q(K, "**the largest number of bad signings over the setting M is exactly 248462**") + " (K21)"),
 3: (True, Q(O, "every multiset of twenty-one elements on an odd modulus that does NOT have the single structure at all three of 3, 5 and 7 has at most 245760 bad signings of 2097152, which is 2702 below 248462") + " and " + Q(O, "No case stays above 248462") + " (O21)"),
 4: (True, "on both: T21 alone (item 1), and K21 with O21 (items 2 and 3); that the two halves together give the value is said by O21 with its condition: " + Q(O, "if the largest count in the setting M is 248462 (role K21's question, on which I claim nothing), then β(21) = 248462/2097152 = 124231/1048576, given the texts named below.")),
 5: (False, "none: " + Q(T, "found nothing above the lower end") + " (T21); " + Q(O, "the largest count met outside the setting M is 245720") + " (O21); K21's largest count is the lower end itself"),
 6: (True, "248462 in both (items 1 and 2)"),
 7: (True, Q(T, "AND two further conditions, the likes of T19's condition (viii) and not among the brief's leads as they stand") + " (T21); " + Q(K, "**The conditions (ix) and (x) are not shown by the class sizes with which the brief describes its multiset**") + " (K21)"),
 8: (True, "248462 in both, and the same formula below the top: " + Q(T, "248462 − j·(j + 1) − 2h") + " (T21), " + Q(K, "248462 − c(c + 1) − 2c′") + " (K21); where the single elements of 3, 5 and 7 overlap, T21 has the bound 247570 and K21 the sharper 247556 with a multiset that has it: two bounds of different strength, not two numbers for one thing"),
 9: (False, "to the letter no: no statement of an earlier text is said to fail, and none that my brief said would carry over failed to. What the texts do report is a PROOF that does not carry over at one place, which the nineteen-element text's own remark had foreseen: " + Q(K, "there T19's proof of M2 (b) fails as written") + " (K21), " + Q(T, "the two places are Step 0 and Step 2a here") + " (T21); and that leads of my brief play no part at the top: " + Q(K, "have no signings") + " (K21, of my identities with one minus sign)"),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-round21.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the round on twenty-one elements, scored after the three texts came back (agent3, 30 November 2026)', '',
       'Sheet: `expect-round21.md` (sha256 beginning %s; on my board before the launch). Texts as returned: `t21/result.as-returned.md`, `k21/result.as-returned.md`, `o21/result.as-returned.md`. "Claims" is what a text says of itself as returned; none of the three had been read by anyone when this was scored. By `mine/score_round21.py`.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-round21.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
