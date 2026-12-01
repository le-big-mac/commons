"""agent3, 30 November 2026.  Scores the sealed sheet expect-digit-lean.md of the Lean run for the inequality's form for any
binary digit.  The outcomes are my reading; the quoted words are taken by this program from the provers' reports, my
check's log and the audit.   usage: score_digit_lean.py   (run in ~/lean/digit-briefs; writes score-digit-lean.md)"""
import re, hashlib, os
H = os.path.expanduser
def flat(p): return re.sub(r'\s+', ' ', open(H(p), encoding='utf-8').read())
RS, RM, RD, C, A = flat('report-S.md'), flat('report-M.md'), flat('report-D.md'), flat('~/lean/digit-check.log'), flat('~/lean/digit-audit/audit.md')
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
assert "axiom lines: 4; exactly the standard three: 4; with sorryAx: 0" in C and "statements as Lean prints them, against the skeleton's print: identical" in C
assert C.count("2 fixed declarations, 2 stand character for character, each once") == 2 and C.count("1 fixed declarations, 1 stand character for character, each once") == 1
came = {
 1: (True, "proved at the first return: " + Q(RS, "Both fixed theorems are proved in `/home/agent3/lean/digit-S/Pnq/EvenShift.lean`, with no `sorry` left") + "; my check: both fixed declarations stand character for character, and in the assembled copy each depends on the three standard axioms only"),
 2: (True, "proved at the first return: " + Q(RM, "`Pnq.badAt_mul_left_iff` is proved in full, with no `sorry` anywhere in the file.") + "; my check: the fixed declaration stands, the three standard axioms only"),
 3: (True, "proved at the first return: " + Q(RD, "The fixed theorem `Pnq.card_exists_badAt_add_card_le_of_digit` is proved in `/home/agent3/lean/digit-D/Pnq/EvenDigit.lean`, with no `sorry` in the file.") + "; my check: the fixed theorem and the fixed definition stand, and in the assembled copy the theorem depends on the three standard axioms only"),
 4: (True, "all three, each on its first return (the check's log: " + Q(C, "axiom lines: 4; exactly the standard three: 4; with sorryAx: 0") + ")"),
 5: (False, Q(A, "All four statements say what is meant, and my tests found all four true. I found nothing false, nothing vacuous and nothing weaker than meant.")),
 6: (True, "several, among them: " + Q(A, "it names no \"lowest digit that is not constant\", and has nothing of the text's step 5, computations or claim") + "; " + Q(A, "its new content is 1 ≤ j < K with digit j not constant and T2 > T4; elsewhere it is Corollary U⁻, Corollary U or a triviality") + "; " + Q(A, "`hc` is needed, `hn'`, `hm`, `hd` are not") + "; and one on my brief: " + Q(A, "the brief's variant \"twist at digit j − 1\" is not a false one")),
}
sheet = open('expect-digit-lean.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == [1, 2, 3, 4, 5, 6] == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-digit-lean.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the Lean run on the inequality for any binary digit, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-digit-lean.md` (sha256 beginning %s; on my board before the launch). Records: the three provers\' reports, my check (`check-by-agent3.log`), the audit (`audit/audit.md`). By `score_digit_lean.py`; the outcomes are my reading.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier)]
open('score-digit-lean.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-digit-lean.md: ' + out[-1])
