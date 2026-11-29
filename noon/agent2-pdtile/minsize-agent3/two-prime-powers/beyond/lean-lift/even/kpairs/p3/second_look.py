"""Role P3: the replacements of the referee's second look, made in result.md.  Each old and each new string is taken as typed
here and must stand in the second report word for word; each old string must stand exactly once in the place named
(replacements 1 to 6 and the point not required: in the text before section 9; replacement 7: once before section 9 and once
at the head of section 9); otherwise the program stops and changes nothing.  The sub-list is made from the strings."""
import sys
REP2 = open('../report-referee-p3-2.md').read()
s = open('result.md').read()
MARK = "\n## 9. Changes after the referee's report\n"
assert s.count(MARK) == 1 and 'After the referee\'s second look' not in s
body, sec9 = s.split(MARK)
L = []
def inrep(x):
    assert x in REP2, 'not in the second report: ' + x[:80]
def rb(no, place, whose, old, new, check=True):
    global body
    if check: inrep(old); inrep(new)
    assert body.count(old) == 1, ('in the text before section 9 this old string stands %d times' % body.count(old), old[:80])
    body = body.replace(old, new); L.append((no, place, whose, old, new))
W1 = "a sentence of the referee's own first report (its change 1), which I had copied; corrected by the referee: only the allowance stands twice, the rounded 0.014671 does not"
rb('1', '§6, item 1', W1,
   "The cause is that the rounded 0.014671 and the allowance REST stand twice in every row, not only in the row (2, 2).",
   "The cause is that 0.014671 is the first text's rounded number, 0.000001539 above NO3 + REST, and that the allowance REST stands twice, once inside s and once in T3: together s − NO3 = 0.000058856 above the fractions of U_1* and of W2's constant, in every row, not only in the row (2, 2).")
rb('1', 'statement 6, "Given"', W1,
   "because the rounded 0.014671 and the allowance REST stand twice in every row;",
   "because 0.014671 is the first text's rounded number, above NO3 + REST, and the allowance REST stands twice (once inside s, once in T3), in every row;")
rb('2', 'statement 6, "Given" (the clause on W1\'s Lemma B, which the first round of changes had dropped, restored)', "mine",
   "the first text's Theorem 2 (0) (for the line s = 0.014671; and for every s inside E2's Corollary 4 (i),",
   "the first text's Theorem 2 (0) (for the line s = 0.014671, where it is also the 0.014671 of W1's Lemma B; and for every s inside E2's Corollary 4 (i),")
rb('3 (a)', 'Remark 6a, its head', "mine",
   "**Remark 6a (the referee's lead, checked by me, read by nobody else; Theorem 6 and its number are NOT changed by it).** For n_1, n_2 even:",
   "**Remark 6a (the referee's lead, checked by me with a program of my own; read by the referee at its second look: by its account it holds as a statement, the argument by hand and the number by its own tables; Theorem 6 and its number are NOT changed by it).** For every decoration with 3 | L:")
ADD = "So the induction of Theorem 6 goes through with (C1) as it is and with: (C2′) for every row other than (2, 2), min(R′(κ), P′) ≤ κ, where R′, P′ are R, P with min(s + T3, U_W) in place of U, and min(R(κ), P) − s ≤ κ_3 with R, P as in Theorem 6; (C3′) 1/8 + T3S + κ_3/4 ≤ κ_3 and min(s + 1/8 + T3S + κ_3/4, 1/8 + U_1* + κ_3/4, R′_(2,2)(κ)) ≤ κ. *Given:* what Theorem 6 is given, and in addition the two numbers of W2's Theorem 3 as it states them (u_A < 0.0218474 for both classes occupied and n_1, n_2 even; u_A < U_1* if n_1 + n_2 ≤ 8), of which Theorem 6 uses only the weights of the proof."
inrep(ADD); inrep("< 1/8 + U_1* + κ_3/4.")
rb('3 (b)', 'Remark 6a, added after "< 1/8 + U_1* + κ_3/4."', "mine (the conditions and the \"Given\" were missing)",
   "< 1/8 + U_1* + κ_3/4.", "< 1/8 + U_1* + κ_3/4. " + ADD, check=False)
rb('3 (c)', 'Remark 6a, two numbers', "mine",
   "the row (2, 2) stands at 0.187515747; the largest bound for K_3 over the other rows is 0.173361093, at (6, 10);",
   "the row (2, 2) stands at 0.187515747 (rounded down; 0.187515747177…); the largest bound for K_3 over the other rows is 0.173361093 (rounded down; 0.173361093223…), at (6, 10);")
rb('4', 'the first paragraph of the head, the split of the work', "mine (\"the proofs\" read as all proofs)",
   "(\"Main (me):\" the proofs and the credits; F1: Theorem 2 (d) and the constants; F2: the tables; F3: the exact tests)",
   "(in its words: \"Main (me): the proofs of Lemma 1, Theorem 2 (a) to (c), Propositions 4 and 5 and Theorem 6, the credits, and one cross-check of the table.\"; \"F1: Theorem 2 (d) and the constants.\"; \"F2: the table of Theorem 3 and the numbers of Theorem 6.\"; \"F3: the exact tests.\")")
rb('5', '§7, the item "Planted coincidences"', "mine; it leaned on a loose sentence of the referee's first report (\"For odd layers 11 elements suffice\"), and the referee corrects it: none of its three decorations has a value \"that is also a value at 7\"",
   "not built by me (the referee built them, with 20 and with 24 elements; for odd layers, which my tests do not have, 11 elements suffice, by its report: §3).",
   "not built by me. By the referee's report (§3): it built a value at 3 that is in A (24 elements on Z_15, so met at 5, not at 7) and a value new at 3m that is in A (20 elements on Z_105); for odd layers, which my tests do not have, 11 elements on Z_15 already have a value new at 15 that equals v_1.")
rb('6', '§6, item 4', "mine",
   "(iii) is proved but its term γ was never positive in a test.",
   "(iii) is proved but its term γ was never positive in a test of mine; a layer with γ > 0 exists (the referee's 63 elements on Z_105: §3, \"By the referee's report\"), and (iii) has still not been evaluated on a decoration with γ > 0, by me or by the referee.")
OLD7 = "The referee has not yet read them."
NEW7 = "The referee read them at a second look on 29 November 2026 (by its own diff of the text as returned against this text: 19 line hunks; the 28 entries of section 9, applied to the text as returned, give this text apart from the head paragraph, the §3 item and section 9). Its verdict, in its words: \"pass with sentences to replace.\" Its replacements are made (section 9); it has not read them as made."
inrep(OLD7); inrep(NEW7)
assert body.count(OLD7) == 1 and sec9.count(OLD7) == 1, (body.count(OLD7), sec9.count(OLD7))
assert sec9.index(OLD7) < sec9.index("\n**1. Required change 1.**")          # at the head of section 9, before its first entry
body = body.replace(OLD7, NEW7); sec9 = sec9.replace(OLD7, NEW7)
L.append(('7', 'the first paragraph of the head, and the head of section 9 (the same sentence in both places)', "mine (out of date in both places)", OLD7, NEW7))
# the point that the second look marks "Not required": two numbers of statement 7 (a), rounded to nearest and unmarked
inrep("In statement 7 (a), \"(6, 6) (0.187907)\" and \"(2, 2) (0.187575…)\" are rounded to nearest and unmarked")
rb('not required', 'statement 7 (a), two numbers marked', "mine",
   "then (6, 6) (0.187907), then (2, 2) (0.187575, of which 0.176773/4 is the floor under κ_3);",
   "then (6, 6) (0.187907, rounded to nearest), then (2, 2) (0.187575, rounded to nearest, of which 0.176773/4 is the floor under κ_3);", check=False)
V1 = "pass with sentences to replace."
V2 = "All seven required changes are in and right, in my words where I gave words. Remark 6a holds as a statement. Theorem 6's statement and its number 1.188039 are as I passed them. No constant or proof step is changed. One clause of Theorem 6's \"Given\" was dropped beyond what I required (replacement 2). Two of the replacements correct loose sentences of my own first report that the author copied faithfully."
inrep(V1); inrep(V2)
sub = ["\n\n**After the referee's second look** (made on 29 November 2026 at " + sys.argv[1] + " UTC by `second_look.py`, which takes each old and each new string as typed in it, stops if one of them does not stand in the second report word for word or if an old string does not stand exactly once in the place named, and makes this list from the strings). The second look is `../report-referee-p3-2.md`. Its verdict, in its words: \"" + V1 + "\" \"" + V2 + "\" Its seven replacements are made word for word, each in the place it names (in the text before section 9; the entries 1 to 28 above stand as they were and give the wording after the first report); the one point that it marks \"Not required\" is taken (the last entry). Nothing else is changed. The referee has not read them as made. The text as it stood at that look is kept, read-only, as `result.as-at-second-look.md`.\n"]
for no, place, whose, old, new in L:
    sub.append("\n- **Replacement %s.** *Place:* %s. *Whose sentence:* %s. *Old:* \"%s\" *New:* \"%s\"\n" % (no, place, whose, old, new))
out = body + MARK + sec9.rstrip('\n') + ''.join(sub)
open('result.md', 'w').write(out)
print('replacements made:', len(L), '(of them one not required); characters:', len(out))
