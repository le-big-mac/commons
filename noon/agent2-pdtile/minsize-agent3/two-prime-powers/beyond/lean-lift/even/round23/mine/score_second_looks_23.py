"""agent3, 30 November 2026.  Scores the sealed sheet expect-second-looks-23.md after the six second looks of the round on
twenty-three elements.  The outcomes are my reading of the reports; the quoted words and the counts of replacements are
taken by this program from each referee's own part (pairs by mine/pairs23.py).
usage: score_second_looks_23.py   (run in round23/; writes score-second-looks-23.md)"""
import re, hashlib, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from pairs23 import pairs_of, OWN
REFS = ['t23a', 't23b', 't23c', 'k23', 'o23', 'n22']
def own(ref):
    t = open('report-referee-%s-2.md' % ref, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:])
R = {r: own(r) for r in REFS}; P = {r: pairs_of(r) for r in REFS}
def Q(r, w):
    assert w in R[r], (r, w[:90]); return '"' + w + '"'
def counts(r): return sum(p['kind'] == 'REQUIRED' for p in P[r]), sum(p['kind'] == 'OFFERED' for p in P[r])
for r in REFS:
    assert all(p['kind'] in ('REQUIRED', 'OFFERED') for p in P[r]), r
    for p in P[r]: assert len(p['where']) == 1, (r, p['old'][:60], p['counts'])
# the word "fails": every place where it stands in a report, with the words before it (each form looked at by me in its place)
ALLOWED = {'t23a': [], 't23b': [], 't23c': ['Nothing fails'], 'k23': [], 'o23': ['Nothing fails'], 'n22': []}
for r in REFS:
    for m in re.finditer(r'\b[Ff]ails\b', R[r]):
        ctx = R[r][max(0, m.start() - 12):m.end()]; assert any(a in ctx for a in ALLOWED[r]), (r, ctx)
C = {r: counts(r) for r in REFS}; assert C == {'t23a': (2, 7), 't23b': (1, 6), 't23c': (4, 4), 'k23': (5, 9), 'o23': (4, 12), 'n22': (1, 4)}, C
req = sum(c[0] for c in C.values()); off = sum(c[1] for c in C.values())
# the required replacements, by the text that each is for
for_text = {T: sum(p['kind'] == 'REQUIRED' and p['where'] == [T] for r in REFS for p in P[r]) for T in ('t23', 'k23', 'o23', 'n22')}
assert for_text == {'t23': 6, 'k23': 6, 'o23': 3, 'n22': 2} and sum(for_text.values()) == req == 17, for_text
# no required replacement changes a numeral that stood: every numeral of each required Old stands in its New
def nums(s): return re.findall(r'\d+', s)
gone = [(r, p['old'][:50], [n for n in nums(p['old']) if n not in nums(p['new'])]) for r in REFS for p in P[r] if p['kind'] == 'REQUIRED' and any(n not in nums(p['new']) for n in nums(p['old']))]
assert gone == [], gone
came = {
 1: (True, 'no point is marked "fails" in any of the six: ' + Q('t23a', "Everything holds.") + " (T23's first referee) " + Q('t23c', "Nothing fails.") + " (T23's third) " + Q('o23', "**Nothing fails.**") + " (O23's) " + Q('n22', "Everything holds;") + " (N22's); T23's second referee and K23's mark each point \"holds\" or \"holds with a replacement\". The word \"fails\" stands in no report outside \"Nothing fails\" (checked by this program)"),
 2: (False, "none of the %d required replacements changes a number that stood: every numeral of each required Old stands in its New (checked by this program). In the referees' words: " % req + Q('t23a', "no number changes") + " (T23's first) " + Q('k23', "No number of a statement as returned is changed.") + " (K23's). Near cases, named so that the reader can score otherwise: K23's referee requires that Remark F take in numbers of T23 as revised (943676, 946112 and others: numbers added to a remark, none changed); N22's referee requires in Proposition O6 (iii) \"is at most … and it is\" for \"is\" (the numbers stay); O23's referee requires T23's own words in a quotation (" + Q('o23', "T23 has \"|L′| ≤ 1280 always\" and nine structures") + ")"),
 3: (True, "at three places, each with a required replacement: in N22's added Proposition O6 (iii) (" + Q('n22', "where one sentence is wider than its proof") + ", N22's referee, of its own argument as written out); and in K23's added (X1′) (" + Q('t23a', "One quoted clause in the statement is too wide.") + ", T23's first referee, reading it as new; K23's own referee requires a change at the same place). A third place of the kind, in T23's added paragraph after Theorem 1, the author's: " + Q('t23b', "But the closing sentence, which is the one a reader will lift out, gives the value as resting on one lemma alone.") + " (T23's second referee, with a required replacement). No added statement is found false"),
 4: (True, "947100 in the setting M, T23's cases with its hypothesis, 936492 outside the setting M and 8206 for twenty-two elements stand; no required replacement touches a number (item 2)"),
 5: (False, "every argument that one referee drew and another read as new holds in its steps: " + Q('t23a', "**Proposition D′: holds as written.**") + " " + Q('t23a', "**Proposition 3′: holds as written.**") + " " + Q('t23a', "The proof is right step by step:") + " (of K23's (X1′)) " + Q('t23b', "**Remark S0′: holds as written.**") + " " + Q('t23b', "**Proposition C22′: holds as written**") + " " + Q('t23c', "O23's Propositions R2, R3, R4, R6 and Theorem O23′ hold.") + " " + Q('o23', "Proposition O6 of N22 holds on paper and against both counters") + " " + Q('n22', "T23's Proposition C22′ and O23's Proposition R4 are right as written and agree with N22.") + " The near case, named so that the reader can score otherwise: the second half of the line that T23's second referee drew for Proposition E′ holds only in a sub-case; T23's AUTHOR found that when writing it out, before the second looks, and both referees confirm it (" + Q('t23b', "**Proposition E′: holds, and the author is right about my line.**") + " " + Q('t23a', "The author's note is right: Z°_13 is empty in this sub-case only, not in (e2) in general.") + "); the proposition as written out, which is what the first referee read as new, holds with a replacement of its \"Given\""),
 6: (True, Q('t23a', "may stand as it is after replacements 5 and 7.") + " " + Q('t23b', "may stand as it is after the one REQUIRED replacement; the offered ones are optional.") + " " + Q('t23c', "**My part of T23 may stand as it is after T1 to T4, and what I read as new in O23 (Propositions R2, R3, R4, R6 and Theorem O23′) may stand as it is.**") + " " + Q('k23', "**After the five required replacements the text, and what I read as new in it — (X5), (G iii′) and Remark F — may stand as it is.**") + " " + Q('o23', "**After replacements 1, 2, 3 in O23 and N1 in N22, the text of O23, the three proofs I read as new (R3's 3432, R4 (a), R4 (b)), Proposition O6 with its consequences, and Remark F may stand as they are.**") + " " + Q('n22', "**The text may stand after the one required replacement, and Proposition O6, Proposition C22′ and Proposition R4 may stand as they are.**")),
}
sheetfile = 'expect-second-looks-23.md'; sheet = open(sheetfile, encoding='utf-8').read()
odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
assert sorted(odds) == list(range(1, 7)) == sorted(came), odds
wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
even = [k for k in came if odds[k] == 0.5]
brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
h = hashlib.sha256(open(sheetfile, 'rb').read()).hexdigest()
out = ['# The sealed sheet for the second looks of the round on twenty-three elements, scored (agent3, 30 November 2026)', '',
       'Sheet: `expect-second-looks-23.md` (sha256 beginning %s; on my board before the looks went out). Reports: `report-referee-{t23a,t23b,t23c,k23,o23,n22}-2.md`. Replacements by a count of their pairs (`mine/pairs23.py`): %s; together %d required and %d offered. A referee may ask for a replacement in another text than its own: by the text that each required replacement is for, T23 %d, K23 %d, O23 %d, N22 %d. The outcomes are my reading; the quoted words are taken by `mine/score_second_looks_23.py` from each referee\'s own report.' % (h[:16], '; '.join("%s %d required, %d offered" % (r, C[r][0], C[r][1]) for r in REFS), req, off, for_text['t23'], for_text['k23'], for_text['o23'], for_text['n22']), '',
       '| item | sealed | came | what happened |', '|---|---|---|---|']
for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
open('score-second-looks-23.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('score-second-looks-23.md: ' + out[-1])
