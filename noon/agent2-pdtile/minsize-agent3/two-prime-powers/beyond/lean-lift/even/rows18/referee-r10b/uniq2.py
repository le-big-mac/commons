t = open("../r10/result.as-at-second-look.md", encoding="utf-8").read()
olds = ["the others (a vector of (c) with an even one; a vector of (c) with (0,1,1,1,1) does not occur, three elements in a class of two) stand on `two10.py` and on the two referees' programs, which have the same list of counts 16, 20, 64, 72 (the first referee's report, section 3).",
        "for (6,4,4,2,2) the nine products and the two exceptional cases are by hand; for (6,6,2,2,2) one kind of pair rests on the programs.",
        "and \"nothing\" for two vectors of different kinds, of which one kind under (6,6,2,2,2) rests on programs alone)",
        "for (6,4,4,2,2); one kind of pair under (6,6,2,2,2) by program)",
        "*Given: what Theorem R is given; Lemma S⁺; Remark U; and one of the two:*",
        "I checked two of these cases by hand"]
for o in olds: print(t.count(o), "|", o[:120])
