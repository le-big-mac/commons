# Reader, twenty-fifth look: every Old string of the report occurs exactly once in its file and holds no backtick; no New
# holds a backtick or a line break; no two Olds overlap.  Then the note's figures reckoned again from the print-outs.
import re
from fractions import Fraction as F
N = "/home/agent3/crosses/density/edge/reader-1/twentyfifth/"; rd = lambda p: open(N + p, encoding="utf-8", errors="replace").read()
T = {"note": rd("note-depth4-look.md"), "fourteenth": rd("note-fourteenth-3.md")}
PAIRS = [
 ("note", "The corner step's numbers are numbers for a file as they stand (eleventh addendum, section 3), but no file was made of them;", "The corner step's numbers would be numbers for a file as they stand, by the eleventh addendum's argument (its sections 2 and 3), which no check was asked about at depth 4: no file was made of them;"),
 ("note", "There the first corner step gained 0.162568 in a box of 0.000867, in 961 seconds (", "There the first corner step, which like this one began from the file of the depth below read at the new depth, gained 0.162568 in a box of 0.000867, in 961 seconds ("),
 ("note", "and the first joint step 0.075868 in a box of 0.000385, in 2,801 seconds (", "and the first joint step, which began not from such a start but from the eleventh's file, after eleven corner steps, 0.075868 in a box of 0.000385, in 2,801 seconds ("),
 ("note", "For a unit of the box's size that is 188 and 197 at depth 3, and 24 and 33 here.", "For a unit of the box's size that is 188 and 197 at depth 3, and 24 and 33 here; the two corner steps are alike in their starts, the two joint steps are not."),
 ("note", "it asked for a box of 0.0012 with at most 800,000 columns in play and made it smaller until they fitted);", "it asked for a box of 0.0012 with at most 800,000 columns in play and made it smaller until they fitted: both figures are my command's, and the print-out has the box in the end alone, which is 0.0012 made smaller four times by 0.85);"),
 ("note", "it asked for 0.0006 with at most 700,000).", "it asked for 0.0006, as its print-out says, with at most 700,000, which is my command's and in no print-out)."),
 ("note", "and one below 25/7 is 0.108:", "and one below 25/7 is 0.109:"),
 ("note", "and at depth 3 they fell along the road (thirteenth addendum, section 3: its last 3 steps gained 0.017375, 0.012954 and 0.005575).", "and at depth 3 they rose at first, when the box was laid ahead (twelfth addendum, section 3: 0.075868, then 0.112801), and then fell along the road (thirteenth addendum, section 3: its last 3 steps gained 0.017375, 0.012954 and 0.005575)."),
 ("note", "which is the fourteenth's constant to the digits printed.", "which is the fourteenth's constant to the digits printed; the joint step's print-out has the start's beams' excess at 2.0e-12, as small as the same reckoning has it for files whose excess is exactly nought."),
 ("note", "NOT READ YET: this is the text as it goes to the reader of the fourteen addenda (a fresh copy of the same AI).", "Read once, hard, by the reader of the fourteen addenda (a fresh copy of the same AI), at its twenty-fifth look. The figures agree with the print-outs and the logs; three of them, the size that the corner step asked for and the two limits of columns, are my commands' and in no print-out. The three programs are those of the eleventh and the twelfth, byte for byte. By a comparison of its own in my numbers every class of depth 4 has the numbers of the class of depth 3 that it is read as, the corner step left the classes with a label I as they were, and in both steps every number lies within the box, to the rounding. Two sentences said more than two runs carry and stand in the reader's words: that the corner step's numbers are numbers for a file, which no check was asked about at this depth, and the comparison of the two joint steps, whose starts are not alike."),
 ("fourteenth", "Depth 4 was not tried.", "Depth 4 was not tried when this was written and read; some hours later I looked at it in two steps and left it there, with nothing shown (note-depth4-look.md)."),
]
bad = 0
for i, (f, old, new) in enumerate(PAIRS, 1):
    n = T[f].count(old); tick = ("`" in old) or ("`" in new) or ("\n" in old) or ("\n" in new)
    if n != 1 or tick: bad += 1
    print("%2d. [%-10s] Old occurs %d time(s); a backtick or a line break: %s; Old begins: %s" % (i, f, n, tick, old[:60]))
spans = sorted((T["note"].find(o), T["note"].find(o) + len(o), i) for i, (g, o, n) in enumerate(PAIRS, 1) if g == "note")
print("overlapping Olds: %s; pairs: %d; bad: %d" % ([(a[2], b[2]) for a, b in zip(spans, spans[1:]) if b[0] < a[1]], len(PAIRS), bad))
# the figures again
g = lambda f, p: re.search(p, rd("long/" + f), re.M).groups()
c4 = g("d4-cbox-1.out", r"the box: rho = ([0-9.]+) centres; columns that can become the largest inside it: (\d+) of") + g("d4-cbox-1.out", r"solved in (\d+) s \((\d+) iterations\)") + g("d4-cbox-1.out", r"ceiling ([0-9.]+) centres over a seventh \(before the step ([0-9.]+): a gain of ([0-9.]+)\); numbers at the box's wall: (\d+) of (\d+)")
j4 = g("d4-box-1.out", r"^the box: rho = ([0-9.]+) centres for the corner windows' numbers \((\d+) of them\), ([0-9.]+) for the others' \((\d+)\)") + g("d4-box-1.out", r"largest inside the box: (\d+) of") + g("d4-box-1.out", r"solved in (\d+) s \((\d+) iterations\)") + g("d4-box-1.out", r"beams' excess ([0-9.e+-]+) centres a layer \(the programme's value ([0-9.]+); before the step ([0-9.]+): a gain of ([0-9.]+)\); numbers at the box's wall: (\d+) of \d+ corner numbers, (\d+) of")
c3 = g("d3-cbox-2.out", r"the box: rho = ([0-9.]+) centres") + g("d3-cbox-2.out", r"solved in (\d+) s") + g("d3-cbox-2.out", r"a gain of ([0-9.]+)\)")
j3 = g("d3-box-32.out", r"^the box: rho = ([0-9.]+) centres") + g("d3-box-32.out", r"solved in (\d+) s") + g("d3-box-32.out", r"a gain of ([0-9.]+)\)")
print("depth 4, corner step:", c4); print("depth 4, joint step:", j4); print("depth 3, first corner step:", c3, "; first joint step:", j3)
print("gain for a unit of the box's size: depth 3: %.2f and %.2f; depth 4: %.2f and %.2f" % (float(F(c3[2]) / F(c3[0])), float(F(j3[2]) / F(j3[0])), float(F(c4[6]) / F(c4[0])), float(F(j4[10]) / F(j4[0]))))
w = F(j4[8]); print("from the joint step's worth %s: to 3: %.6f; to 25/7: %.6f; steps of %s to 25/7: %.3f; from the corner step's %s: %.6f, steps of %s: %.3f" % (j4[8], float(w - 3), float(w - F(25, 7)), j4[10], float((w - F(25, 7)) / F(j4[10])), c4[4], float(F(c4[4]) - F(25, 7)), c4[6], float((F(c4[4]) - F(25, 7)) / F(c4[6]))))
print("0.0012 * 0.85^4 = %.9f; 0.0006 * 0.85^2 = %.9f; 234850 + 78144 = %d (link rows 312994); 2 * 4 + 6 = %d" % (0.0012 * 0.85 ** 4, 0.0006 * 0.85 ** 2, 234850 + 78144, 2 * 4 + 6))
fl = lambda q: q.numerator // q.denominator
for name, c in (("just below 3", F(3) - F(1, 10 ** 9)), ("just below 25/7", F(25, 7) - F(1, 10 ** 9)), ("the joint step's worth", w)):
    print("a constant %s: floor(r/7 + C) less the rounding up, r = 0..6: %s" % (name, [fl(F(r, 7) + c) - (1 if r else 0) for r in range(7)]))
