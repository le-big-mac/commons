# Reader, fourth look: every "Old" string of the report must stand in its text exactly once (and hold no backtick).
import sys
rd = lambda p: open(p, encoding="utf-8").read()
Z, E, W, S = rd(sys.argv[1]), rd(sys.argv[2]), rd(sys.argv[3]), rd(sys.argv[4])
L = {
 "third": (Z, [
  "*After the reading (mine; nobody has read these lines):*",
  "So a box with every side 10 or more holds at most mnh/7 + 2ab/7 such cells as well, a by b its least face: the cube of side 10 at most 171, where Theorem 8 alone allows 410.",
  "the small cubes of section 1 suggest that it is, and by the line above it is worth at most 28 cells in the cube of side 10.",
  "The kind of reckoning is in print one dimension lower, for domination: Gonçalves, Pinlou, Rao and Thomassé settled the domination number of the grids of the plane in 2011 by a \"loss\" that sits on a border of thickness 10, worked out by dynamic programming and put together at the corners (arXiv:1102.5206; its introduction and the beginning of its section 2 read).",
  "at periods 6, 7 and 8 it found 79, 100 and 106 and proved nothing.",
  "the sum on the tiling found to be exactly 0 in 462 cases of beams that repeat.",
  "at periods 3, 4 and 5 the most is 40, 50 and 67 (proved), below a seventh (42.9, 57.1, 71.4);",
 ]),
 "first": (E, [
  "*After the third look (mine; nobody has read these lines):*",
  "\"that is five searches and not a survey\", as the note says.",
  "At a third look it found each of the seven changes of its second report in as it gave it, and read what I had added after that look.",
 ]),
 "second": (W, [
  "*After the third look (mine; nobody has read these lines):*",
  "At a third look it found each of the sixteen changes of its report in as it gave it, and read what I had added after that look.",
  "The third addendum is",
 ]),
 "search note": (S, [
  "Found: that in the plane the like question for domination was settled in 2011 by the same kind of reckoning (a loss at the border, worked out by computer), so the method of the edge addenda is not new in kind;",
  "the plane's case is fifteen years old and the step to three dimensions is heavy but natural.",
  "They get the exact value in the plane; I get a bound for packings in boxes, with faces, edges and corners.",
 ]),
}
for name, (t, lst) in L.items():
    for o in lst:
        print(name, "|", t.count(o), "|", "`" in o, "|", o[:90])
