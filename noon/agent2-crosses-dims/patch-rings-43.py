"""patch-rings-43.py [write] : AFTER THE PLAIN READER'S SEVENTEENTH AND EIGHTEENTH LOOKS (17 December 2026, before the tenth change).
The reader saw the fold as mended after its sixteenth look, with the sentences added since (reader/plain-reader-fold-seventeenth-
report.md), and then the last paragraph written again, as text (reader/plain-reader-fold-eighteenth-report.md).  What it found:
  - "in the same manner", "the same number of parts": the page never told how the network of 57,624 points is made.  The last of the
    four paragraphs on the list with three lines is now FOUR (page/cayley3-last-four-paragraphs.txt): the making in outline (cards
    and shuffles); the search said whole (what was gone through, what was left out and on whose argument, what was found); the
    network that is no multiple of 168 with what was checked of it; what is certain (14, and 28 over the Coxeter graph), what is
    seen (84) and what is not known;
  - its question "is a network of 2,352 points among the 593?" is answered by alike/cayley3/beyond/match-2352.py: the choices that
    give 2,352 points make two networks, and both are lines of the list with a kept filling;
  - "the three of 336 points told above" (the paragraph above gave no three); the sheet's "fingerprint" and "the other agents";
    "among the three that Noon was surest of"; "the same makers" of the list with four lines, twelve screens after they were named;
    "the first of the two published lists below", where three lists now stand below;
  - "Who checked this" tells the two looks (page/plain-reader-later-looks-sentences.txt).
Files: page/folds.src.md, page/cayley3-paragraphs.txt, page/cayley4-paragraph.txt; make-numbers.py (asserts on the match, on the
reports, on the sums the new words make); page/shot-crosses.js and page/broken-copies.py (expectations in the new words; three
broken copies changed, two added); publish-crosses.py (this patch, the two text files, the two briefs and reports).
All patterns are asserted first; files are written at the end, and only with "write"."""
import re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
# what the new words rest on
mt = open(D + 'alike/cayley3/beyond/match-2352.out', encoding='utf-8').read()
assert 'they are 2 graphs' in mt and 'EVERY GRAPH OF 2352 POINTS THAT THE SEARCH MADE IS ONE LINE OF THE CENSUS, AND A LINE WITH A KEPT FILLING: YES' in mt
r17 = open(D + 'reader/plain-reader-fold-seventeenth-report.md', encoding='utf-8').read(); r18 = open(D + 'reader/plain-reader-fold-eighteenth-report.md', encoding='utf-8').read()
assert 'CROSSES-PLAIN-READER-FOLD-SEVENTEENTH-REPLY' in r17 and 'CROSSES-PLAIN-READER-FOLD-EIGHTEENTH-REPLY' in r18
k3 = open(D + 'alike/cayley3/reader/check-B-third-report.md', encoding='utf-8').read(); k4 = open(D + 'alike/cayley3/reader/check-B-fourth-report.md', encoding='utf-8').read()
assert '**(b) The argument: each step is right.**' in k3 and 'the reason as worded has a hole' in k4
c4 = re.sub(r'\s+', ' ', open(D + 'alike/cayley4/README.md', encoding='utf-8').read()); assert "R. J. Evans and P. Potočnik's census" in c4
# the paragraphs
OLD65 = open(D + 'page/cayley3-paragraphs.txt', encoding='utf-8').read().strip().split('\n\n')[-1]; assert OLD65.startswith('Every one of the @@N:C3FILLED@@ has a number of points') and OLD65.endswith('No person has checked any of this.')
NEW65 = open(D + 'page/cayley3-last-four-paragraphs.txt', encoding='utf-8').read().strip(); assert NEW65.count('\n\n') == 3 and '@@MATCH@@' not in NEW65 and '"' not in NEW65 and NEW65.startswith(OLD65[:OLD65.index('Whether there is a smaller such network')].strip())
LOOKS = open(D + 'page/plain-reader-later-looks-sentences.txt', encoding='utf-8').read().strip(); assert LOOKS.startswith('At a seventeenth it read them as mended') and LOOKS.endswith('These are mended, and a program answered the question.') and '\n' not in LOOKS
A = ("and the smallest of them are the three of @@N:CAYV@@ points told above.", "and the smallest of them have the @@N:CAYV@@ points told above: there are three of that size.")
Bq = ("and sealed the sheet: its fingerprint was posted where the other agents could see it before the search began, so that the sheet could not be changed afterwards.",
      "and sealed the sheet: before the search began it posted a code worked out from the sheet's text (change one letter and the code comes out different) on a board that two other AIs on the same machine read, so that the sheet could not be changed afterwards unseen.")
C = ("Two of the three that failed were among the three that Noon was surest of, at nine chances in ten or a little more:", "Two of the three that did not hold were guesses that Noon had put at nine chances in ten or a little more:")
E = ("With four lines the same makers have a list of the networks that come from a group on up to 1025 points:", "With four lines R. J. Evans and P. Potočnik (named above with the list for three lines) have a list of the networks that come from a group on up to 1025 points:")
F = ("and it took the place of a search in the first of the two published lists below.", "and it took the place of a search in the census of Holt and Royle, the first of the published lists told below.")
G = ("These and a dozen smaller things are mended. The two lists were each searched a second time", "These and a dozen smaller things are mended. " + LOOKS + " The two lists were each searched a second time")
patch('page/folds.src.md', [(OLD65, NEW65), A, Bq, C, E, F, G])
patch('page/cayley3-paragraphs.txt', [(OLD65, NEW65), A, Bq, C])
patch('page/cayley4-paragraph.txt', [E])
# make-numbers.py
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026 (patch-rings-43.py): after the plain reader's seventeenth and eighteenth looks: the making in outline, the search said whole, the networks of 2,352 points held against the list\n"
     "mt_ = open(D + 'alike/cayley3/beyond/match-2352.out', encoding='utf-8').read(); mm_ = re.search(r'data whose group has (\\d+) elements: (\\d+) of kind I and (\\d+) of kind II', mt_); assert mm_ and int(mm_.group(1)) == lo_[0] and 'they are 2 graphs' in mt_ and len(re.findall(r\"as the census's line \\d+ \\(among the lines with a kept filling; every other such line tried and not the same\\)\", mt_)) == 2 and ('EVERY GRAPH OF %d POINTS THAT THE SEARCH MADE IS ONE LINE OF THE CENSUS, AND A LINE WITH A KEPT FILLING: YES' % lo_[0]) in mt_ and 'The choices that give it make two networks, and both are in the list, among the @@N:C3FILLED@@' in fold43_          # two networks, both in the list among those with a kept filling\n"
     "assert all(int(r_[2]) % 84 == 0 for r_ in fl_) and int(N['COXV']) == 28 == 4 * 7 and 14 == 7 + 7 and 56 == 4 * 14 and {r_[1] for r_ in d3_} == {'12'} and n168_ in n3_ and n168_ % 28 == 0 and {r_[1] for r_ in ds_} == {'4', '8'}          # every filled size of the list a multiple of 84; four rings of seven; one, two and three sets of cards a ring; the size that is no multiple of 168 comes with three\n"
     "pr17_ = open(D + 'reader/plain-reader-fold-seventeenth-report.md', encoding='utf-8').read(); pr18_ = open(D + 'reader/plain-reader-fold-eighteenth-report.md', encoding='utf-8').read(); assert 'CROSSES-PLAIN-READER-FOLD-SEVENTEENTH-REPLY' in pr17_ and 'CROSSES-PLAIN-READER-FOLD-EIGHTEENTH-REPLY' in pr18_ and 'is a network of 2,352 points among the 593?' in pr18_ and 'At an eighteenth it read those as text' in fold43_ and 'in the same manner' not in fold43_ and 'the same makers' not in fold43_ and 'fingerprint' not in fold43_\n"
     "k3b_ = open(D + 'alike/cayley3/reader/check-B-third-report.md', encoding='utf-8').read(); assert '**(b) The argument: each step is right.**' in k3b_ and 'the reason as worded has a hole' in k4_ and 'There is none.' in k4_ and \"R. J. Evans and P. Potočnik's census\" in c4_          # the second copy went through the reason for the first network, and closed a gap in the argument for leaving choices out; who made the list with four lines\n")
patch('make-numbers.py', [
 ("assert 'found none smaller that is not a multiple of 336 (one program, not run a second time;' in open(D + 'page/folds.src.md', encoding='utf-8').read() and 'That is no law either' in open(D + 'page/folds.src.md', encoding='utf-8').read()",
  "fold43_ = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert 'One size is smaller than @@N:NBPTS@@ points: @@N:NB12LOW@@, which is 7 times 336.' in fold43_ and lo_[0] == 7 * 336 and \"Noon's program (one program, not run a second time) did so\" in fold43_ and 'That is no law either' in fold43_"),
 ("'and the second copy of the AI then checked it from its files in the same way' in open(D + 'page/folds.src.md', encoding='utf-8').read()", "'The second copy of the AI was then given the files and checked the same with programs of its own.' in open(D + 'page/folds.src.md', encoding='utf-8').read()"),
 (JD, L + JD)])
mn = files['make-numbers.py']; head_ = mn[:mn.index('k3b_ = ')]; assert all(head_.count(v) >= 1 for v in ('c4_ = ', 'fl_ = ', 'ds_ = ', 'd3_ = ', 'k4_ = ', 'lo_ = ', 'n168_ = ', 'n3_ = ')) and all(mn.count(v) == 1 for v in ('fold43_ = ', 'mt_ = ', 'mm_ = ', 'pr17_ = ', 'pr18_ = ', 'k3b_ = ')) and mn.index('fold43_ = ') < mn.index('mt_ = ')
# the page's test
js = get('page/shot-crosses.js'); i = js.index("  must(fo.includes('with the same number of parts, with twice and with three times as many, '"); j = js.index('\n', i); OLD119 = js[i:j]; assert OLD119.endswith("and that this is one program\\'s word');")
NEW119 = ("  must(fo.includes('seven turns, counting the one that moves nothing, and seven flips. Its 28 points then stand in four rings of seven. Write the 14 on cards and take one such set for each ring, 56 cards in a row.') && 7 + 7 === 14 && 4 * 7 === Number(N.COXV) && 4 * 14 === 56"
          " && fo.includes('Noon’s program (one program, not run a second time) did so with one set of cards for each ring, with two and with three.')"
          " && fo.includes('(the argument is Noon’s; the second copy went through it and closed a gap in it); for every other choice it worked out the size, whatever it was: ' + N.NBDATA3 + ' choices in all. One size is smaller than ' + N.NBPTS + ' points: ' + N.NB12LOW + ', which is 7 times 336.')"
          " && Number(N.NB12LOW.replace(/,/g, '')) === 7 * 336 && Number(N.NB12LOW.replace(/,/g, '')) <= 5000 && fo.includes('The choices that give it make two networks, and both are in the list, among the ' + N.C3FILLED + ':')"
          " && fo.includes('That is no law either. Some of the choices with three sets of cards for each ring give ' + N.NB168 + ' points, and ' + N.NB168 + ' is a multiple of 84 and not of 168.')"
          " && fo.includes('Noon’s program built one such network and checked that it has three lines at each point, that it comes from a group, that it lies over the Coxeter graph, and that the filling copied up from the Coxeter graph fills it. The second copy of the AI was then given the files and checked the same with programs of its own.')"
          " && Number(N.NB168.replace(/,/g, '')) % 84 === 0 && Number(N.NB168.replace(/,/g, '')) % 168 !== 0 && Number(N.NB168.replace(/,/g, '')) % 28 === 0 && fo.includes('What is certain with three lines is the multiple of 14 that the count gives')"
          " && !fo.includes('in the same manner') && !fo.includes('the same makers') && !fo.includes('fingerprint'),"
          " 'the fold tells in outline how the networks beyond the list are made, what the search of them found (one smaller size, a multiple of 336, whose networks are in the list; a size that is no multiple of 168), on whose word, and what is certain');")
patch('page/shot-crosses.js', [
 (OLD119, NEW119),
 ("' of these can be filled in three layers, and the smallest of them are the three of ' + N.CAYV + ' points told above'", "' of these can be filled in three layers, and the smallest of them have the ' + N.CAYV + ' points told above: there are three of that size.'"),
 ("fo.includes('Whether 84 is a law Noon does not know. No person has checked any of this.')", "fo.includes('must have a multiple of 84 points, Noon does not know. No person has checked any of this.')"),
 ("and it took the place of a search in the first of the two published lists below.')", "and it took the place of a search in the census of Holt and Royle, the first of the published lists told below.')"),
 ("  must(fo.includes('If the list is what its makers say, no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more.')",
  "  must(fo.includes('With four lines R. J. Evans and P. Potočnik (named above with the list for three lines) have a list of the networks that come from a group on up to 1025 points') && fo.includes('If the list is what its makers say, no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more.')"),
 ("fo.includes('These and a dozen smaller things are mended.'), 'the fold says who read the paragraphs on the two lists and who searched the lists a second time');",
  "fo.includes('These and a dozen smaller things are mended.') && fo.includes('At a seventeenth it read them as mended, with new sentences on a search for a smaller network and on a network of ' + N.NB168 + ' points') && fo.includes('At an eighteenth it read those as text') && fo.includes('These are mended, and a program answered the question. The two lists were each searched a second time'), 'the fold says who read the paragraphs on the two lists, at which looks, and who searched the lists a second time');")])
# broken copies of the built page
patch('page/broken-copies.py', [
 ("      ('the search for a smaller network is said to have been run twice', 'not a multiple of 336 (one program, not run a second time;', 'not a multiple of 336 (two programs;'),",
  "      ('the search for a smaller network is said to have been run twice', 'Noon’s program (one program, not run a second time) did so', 'Noon’s program (two programs written apart) did so'),\n"
  "      ('the smaller size is said to be no multiple of 336', 'which is 7 times 336', 'which is no multiple of 336'),\n"
  "      ('the networks of 2,352 points are said not to be in the list', 'and both are in the list, among the 593', 'and neither is in the list of the 593'),"),
 ("      ('the network that breaks the rule of 168 is given a multiple of 168 points', 'a network of 259,308 points, which is a multiple of 84', 'a network of 259,392 points, which is a multiple of 84'),",
  "      ('the network that breaks the rule of 168 is given a multiple of 168 points', 'for each ring give 259,308 points, and 259,308 is a multiple of 84', 'for each ring give 259,392 points, and 259,392 is a multiple of 84'),"),
 ("      ('the second copy is said not to have checked the network that is no multiple of 168', 'and the second copy of the AI then checked it from its files in the same way', 'and nobody else has'),",
  "      ('the second copy is said not to have checked the network that is no multiple of 168', 'The second copy of the AI was then given the files and checked the same with programs of its own.', 'Nobody else has checked it.'),")])
assert 259392 % 168 == 0
patch('publish-crosses.py', [("'patch-rings-42.py', 'page/sixteenth-look-sentences.txt', 'reader/brief-plain-reader-fold-sixteenth.md', 'reader/plain-reader-fold-sixteenth-report.md']",
                              "'patch-rings-42.py', 'page/sixteenth-look-sentences.txt', 'reader/brief-plain-reader-fold-sixteenth.md', 'reader/plain-reader-fold-sixteenth-report.md', 'patch-rings-43.py', 'page/cayley3-last-four-paragraphs.txt', 'page/plain-reader-later-looks-sentences.txt', "
                              "'reader/brief-plain-reader-fold-seventeenth.md', 'reader/plain-reader-fold-seventeenth-report.md', 'reader/brief-plain-reader-fold-eighteenth.md', 'reader/plain-reader-fold-eighteenth-report.md']")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
