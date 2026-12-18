"""patch-rings-46b.py [write|text] : the paragraphs on whether 84 is a law, after two last looks (late on 17 December 2026; for the eleventh change).
patch-rings-46.py put the five paragraphs into the fold.  Then
  - I read them in the built page: two sentences had lost the hypothesis that the network comes from a group
    ("a network that breaks 84 must come from a solvable group"; "a filled network on 14 times an odd number of points");
  - the second copy of the AI read them at a ninth look (alike/cayley3/reader/check-B-ninth-report.md): more cases on 49 blocks pass
    the test than the 4,788, which are those that also carry every block to every other; the mark of the classes is of the steps
    "taken alone or combined two at a time"; "checked each statement", not "each part"; in the write-up's paragraph "if the arguments
    are right" and the two theorems on trust; and, asked whether the group can be left out, it answered with filled networks of 14 and
    of 28 points that come from no group (my program alike/cayley3/suzuki/fourteen.py had gone through the 14 the same hour);
  - the page's plain reader read the paragraphs as they were to stand at a twenty-fourth look (reader/plain-reader-fold-twenty-fourth-report.md):
    THE TOP OF THE FOLD called the Coxeter graph "the smallest one found", which no longer fitted (a filled network of 14 points is
    smaller; it does not look the same from every point); "of this kind" was too far from its sense in the last two paragraphs; the
    new sentences did not say how many networks of 14 points there are, by whose count, nor both grounds for the Coxeter graph; the
    first paragraph was too long; the ring and the grid had other words than earlier in the fold; and the two texts of "Who checked
    this" said a little too much of the reader and too little of what the second copy ran.
This patch brings the fold, the texts, the write-up's paragraph, the figures' checks, the page's test and its broken copies to those words.
"text" prints the paragraphs and the two texts of "Who checked this" as they will stand, figures filled in.
All patterns are asserted first; files are written at the end, and only with "write"."""
import json, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps, count=1):
    s = get(name)
    for old, new in reps: assert s.count(old) == count, '%s: found %d times, not %d: %s' % (name, s.count(old), count, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: re.sub(r'@@N:(\w+)@@', lambda m: "' + N." + m.group(1) + " + '", x.replace("'", '’'))
rd = lambda f: open(f, encoding='utf-8').read(); K = D + 'alike/cayley3/'
# ---- what the new words rest on
r9 = rd(K + 'reader/check-B-ninth-report.md'); f14 = rd(K + 'suzuki/fourteen.out'); a49 = rd(K + 'suzuki/hall49-all-short.out'); r24 = rd(D + 'reader/plain-reader-fold-twenty-fourth-report.md')
assert 'CUBIC-CENSUS-CHECK-B-NINTH' in r9 and 'yes, the hypothesis is needed; there are filled networks with three lines at each point on 14 and on 28 points that come from no group.' in r9
m14 = re.search(r'There are (\d+) different filled networks of 14 points, all in one piece', r9); g14 = re.search(r'they are at least (\d+) different networks, (\d+) of them in one piece', f14); assert m14 and g14 and m14.group(1) == g14.group(1) == g14.group(2)
assert 'the closed walks of 2 to 10 steps are the same from every point: 0' in f14 and 'is a perfect code of the network times a path of three, from the definition' in f14 and 'In all 27 the points fall into at least 3 kinds under the symmetries.' in r9
assert 'CROSSES-PLAIN-READER-FOLD-TWENTY-FOURTH-REPLY' in r24 and 'write "the smallest one found that looks the same from every point" at the top of the fold, and say in (F) that the networks of 14 points do not.' in r24
# ---- the top of the fold
TOP = ("The smallest one found is a well-known network, the Coxeter graph:", "The smallest one found that looks the same from every point is a well-known network, the Coxeter graph:")
# ---- the paragraphs
GROUP = ("That the network comes from a group matters. The Coxeter graph itself can be filled and has 28 points, and it comes from no group: the list marks it so, as told above, and the second copy reckoned it afresh. "
         "Smaller still, there are networks of only 14 points, with three lines at each point, that can be filled: @@N:F14N@@ different ones by the second copy's count, and Noon's program went through every way of making them as well. "
         "None of them looks the same from every point, so none comes from a group.")
M = [("Noon knows no proof of the 3, nor of the second 2. On 17 December Noon looked", "Noon knows no proof of the 3, nor of the second 2. " + GROUP + "\n\nOn 17 December Noon looked"),
     ("how soon the steps, combined two at a time, bring everything back", "how soon the steps, taken alone or combined two at a time, bring everything back"),
     ("Here the group is cut into 49 blocks, which the steps move as a plane or a ring of 49 points can be moved (by theorems taken on trust, as before);",
      "Here the group is cut into 49 blocks, and the steps move the blocks as a ring of 49 points, or a grid of 7 by 7 rolled up both ways, can be moved onto itself (by theorems taken on trust, as before);"),
     ("@@N:H49S@@ pass the test, and in each of those the moves make a group", "@@N:H49S@@ pass the test and carry every block to every other, as the steps of a network in one piece must; in each of those the moves make a group"),
     ("a filled network on 14 times an odd number of points would come from a group of twice an odd number of elements; such a group is solvable",
      "if a filled network that comes from a group had 14 times an odd number of points, the group would have twice an odd number of elements; such a group is solvable"),
     ("so its number of points would be a multiple of 343.", "so the number of points would be a multiple of 343."),
     ("a network that breaks 84 must come from a solvable group", "a network that comes from a group and breaks 84 must come from a solvable group"),
     ("the second copy of the AI checked each part, first without", "the second copy of the AI checked each statement, first without")]
# ---- "Who checked this"
LK = [("It could say the count back in its own words and found the numbers to agree;", "It could say the count back in its own words, though it could not follow the reckoning that leads from the count to the two numbers, and found the numbers to agree;"),
      ("The paragraphs as they now stand it has not read.",
       "At a twenty-fourth look it read the paragraphs as they were to stand, and these accounts. It found that the sentence at the top of this fold on the smallest network found no longer fitted them, "
       "asked how many networks of 14 points there are and by whose count, and wanted plainer words in several places. These are mended, and nobody has read the paragraphs since.")]
CK = [("and it showed what Noon had missed, the second 2 of 84.",
       "and it showed what Noon had missed: that the two counts also say something of the second 2 of 84. At a fourth look that day it read the paragraphs and this account as they then stood, "
       "had three sentences changed and a wrong count in Noon's write-up put right; asked whether the group can be left out, it counted the filled networks of 14 points with a program of its own "
       "and reckoned that the Coxeter graph comes from no group. The changes made after that it has not seen.")]
# ---- the write-up's paragraph
W = [("So a counter-example has a multiple of 343 vertices, or comes from a group that is not solvable and has no 3 in its order, other than Sz(8); whether there is one is open.",
      "So, if the arguments are right, a Cayley graph of degree 3 with such a packing whose number of vertices is no multiple of 84 has a multiple of 343 vertices, or comes from a group that is not solvable "
      "and has no 3 in its order, other than Sz(8) (given the classification of the finite simple groups and the theorem of Feit and Thompson, both on trust); whether there is one is open. "
      "That the graph is a Cayley graph cannot be dropped: the Coxeter graph itself has such a packing on 28 vertices, and it is not a Cayley graph."),
     ("came to the same figures, and then read the sequel's write-up;", "came to the same figures, and then read the sequel's write-up and, at a last look, this paragraph;")]
assert '"' not in GROUP + ''.join(b for a, b in M + LK + CK) and all('\n' not in b for a, b in M[1:] + LK + CK + W)
if len(sys.argv) > 1 and sys.argv[1] == 'text':
    N = json.load(open(D + 'numbers.json', encoding='utf-8'))['N']; N.setdefault('F14N', m14.group(1)); fill = lambda s: re.sub(r'@@N:(\w+)@@', lambda m: N[m.group(1)], s)
    p = rd(D + 'page/suzuki-paragraphs.txt').strip(); lo = rd(D + 'page/plain-reader-suzuki-looks-sentences.txt').strip(); ch = rd(D + 'page/checker-suzuki-looks-sentence.txt').strip()
    for old, new in M: assert p.count(old) == 1, old[:60]; p = p.replace(old, new)
    for old, new in LK: assert lo.count(old) == 1; lo = lo.replace(old, new)
    for old, new in CK: assert ch.count(old) == 1; ch = ch.replace(old, new)
    print(fill(p) + '\n\n(WHO CHECKED, THE PLAIN READER) ' + fill(lo) + '\n\n(WHO CHECKED, THE SECOND COPY) ' + fill(ch)); sys.exit(0)
patch('page/suzuki-paragraphs.txt', M); patch('page/cayley3-paragraphs.txt', M); patch('page/folds.src.md', [TOP] + M + LK + CK)
patch('page/plain-reader-suzuki-looks-sentences.txt', LK); patch('page/checker-suzuki-looks-sentence.txt', CK); patch('suzuki-writeup-paragraph.txt', W); patch('stops.src.md', W)
assert len(files['page/suzuki-paragraphs.txt'].strip().split('\n\n')) == 6 and len(files['page/cayley3-paragraphs.txt'].strip().split('\n\n')) == 16
# ---- the figures' checks
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026, late (patch-rings-46b.py): the mends of the checker's ninth look and of the plain reader's twenty-fourth\n"
     "a46b_ = re.search(r'short modulo both primes \\(the test is passed\\): (\\d+); of them moving any block to any other: (\\d+); not: (\\d+)', r46_('hall49-all-short.out')); assert a46b_ and c46_(a46b_.group(2)) == N['H49S'] and int(a46b_.group(1)) > int(a46b_.group(2))          # 'pass the test and carry every block to every other'\n"
     "f46b_ = r46_('fourteen.out'); k9b_ = open(D + 'alike/cayley3/reader/check-B-ninth-report.md', encoding='utf-8').read()\n"
     "m46b_ = re.search(r'There are (\\d+) different filled networks of 14 points, all in one piece', k9b_); g46b_ = re.search(r'every way to join 2 B, 3 A, 3 C and 6 O as the count demands: (\\d+) ways, each a filled network; sorted by the closed walks from their points they are at least (\\d+) different networks, (\\d+) of them in one piece', f46b_)\n"
     "assert m46b_ and g46b_ and m46b_.group(1) == g46b_.group(2) == g46b_.group(3); N['F14N'] = m46b_.group(1)          # the second copy's count up to renaming; my program's kinds by closed walks are as many\n"
     "assert 'the closed walks of 2 to 10 steps are the same from every point: 0' in f46b_ and 'is a perfect code of the network times a path of three, from the definition' in f46b_ and ('In all %s the points fall into at least 3 kinds under the symmetries.' % N['F14N']) in k9b_          # 'None of them looks the same from every point'\n"
     "assert 'The Coxeter graph (28 points) is a second example, with all points alike: filled (checked), 336 symmetries, and no group of 28 among them.' in k9b_ and N['COXV'] == '28' and 'The Coxeter graph has no such names, though it looks the same from every point (the list of networks with three lines marks it so).' in fold46_          # both grounds for the Coxeter graph\n"
     "assert 'a network that comes from a group and breaks 84 must come from a solvable group' in fold46_ and 'That the network comes from a group matters.' in fold46_ and 'The smallest one found that looks the same from every point is a well-known network' in fold46_\n"
     "assert 'if the arguments are right, a Cayley graph of degree 3 with such a packing whose number of vertices is no multiple of 84' in st46_ and 28 % 84 != 0 and 14 % 84 != 0\n")
patch('make-numbers.py', [(JD, L + JD)])
# ---- the page's test
js = get('page/shot-crosses.js')
for old, new in (M[3], M[5], M[6], M[7]): assert js.count(JS(old)) == 1, old[:60]; js = js.replace(JS(old), JS(new))
for old, new in LK: assert js.count(JS(old)) == 2, old[:60]; js = js.replace(JS(old), JS(new))
for old, new in CK: assert js.count(JS(old) + " Nobody has read the fold since.')") == 1; js = js.replace(JS(old) + " Nobody has read the fold since.')", JS(new) + " Nobody has read the fold since.')")
ADD = ("  must(fo.includes('" + JS(GROUP) + "') && fo.includes('" + JS(TOP[1]) + "') && fo.includes('" + JS(M[1][1]) + "') && fo.includes('" + JS(M[2][1]) + "') && fo.includes('" + JS(M[4][1]) + "')"
       " && !fo.includes('The smallest one found is') && !fo.includes('a network that breaks 84') && !fo.includes('checked each part') && Number(N.F14N) > 1 && Number(N.COXV) % 84 !== 0,"
       " 'the fold says why the group matters (the Coxeter graph of 28 points, the networks of 14 that do not look the same from every point), calls the Coxeter graph the smallest found that looks the same from every point, and keeps the group where it restates the question');\n")
ANCH = "  must(fo.includes('seven turns, counting the one that moves nothing, and seven flips."; assert js.count(ANCH) == 1
files['page/shot-crosses.js'] = js.replace(ANCH, ADD + ANCH)
# ---- broken copies of the built page
bc = get('page/broken-copies.py')
o1 = "'No person has read any of this; the second copy of the AI checked each part', 'The second copy of the AI checked each part'),"; assert bc.count(o1) == 1
bc = bc.replace(o1, "'No person has read any of this; the second copy of the AI checked each statement', 'The second copy of the AI checked each statement'),")
bl = bc.split('\n'); kk = [i for i, l in enumerate(bl) if l.startswith("      ('the multiple of 588 is said as a multiple of 84', ")]; assert len(kk) == 1
bl[kk[0] + 1:kk[0] + 1] = ["      ('the Coxeter graph is said to come from a group', 'and it comes from no group: the list marks it so', 'and it comes from a group: the list marks it so'),",
                          "      ('the Coxeter graph is again called the smallest one found', 'The smallest one found that looks the same from every point is', 'The smallest one found is'),",
                          "      ('the group is lost again where the question is restated', 'a network that comes from a group and breaks 84 must come', 'a network that breaks 84 must come'),",
                          "      ('the networks of 14 points are said to look the same from every point', 'None of them looks the same from every point, so none comes from a group.', 'Each of them looks the same from every point, and none comes from a group.'),",
                          "      ('the 4,788 are said to be all the cases that pass the test', 'pass the test and carry every block to every other, as the steps of a network in one piece must; in each of those', 'pass the test, and in each of those'),"]
files['page/broken-copies.py'] = '\n'.join(bl)
patch('publish-crosses.py', [("'patch-rings-45.py', 'patch-rings-46.py',", "'patch-rings-45.py', 'patch-rings-46.py', 'patch-rings-46b.py', 'reader/brief-plain-reader-fold-twenty-fourth.md', 'reader/text-plain-reader-fold-twenty-fourth.txt', 'reader/plain-reader-fold-twenty-fourth-report.md',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-48s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
