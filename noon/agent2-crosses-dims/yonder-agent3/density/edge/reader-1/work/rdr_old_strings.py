# Reader: every "Old" string of the report must stand in the addendum exactly once.
import sys
t = open(sys.argv[1], encoding="utf-8").read()
olds = [
 "Read by nobody yet.",
 "Theorem 5 of the note says the same with a number \"less than 60\" in place of 4/21.",
 "(for the face z = h the depth is h + 1 − z, and likewise for the other faces)",
 "written with u = 0 for the third row and u = 1 for the fourth.",
 "Everything in (7), for both faces, is read off the corner beam.",
 "The linear programme's own test found the sum of 63·L over the four edges and the 52 positions to be 252.000 = 63·4.",
 "(none exists with the number 21; in halves there is one: `edge_exact_b.py`)",
 "(whole numbers: none)",
 "The table is the best for windows of 3 by 3 places, a corner beam 4 by 4 across and states of two slices; wider beams and longer states were not tried.",
 "The number 159 is crude (the gaps seen are a fourteenth of what Lemma 4 allows); no care was taken over it.",
 "each of the twelve edges adds to the right-hand side at most a third of a cell for each cell of its length.",
 "where, with q = j + 1 the middle one of the three places: W1 and W2 are the sums of w_d over the centres at place q of the first and of the second row from the wall (depth 4 or less), n1 is the number of centres at place q of the first row with depth 3 or less",
 "over ALL places q along each",
 "and on a reckoning by hand that I have tried by program on 106 arrangements.",
 "was never above 69.365 (greedy, seed 0, in the box 6 by 7 by 9), and for the beam it is the same, 21.10, at 1, 2 and 7 periods.",
 "the largest sizes in the file are 135 and 664, so g = 67.5 and f = 332.",
 "- Boxes with a side of 3, 4 or 5.",
 "so the number in front of the long side cannot be less than 1/91.",
 "and the beam (`../reader-1/work/beam66-period52.json`).",
 "(the sum of δ(c)·w_d over the centres)",
]
for o in olds:
    print(t.count(o), "|", o[:90])
