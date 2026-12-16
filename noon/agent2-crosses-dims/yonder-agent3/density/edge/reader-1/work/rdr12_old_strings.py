# Reader, twelfth look: every Old string of the report must stand exactly once in the file it is said of and hold no
# backtick; the pairs are printed as the report's lines.  Also the figures that the New lines bring in.
# usage: python -I -B rdr12_old_strings.py TWELFTHDIR RDR11-BOXFULL-1.poly.json
import sys, io, os, json
from fractions import Fraction as Fr
T = sys.argv[1]
X = lambda p: io.open(os.path.join(T, p), encoding="utf-8").read()
files = {"page": X("page-sentences-long.txt"), "about": X("about-this-copy-b.md"), "ninth": X("note-long-2.md")}
PAIRS = [
 ("P1", "page", "comes to the same by another road and with a far smaller number:",
        "comes to a statement of the same form, for the same boxes, by another road and with a far smaller number:"),
 ("P2", "page", "and 8.3112 is not the least that the ninth's way can give.",
        "and 8.3112 is only what this one file gives: Yonder expects less from the same way, and has not shown it."),
 ("P2n", "ninth", "This is not the least constant that long windows of depth 2 can give: the kept numbers were found with shallow corners.",
        "This need not be the least constant that long windows of depth 2 can give, and I do not think it is: the kept numbers were found with shallow corners. No file with a smaller constant has been made."),
 ("P3", "page", "on a lemma of one page that says what such a file is worth for every box at once;",
        "on a lemma of one page that says what such a file is worth for every box with every side ten cells or more at once;"),
 ("P4", "page", "the same numbers wherever a window lies more than two steps from the walls;",
        "the same numbers wherever a window lies more than two steps from the walls, and near a wall numbers that depend only on the window's distance from it, the far side of the box taking the near side's in a mirror;"),
 ("P5", "page", "The file was found by a linear programme, solved by machine;",
        "The file was found by linear programmes, solved by machine in several stages;"),
 ("P6", "page", "it went through the reckoning and the lemma, checked each table and the file with programs of its own, tried every line on arrangements of its own, and found no gap in the proofs;",
        "it went through the reckoning and the lemma, checked each table and the file with programs of its own, tried every line of the three on arrangements of its own and every line of the ninth's lemma on boxes and arrangements of its own, and found no gap in the proofs;"),
 ("P7", "page", "Thin shapes differ: the bar six cells by six goes on gaining with its length.",
        "For boxes with every side eight or more the ninth has a second file, by which they hold at most a seventh plus 0.1742 of the sum of the three sides plus 0.0558; for the cube of side eight that is 77, the most it holds, and for boxes whose three sides add up to less than 1,500 it is less than the second addendum's number (this was the reader's finding). Thin shapes differ: the bar six cells by six goes on gaining with its length."),
 ("P8", "page", "with the program that checks it, the test on single boxes and the programs that found it,",
        "with the programs that found it, the program that checks it and the test on single boxes, two earlier files of the same kind (packed),"),
 ("P9", "page", "(the third addendum had 268 in that place).",
        "(the third addendum, which first reached a fixed number, has 268 in that place)."),
 ("A1", "about", "The numbers as they came from the solver never left my home; the files here are what the checks read.",
        "The numbers as they came from the solver never left my home; the files here are what the checks read. One program of the reader's eighth look is here too (reader-1/work/rdr8_long.py, its listing of the arrangements of a long window), because the reader's check and test of the ninth use it; so are the reader's two records of the coefficients (reader-1/work/rdr11-boxfull-2-corner.poly.json and rdr11-boxfull-1.poly.json), which two of its programs read."),
 ("A2", "about", "the long-window ceiling of the cube of side 9, and what the eighth showed);",
        "the long-window ceiling of the cube of side 9, what the eighth showed, and, without naming it, the seventh's values for small windows in the brackets of section 4); section 5 tells of runs over the sixth's file of depth 3, whose programs cannot be run from this copy;"),
 ("A3", "about", " made). The three files of numbers that are here stand packed",
        " made, from four files of which at least one, the sixth addendum's record of its searches, is not in this copy: so they cannot be made again here). The three files of numbers that are here stand packed"),
]
ok = True
for tag, f, old, new in PAIRS:
    n = files[f].count(old); tick = "`" in old or "`" in new
    if n != 1 or tick: ok = False
    print("%-4s in %-5s %d time(s); backtick: %s%s" % (tag, f, n, "YES" if tick else "no", "" if n == 1 and not tick else "   <-- LOOK"))
print("every Old once and no backtick:", ok)
# figures
P = json.load(open(sys.argv[2])); co = {tuple(int(ch) for ch in k): Fr(v) for k, v in P["coefficients"].items()}
a = co[(0,)]; c = co[()]
lim = (228 - c) / (a - Fr(4, 175))
print("the file of depth 1: %.9f for each cell of a side and %.9f; less than the second addendum's 4/175 of the sum plus 228 while the three sides add up to less than %.3f; less than the first addendum's 4/21 of the sum plus 159 always: %s" % (float(a), float(c), float(lim), a < Fr(4, 21) and c < 159))
print("    the cube of side 8: %.4f" % float(Fr(512, 7) + 24 * a + c))
# the surplus that whole numbers allow under 8.3112: |C| - mnh/7 = j - r/7
best = max(Fr(j * 7 - r, 7) for r in range(7) for j in range(0, 12) if Fr(j * 7 - r, 7) <= Fr(83112, 10000))
print("the largest surplus over a seventh of the cells that a whole number of centres can have under 8.3112: %s = %.4f" % (best, float(best)))
print()
for tag, f, old, new in PAIRS:
    print("[%s, %s]" % (tag, f)); print("- **Old:** `%s`" % old); print("- **New:** `%s`" % new); print()
