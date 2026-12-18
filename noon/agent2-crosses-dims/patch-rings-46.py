"""patch-rings-46.py [write] : IS 84 A LAW?  (for the eleventh change; found on 17 December 2026, after the tenth change went out)
A sequel to the search of the list with three lines, with a write-up of its own (alike/cayley3/suzuki/README.md):
  - a count (a lemma): in a filled network that comes from a group, the centres of the middle layer, counted in the blocks into which a
    subgroup cuts it, cannot be equally many in every block when the block's size is no multiple of 7; then the small network of the
    blocks has -1 + root 2 and -1 - root 2 among its eigenvalues;
  - none of the 264 connected networks with three lines of the Suzuki group of 29,120 elements can be filled;
  - none from a solvable group whose order 7 divides exactly once; from one whose order 49 divides and 343 does not, only with a
    multiple of 588 points; three known filled networks come from solvable groups;
  - so a network that breaks 84 has a multiple of 343 points or comes from a group that is not solvable, with no 3 in its order.
The second copy of the AI took each part blind and then read the write-up (its sixth, seventh and eighth looks); the page's plain
reader read the paragraphs as text at a twenty-first, a twenty-second and a twenty-third look.
  page/folds.src.md, page/cayley3-paragraphs.txt   five paragraphs (page/suzuki-paragraphs.txt) after the last one on three lines; in
                      "Who checked this" the reader's three looks and the second copy's three (page/plain-reader-suzuki-looks-sentences.txt,
                      page/checker-suzuki-looks-sentence.txt); the sentence on the files names suzuki/
  stops.src.md        (the write-up's section 14) one paragraph after the one on the two lists (suzuki-writeup-paragraph.txt)
  make-numbers.py     the figures SZORD, SZQ, SZN, SZCL, LFD, LFD7, H7N, C6U, H49N, H49S, H49A, H49B, C8U from the print-outs in
                      alike/cayley3/suzuki/ and from the second copy's reports, with asserts
  page/shot-crosses.js, page/broken-copies.py   expectations for the new words; the run of the readers' looks; five broken copies
  publish-crosses.py  this patch, the texts, the three briefs and reports
All patterns are asserted first; files are written at the end, and only with "write"."""
import json, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: re.sub(r'@@N:(\w+)@@', lambda m: "' + N." + m.group(1) + " + '", x.replace("'", '’'))
K = D + 'alike/cayley3/suzuki/'; rd = lambda f: open(f, encoding='utf-8').read()
# ---- what the new words rest on
assert 'passing every test: 0' in rd(K + 'score-sz8.stage4.out') and 'U3    0.60    HELD' in rd(K + 'score-hall49.out') and 'H2    0.70    HELD' in rd(K + 'score-hall7.out') and 'EVERY ROW IS THE SAME' in rd(K + 'hold-checker.out')
assert rd(K + 'derived-series.out').count('THE GROUP IS SOLVABLE') == 3
r6, r7, r8 = (rd(D + 'alike/cayley3/reader/check-B-%s-report.md' % w) for w in ('sixth', 'seventh', 'eighth'))
assert 'CUBIC-CENSUS-CHECK-B-SIXTH' in r6 and '**Verdict: 0 can be filled, 264 cannot, 0 undecided.**' in r6 and 'CUBIC-CENSUS-CHECK-B-SEVENTH' in r7 and 'Nothing I found changes a headline.' in r7 and 'CUBIC-CENSUS-CHECK-B-EIGHTH' in r8 and 'Part one agrees with your print-outs in every figure I can hold' in r8
for w in ('twenty-first', 'twenty-second', 'twenty-third'): assert ('CROSSES-PLAIN-READER-FOLD-%s-REPLY' % w.upper()) in rd(D + 'reader/plain-reader-fold-%s-report.md' % w)
# ---- the texts
P = rd(D + 'page/suzuki-paragraphs.txt').strip().split('\n\n'); LOOKS = rd(D + 'page/plain-reader-suzuki-looks-sentences.txt').strip(); CHK = rd(D + 'page/checker-suzuki-looks-sentence.txt').strip(); WP = rd(D + 'suzuki-writeup-paragraph.txt').strip()
assert len(P) == 5 and P[0].startswith('Must a network of this kind that can be filled have a multiple of 84 points, then?') and P[1].startswith('The tool is a count.') and P[2].startswith('The count also settles many groups of the first sort.') and P[3].startswith('The 49 cannot be left out:') and P[4].startswith('What is left, if these reckonings are right:')
assert '"' not in LOOKS + CHK + WP and '\n' not in LOOKS + CHK + WP and all('\n' not in p for p in P)
END = "must have a multiple of 84 points, Noon does not know. No person has checked any of this."
INS = END + "\n\n" + "\n\n".join(P)
WHO1 = ("These are mended, and nobody has read those paragraphs since. The two lists were each searched a second time", "These are mended, and nobody has read those paragraphs since. " + LOOKS + " The two lists were each searched a second time")
WHO2 = ("and the making with the ring is its own. Nobody has read the fold since.", "and the making with the ring is its own. " + CHK + " Nobody has read the fold since.")
FILES = ("and the second copy's making made again;", "and the second copy's making made again; `suzuki/` has the question of 84, with a write-up of its own (the count, Suzuki's group, the solvable groups);")
patch('page/folds.src.md', [(END, INS), WHO1, WHO2, FILES])
patch('page/cayley3-paragraphs.txt', [(END, INS)])
patch('page/cayley-files-sentence.txt', [FILES])
assert len(files['page/cayley3-paragraphs.txt'].strip().split('\n\n')) == 15
patch('stops.src.md', [("checked the graph on 57,624 vertices from its files; the paper's referee has not read any of this, and no person has.\n", "checked the graph on 57,624 vertices from its files; the paper's referee has not read any of this, and no person has.\n\n" + WP + "\n")])
# ---- the figures
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026 (patch-rings-46.py): is 84 a law? The count on cosets, the Suzuki group, the solvable groups (alike/cayley3/suzuki/)\n"
     "K46_ = D + 'alike/cayley3/suzuki/'; r46_ = lambda f_: open(K46_ + f_, encoding='utf-8').read(); c46_ = lambda x_: '{:,}'.format(int(x_))\n"
     "s46_ = r46_('sets-Sz8.out'); m46_ = re.search(r'Sz8: (\\d+) elements, (\\d+) involutions in 1 classes', s46_); g46_ = re.search(r'in all (\\d+) Cayley graphs with three neighbours', s46_); assert m46_ and g46_ and int(m46_.group(1)) % 14 == 0 and int(m46_.group(1)) % 3 != 0\n"
     "N['SZORD'] = c46_(m46_.group(1)); N['SZQ'] = c46_(int(m46_.group(1)) // 14); N['SZN'] = g46_.group(1); assert ('%s graphs: with -1: ' % g46_.group(1)) in r46_('score-sz8.stage4.out') and 'passing every test: 0' in r46_('score-sz8.stage4.out')\n"
     "hc46_ = r46_('hold-checker.out'); assert 'EVERY ROW IS THE SAME' in hc46_ and 'DIFFERENT' not in hc46_; N['SZCL'] = str(hc46_.count('the same\\n')); assert N['SZCL'] == '30'\n"
     "lf46_ = re.findall(r'different cuts among these: (\\d+), of which (\\d+) with blocks whose size 7 does not divide, the counts uneven in (\\d+) of them', r46_('lemma-on-filled.controls.out') + r46_('lemma-on-filled.beyond.out')); assert len(lf46_) == 17 and all(b_ == c_ for a_, b_, c_ in lf46_)          # 'seventeen networks' in the fold\n"
     "N['LFD'] = str(sum(int(a_) for a_, b_, c_ in lf46_)); N['LFD7'] = str(sum(int(b_) for a_, b_, c_ in lf46_)); assert all(('%d points' % k_) in r46_('lemma-on-filled.beyond.out') for k_ in (26208, 57624, 259308))\n"
     "h7_ = r46_('hall7.out'); a7_ = re.search(r'kind I: (\\d+) choices .*?= 0: (\\d+)', h7_); b7_ = re.search(r'kind II: (\\d+) choices .*?= 0: (\\d+)', h7_); assert a7_.group(2) == b7_.group(2) == '0'; N['H7N'] = str(int(a7_.group(1)) + int(b7_.group(1)))\n"
     "k6_ = open(D + 'alike/cayley3/reader/check-B-sixth-report.md', encoding='utf-8').read(); u6_ = re.search(r'- (\\d+) are left undecided by these means', k6_); n6_ = re.search(r'- ([\\d,]+) sets generated a group of order 14m\\.', k6_); assert u6_ and n6_ and 80000 < int(n6_.group(1).replace(',', '')) < 90000 and '- A filling: 0' not in k6_ and 'No filling found.' in k6_          # 'more than eighty thousand choices' in the fold\n"
     "N['C6U'] = u6_.group(1)\n"
     "t49_ = r46_('hall49.tally.out'); x49_ = re.search(r'in all (\\d+) such cases; with an order that 3 does not divide: (\\d+); on the ring: (\\d+); on the plane: (\\d+)', t49_); o49_ = sorted({int(x_) for x_ in re.findall(r'order (\\d+) \\(3', t49_)}); assert x49_ and x49_.group(2) == '0' and x49_.group(3) == '0' and o49_ == [12, 72]\n"
     "N['H49N'] = c46_(sum(int(x_) for x_ in re.findall(r'(?m)^(?:ring|plane), kind I+: (\\d+) cases', t49_))); N['H49S'] = c46_(x49_.group(1)); N['H49A'] = c46_(49 * o49_[0]); N['H49B'] = c46_(49 * o49_[1]); assert 49 * o49_[0] == 588 == 4 * 3 * 49 == 7 * 84 and n_(N['NB12LOW']) % 588 == 0 and n_(N['NB12LOW']) % 343 != 0\n"
     "k8_ = open(D + 'alike/cayley3/reader/check-B-eighth-report.md', encoding='utf-8').read(); u8_ = re.search(r'- No answer: (\\d+)\\.', k8_); n8_ = re.search(r'- ([\\d,]+) connection sets generated a group of the kind asked', k8_); assert u8_ and n8_ and 27500 < int(n8_.group(1).replace(',', '')) < 28000 and '- A filling: 0.' in k8_          # 'nearly twenty-eight thousand choices' in the fold\n"
     "N['C8U'] = u8_.group(1)\n"
     "ds46_ = r46_('derived-series.out'); assert ds46_.count('THE GROUP IS SOLVABLE') == 3 and all(re.search(r'(?m)^\\S+: %d points; .*THE GROUP IS SOLVABLE$' % k_, ds46_) for k_ in (n_(N['NB12LOW']), n_(N['NBPTS']), n_(N['NB168']))) and all(k_ % 49 == 0 for k_ in (n_(N['NB12LOW']), n_(N['NBPTS']), n_(N['NB168'])))\n"
     "fold46_ = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert 'Must a network of this kind that can be filled have a multiple of 84 points, then?' in fold46_ and 'At a twenty-first, a twenty-second and a twenty-third look' in fold46_ and n_(N['SZORD']) == 14 * n_(N['SZQ'])\n"
     "st46_ = open(D + 'stops.src.md', encoding='utf-8').read(); assert ('none of the %s connected Cayley graphs of degree 3 of the Suzuki group Sz(8)' % N['SZN']) in st46_ and ('has a multiple of %s vertices, if it has one' % N['H49A']) in st46_ and ('(on %s, %s and %s vertices; the census write-up has them)' % (N['NB12LOW'], N['NBPTS'], N['NB168'])) in st46_          # the write-up's paragraph has its figures typed: held here against the print-outs\n")
patch('make-numbers.py', [(JD, L + JD)])
# ---- the page's test: each expectation is a piece of the paragraphs as they stand in the file
PIECES = ["Must a network of this kind that can be filled have a multiple of 84 points, then? 84 is 2 times 2 times 3 times 7.",
          "The smallest group of the second sort is Suzuki's group of @@N:SZORD@@ elements, and @@N:SZORD@@ is 14 times @@N:SZQ@@.",
          "that comes from it: @@N:SZN@@, counting as one those that the group's own symmetries carry onto each other. None of them can be filled, if the tool that follows is right.",
          "Each of the @@N:SZN@@ networks fails the test for some way of cutting it into blocks whose size is no multiple of 7.",
          "cutting them into blocks in @@N:LFD@@ different ways: in each of the @@N:LFD7@@ ways with blocks whose size is no multiple of 7, the counts were unequal and the small network had the two numbers.",
          "came to the same count, @@N:SZN@@, sorted into the same @@N:SZCL@@ classes",
          "the three steps can shuffle seven blocks in at most @@N:H7N@@ ways",
          "So no network with three lines at a point that comes from such a group can be filled.",
          "for all but @@N:C6U@@ of them it showed by means of its own",
          "The 49 cannot be left out: Noon's program worked out, from the files of three networks built above (one of @@N:NB12LOW@@ points, one of @@N:NBPTS@@, and the one of @@N:NB168@@), that the groups they come from are solvable",
          "a network from it that can be filled has a multiple of @@N:H49A@@ = 4 x 3 x 49 points; the network of @@N:NB12LOW@@ points is one.",
          "of the @@N:H49N@@ cases in Noon's list of the ways the three steps can do that, @@N:H49S@@ pass the test, and in each of those the moves make a group of @@N:H49A@@ or @@N:H49B@@ elements",
          "with @@N:C8U@@ left without an answer.",
          "so its number of points would be a multiple of 343.",
          "What is left, if these reckonings are right: a network that breaks 84 must come from a solvable group and have a multiple of 343 points, or come from a group of more than @@N:SZORD@@ elements that has one of Suzuki's groups among its pieces",
          "Whether there is such a network nobody knows: 84 is a pattern that has been neither broken nor proved. No person has read any of this; the second copy of the AI checked each part, first without being told Noon's numbers and then reading Noon's account."]
allp = "\n\n".join(P)
for x in PIECES: assert allp.count(x) == 1, x[:60]
ADD = ("  must(" + " && ".join("fo.includes('" + JS(x) + "')" for x in PIECES)
       + " && Number(N.SZORD.replace(/,/g, '')) === 14 * Number(N.SZQ.replace(/,/g, '')) && Number(N.SZORD.replace(/,/g, '')) % 3 !== 0 && Number(N.H49A) === 4 * 3 * 49 && Number(N.H49B.replace(/,/g, '')) === 72 * 49 && Number(N.NB12LOW.replace(/,/g, '')) % 588 === 0 && Number(N.LFD7) < Number(N.LFD) && !fo.includes('must have a multiple of 49 points, or come'),"
       " 'the fold tells the question of 84: Suzuki\\'s group, the count and on whose word it stands, the solvable groups with one 7 and with two, and what is left');\n")
ANCH = "  must(fo.includes('seven turns, counting the one that moves nothing, and seven flips."
js = get('page/shot-crosses.js'); w1 = "nobody has read those paragraphs since. The two lists were each searched a second time"; assert js.count(w1) == 2 and js.count(ANCH) == 1
js = js.replace(w1, "nobody has read those paragraphs since. " + JS(LOOKS) + " The two lists were each searched a second time")
w2 = "and the making with the ring is its own. Nobody has read the fold since.')"; assert js.count(w2) == 1
js = js.replace(w2, "and the making with the ring is its own. " + JS(CHK) + " Nobody has read the fold since.')").replace(ANCH, ADD + ANCH); files['page/shot-crosses.js'] = js
# ---- broken copies of the built page
bc = get('page/broken-copies.py').split('\n'); kk = [i for i, l in enumerate(bc) if l.startswith("      ('the second copy is said not to have checked the network of 26,208 points', ")]; assert len(kk) == 1
bc[kk[0] + 1:kk[0] + 1] = ["      ('one of the networks of Suzuki\\'s group is said to be fillable', 'None of them can be filled, if the tool that follows is right.', 'One of them can be filled, if the tool that follows is right.'),",
                          "      ('what is left is said with 49 where it must be 343', 'must come from a solvable group and have a multiple of 343 points', 'must come from a solvable group and have a multiple of 49 points'),",
                          "      ('84 is said to be proved', '84 is a pattern that has been neither broken nor proved', '84 is a law that has now been proved'),",
                          "      ('the line that no person has read the paragraphs on 84 is gone', 'No person has read any of this; the second copy of the AI checked each part', 'The second copy of the AI checked each part'),",
                          "      ('the multiple of 588 is said as a multiple of 84', 'has a multiple of 588 = 4 x 3 x 49 points', 'has a multiple of 84 points'),"]
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-45.py', 'page/cayley3-covers-paragraphs.txt',", "'patch-rings-45.py', 'patch-rings-46.py', 'page/suzuki-paragraphs.txt', 'page/plain-reader-suzuki-looks-sentences.txt', 'page/checker-suzuki-looks-sentence.txt', 'suzuki-writeup-paragraph.txt', "
                              "'reader/brief-plain-reader-fold-twenty-first.md', 'reader/plain-reader-fold-twenty-first-report.md', 'reader/brief-plain-reader-fold-twenty-second.md', 'reader/plain-reader-fold-twenty-second-report.md', "
                              "'reader/brief-plain-reader-fold-twenty-third.md', 'reader/plain-reader-fold-twenty-third-report.md', 'page/cayley3-covers-paragraphs.txt',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
