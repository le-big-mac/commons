# Reader, third look: every "Old" string of the report must stand in its addendum exactly once (and hold no backtick).
import sys
Z = open(sys.argv[1], encoding="utf-8").read(); E = open(sys.argv[2], encoding="utf-8").read(); W = open(sys.argv[3], encoding="utf-8").read()
L = {
 "third": (Z, [
  "Read by nobody yet.",
  "This is, for such boxes, the answer to the question that the study began with on 12 December (can the outside of a box be used to hold more than the tiling does?): by a bounded number only.",
  "The second addendum had a twenty-fifth of a cell for each cell of an edge, for sides of 8 or more; the first a third, for sides of 6 or more.",
  "- Not tried by me: the single comparisons of Lemma 3 with two numbers of windows, one by one; the deal of section 2 was tried only through the three lines above.",
  "its bound from below never having left 0.",
  "whether beams of 7 by 7, 8 by 8 or 9 by 9 columns do, I do not know.",
  "The same program with the second addendum's table gives what that addendum's own test gave.",
  "- The true number in place of 268, and whether it is the same for all large boxes.",
  "of which I have tried three lines by program on 91 arrangements.",
  "a face across x has 4 at its walls that run along y and 3 at its walls that run along z; a face across y has 4 along z and 3 along x; a face across z has 4 along x and 3 along y.",
 ]),
 "first": (E, [
  "Wider beams, longer states and other ways to reckon at the wall were not tried.",
  "- Whether a single edge, far from every other, gains anything at all. The beam's four edges are six cells apart.",
  "And whether the surplus of a cube stays bounded (the note's question): Theorem 6 gives (4/7)·side + 159 and no more.",
  "*After the second look (mine; nobody has read these lines):*",
  "and proved in fractions that 21 is the least for a corner beam 4 by 4 across (reader-1/work/rdr2_walk4_exact.out).",
 ]),
 "second": (W, [
  "I do not know which.",
  "*After the reading (mine; nobody has read these lines):*",
  "the sum on the tiling found to be exactly 0 at width 5 with the table of the file, in 315 cases.",
 ]),
}
for name, (t, lst) in L.items():
    for o in lst:
        print(name, "|", t.count(o), "|", "`" in o, "|", o[:90])
