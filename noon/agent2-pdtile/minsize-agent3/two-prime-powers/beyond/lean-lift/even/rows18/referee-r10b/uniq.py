import sys
t = open("../r10/result.as-at-second-look.md", encoding="utf-8").read()
olds = ["So |T| = 32 for every j",
        "by the product, |T| = 2·f(2,4,4) = 2·69 = 138",
        "and the six vectors (1,1; 2,0,0 in some order) of (c)",
        "It is used here in Theorem R⁺⁺ only (one of its two roads), with that standing.",
        "the others (a vector of (c) with an even one; a vector of (c) with (0,1,1,1,1) does not occur, three elements in a class of two) stand on `two10.py` and on the two referees' programs, which have the same list of counts 16, 20, 64, 72 (the first referee's report, section 3).",
        "for (6,6,2,2,2) one kind of pair rests on the programs.",
        "*Given: what Theorem R is given; Lemma S⁺; Remark U; and one of the two:*",
        "Words as in T18 (as returned), part 1:",
        "(6,6,2,2,2): one kind of pair rests on programs",
        "one kind of pair under (6,6,2,2,2) by program",
        "of which one kind under (6,6,2,2,2) rests on programs alone",
        "*Two vectors of different kinds:* nothing. I checked two of these cases by hand"]
for o in olds: print(t.count(o), "|", o[:110])
