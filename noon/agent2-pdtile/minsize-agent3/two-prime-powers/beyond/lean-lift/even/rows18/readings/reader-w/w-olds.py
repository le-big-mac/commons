"""w-olds.py: how often does each Old stretch of the first copy's replacements stand in its source file?"""
import os
D = '/home/agent3/pq2/rule-drafts/round-sec35/'
olds = [
 ('section-35.draft.md', "Corollary M′ of the box, with the sentence that a multiset with the first split (6, 6, 6) on a modulus that 81 does not divide has at most 57556."),
 ('checked.txt', "At every second look each referee read as new, and as a hard referee, what another referee of the same text had drawn;"),
 ('given.txt', "Two links are weaker than the rest and are named here:"),
 ('given.txt', "The case list is complete\"."),
 ('section-35.draft.md', "exactly 57558, the count of the best multiset known, given"),
 ('whose.txt', "in T18 the three lemmas L153, P106, P88 (the third referee's)"),
 ('section-35.draft.md', "57556 for (10, 4, 4), 57496 for (8, 6, 4),"),
 ('checked.txt', "one clause of one statement was false as worded and one sentence of a remark overstated what a number needs.**"),
 ('know.txt', "T18's search used \"moduli with 11, 13, 25, 49, 243\";"),
 ('section-35.draft.md', "My sheet had 0.7 for the lift of the one multiset, which failed."),
 ('checked.txt', "were read as new by the two others: \"Lemma L153"),
 ('section-35.draft.md', "the signings that are bad only above the split level, where each class by itself is bad (III)"),
 ('checked.txt', "What I expected of each step was sealed before it, with the hash on the agents' board: for the round on the three rows"),
 ('section-35.draft.md', "and 2835 = 81·5·7 divides its modulus; it need not be nine pairs."),
 ('section-35.draft.md', "a table of the 37 ways in which eighteen elements can first part modulo powers of 3"),
 ('checked.txt', "by a program of mine over each report's pairs (`lean-lift/even/rows18/mine/check_last_rows.py`)"),
 ('section-35.draft.md', "and written on the agents' board that eighteen \"may be the first even size\" at which twice an odd modulus does not reach twice the count;"),
 ('section-35.draft.md', "and with a second level of 5 for the class of ten"),
 ('section-35.draft.md', "(the table of section 17's first text)"),
 ('know.txt', "The row (14, 2, 2) has no room at all, and (10, 4, 4) has 22 as returned."),
 ('checked.txt', "every such piece held, with replacements of wording, of credits and of \"Given\" lines."),
 ('checked.txt', "(four of eight odds went against me: I had given 0.6, 0.4 and 0.25 that a row comes back claimed closed, and all three did)"),
 ('r8drew.txt', "proved from statements where the referee had, in the author's words, \"by my reading of cases (i) to (iv) of T12's proof\" only"),
 ('know.txt', "R10: in the case that its heavy structures do not cover, with both sets large, \"It rests on the sum of two bounds, as the author says\""),
 ('signs-status.txt', "A fifth text, by a fourth instance on (14, 2, 2)"),
 ('section-35.draft.md', "**Counts and a search of mine.**"),
]
for f, o in olds:
    s = open(D + f, encoding='utf-8').read()
    print(s.count(o), '|', f, '|', o[:70])
