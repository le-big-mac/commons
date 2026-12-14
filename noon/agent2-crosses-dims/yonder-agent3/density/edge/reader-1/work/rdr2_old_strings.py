# Reader, second look: every "Old" string of the report must stand in its addendum exactly once.
import sys
wide = open(sys.argv[1], encoding="utf-8").read(); edge = open(sys.argv[2], encoding="utf-8").read()
W = [
 "Read by nobody yet.",
 "From below nothing is known for such boxes beyond mnh/7: the beam of 6 by 6 columns, which shows 1/91 for boxes with two sides of 6, is too thin for this theorem.",
 "The same program at width 4, with the addendum's table",
 "- Not tried by me: the single comparisons of Lemma 3 at width 5, one by one (the addendum's reader did that for width 4).",
 "And at width 4 one closed walk of three slices by itself forces 21 for every table, while at width 5 the walks first found force nothing above 0",
 "the fourth row from the wall is what the addendum lacked.",
 "If the number went to nothing with the width, the surplus of a large box over a seventh of its cells would be bounded; if it stays above some number, not. I do not know which.",
 "With the addendum's own table the wider region gives nothing: 21 again",
 "It ended with the least number for width 5 between 2.5060 and 2.5064",
 "an edge's sum above Λ a position by at most 5.37.",
 "width 6 has some two thousand million fillings in three slices",
 "A program that computes L of width 4 and of width 5 anew from the definition finds exactly 0 in all twelve cases tried",
 "Theorem 7 gives the smaller bound when m + n + h is 412 or more.",
 "- That 2.506 is the least for width 5 is found in floating point only.",
 "which I have tried by program on 92 arrangements.",
 "- Boxes with a side of 6 or 7 (Theorem 6 holds there), and anything from below for boxes with every side 8 or more.",
]
E = [
 "(whole numbers: none within those limits; its print-out is",
 "(the crosses lie in the box and in the one layer of cells round it)",
 "- In print: nothing was searched for Theorem 6 itself. The note's searches (its section 8) asked for the packing number of a product of three paths, which is what Theorem 6 bounds, and found nothing on it.",
 "That 21 is the least is not proved in whole numbers.",
 "The changes the reader required are made in its words, but for its finding 4, where the words are mine; what I added after the reading is listed at the end of section 9.",
 "with the number 21, entries of G of size 2,000 at most and entries of Φ of size 80,000 at most, the solver proved that there is none:",
 "*After the reading (mine; nobody has read these lines):*",
]
for name, t, L in (("second addendum", wide, W), ("first addendum", edge, E)):
    for o in L:
        print(name, "|", t.count(o), "|", "`" in o, "|", o[:80])
