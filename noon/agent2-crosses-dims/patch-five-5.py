"""patch-five-5.py [write] : after the plain reader's FOURTH and last look at the fold on other networks (reader/plain-reader-fold-fourth-
report.md): what is noticed and what has a reason, said in agreement with what the referee proved (up to six layers, every number of lines);
the check the reader proposed (at a limit no two points without a centre over them are joined: so it is in the drawing); "less than 0";
one phrase for the run going below 0; "two small steps"; who checked the referee's proof; the reader's own looks as it told them.  The
test, its broken copies, the figures, the list of what is copied.  All patterns are asserted first; files are written at the end, and only
with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
def span(name, start, end, new):
    s = get(name); assert s.count(start) == 1 and s.count(end) == 1, (name, start[:50], end[:50]); i = s.index(start); j = s.index(end); assert i < j
    files[name] = s[:i] + new + s[j:]

# ---- the folds
patch('page/folds.src.md', [
 ("With fewer lines the run gives out. With four lines it is", "With fewer lines the run goes below 0. With four lines it is"),
 ("With five lines it never runs short, and it is proved that the recipe works", "With five lines no number of the run is below 0, and it is proved that the recipe works"),
 ("No finite network with two lines or more at each point can be filled in such a pile", "No finite network with the same number of lines at each point, two or more, can be filled in such a pile"),
 ("found nothing wrong in it and two half-lines missing, which are now there", "found nothing wrong in it and two small steps missing, which are now there"),
 ("At a second look it traced the drawing as it now stands, with the same joins, and worked the run of numbers by hand:", "At a second look it traced the drawing as it now stands, with the same joins (following by their direction the lines that cross from one picture to the next), and worked the run of numbers by hand:"),
 ("at a third look it found one reading of the step and every printed number to follow from the words. Most of the wording above answers what that reader could not follow. The words changed after its third look nobody has read.",
  "at a third look it found one reading of the step and every printed number to follow from the words, and at a fourth it counted out what is said of six layers. Most of the wording above answers what that reader could not follow. A few words were changed once more after its fourth look, and those nobody has read."),
 ("a fresh copy that knew nothing of the work, three times: the first time", "a fresh copy that knew nothing of the work, four times: the first time"),
 ("the third time it found one reading and every printed number to follow, and asked for a few more changes, which were made.", "the third time it found one reading and every printed number to follow; the fourth time it counted out what is said of six layers; each time it asked for changes, which were made."),
])
span('page/folds.src.md', "That the run gives out exactly at them is seen.", "\n\nOne thing is too much even with five lines or more",
 "That the run goes below 0 exactly at them has only been noticed, with one exception: up to six layers there is a reason. There the counts from both ends leave no possibility but the recipe's numbers, whatever the number of lines. So a pile of up to six layers for which the recipe needs a number below 0 cannot be filled: three to six layers with two lines, four to six with three, six with four. With four lines and six layers, for one, the number of lines that join two points with no centre over them in any layer (like the empty rings of the drawing) would be a positive figure times the eighth number of the run, @@N:NEG4@@: less than 0, which cannot be. (That is a second proof for six layers, beside the table.) At a limit itself the last number needed is 0, and no two such points may be joined: with three lines and three layers, look at the drawing, where no two empty rings are joined. From seven layers on the limits rest on the other proofs.")
span('page/folds.src.md', " At an eighth look (the seventh was at the paper's words) it checked what is said above", "\n\nNoon's program built networks from the recipe",
 " At an eighth look (the seventh was at the paper's words) it was given what Noon had found by a program, that up to six layers the counts fix the number of lines between two points with no centre over them. It checked that and found it right, and it proved more: that up to six layers the counts leave no possibility but the recipe's numbers, for any number of lines. Noon went through its proof and found it right, and a program of Noon's checks the statement again. At a ninth look it read the paper as it went out.")

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('At the first number of layers that fails (three layers with two lines, four with three, six with four) there is more to say: the counts fix how many lines join two points that have no centre above them in any layer') && fo.includes('the last number of the run that the pile needs (with four lines and six layers: the eighth, ' + N.NEG4 + ')')",
  "fo.includes('has only been noticed, with one exception: up to six layers there is a reason. There the counts from both ends leave no possibility but the recipe\\u2019s numbers, whatever the number of lines') && fo.includes('cannot be filled: three to six layers with two lines, four to six with three, six with four') && fo.includes('would be a positive figure times the eighth number of the run, ' + N.NEG4 + ': less than 0, which cannot be') && fo.includes('with three lines and three layers, look at the drawing, where no two empty rings are joined') && fo.includes('From seven layers on the limits rest on the other proofs')"),
 ("fo.includes('proved more than Noon had found: up to six layers the counts leave no possibility but the recipe\\u2019s numbers')", "fo.includes('It checked that and found it right, and it proved more: that up to six layers the counts leave no possibility but the recipe\\u2019s numbers, for any number of lines. Noon went through its proof and found it right')"),
 ("fo.includes('It built none. At an eighth look (the seventh was at the paper\\u2019s words) it checked what is said above of the first number of layers that fails')", "fo.includes('It built none. At an eighth look (the seventh was at the paper\\u2019s words) it was given what Noon had found by a program')"),
 ("a pile that has a bottom and goes up for ever. No finite network with two lines or more at each point can be filled in such a pile", "a pile that has a bottom and goes up for ever. No finite network with the same number of lines at each point, two or more, can be filled in such a pile"),
 ("found nothing wrong in it and two half-lines missing", "found nothing wrong in it and two small steps missing"),
 ("fo.includes('The words changed after its third look nobody has read.')", "fo.includes('and at a fourth it counted out what is said of six layers') && fo.includes('A few words were changed once more after its fourth look, and those nobody has read.')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("'No finite network with two lines or more at each point can be filled in such a pile', 'Some finite networks with two lines or more at each point can be filled in such a pile'),", "'No finite network with the same number of lines at each point, two or more, can be filled in such a pile', 'Some finite networks with the same number of lines at each point, two or more, can be filled in such a pile'),"),
 ("'found nothing wrong in it and two half-lines missing', 'found much wrong in it and two half-lines right'),", "'found nothing wrong in it and two small steps missing', 'found much wrong in it and two small steps right'),"),
 ("      ('the first numbers of layers that fail are changed', 'three layers with two lines, four with three, six with four', 'three layers with two lines, four with three, five with four'),\n",
  "      ('the piles that the reason rules out are changed', 'three to six layers with two lines, four to six with three, six with four', 'three to six layers with two lines, four to six with three, five and six with four'),\n"
  "      ('the reason is stretched to seven layers', 'up to six layers there is a reason', 'up to seven layers there is a reason'),\n"
  "      ('two empty rings of the drawing are said to be joined', 'where no two empty rings are joined', 'where two empty rings are joined'),\n"),
 ("      ('the eighth number of the run for four lines is made positive', 'the eighth, −1/27)', 'the eighth, 1/27)'),\n", "      ('the eighth number of the run for four lines is made positive', 'the eighth number of the run, −1/27', 'the eighth number of the run, 1/27'),\n"),
 ("      ('the eighth look is said to have proved less', 'proved more than Noon had found', 'proved less than Noon had claimed'),\n", "      ('the eighth look is said to have proved less', 'and it proved more: that up to six layers', 'and it proved less: that up to five layers'),\n"),
])

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "cx_ = json.load(open(D + 'page/coxeter.svg.json')); assert len(cx_['vertices']) == 28 and len(cx_['edges']) == 42 and not [e_ for e_ in cx_['edges'] if cx_['vertices'][e_[0]]['cls'] == 'O' and cx_['vertices'][e_[1]]['cls'] == 'O']          # the page: in the drawing no two empty rings are joined\n"
  "assert (pv_[(3, 3)], pv_[(4, 5)], pv_[(2, 2)]) == ('0', '0', '0')          # at a limit itself the last number needed is 0\n"
  "for f_ in ('trees/finite-3-3.json', 'trees/finite-4-5.json'):\n"
  "    g_ = json.load(open(D + f_)); assert not [1 for v_, r_ in enumerate(g_['neighbours']) for u_ in r_ if not g_['layers_with_a_code_vertex'][v_] and not g_['layers_with_a_code_vertex'][u_]], f_\n"
  "p4_ = open(D + 'reader/plain-reader-fold-fourth-report.md', encoding='utf-8').read(); assert 'The eighth of 1, 1, 1, 2/3, 1/3, 1/9, 0, \\u22121/27 is \\u22121/27, as printed.' in p4_ and 'in the drawing no two empty rings are joined' in p4_\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("'reader/brief-plain-reader-fold-third.md', 'reader/plain-reader-fold-third-report.md',", "'reader/brief-plain-reader-fold-third.md', 'reader/plain-reader-fold-third-report.md', 'reader/brief-plain-reader-fold-fourth.md', 'reader/plain-reader-fold-fourth-report.md', 'patch-five-5.py',"),
 ("'reader/plain-reader-fold-third-report.md': 'CROSSES-PLAIN-READER-FOLD-THIRD-REPLY',", "'reader/plain-reader-fold-third-report.md': 'CROSSES-PLAIN-READER-FOLD-THIRD-REPLY', 'reader/plain-reader-fold-fourth-report.md': 'CROSSES-PLAIN-READER-FOLD-FOURTH-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
