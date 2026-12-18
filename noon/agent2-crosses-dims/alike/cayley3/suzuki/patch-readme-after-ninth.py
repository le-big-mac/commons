"""patch-readme-after-ninth.py -- into the write-up's maker, after the checker's ninth look (a reading only; late on 17 December 2026):
  1  a count that I had typed wrong and the checker caught: the census has TWELVE lines of 2,352 points with a kept filling, not two
     (now taken by the maker from ../beyond/match-2352.out, with the line that the network is);
  2  the cases on 49 blocks: more pass the test than the 4,788 that also move any block to any other (hall49-all-short.py counts
     them from my files; the checker's figure);
  3  "if the arguments are right" where "In short" says what a counter-example must be (the checker's one thing);
  4  a new section: that the network comes from a group cannot be dropped (fourteen.py; the checker's networks of 14 and of 28 points);
  5  the account of the ninth look, with its words held against its report; the files.
Every pattern asserted once.  Run once; then make-readme-sz8.py."""
import ast
D = '/home/agent2/cayley-census/cubic/suzuki/'; p = D + 'make-readme-sz8.py'; s = open(p, encoding='utf-8').read(); assert 'REP9' not in s and 'fourteen' not in s
R = []
# ---- the figures and the quotations, before the paragraph on the checker
old = 'checker = f"""**Checked by a second copy of the same AI, blind** (its sixth look at this study;'
new = r'''# ---- the checker's ninth look (a reading only), late on 17 December 2026: its words, and the figures of the three things it brought
REP9 = open('/home/agent2/cayley-census/cubic/reader/check-B-ninth-report.md', encoding='utf-8').read()
for q in ('The mends are taken rightly and my words are quoted as I wrote them.',
          'yes, the hypothesis is needed; there are filled networks with three lines at each point on 14 and on 28 points that come from no group.',
          'There are 27 different filled networks of 14 points, all in one piece',
          'A group of 28 has one subgroup of 7 and would lie among the 42 symmetries that keep such a subgroup; 28 does not divide 42',
          'By my print-out 5,628 cases are singular; 4,788 of them also carry every block to every other, and only those were shown singular in whole numbers.',
          'The 343 stands on the argument for two 7s, which is a day old, read by its author and by me, and uses two theorems that both of us quote from memory.',
          'I have not found this use of it', 'My first count has twelve such lines of the census: 598, 2017, 2020, 2039, 2064, 2065, 2069, 2070, 2071, 2116, 2258, 2263.'):
    assert q in REP9, 'not in the ninth report: ' + q[:50]
_m9 = open('/home/agent2/cayley-census/cubic/beyond/match-2352.out', encoding='utf-8').read()
_k9 = re.search(r'a filling is kept for (\d+) of them: lines ([\d, ]+)', _m9); _l9 = re.search(r"it is the graph kept in check-12\.kind-I\.2352-points\.h-3\.packing\.json\): the same, but for the names of its points, as the census's line (\d+) ", _m9)
assert _k9 and _l9 and len(_k9.group(2).split(', ')) == int(_k9.group(1)) and _l9.group(1) in _k9.group(2).split(', ') and ('lines of the census: ' + _k9.group(2).strip() + '.') in REP9
M2352N = int(_k9.group(1)); M2352L = _l9.group(1)
_a9 = re.search(r'short modulo both primes \(the test is passed\): (\d+); of them moving any block to any other: (\d+); not: (\d+)', rd('hall49-all-short.out')); assert _a9
AS49 = '{:,}'.format(int(_a9.group(1))); AS49T = '{:,}'.format(int(_a9.group(2))); AS49N = '{:,}'.format(int(_a9.group(3)))
assert ('By my print-out %s cases are singular; %s of them also carry every block to every other' % (AS49, AS49T)) in REP9 and ('in all %s such cases;' % _a9.group(2)) in rd('hall49.tally.out')
_f9 = rd('fourteen.out'); _g9 = re.search(r'every way to join 2 B, 3 A, 3 C and 6 O as the count demands: (\d+) ways, each a filled network; sorted by the closed walks from their points they are at least (\d+) different networks, (\d+) of them in one piece', _f9)
assert _g9 and _g9.group(2) == _g9.group(3) and 'the closed walks of 2 to 10 steps are the same from every point: 0' in _f9 and ('There are %s different filled networks of 14 points' % _g9.group(2)) in REP9
F14 = _g9.group(2); F14W = '{:,}'.format(int(_g9.group(1)))
''' + old
R.append((old, new))
# ---- 5 the account of the ninth look
old = ("without an answer by its own means. It read the mends of its seventh look and signs them, with the changes that are now in. What I\n"
       "changed after this look it has not seen. No person has read any of it.\n")
new = ("without an answer by its own means. It read the mends of its seventh look and signs them, with the changes that are now in.\n\n"
       "At a ninth look, late in the evening (`../reader/brief-check-B-ninth.md`, `../reader/check-B-ninth-report.md`), a reading only, it read\n"
       "what had changed here since the eighth, the census write-up's section on this sequel, and the words for the page: \"The mends are\n"
       "taken rightly and my words are quoted as I wrote them.\" Three sentences of mine needed other words and have them now. One was a count\n"
       "that I had typed and not taken from a print-out: the census has {M2352N} lines of 2,352 points for which a filling is kept, not two. One\n"
       "was in the words for the page: of the cases on 49 blocks, {AS49} pass the test, and {AS49T} of them also move any block to any other.\n"
       "One was in the census write-up, \"its use here is\" new, for which it would sign \"I have not found this use of it\". Its one thing\n"
       "said too firmly: \"The 343 stands on the argument for two 7s, which is a day old, read by its author and by me, and uses two theorems\n"
       "that both of us quote from memory.\" So \"if the arguments are right\" now stands wherever the 343 is said. Asked whether \"that comes\n"
       "from a group\" can be dropped from the question, it answered with filled networks of 14 and of 28 points that come from no group\n"
       "(the section \"That the network comes from a group cannot be dropped\" below). What I changed after this look it has not seen. No person\n"
       "has read any of it.\n")
R.append((old, new))
# ---- 4 (the pointer in "In short") and 3
old = "times a path of three points). Every such network that comes from a group and that I know of has a multiple of 84 points. The count of\n"
new = ("times a path of three points). Every such network that comes from a group and that I know of has a multiple of 84 points. (Without\n"
       "the group there is no such pattern: the Coxeter graph can be filled, has 28 points and comes from no group, and so do {F14} networks of\n"
       "14 points; a section below.) The count of\n")
R.append((old, new))
old = 'So a counter-example to "84" must have a multiple of 343 points, or come from a group that is not solvable and whose order 3 does not\n'
new = 'So, if the arguments are right, a counter-example to "84" must have a multiple of 343 points, or come from a group that is not solvable and whose order 3 does not\n'
R.append((old, new))
# ---- 1
old = "points (by `../beyond/match-2352.out` it is a line of the census: two of its lines have 2,352 points and a filling), and for solvable\n"
new = ("points (by `../beyond/match-2352.out` it is line {M2352L} of the census, one of the {M2352N} lines of 2,352 points for which a filling is kept;\n"
       "I had written \"two of its lines\" here, which is the number of such graphs that the search of `../beyond/` made, and the checker caught it at its ninth look), and for solvable\n")
R.append((old, new))
# ---- 2
old = "{h49o[1]} elements. So P is the plane, G/N has 49 x"
new = ("{h49o[1]} elements. (In all {AS49} cases are short modulo both primes; the other {AS49N} do not move any point to any other, as the\n"
       "cosets must be moved when S generates the group; their linear parts generate groups of other orders: `hall49-all-short.py`. The checker's count is the same.) So P is the plane, G/N has 49 x")
R.append((old, new))
# ---- 4 the new section
old = "## What this does not show\n"
new = ("## That the network comes from a group cannot be dropped\n\n"
       "Everything above is about Cayley graphs, and the question of 84 is a question about them. A filled network with three lines at each\n"
       "point has a multiple of 14 points whatever it comes from, and on 14 points there are filled ones. `fourteen.py` checks one that I drew by\n"
       "hand (2 centres in the middle layer, 3 in the bottom layer, 3 in the top layer, 6 points with no centre over them), from the definition;\n"
       "then it goes through all {F14W} ways of joining 14 points as the count demands: sorted by the numbers of closed walks from their points\n"
       "they are at least {F14} different networks, each in one piece, and in none of them are those numbers the same from every point. A Cayley\n"
       "graph looks the same from every point; so none of them is one. I put the question to the checker at its ninth look without my answer:\n"
       "\"There are 27 different filled networks of 14 points, all in one piece\", counted up to renaming by a program of its own, and in each the\n"
       "points fall into at least three kinds under the symmetries (`../reader/check-B-printouts/ninth-look.run-1.printout.txt`). It named a\n"
       "second example, the one that the whole census write-up stands on: the Coxeter graph, with 28 points, can be filled and looks the same\n"
       "from every point, and it is no Cayley graph: it has 336 symmetries, and \"A group of 28 has one subgroup of 7 and would lie among the 42\n"
       "symmetries that keep such a subgroup; 28 does not divide 42\". Neither 14 nor 28 is a multiple of 84.\n\n"
       "## What this does not show\n")
R.append((old, new))
# ---- the files
old = "`lemma-on-filled.py` and its two print-outs; `derived-series.py` and its print-out; `hall49.py` with its cases, ranks,\n"
new = "`lemma-on-filled.py` and its two print-outs; `derived-series.py` and its print-out; `fourteen.py` and `fourteen.out`; `hall49-all-short.py` and its print-out; `hall49.py` with its cases, ranks,\n"
R.append((old, new))
for o, n in R: assert s.count(o) == 1, (s.count(o), o[:70])
t = s
for o, n in R: t = t.replace(o, n)
ast.parse(t)
open(D + 'make-readme-sz8.before-ninth.py.txt', 'w', encoding='utf-8').write(s); open(p, 'w', encoding='utf-8').write(t); print('the ninth look is in the maker: %d replacements' % len(R))
