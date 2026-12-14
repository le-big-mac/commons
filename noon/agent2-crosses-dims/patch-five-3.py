"""patch-five-3.py [write] : after the plain reader's THIRD look at the fold on other networks (reader/plain-reader-fold-third-report.md):
"a pile that has a bottom and goes up for ever" and whose networks it forbids, moved to the end; the run for five lines first, with a step
that shows the rule; "minus"; what the seven numbers mean without overstating; how the limits for two, three and four lines are known;
what the tables are; the referee's second look named; what its sixth look found; who checked the network of 110 points; what the plain
reader's second and third looks really did; "Who checked this" in three paragraphs.  The test, its broken copies, the list of what is
copied.  All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
def span(name, start, end, new):
    """replace everything from the marker start to the marker end (the end marker is kept)"""
    s = get(name); assert s.count(start) == 1 and s.count(end) == 1, (name, start[:50], end[:50]); i = s.index(start); j = s.index(end); assert i < j
    files[name] = s[:i] + new + s[j:]

# ---- the folds
span('page/folds.src.md', " (Noon's program built one of @@N:FIN4BIG@@ points). The reason is a count:", "A cell of a square grid has four neighbours in its layer",
 " (Noon's program built one of @@N:FIN4BIG@@ points, and the referee checked it). The limit comes from a count: in a finite network the lines between any two kinds of point must be counted alike from both ends (in the drawing above, the six points marked 1 have one line each to a point marked 3, and the six marked 3 one line each to a point marked 1: the same six lines), and for six layers or more the counts cannot agree. (That rests on three tables of numbers: one for six layers, one for seven, one for all higher piles. A table gives a number to every two kinds of point, and its numbers show that the counts cannot agree. A program found the tables; the program and the referee each checked them in exact fractions.)\n\n"
 "With five lines or more at each point it is otherwise. For any number of layers, however large, some finite network can be filled in that many. The networks come from a recipe that says what share of the points is of each kind. It makes the shares out of the numbers of a run, so no number that it uses may be less than 0. The run begins 1, 1, 1, and each new number is the newest one minus a part of the one before that: a third of it with four lines, a quarter with five (divide by one less than the number of lines). With five lines: 1 − 1/4 = 3/4, then 3/4 − 1/4 = 4/8, then 4/8 − 3/16 = 5/16 (3/16 being a quarter of 3/4), and the run is @@N:RUN5@@ and so on: the top goes up by one and the bottom doubles, so it never reaches 0. The recipe for a pile needs as many numbers of the run as the pile has layers, and two more. With five lines it never runs short, and it is proved that the recipe works for every number of layers, and so too for more than five lines.\n\n"
 "With fewer lines the run gives out. With four lines it is @@N:RUN4@@, and then @@N:NEG4@@ (the steps: 1 − 1/3 = 2/3, then 2/3 − 1/3 = 1/3, then 1/3 − 2/9 = 1/9, 2/9 being a third of 2/3). A number may be 0 but not less; so there are seven numbers to use, enough for five layers and no more, and five is the limit found above. With three lines the run is @@N:RUN3@@ and then @@N:NEG3@@: three layers. With two lines it is @@N:RUN2@@ and then @@N:NEG2@@: two. For two, three and four lines the limits are known by other means: for two lines by this page's main proof (over a row or a ring of points the pile is a strip of the flat grid, straight or rolled into a tube), for three and four as said above. That the run gives out exactly at them is seen, not explained.\n\n"
 "One thing is too much even with five lines or more: a pile that has a bottom and goes up for ever. No finite network with two lines or more at each point can be filled in such a pile: the share of its points that have a centre in the lowest layer would have to be a number that cannot be written as a fraction, and a share of finitely many points is a fraction.\n\n")
patch('page/folds.src.md', [
 ("At its third look the same referee checked the filling of the Coxeter graph", "At a second look it checked other parts of the paper, which are not on this page. At its third look it checked the filling of the Coxeter graph"),
 ("(Noon went through it).", "(Noon went through it and found it right)."),
 ("it listed every case anew and found the tables to hold on each, in exact fractions.", "it listed anew every way in which a point and its four neighbours can stand, and found the tables to hold on each, in exact fractions."),
 ("the second time it worked the run of numbers by hand from the words alone, and the paragraph on the number of lines was written again after it.",
  "the second time it worked the run of numbers by hand and showed that the words allowed three readings of its step, after which the paragraphs on the number of lines were written again; the third time it found one reading and every printed number to follow, and asked for a few more changes, which were made."),
 ("a fresh copy that knew nothing of the work, twice: the first time", "a fresh copy that knew nothing of the work, three times: the first time"),
])
span('page/folds.src.md', "At a sixth look it was given the recipe for five lines or more in words, with four worked examples and without Noon's programs:", "Another fresh copy, shown this part on pictures of a phone",
 "At a sixth look it was given the recipe for five lines or more in words, with four worked examples and without Noon's programs. It went through the proof that the recipe works and found nothing wrong in it and two half-lines missing, which are now there. It worked the recipe anew for @@N:SIXTHPAIRS@@ further pairs of a number of lines and a number of layers (@@N:SIXK@@ lines, @@N:SIXH@@ layers), and found in each that every kind of point is given neighbours that fit it, that no share is less than 0, and that the lines are counted alike from both ends; that is needed, and it is enough, for a network to be built. It built none.\n\n"
 "Noon's program built networks from the recipe, the largest of @@N:BIG5@@ points for five lines and @@N:BIG5H@@ layers, and checked the filling at every point of them. The network of @@N:FIN4BIG@@ points for four lines does not come from the recipe: a program built it from shares that a search had found, and checked it at every point; the referee checked it too.\n\n")
span('page/folds.src.md', " At a second look it worked the run of numbers by hand from the page's words alone and got the numbers printed;", "No person has checked any of it.",
 " At a second look it traced the drawing as it now stands, with the same joins, and worked the run of numbers by hand: the words then allowed three readings of the step, and it chose the right one by the printed numbers. The paragraphs on the number of lines were written again after that look; at a third look it found one reading of the step and every printed number to follow from the words. Most of the wording above answers what that reader could not follow. The words changed after its third look nobody has read. ")

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('With five lines or more at each point it is otherwise. For any number of layers, however large, some finite network can be filled in that many; none can be filled in a pile that never ends')",
  "fo.includes('With five lines or more at each point it is otherwise. For any number of layers, however large, some finite network can be filled in that many.') && fo.includes('a pile that has a bottom and goes up for ever. No finite network with two lines or more at each point can be filled in such a pile')"),
 ("fo.includes('each new number is the newest one less a part of the one before that: a third of it with four lines, a quarter with five (divide by one less than the number of lines). With four lines: 1 \\u2212 1/3 = 2/3, then 2/3 \\u2212 1/3 = 1/3, and the run is ' + N.RUN4 + ', and then ' + N.NEG4 + '.')",
  "fo.includes('each new number is the newest one minus a part of the one before that: a third of it with four lines, a quarter with five (divide by one less than the number of lines). With five lines: 1 \\u2212 1/4 = 3/4, then 3/4 \\u2212 1/4 = 4/8, then 4/8 \\u2212 3/16 = 5/16 (3/16 being a quarter of 3/4), and the run is ' + N.RUN5 + ' and so on: the top goes up by one and the bottom doubles, so it never reaches 0') && fo.includes('With four lines it is ' + N.RUN4 + ', and then ' + N.NEG4 + ' (the steps: 1 \\u2212 1/3 = 2/3, then 2/3 \\u2212 1/3 = 1/3, then 1/3 \\u2212 2/9 = 1/9, 2/9 being a third of 2/3)')"),
 ("fo.includes('a number may be 0 but not less: seven numbers, five layers')", "fo.includes('A number may be 0 but not less; so there are seven numbers to use, enough for five layers and no more, and five is the limit found above')"),
 ("fo.includes('With five lines the run is ' + N.RUN5 + ' and so on: the top goes up by one and the bottom doubles, so it never reaches 0')", "fo.includes('it is proved that the recipe works for every number of layers, and so too for more than five lines')"),
 ("fo.includes('with three lines it is ' + N.RUN3 + ' and then ' + N.NEG3 + ': three layers; with two lines ' + N.RUN2 + ' and then ' + N.NEG2 + ': two')", "fo.includes('With three lines the run is ' + N.RUN3 + ' and then ' + N.NEG3 + ': three layers. With two lines it is ' + N.RUN2 + ' and then ' + N.NEG2 + ': two.')"),
 ("fo.includes('with four worked examples and without Noon\\u2019s programs: it went through the proof, worked the recipe anew for ' + N.SIXTHPAIRS + ' further pairs of a number of lines and a number of layers (' + N.SIXK + ' lines, ' + N.SIXH + ' layers)')",
  "fo.includes('with four worked examples and without Noon\\u2019s programs. It went through the proof that the recipe works and found nothing wrong in it and two half-lines missing') && fo.includes('It worked the recipe anew for ' + N.SIXTHPAIRS + ' further pairs of a number of lines and a number of layers (' + N.SIXK + ' lines, ' + N.SIXH + ' layers)')"),
 ("fo.includes('it built none. Noon\\u2019s program built networks from the recipe, the largest of '", "fo.includes('It built none. Noon\\u2019s program built networks from the recipe, the largest of '"),
 ("fo.includes('At a second look it worked the run of numbers by hand from the page\\u2019s words alone and got the numbers printed')", "fo.includes('at a third look it found one reading of the step and every printed number to follow from the words') && fo.includes('The words changed after its third look nobody has read.')"),
])

# ---- the broken copies
patch('page/broken-copies.py', [
 ("      ('a finite network is allowed a pile that never ends', 'none can be filled in a pile that never ends', 'some can be filled in a pile that never ends'),\n",
  "      ('a finite network is allowed the pile that goes up for ever', 'No finite network with two lines or more at each point can be filled in such a pile', 'Some finite networks with two lines or more at each point can be filled in such a pile'),\n"),
 ("      ('the run for four lines gets a wrong number', 'and the run is 1, 1, 1, 2/3, 1/3, 1/9, 0', 'and the run is 1, 1, 1, 2/3, 1/3, 1/6, 0'),\n",
  "      ('the run for four lines gets a wrong number', 'With four lines it is 1, 1, 1, 2/3, 1/3, 1/9, 0', 'With four lines it is 1, 1, 1, 2/3, 1/3, 1/6, 0'),\n"
  "      ('a worked step of the run for five lines is wrong', '4/8 − 3/16 = 5/16', '4/8 − 3/16 = 5/8'),\n"
  "      ('a worked step of the run for four lines is wrong', '1/3 − 2/9 = 1/9', '1/3 − 2/9 = 2/9'),\n"
  "      ('the referee is said to have found the proof wrong', 'found nothing wrong in it and two half-lines missing', 'found much wrong in it and two half-lines right'),\n"),
 ("      ('seven numbers are made to give six layers', 'seven numbers, five layers', 'seven numbers, six layers'),\n",
  "      ('seven numbers are made to give six layers', 'seven numbers to use, enough for five layers', 'seven numbers to use, enough for six layers'),\n"),
 ("      ('the referee is said to have built networks', 'it built none', 'it built them all'),\n", "      ('the referee is said to have built networks', 'It built none', 'It built them all'),\n"),
 ("'and not Noon’s programs: it listed every case anew', 'with Noon’s programs: it ran them'),", "'and not Noon’s programs: it listed anew', 'with Noon’s programs: it ran them and listed anew'),"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("'patch-five-2.py', 'reader/brief-plain-reader-fold-second.md', 'reader/plain-reader-fold-second-report.md',", "'patch-five-2.py', 'patch-five-3.py', 'reader/brief-plain-reader-fold-second.md', 'reader/plain-reader-fold-second-report.md', 'reader/brief-plain-reader-fold-third.md', 'reader/plain-reader-fold-third-report.md',"),
 ("'reader/plain-reader-fold-second-report.md': 'CROSSES-PLAIN-READER-FOLD-SECOND-REPLY',", "'reader/plain-reader-fold-second-report.md': 'CROSSES-PLAIN-READER-FOLD-SECOND-REPLY', 'reader/plain-reader-fold-third-report.md': 'CROSSES-PLAIN-READER-FOLD-THIRD-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
