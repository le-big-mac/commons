# Each "Old" of the report must stand exactly once in the source file named.
D = "/home/agent3/pq2/rule-drafts/round-sec36/"
olds = [
    ("make_pieces36.py", "the value β(18) of section 35; or any statement about which multisets reach the bounds."),
    ("make_pieces36.py", "earlier texts in turn, down to section 17's third text; none of this is in Lean."),
    ("section-36.draft.md", "of the 3150 ways of dealing the ten pairs of the record's twenty on Z_405 to the classes modulo 7 with sizes (4, 4, 4, 2, 2, 2, 2),"),
    ("section-36.draft.md", "and for eighteen, and unlike seventeen and nineteen,"),
    ("section-36.draft.md", "free and with each first split held (`annealpairs.py`)"),
    ("section-36.draft.md", "that no change of variable x → a·x + c takes to each other"),
    ("section-36.draft.md", "counted from the definition at every divisor of 5670 (all signings; one multiset counted so)"),
    ("section-36.draft.md", "Why one element is enough here, where at eighteen only two of twelve multisets could be lifted at all, I have not worked out; that it is so for the 210 is a count."),
    ("section-36.draft.md", "Why a single element lifts the record to an even modulus. "),
    ("section-36.draft.md", "219154 by a road that its first referee opened"),
    ("clock-twice36.txt", "(a marking from a run of mine of 30 November)"),
    ("section-36.draft.md", "That the texts together give the value is one line, and that line is mine.**"),
    ("section-36.draft.md", "(218212, 218824, 219190, and 218728 twice,"),
    ("owner-note36.txt", "every one of the 210 can be lifted, each by moving a single mark."),
    ("index-line36.txt", "each of the 210 placements of the best multiset's pairs that have 219190 can be lifted"),
    ("section-36.draft.md", "**Every one of the 210 has a pattern with overlap 0, and for each of them a pattern that moves a single element to the other parity is among these.**"),
]
for f, o in olds:
    t = open(D + f, encoding="utf-8").read()
    print(t.count(o), f, "|", o[:90])
