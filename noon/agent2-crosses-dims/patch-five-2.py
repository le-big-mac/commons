"""patch-five-2.py [write] : after the plain reader's SECOND look at the fold on other networks (reader/plain-reader-fold-second-report.md):
the paragraph on what the number of lines allows is written again (what is decided; endless or finite; what a tree is; an example of the
count from both ends; what the tables are; the step of the run in one reading, with one step worked; 0 allowed; the run for five lines
uncancelled; the runs for three and two lines; what is proved and what is seen), the paragraph on who checked (the looks in their order;
what the sixth look did and did not do; the networks built), the fold on who checked what; the figures, the test, its broken copies, the
list of what is copied.  All patterns are asserted first; files are written at the end, and only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:80])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
def span(name, start, end, new):
    """replace everything from the marker start (kept out) to the marker end (kept)"""
    s = get(name); assert s.count(start) == 1 and s.count(end) == 1, (name, start[:50], end[:50]); i = s.index(start); j = s.index(end); assert i < j
    files[name] = s[:i] + new + s[j:]

# ---- the folds
patch('page/folds.src.md', [
 ("Does the number of lines at a point decide it, then? Up to three, yes: with two lines", "Does the number of lines at a point decide how many layers can be filled at most, then? Up to three lines, yes: with two lines"),
 ("From four lines on it depends on room. An endless tree with four lines", "From four lines on it depends on whether the network is endless or finite. A tree is a network that branches and never closes a ring. An endless tree with four lines"),
 ("The same referee then checked the filling of the Coxeter graph", "At its third look the same referee checked the filling of the Coxeter graph"),
 ("and it gave the reason why a tree with four lines or more can be filled in every number of layers.", "and it gave the reason why an endless tree with four lines or more can be filled in every number of layers (Noon went through it)."),
 ("it was given the three tables of numbers for finite networks and not Noon's programs", "it was given the three tables of numbers for finite networks with four lines and not Noon's programs"),
 ("and found the four rules kept; most of the wording above is owed to what it could not follow, and nobody has read the words since.",
  "and found the four rules kept. At a second look it worked the run of numbers by hand from the page's words alone and got the numbers printed; the paragraph on the number of lines was written again after that look. Most of the wording above answers what that reader could not follow, and nobody has read the words since."),
 ("The fold was then shown once, on phone pictures, to a plain reader, a fresh copy that knew nothing of the work: it traced the drawing point by point and asked for most of the fold's present wording.",
  "The fold was then shown on phone pictures to a plain reader, a fresh copy that knew nothing of the work, twice: the first time it traced the drawing point by point and asked for most of the fold's present wording; the second time it worked the run of numbers by hand from the words alone, and the paragraph on the number of lines was written again after it."),
])
span('page/folds.src.md', ": in a finite network the lines between any two kinds of point must be counted alike from both ends, and for six layers or more the counts cannot agree.", "A cell of a square grid has four neighbours in its layer",
 " (Noon's program built one of @@N:FIN4BIG@@ points). The reason is a count: in a finite network the lines between any two kinds of point must be counted alike from both ends (in the drawing above, the six points marked 1 have one line each to a point marked 3, and the six marked 3 one line each to a point marked 1: the same six lines), and for six layers or more the counts cannot agree. (That rests on three tables of numbers, one number for every two kinds of point, found by a program; the program and the referee each checked them in exact fractions.)\n\n"
 "With five lines or more at each point it is otherwise. For any number of layers, however large, some finite network can be filled in that many; none can be filled in a pile that never ends (there the share of the points with a centre in the lowest layer would have to be a number that cannot be written as a fraction, and a share of finitely many points is a fraction). The networks come from a recipe that says what share of the points is of each kind. It makes the shares out of the numbers of a run, so no number that it uses may be less than 0. The run begins 1, 1, 1, and each new number is the newest one less a part of the one before that: a third of it with four lines, a quarter with five (divide by one less than the number of lines). With four lines: 1 − 1/3 = 2/3, then 2/3 − 1/3 = 1/3, and the run is @@N:RUN4@@, and then @@N:NEG4@@. A pile needs as many numbers of the run as it has layers, and two more, and a number may be 0 but not less: seven numbers, five layers. With five lines the run is @@N:RUN5@@ and so on: the top goes up by one and the bottom doubles, so it never reaches 0. For five lines or more it is proved that the recipe works for every number of layers. For two, three and four lines the limits are proved by other means, as said above; the run stops exactly at them (with three lines it is @@N:RUN3@@ and then @@N:NEG3@@: three layers; with two lines @@N:RUN2@@ and then @@N:NEG2@@: two), and that is seen, not explained.\n\n")
span('page/folds.src.md', "At a sixth look it was given the recipe for five lines or more in words, with four worked examples and without Noon's programs:", "Another fresh copy, shown this part on pictures of a phone",
 "At a sixth look it was given the recipe for five lines or more in words, with four worked examples and without Noon's programs: it went through the proof, worked the recipe anew for @@N:SIXTHPAIRS@@ further pairs of a number of lines and a number of layers (@@N:SIXK@@ lines, @@N:SIXH@@ layers), and found in each that the shares are lawful and that the lines are counted alike from both ends, which is what it takes for a network to be built; it built none. Noon's program built networks from the recipe, the largest of @@N:BIG5@@ points for five lines and @@N:BIG5H@@ layers, and checked the filling at every point of them. ")

# ---- the test
patch('page/shot-crosses.js', [
 ("fo.includes('With five lines or more at each point it is otherwise: name any number of layers, and there are finite networks that can be filled in so many (though none in endlessly many)') && fo.includes('With four lines the run is ' + N.RUN4 + ' and then goes below nothing: seven numbers, five layers. With five lines it is ' + N.RUN5 + ' and so on, never below nothing') && N.RUN4 === '1, 1, 1, 2/3, 1/3, 1/9, 0' && fo.includes('take the last one and take away from it the one before it divided by one less than the number of lines (with four lines: divided by three)') && fo.includes('with four worked examples and without Noon\\u2019s programs: it worked the recipe anew for ' + N.SIXTHPAIRS + ' further cases')",
  "fo.includes('With five lines or more at each point it is otherwise. For any number of layers, however large, some finite network can be filled in that many; none can be filled in a pile that never ends') && fo.includes('each new number is the newest one less a part of the one before that: a third of it with four lines, a quarter with five (divide by one less than the number of lines). With four lines: 1 \\u2212 1/3 = 2/3, then 2/3 \\u2212 1/3 = 1/3, and the run is ' + N.RUN4 + ', and then ' + N.NEG4 + '.') && N.RUN4 === '1, 1, 1, 2/3, 1/3, 1/9, 0' && N.NEG4 === '\\u22121/27' && fo.includes('a number may be 0 but not less: seven numbers, five layers') && fo.includes('With five lines the run is ' + N.RUN5 + ' and so on: the top goes up by one and the bottom doubles, so it never reaches 0') && fo.includes('with three lines it is ' + N.RUN3 + ' and then ' + N.NEG3 + ': three layers; with two lines ' + N.RUN2 + ' and then ' + N.NEG2 + ': two') && fo.includes('Noon\\u2019s program built one of ' + N.FIN4BIG + ' points') && fo.includes('with four worked examples and without Noon\\u2019s programs: it went through the proof, worked the recipe anew for ' + N.SIXTHPAIRS + ' further pairs of a number of lines and a number of layers (' + N.SIXK + ' lines, ' + N.SIXH + ' layers)') && fo.includes('it built none. Noon\\u2019s program built networks from the recipe, the largest of ' + N.BIG5 + ' points for five lines and ' + N.BIG5H + ' layers') && fo.includes('At a second look it worked the run of numbers by hand from the page\\u2019s words alone and got the numbers printed')"),
 ("At a fifth look it was given the three tables of numbers for finite networks and not Noon’s programs'", "At a fifth look it was given the three tables of numbers for finite networks with four lines and not Noon’s programs'"),
])

# ---- the broken copies
s = get('page/broken-copies.py'); a = "      ('the recipe is given to four lines', 'With five lines or more at each point it is otherwise', 'With four lines or more at each point it is otherwise'),\n"; b = "      ('the sixth look is given more cases',"
assert s.count(a) == 1 and s.count(b) == 1; i = s.index(a); j = s.index('\n', s.index(b)) + 1
r6 = open(D + 'paper/reader/paper-referee-sixth-report.md', encoding='utf-8').read(); SIX = re.search(r'for (\d+) further pairs \(k, h\)', r6).group(1)
files['page/broken-copies.py'] = s[:i] + a + (
  "      ('a finite network is allowed a pile that never ends', 'none can be filled in a pile that never ends', 'some can be filled in a pile that never ends'),\n"
  "      ('the run for four lines gets a wrong number', 'and the run is 1, 1, 1, 2/3, 1/3, 1/9, 0', 'and the run is 1, 1, 1, 2/3, 1/3, 1/6, 0'),\n"
  "      ('the run for five lines gets a wrong number', '1, 1, 1, 3/4, 4/8, 5/16, 6/32, 7/64 and so on', '1, 1, 1, 3/4, 4/8, 5/16, 6/32, 7/48 and so on'),\n"
  "      ('seven numbers are made to give six layers', 'seven numbers, five layers', 'seven numbers, six layers'),\n"
  "      ('the rule of the run divides by the number of lines', 'a third of it with four lines, a quarter with five (divide by one less than the number of lines)', 'a quarter of it with four lines, a fifth with five (divide by the number of lines)'),\n"
  "      ('the run for three lines is given four layers', 'and then −1/4: three layers', 'and then −1/4: four layers'),\n"
  "      ('the referee is said to have had Noon\\'s programs at its sixth look', 'with four worked examples and without Noon’s programs', 'with four worked examples and with Noon’s programs'),\n"
  "      ('the sixth look is given more cases', 'worked the recipe anew for %s further pairs', 'worked the recipe anew for 91 further pairs'),\n"
  "      ('the referee is said to have built networks', 'it built none', 'it built them all'),\n"
  "      ('the largest network gets more points', 'the largest of 22,288 points', 'the largest of 82,222 points'),\n"
  "      ('the network of four lines and five layers gets fewer points', 'built one of 110 points', 'built one of 101 points'),\n" % SIX) + s[j:]

# ---- the figures
patch('make-numbers.py', [
 ("pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();",
  "_neg = lambda x: str(x).replace('-', '\\u2212')          # the page's figures after the plain reader's second look\n"
  "N['RUN5'] = '1, 1, 1, ' + ', '.join('%d/%d' % (n_, 2 ** (n_ - 1)) for n_ in range(3, 8)); assert all(_F(n_, 2 ** (n_ - 1)) == _run(5, 12)[n_] for n_ in range(1, 12))          # uncancelled: the top goes up by one, the bottom doubles\n"
  "N['NEG4'] = _neg(_run(4, 9)[7]); N['RUN3'] = ', '.join(str(x) for x in _run(3, 6)[:5]); N['NEG3'] = _neg(_run(3, 6)[5]); N['RUN2'] = ', '.join(str(x) for x in _run(2, 5)[:4]); N['NEG2'] = _neg(_run(2, 5)[4])\n"
  "assert (N['RUN4'], N['NEG4'], N['RUN3'], N['NEG3'], N['RUN2'], N['NEG2']) == ('1, 1, 1, 2/3, 1/3, 1/9, 0', '\\u22121/27', '1, 1, 1, 1/2, 0', '\\u22121/4', '1, 1, 1, 0', '\\u22121'), 'the page\\'s words on the runs (seven numbers, five layers; three; two) must be read again'\n"
  "for k_, key_ in ((3, 'RUN3'), (2, 'RUN2')): assert open(D + 'trees/five-%d.out' % k_, encoding='utf-8').read().split('\\n')[0].split('= ')[-1].split()[:len(N[key_].split(', '))] == N[key_].split(', ')\n"
  "g4_ = [n_ for n_, k_, h_ in re.findall(r'a graph on (\\d+) points, every point with (\\d+) different neighbours \\([^)]*\\); its product with a path of (\\d+):', open(D + 'trees/finite-build.out', encoding='utf-8').read()) if (k_, h_) == ('4', '5')]; assert len(g4_) == 1; N['FIN4BIG'] = g4_[0]\n"
  "ps_ = re.search(r'(?m)^- \\*\\*Pairs not among your files:\\*\\* (.+)$', r6).group(1); pr_ = [(int(a_), int(b_)) for a_, b_ in re.findall(r'\\((\\d+),(\\d+)\\)', ps_)]; assert len(pr_) == int(N['SIXTHPAIRS']) == len(set(pr_))\n"
  "W_ = {2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}\n"
  "N['SIXK'] = '%s to %s' % (W_[min(a_ for a_, b_ in pr_)], W_[max(a_ for a_, b_ in pr_)]); N['SIXH'] = '%s to %s' % (W_[min(b_ for a_, b_ in pr_)], W_[max(b_ for a_, b_ in pr_)])\n"
  "N['BIG5'] = format(big_[0], ','); N['BIG5H'] = W_[int(big_[2])]; assert big_[1] == '5'\n"
  "p2_ = open(D + 'reader/plain-reader-fold-second-report.md', encoding='utf-8').read(); assert 'Same as printed. Seven numbers stand before it, so 7 \\u2212 2 = 5 layers.' in p2_ and 'Same as printed. Going on I get 7/64, 1/16, 9/256.' in p2_ and 'Five numbers, so three layers.' in p2_ and 'Four numbers, so two layers.' in p2_\n"
  "pf = open(D + 'reader/plain-reader-fold-report.md', encoding='utf-8').read();"),
])

# ---- what is copied
patch('publish-crosses.py', [
 ("LIST += ['patch-next.py', 'patch-finite.py', 'patch-five.py', 'page/seventh-look-sentence.txt',", "LIST += ['patch-next.py', 'patch-finite.py', 'patch-five.py', 'patch-five-2.py', 'reader/brief-plain-reader-fold-second.md', 'reader/plain-reader-fold-second-report.md', 'page/seventh-look-sentence.txt',"),
 ("'reader/plain-reader-fold-report.md': 'CROSSES-PLAIN-READER-FOLD-REPLY',", "'reader/plain-reader-fold-report.md': 'CROSSES-PLAIN-READER-FOLD-REPLY', 'reader/plain-reader-fold-second-report.md': 'CROSSES-PLAIN-READER-FOLD-SECOND-REPLY',"),
])

for name, s in files.items(): print('%-28s patterns found; %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
