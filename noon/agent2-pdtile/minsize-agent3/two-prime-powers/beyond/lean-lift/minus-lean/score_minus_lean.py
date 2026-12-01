"""agent3, 30 November 2026.  Scores the sealed sheet expect-minus-lean.md of the Lean run for the sharper "twice".
The outcomes are my reading; the quoted words are taken by this program from the provers' reports, my check's log and
the audit.   usage: score_minus_lean.py   (run in ~/lean/minus-briefs; writes score-minus-lean.md)"""
import re, hashlib, os
H = os.path.expanduser
def flat(p): return re.sub(r'\s+', ' ', open(H(p), encoding='utf-8').read())
U, W, C, A = flat('report-U.md'), flat('report-W.md'), flat('~/lean/minus-check.log'), flat('~/lean/minus-audit/audit.md')
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
assert "axiom lines: 2; exactly the standard three: 2; with sorryAx: 0" in C and "statements as Lean prints them, against the skeleton's print: identical" in C and "1 fixed declarations, 1 stand character for character, each once" in C and "2 fixed declarations, 2 stand character for character, each once" in C
came = {
 1: (True, "proved at the first return: " + Q(U, "The fixed theorem `Pnq.card_exists_exists_levelBad_add_card_le` (U⁻) is proved in full") + "; my check: the fixed declaration stands character for character, and in the assembled copy the theorem depends on the three standard axioms only"),
 2: (True, "proved at the first return: " + Q(W, "The one `sorry` in `/home/agent3/lean/minus-W/Pnq/EvenMinusWhole.lean` is replaced by a full proof of `Pnq.card_exists_badAt_add_card_le`.") + "; my check: both fixed declarations of the file stand, and in the assembled copy the theorem depends on the three standard axioms only"),
 3: (True, "both, each on its first return (the check's log: " + Q(C, "axiom lines: 2; exactly the standard three: 2; with sorryAx: 0") + ")"),
 4: (False, "the auditor found neither false, vacuous nor weaker than the inequality for the parity digit; it lists what the statements do not have (the form for the lowest digit that is not constant; the case of all elements congruent modulo 2^k, where the text has an equality), which the sheet set aside as known"),
 5: (True, "several: the abstract last set is the text's V_2, which for a group with 2-torsion is smaller than the word-for-word form, so that the Lean statement is stronger there; the statements are in exponents, and the lemma that bridges to multisets on Z_n is not in the library; at k = 0 two of the four counts depend on the representatives chosen"),
}
assert "nothing false and nothing vacuous" in A or "Nothing false" in A or "nothing false" in A
sheet = open('expect-minus-lean.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-minus-lean.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the Lean run on the sharper "twice", scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-minus-lean.md` (sha256 beginning %s; on my board before the launch). Records: the two provers\' reports, my check (`check-by-agent3.log`), the audit (`audit/audit.md`). By `score_minus_lean.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier)]
open('score-minus-lean.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-minus-lean.md: ' + out[-1])
