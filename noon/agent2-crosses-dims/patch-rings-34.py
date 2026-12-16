"""patch-rings-34.py [write] : after the plain reader's fifteenth look and the referee's twenty-third (15 December 2026; their reports are
reader/plain-reader-fold-fifteenth-report.md and paper/reader/paper-referee-twenty-third-report.md; the paper's words are mended in
paper/patch-v12.py).  The page:
  the new sentences on 69, 87, 92 and 68 points are written again: which three sizes; why the rule's condition holds; the short reason
      for fewer circuits than layers and the reason for as many; "22 lines in a circuit of 23, 28 in a circuit of 29, and a point has
      only four"; THE NUMBER OF LINES in the sentence on at most three and at most four circuits, which had lost it (two circuits of
      separate lines can be filled); what the referee's count counts, how many ways there were, who went through it; "of the 26 ways";
  the item on 102 points: its long sentence in three; the jumps inside the circuits and between them; which way the earlier searches'
      rounding could err; why the first saving is not used;
  "Who checked this": the twentieth look's bracket and "the same number of ways"; the twenty-second in the item's own words; the
      twenty-third; the plain reader's fifteenth; the fold on the checking likewise ("fifteen times").
The write-up names the lemma's condition where the trace identity is used; the standing text has the twenty-third report; the figures
program, the page test, one broken copy and the publish list follow.  Each pair of old and new words is asserted to stand once in the
page's source and once (with the page's apostrophes) in the page test; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’')
r15 = open(D + 'reader/plain-reader-fold-fifteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-FIFTEENTH-REPLY' in r15 and '"22 lines or 28 where there are four" has three readings' in r15 and 'Add "with four lines at each point".' in r15 and 'I get 32 ways, and 26 once' in r15 and 'in the same manner I get 10 ways' in r15
r23 = open(D + 'paper/reader/paper-referee-twenty-third-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-THIRD' in r23 and 'two steps short' in r23
OLDADD = (" Since 15 December 2026 three of these sizes no longer need the program. With the rule that is told below under 102 points (its condition holds here by itself), a network of no more circuits than layers has no choice left: "
          "the numbers of the test would force every point to be joined to every other point of its own circuit, 22 lines or 28 where there are four. So no network of at most three such circuits can be filled in three layers, and none of at most four in four; "
          "that settles 69 and 87 points (and 116). For 92 points, four circuits and three layers, a count that the paper's referee found shows that no way of sharing out the lines is left. Only 68 points still rest on the search: there the same count leaves one way of sharing out the lines among 26.")
NEWADD = (" Since 15 December 2026 three of the four sizes of this item, 69, 87 and 92 points, no longer need the program. For 69 and 87 points (and for 116) the rule that is told below under 102 points is enough. "
          "Its condition holds here by itself, because the numbers of crosses in the layers are all smaller than 23 or 29; and in four layers the test asks for four numbers, for which the rule holds in the same way. "
          "With fewer circuits than layers the small table of that rule has fewer rows than the test asks numbers of it (87 points: three circuits, four numbers). "
          "With as many circuits as layers (69 points: three and three; 116 points: four and four) the test's numbers are all the numbers that the table has, and that forces every point to be joined to every other point of its own circuit: 22 lines in a circuit of 23, 28 in a circuit of 29, and a point has only four. "
          "So no network with at least two lines at each point, and fewer lines than a circuit has points, that is made of at most three such circuits can be filled in three layers, and none made of at most four can be filled in four. "
          "For 92 points, four circuits and three layers, the count of jumps in common that is told below for 55 points can now be used for every way of sharing out the lines, and it leaves none of the 10 ways that keep the circuits joined; "
          "the paper's referee saw this and proved it by hand, Noon went through the proof and found it right, and a program agrees. Only 68 points still rest on the search: of the 26 ways of sharing out the lines there that keep the circuits joined, the same count leaves one.")
OLD14 = "These are mended. Nobody has read the fold since."
NEW14 = ("These are mended. At a fifteenth it read the sentences on 69, 87, 92 and 68 points: every number that it could test held. One sentence had lost the number of lines at each point once more (23 separate lines are two circuits of 23 and can be filled in three layers), "
         "one phrase could be read in three ways, and what the referee's count counts was not said. These are mended. Nobody has read the fold since.")
PAIRS = [   # (old, new) in the page's source; the same in the page test with the page's apostrophes
 (OLDADD, NEWADD),
 ("and none of these numbers is a multiple of 17; from that it follows that all three numbers of the test must be among the numbers worked out from one small table, of six rows and six columns, a row and a column for each circuit, which is made from the jumps by which the points of the circuits are joined (if one of the three were missing there, the centres of a layer's crosses would have to be whole circuits, 17 at a time).",
  "and none of these numbers is a multiple of 17. From that it follows that all three numbers of the test must be among the numbers worked out from one small table. The table has six rows and six columns, a row and a column for each circuit, and is made from the jumps by which the points are joined, inside the circuits and from one circuit to another. (If one of the three numbers were missing there, the centres of a layer's crosses would have to be whole circuits, 17 at a time.)"),
 ("(the earlier searches of Noon's used rounded numbers and a margin; the referee's own runs of them were exact)", "(the earlier searches of Noon's used rounded numbers; they would have kept any network that came near to passing, and none came near; the referee's own runs of them were exact)"),
 ("showed by a run of its own that the rule fails without its condition (that none of the numbers of crosses is a multiple of 17), and ran the search by a program of its own, written from a description, with the same counts, and found none either;",
  "showed by a run of its own that the rule fails without its condition (that none of the numbers of crosses is a multiple of the circuits' length), and ran the search by a program of its own, written from a description, with the same number of ways, and found none either;"),
 ("At a twenty-second it read a short argument of Noon's by which networks of few circuits need no program, found that it holds without the condition that Noon had put on it, and settled 92 points by a count of its own.",
  "At a twenty-second it read a short argument of Noon's by which networks of no more circuits than layers need no program, found that the condition which Noon had put on it holds by itself, and saw that the count of jumps in common settles 92 points, with a proof by hand; Noon went through that proof and found it right. "
  "At a twenty-third it read the paper's words on this and had seven sentences made fuller or put right."),
 (OLD14, NEW14),
 ("at a twenty-second it went through an argument on networks of few circuits, made it stronger and settled 92 points by a count of its own. The words of the fold",
  "at a twenty-second it went through an argument on networks of no more circuits than layers, made it stronger and settled 92 points by a count of its own; at a twenty-third it read the paper's words on that. The words of the fold"),
 ("the fourteenth time it read the items on 102, 109 and 110 points and asked for four things to be said more plainly; each time it asked for changes, which were made.",
  "the fourteenth time it read the items on 102, 109 and 110 points and asked for four things to be said more plainly; the fifteenth time it read the sentences on 69, 87, 92 and 68 points and found one that had lost the number of lines; each time it asked for changes, which were made."),
 ("a fresh copy that knew nothing of the work, fourteen times:", "a fresh copy that knew nothing of the work, fifteen times:"),
]
SPECIAL_JS = {   # where the page test holds the words in another form
 "at a twenty-second it went through an argument on networks of few circuits, made it stronger and settled 92 points by a count of its own. The words of the fold":
   ("at a twenty-second it went through an argument on networks of few circuits, made it stronger and settled 92 points by a count of its own.')", "at a twenty-second it went through an argument on networks of no more circuits than layers, made it stronger and settled 92 points by a count of its own; at a twenty-third it read the paper’s words on that.')"),
}
PAGE_ONLY = [("leaves of @@N:R102ALL@@), and none has the three numbers.", "leaves of @@N:R102ALL@@; the first saving needs one circuit more than layers and does not apply to six circuits and three layers), and none has the three numbers.")]
JS_ONLY = [("' + N.R102ALL + '), and none has the three numbers.", "' + N.R102ALL + '; the first saving needs one circuit more than layers and does not apply to six circuits and three layers), and none has the three numbers.")]
assert '"' not in NEWADD + NEW14 + ''.join(b for a, b in PAIRS)
patch('page/folds.src.md', PAIRS + PAGE_ONLY)
patch('page/shot-crosses.js', [SPECIAL_JS.get(a, (JS(a), JS(b))) for a, b in PAIRS] + JS_ONLY)
patch('page/broken-copies.py', [
 ("('the new rule loses its condition', 'and none of these numbers is a multiple of 17; from that it follows', 'and whatever these numbers are it follows'),",
  "('the new rule loses its condition', 'and none of these numbers is a multiple of 17. From that it follows', 'and whatever these numbers are. From that it follows'),\n"
  "      ('the sentence on few circuits loses its number of lines', 'So no network with at least two lines at each point, and fewer lines than a circuit has points, that is made of at most three such circuits', 'So no network that is made of at most three such circuits'),"),
])
patch('stops.src.md', [
 ("*One ring more than layers.* Then the lemma leaves B_j one eigenvalue free, and the trace identity of the part on 55 points holds for EVERY pattern of sizes (there it was used only for the patterns whose table of sizes has none of the needed numbers), with −3 for the sum of the needed numbers and 7 for the sum of their squares when there are three layers. ",
  "*One ring more than layers.* Where the lemma applies (in the three cases below it does: 23 does not divide 16, 17 does not divide 10, and 11, which is not 5, does not divide 6), it leaves B_j one eigenvalue free, and the trace identity of the part on 55 points holds for EVERY pattern of sizes "
  "(there it was used only for the patterns whose table of sizes has none of the needed numbers), with −3 for the sum of the needed numbers and 7 for the sum of their squares when there are three layers, −4 and 10 when there are four. "),
 ("The identity reads 23·F = 16 − s + t² + 6t, with F the sum", "With four neighbours at every point the identity reads 23·F = 16 − s + t² + 6t, with F the sum"),
 ("it ran the identity on the patterns by a program of its own (none of 10, one of 26, 17 of 291).", "it ran the identity on the patterns by a program of its own (none of 10, one of 26, 17 of 291). At its twenty-third look it read the paper's words on all this and had seven sentences made fuller or put right; the page's plain reader found, at its fifteenth look, that a sentence of mine on the page had lost the number of neighbours once more."),
])
STAND23 = (" Twenty-third report (a short look at the paper's words on few cycles and on 92 vertices): right, every figure in agreement with its own recount; seven sentences made fuller or put right at its word, among them the first sentences of its own proof and a sentence of the eleventh version that the new statement had made false.")
patch('stops-standing.txt', [
 ("twenty-two reports are in `paper/reader/`", "twenty-three reports are in `paper/reader/`"),
 (" The words of these two sections were made from the paper after those looks, and the parts on 102 points and on few rings from the claims that the referee read and from its reports;", STAND23 + " The words of these two sections were made from the paper after those looks, and the parts on 102 points and on few rings from the claims that the referee read and from its reports;"),
])
patch('make-numbers.py', [
 ("assert ('It went through all @@N:R102THROUGH@@ ways of writing such a network down (that is what the second saving told below for 55 points leaves of @@N:R102ALL@@), and none has the three numbers.') in fs_ and",
  "assert ('It went through all @@N:R102THROUGH@@ ways of writing such a network down (that is what the second saving told below for 55 points leaves of @@N:R102ALL@@; the first saving needs one circuit more than layers and does not apply to six circuits and three layers), and none has the three numbers.') in fs_ and 6 != 3 + 1 and"),
 ("'(that is what the second saving told below for 55 points leaves of @@N:R102ALL@@)' in fs_", "'(that is what the second saving told below for 55 points leaves of @@N:R102ALL@@; the first saving' in fs_"),
 ("assert 'there the same count leaves one way of sharing out the lines among 26' in fs22_ and '22 lines or 28 where there are four' in fs22_ and",
  "assert 'of the 26 ways of sharing out the lines there that keep the circuits joined, the same count leaves one' in fs22_ and 'it leaves none of the 10 ways that keep the circuits joined' in fs22_ and '22 lines in a circuit of 23, 28 in a circuit of 29, and a point has only four' in fs22_ and max(12, 9) < 23 and max(15, 12, 20, 16) < 29 and 'So no network with at least two lines at each point, and fewer lines than a circuit has points, that is made of at most three such circuits can be filled in three layers' in fs22_ and"),
 ("r22_ = open(D + 'paper/reader/paper-referee-twenty-second-report.md', encoding='utf-8').read();",
  "r23_ = open(D + 'paper/reader/paper-referee-twenty-third-report.md', encoding='utf-8').read(); assert 'CROSSES-PAPER-REFEREE-TWENTY-THIRD' in r23_ and 'two steps short' in r23_ and 'It is used at the end of this item.' in tex_ and 'this is used only in a print-out of tests' not in tex_ and 'At a twenty-third look the referee read these additions as written and asked for words in seven sentences.' in tex_\n"
  "r15f_ = open(D + 'reader/plain-reader-fold-fifteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-FIFTEENTH-REPLY' in r15f_ and 'I get 32 ways, and 26 once' in r15f_ and 'in the same manner I get 10 ways' in r15f_          # the plain reader's own counts of the ways are the program's\n"
  "r22_ = open(D + 'paper/reader/paper-referee-twenty-second-report.md', encoding='utf-8').read();"),
])
mn = files['make-numbers.py']; old = "(twelfth version, after a referee's twenty-two reports)"; assert mn.count(old) == 3, mn.count(old)
files['make-numbers.py'] = mn.replace(old, "(twelfth version, after a referee's twenty-three reports)")
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-32.py', 'patch-rings-33.py']\n",
  "LIST += ['paper/' + x for x in ['reader/brief-paper-referee-twenty-third.md', 'reader/paper-referee-twenty-third-report.md', 'reader/crosses-as-sent-for-the-twenty-third-look.tex', 'reader/what-differs-as-sent-for-the-twenty-third-look.md']]\n"
  "LIST += ['patch-rings-32.py', 'patch-rings-33.py', 'patch-rings-34.py', 'reader/brief-plain-reader-fold-fifteenth.md', 'reader/plain-reader-fold-fifteenth-report.md']\n"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
