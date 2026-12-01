"""agent3, 30 November 2026.  Scores the sealed sheet expect-referee-even.md after the report of the referee of the
argument on even moduli.  The outcomes are my reading; the quoted words are taken by this program from the report.
usage: score_referee_even.py   (writes score-referee-even.md)"""
import re, hashlib
t = open('report-referee-even.md', encoding='utf-8').read(); R = re.sub(r'\s+', ' ', t[t.index('## Report'):])
def Q(w):
    assert w in R, w[:90]; return '"' + w + '"'
came = {
 1: (True, Q("## 1. The inequality — holds") + "; " + Q("The two forms state the same bound.") + " Its own exact counts on 13000 small multisets: " + Q("X > 0 in 339, and no violation.") if "X > 0 in 339, and no violation." in R else Q("## 1. The inequality — holds") + "; " + Q("The two forms state the same bound.")),
 2: (True, Q("## 3. Every multiset with 947100 has X(χ) ≥ 8 — holds") + "; its enumeration: " + Q("least of X0 + 2 e17 + 2 e19 over the triples: 8") + "; and " + Q("**The enumeration is not needed.**")),
 3: (True, Q("## 4. Every multiset with 947098 has X(χ) ≥ 4 — holds, and X ≥ 8") + "; " + Q("Four with 19 at ((3,3,1^17); 0)")),
 4: (False, "the claim holds, but not as worded with what it named: " + Q("## 6. The claim as worded — holds with changes") + "; " + Q("The \"given\" is short by (F1) and by Proposition M2's statement.") + " " + Q("\"On every Z_n\" is wrong as it reads.")),
 5: (True, Q("The missing two are the fact (F1) of the same text as (F2), and Proposition M2's statement on the sets of 17 and 19.")),
 6: (False, "none: " + Q("I found no failing step, and 1894192 is the largest number on any even modulus") + "; it counted 67 lifts from the definition, none above its bound"),
}
assert "67 lifts of built multisets to eight times the odd modulus were counted from the definition" in R
sheet = open('expect-referee-even.md', encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 7)) == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open('expect-referee-even.md', 'rb').read()).hexdigest()
out = ['# The sealed sheet for the referee of the argument on even moduli, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-referee-even.md` (sha256 beginning %s; on my board before the launch). Report: `report-referee-even.md`. By `score_referee_even.py`; the outcomes are my reading, the quoted words are taken by the program from the report.' % h[:16], '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s). Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', brier)]
open('score-referee-even.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-referee-even.md: ' + out[-1])
