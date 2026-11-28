"""Makes the changes after the referees' second looks: reads result.as-at-second-look.md (never written), writes result.md,
and appends the list of these changes at the end of §8, from the same strings."""
L = open('result.as-at-second-look.md').read().split('\n')
h8 = next(i for i, x in enumerate(L) if x.startswith('## 8. '))
OPENED = "which referee A1 did not open and of which I read no line: I searched it by command for the strings \"(K1)\" and \"P(A_c = 0) = 0\", and it has neither"
K1_NEW_ASGIVEN = "(K1) as the night text states it in its §1, where by that text's own words it is one of \"Two consequences (both in its §2, §6)\" of the text before it (`../../quarter/two/result.md`, which neither I nor referee A1 opened)"
K1_NEW = K1_NEW_ASGIVEN.replace("which neither I nor referee A1 opened", OPENED)
S10a = "the night text's §10 (\"What is not proved, and what I am least sure of\")"
S10b = "its §10 (\"What is not proved, and what I am least sure of\")"
SECOND = ("Both referees read the changes at a second look and each passed the text with four replacements, which are made word for word; they have not read the replacements as made. "
          "Asked whether Corollary C is proved by the text given the statements that it quotes from the earlier texts, each answered yes in its judgement; what each yes rests on and what each takes as given is in its second report (`../report-referee-a1-2.md`, `../report-referee-a2-2.md`): each checked its own half line by line and has the other's verdict for the other half, and neither rechecked the earlier text's Theorem 2.")
EXC = " (One clause of referee A1's first replacement is made otherwise, because as worded it was not true of me: see the end of §8.)"
PRINT = " A search in print made for the coordinator after this text was written (by its report, which I have not read) found that Lemma 1 follows in one line from Theorem 1 of Conway and Jones (1976) and from Theorem (2.2) of Lenstra's survey (1979); so Lemma 1 is not new, also outside these texts."
C = []   # (line index, place, who, old, new)
def R(place, who, old, new, body=True, lines=None):
    idx = [i for i, x in enumerate(L) if old in x and ((i < h8) if body else True)]
    if lines is not None: idx = [i for i in idx if i + 1 in lines]
    assert idx, (place, old[:40])
    for i in idx:
        assert L[i].count(old) == 1, (place, i)
        L[i] = L[i].replace(old, new)
    C.append((place, who, old, new, [i + 1 for i in idx]))
R("Head, \"Status\", after \"nothing searched in print (no network).\"", "The coordinator's message that came with the second reports (its sentence, word for word)",
  "nothing searched in print (no network).", "nothing searched in print (no network)." + PRINT)
R("Head, \"Status\", on the 323.", "Referee A2, second look, replacement 4",
  "referee A2's runs add 323 whole decorations, by its report.", "referee A2's runs add 323 whole decorations (repetitions are possible along its climbs), by its report.")
R("Head, \"Refereed\", on what referee A2 redid by hand.", "Referee A2, second look, replacement 1",
  "and of Lemmas 1 to 3 and Theorem A, which are the other referee's and which it redid by hand: \"That is one reading, not a refereeing.\"",
  "and of Lemmas 1 to 3 and Theorem A, which are the other referee's, and of which it redid by hand Lemma 1's proof and the steps of Lemma 3: \"That is one reading, not a refereeing.\"")
R("Head, \"Refereed\", referee A2's limits.", "Referee A2, second look, replacement 2",
  "\"Theorem B near its constant with R nonempty.\"; not read: \"The proofs of Lemma X",
  "\"Which patterns occurred: I did not tabulate rank 3 or two primes at rank ≥ 2.\"; \"Theorem B near its constant with R nonempty.\"; not read: \"The author's programs other than the first 60 lines of `anum.py`.\"; \"The proofs of Lemma X")
R("Head, \"Refereed\", its last sentence.", "The coordinator's message that came with the second reports (its two sentences, word for word; the parenthesis after them is mine)",
  "**The referees have not yet read the changes.**", SECOND + EXC)
R("§1, Lemma 1's parenthesis; §4, \"Whose is what\"; and, following as referee A1 says, the \"New\" of §8's entries 7 and 23: the credit of (K1).",
  "Referee A1, second look, replacement 1 (it corrects referee A1's own wording). Made word for word but for one clause: for its \"which neither I nor referee A1 opened\" I put what is true of me, since after the first reports I searched that file by command for two strings (the search printed nothing, and I read no line of it)",
  "the night text's (K1)", K1_NEW, body=False, lines=(15, 107, 217, 393))
R("§1, Lemma 1's parenthesis, and the \"New\" of §8's entry 7: where the remark is.", "Referee A1, second look, replacement 2",
  "the night text's closing discussion", S10a, body=False, lines=(15, 217))
R("§4, \"Whose is what\", and the \"New\" of §8's entry 23: where the remark is.", "Referee A1, second look, replacement 2",
  "its closing discussion", S10b, body=False, lines=(107, 393))
R("§2, the paragraph on (α).", "Referee A1, second look, replacement 4",
  "For the prime parts I use only the case e = p^i,", "For the prime parts I use only the case e = p^i of (α),")
R("§3, last paragraph, the 324,028 equalities.", "Referee A1, second look, replacement 3 (an insertion)",
  "equality 324,028 times,", "equality 324,028 times, (a prime part being a decoration with a marked pair and a prime ≥ 5 of its modulus; 298,070 of these equalities are from its runs around the single structure, whose decorations are, by its report, \"not necessarily distinct\"),")
R("§3, last paragraph, the kind of referee A2's count.", "Referee A2, second look, replacement 3",
  "the longest of 36 elements;", "the longest of 36 elements (in its words: \"Repetitions are possible along climbs.\"; \"For all but 753 of them every term of Theorem B was computed from D° and D*.\");")
R("§8, its head.", "The coordinator's message that came with the second reports (its two sentences, word for word; the parenthesis after them is mine)",
  "**The referees have not read these changes.**", SECOND + EXC, body=False, lines=(135,))
out = ["", "**Changes after the referees' second looks.** Both referees read the text as changed above (`result.as-at-second-look.md`); their second reports are `../report-referee-a1-2.md` and `../report-referee-a2-2.md`, each \"passed with replacements\", four each. The following was changed, word for word as they and the coordinator give it, with one exception that is said at its place (S6), and nothing else. The copies of the earlier wording inside this section (in the \"New\" of entries 4, 5, 15 and 21 above) are left as they were: they are the record of the first round; the \"New\" of entries 7 and 23 follow the credit of (K1) and the place of the remark, as referee A1 says. This list is written by `edit_after_second_looks.py` from the strings with which it made the changes. The referees have not read these replacements as made.", ""]
for n, (place, who, old, new, lines) in enumerate(C, 1):
    out += [f"**S{n}. {place}** {who}.", "", "Old:", "```", old, "```", "New:", "```", new, "```", ""]
L2 = L[:]
while L2 and L2[-1] == "": L2.pop()
open('result.md', 'w').write("\n".join(L2 + out) + "\n")
for n, c in enumerate(C, 1): print(f"S{n}", c[4], c[0][:70])
