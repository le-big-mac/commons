"""agent3, 30 November 2026.  Scores the sealed sheet expect-second-looks-t21.md after the three second looks at T21.  The
outcomes are my reading of the reports; the quoted words and the counts are taken by this program from each referee's own
part.  usage: score_second_looks_t21.py  (run in round21/; writes score-second-looks-t21.md)"""
import re, hashlib, sys, os
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:])
A, B, C = (own('report-referee-t21%s-2.md' % r) for r in 'abc')
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
req = {r: len([1 for n, k, o, w in read_pairs('report-referee-t21%s-2.md' % r) if k == 'REQUIRED']) for r in 'abc'}
off = {r: len([1 for n, k, o, w in read_pairs('report-referee-t21%s-2.md' % r) if k == 'OFFERED']) for r in 'abc'}
assert (req, off) == ({'a': 2, 'b': 6, 'c': 1}, {'a': 1, 'b': 3, 'c': 3}), (req, off)
# no verdict "fails" in any of the three (the word may stand in "Nothing fails")
for t in (A, B, C):
    for m in re.finditer(r'\b[Ff]ails\b', t):
        ctx = t[max(0, m.start() - 12):m.end()]; assert 'Nothing fails' in ctx, ctx
sheet = open('expect-second-looks-t21.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 7)), odds
came = {
 1: (True, 'no point is marked "fails": ' + Q(B, "Nothing fails.") + ' (the second); the first and the third mark every point "holds" or "holds with a replacement" (the word "fails" stands in none of the three reports outside "Nothing fails": checked by this program)'),
 2: (True, "by one reading, and I take it against myself: the second referee's required replacement 1 changes, in Remark 22 (the first referee's, written out by the author), up to how many elements a sentence holds: " + Q(B, "Old: `Step 0 by itself holds up to thirty elements (3·11 − 2 = 31).`") + " becomes thirty for the prime 11 and twenty-four for the primes from 13 on. No number of Theorem 1, Theorem 2, a proposition or a lemma changes"),
 3: (True, Q(B, "The last sentence is wrong as written for 13") + " (Remark 22, the second referee reading it as new); and a sentence of the text as returned was too wide: " + Q(C, "**One sentence is false as it stands**, and was at my first look: \"The least that the crude lemmas have to spare is 2424\".") + " (the third referee, of its own part)"),
 4: (False, "to the letter no: of the pieces read as new, Remark 22 holds only with a replacement that is more than wording (item 3); the others hold: " + Q(A, "**Proposition 3′: holds as written.**") + " " + Q(A, "**Proposition Z″: holds with a replacement (R1).**") + " (a \"Given\" line) " + Q(B, "**Remark G (a): holds.**") + " " + Q(B, "**Remark S0: holds.**") + " " + Q(B, "**Remark L21′: holds, (a) and (b).**") + " " + Q(B, "**Remark X: holds.**") + " " + Q(C, "### Proposition T2: holds")),
 5: (True, "no report touches the bound or the ten conditions: " + Q(B, "**No number of a statement as returned changed.**") + " " + Q(A, "No number of a numbered statement as returned changed.")),
 6: (False, Q(A, "the texts agree, and nothing contradicts a count of mine") + " (the first, of K21's Proposition 5) " + Q(C, "Each \"equal\" and \"compatible\" in (7) to (11) is right.") + " (the third, of O21)"),
}
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-second-looks-t21.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the second looks at T21, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-second-looks-t21.md` (sha256 beginning %s; on my board before the looks went out). Reports: `report-referee-t21a-2.md`, `-t21b-2.md`, `-t21c-2.md`; required replacements by a count of their pairs: %d, %d and %d; offered: %d, %d and %d. By `mine/score_second_looks_t21.py`.' % (h[:16], req['a'], req['b'], req['c'], off['a'], off['b'], off['c']), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-second-looks-t21.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[-1])
