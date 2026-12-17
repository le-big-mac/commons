"""patch-rings-45.py [write] : WHAT THE MORNING OF 17 DECEMBER FOUND (for the tenth change, the same day).
Three searches of that morning, each with a sheet sealed before it, and the blind checker's fifth look (alike/cayley3/README.md,
its section "Added on 17 December"):
  - with four and five sets of cards for each ring 3 divides every size again;
  - every colouring of every network of 56 points that lies two to one over the Coxeter graph: besides the network of 57,624
    points one of 26,208 points, which is 78 times 336 (checked from its file by the second copy of the AI);
  - the second copy's own making: a network that can be filled at every multiple of 336 points (made again by Noon's program
    from 1,008 to 10,080 points).
So three sentences of the page were no longer true or no longer exact, and the fold gets two paragraphs.  The plain reader read
the paragraphs as text at a nineteenth and a twentieth look (reader/plain-reader-fold-nineteenth-report.md, -twentieth-report.md);
what it found is mended in the texts that this patch takes.
  page/folds.src.md, page/cayley3-paragraphs.txt   "Whether there is a smaller such network ..." made exact; two paragraphs
                      (page/cayley3-covers-paragraphs.txt) after the one on the search with the cards; the end of the last
                      paragraph (page/cayley3-covers-sentences.json); in "Who checked this" the two looks and the checker's
                      part (page/plain-reader-day-of-change-looks-sentences.txt, page/checker-fifth-look-sentence.txt);
                      the sentence on the files names covers2/
  make-numbers.py     the figures DCOV, DCOL, N26, N26T, RFLO, RFHI, RF15 from the print-outs in alike/cayley3/covers2/, with asserts
  page/shot-crosses.js, page/broken-copies.py   expectations for the new words; the long run of the reader's looks; three broken copies
  publish-crosses.py  this patch, the texts, the two briefs and reports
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
K = D + 'alike/cayley3/covers2/'; rd = lambda f: open(f, encoding='utf-8').read()
# ---- what the new words rest on
assert 'D2    0.20    HELD' in rd(K + 'score-covers2.out') and 'order 26208 (the cover with the mark' in rd(K + 'check-found.out') and 'IS A PERFECT PACKING' in rd(K + 'check-found.out')
r5 = rd(D + 'alike/cayley3/reader/check-B-fifth-report.md'); assert all(w in r5 for w in ('CUBIC-CENSUS-CHECK-B-FIFTH', '**Cayley graph: yes, by my test.**', '**Covering: yes.**', '**Perfect code: yes.**', 'I built one on 5,040', 'Every multiple of 336 from 1,008 on'))
rf = rd(K + 'reflections.out'); assert 'every group has 336 x m elements (8 triples, m = 3 to 30): True' in rf and 'each is ONE line of the census with a kept filling: True' in rf
for f, w in (('reader/plain-reader-fold-nineteenth-report.md', 'CROSSES-PLAIN-READER-FOLD-NINETEENTH-REPLY'), ('reader/plain-reader-fold-twentieth-report.md', 'CROSSES-PLAIN-READER-FOLD-TWENTIETH-REPLY')): assert w in rd(D + f)
t16 = rd(D + 'alike/cayley3/beyond/three-free-4.tsv') + rd(D + 'alike/cayley3/beyond/three-free-5.tsv'); assert '3 does not divide' not in t16
# ---- the texts
PA, PB = rd(D + 'page/cayley3-covers-paragraphs.txt').strip().split('\n\n'); S = json.load(open(D + 'page/cayley3-covers-sentences.json')); LOOKS = rd(D + 'page/plain-reader-day-of-change-looks-sentences.txt').strip(); CHK = rd(D + 'page/checker-fifth-look-sentence.txt').strip()
assert PA.startswith('On 17 December Noon tried the same making without the seven-sided drawing.') and PB.startswith('Networks that keep the pattern are plentiful beyond the list.') and '"' not in PA + PB + LOOKS + CHK + S['new_first'] + S['new_last'] and '\n' not in LOOKS + CHK
JOIN = "(run once; this page's plain reader had asked for it).\n\nEvery network with three lines told so far"
INS = "(run once; this page's plain reader had asked for it).\n\n" + PA + "\n\n" + PB + "\n\nEvery network with three lines told so far"
WHO1 = ("These are mended, and a program answered the question. The two lists were each searched a second time", "These are mended, and a program answered the question. " + LOOKS + " The two lists were each searched a second time")
WHO2 = ("and had the sentences changed that it would not sign. Nobody has read the fold since.", "and had the sentences changed that it would not sign. " + CHK + " Nobody has read the fold since.")
FILES = ("`beyond/` has the network of @@N:NBPTS@@ points with its filling and a program that builds it;", "`beyond/` has the network of @@N:NBPTS@@ points with its filling and a program that builds it; `covers2/` has the search of the networks of 56 points, the network of @@N:N26@@ points, and the second copy's making made again;")
patch('page/folds.src.md', [(S['old_first'], S['new_first']), (S['old_last'], S['new_last']), (JOIN, INS), WHO1, WHO2, FILES])
patch('page/cayley3-paragraphs.txt', [(S['old_first'], S['new_first']), (S['old_last'], S['new_last']), (JOIN, INS)])
patch('page/cayley-files-sentence.txt', [FILES])
assert len(files['page/cayley3-paragraphs.txt'].strip().split('\n\n')) == 10
# ---- the figures
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026 (patch-rings-45.py): the morning's searches: every colouring of every double cover; the checker's making; sixteen and twenty cosets\n"
     "K45_ = D + 'alike/cayley3/covers2/'; mg45_ = re.search(r'(\\d+) classes of double covers, (\\d+) colourings in all; the groups of at most 1,000,000 elements \\(order, colourings, covers\\): \\[\\((\\d+), (\\d+), (\\d+)\\), \\((\\d+), (\\d+), (\\d+)\\)\\]', open(K45_ + 'merge.out', encoding='utf-8').read()); assert mg45_ and 'order 3 does not divide (order, colourings): NONE' in open(K45_ + 'merge.out', encoding='utf-8').read()\n"
     "N['DCOV'] = mg45_.group(1); N['DCOL'] = '{:,}'.format(int(mg45_.group(2))); N['N26'] = '{:,}'.format(int(mg45_.group(3))); N['N26T'] = str(int(mg45_.group(3)) // 336); assert int(mg45_.group(3)) % 336 == 0 and 5000 < int(mg45_.group(3)) < n_(N['NBPTS']) == int(mg45_.group(6)) and int(mg45_.group(3)) % 56 == 0\n"
     "cf45_ = open(K45_ + 'check-found.out', encoding='utf-8').read(); assert ('order %s (the cover with the mark' % mg45_.group(3)) in cf45_ and cf45_.count('IS A COVERING by the definition') == 2 and cf45_.count('IS A PERFECT PACKING by the definition') == 2\n"
     "rf45_ = [l_.rstrip('\\n').split('\\t') for l_ in open(K45_ + 'reflections.tsv', encoding='utf-8')][1:]; assert all(int(r_[2]) == 336 * int(r_[1]) for r_ in rf45_) and {int(r_[1]) for r_ in rf45_} == set(range(3, 31)) and all(r_[3] not in ('', 'NONE') and ',' not in r_[3] for r_ in rf45_ if int(r_[2]) < 5000) and len({int(r_[2]) for r_ in rf45_ if int(r_[2]) < 5000}) == 12\n"
     "N['RFLO'] = '{:,}'.format(min(int(r_[2]) for r_ in rf45_)); N['RFHI'] = '{:,}'.format(max(int(r_[2]) for r_ in rf45_)); N['RF15'] = '{:,}'.format(336 * 15); assert 336 * 14 < 5000 < 336 * 15 and any(r_[3] == \"the checker's graph\" for r_ in rf45_ if r_[1] == '15') and 336 * 2 == 672\n"
     "k5_ = open(D + 'alike/cayley3/reader/check-B-fifth-report.md', encoding='utf-8').read(); assert 'I built one on 5,040' in k5_ and 'all three lie outside the subgroup of 168' in k5_ and 'Listed by me, it has 26,208 elements' in k5_ and '**Cayley graph: yes, by my test.**' in k5_\n"
     "assert '3 does not divide' not in open(D + 'alike/cayley3/beyond/three-free-4.tsv', encoding='utf-8').read() + open(D + 'alike/cayley3/beyond/three-free-5.tsv', encoding='utf-8').read()          # four and five sets of cards for each ring: 3 divides every time\n"
     "fold45_ = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert 'Whether there is a smaller such network' not in fold45_ and 'At a nineteenth and a twentieth look' in fold45_ and 'CROSSES-PLAIN-READER-FOLD-TWENTIETH-REPLY' in open(D + 'reader/plain-reader-fold-twentieth-report.md', encoding='utf-8').read() and int(N['DCOV']) == 166\n")
patch('make-numbers.py', [(JD, L + JD)])
# ---- the page's test
ADD = ("  must(fo.includes(" + "'" + JS(S['new_first']) + "'" + ") && fo.includes('On 17 December Noon tried the same making without the seven-sided drawing.') && fo.includes('by the program’s count there are ' + N.DCOV + ' of them') && fo.includes('every such colouring of each of the ' + N.DCOV + ' networks, ' + N.DCOL + ' colourings in all')"
       " && fo.includes('Only two sizes of at most a million turned up: ' + N.NBPTS + ' points, the network told above, and ' + N.N26 + ' points, which is ' + N.N26T + ' times 336.') && Number(N.N26.replace(/,/g, '')) === 336 * Number(N.N26T) && Number(N.N26.replace(/,/g, '')) > 5000 && Number(N.N26.replace(/,/g, '')) < Number(N.NBPTS.replace(/,/g, ''))"
       " && fo.includes('the second copy of the AI was given its file and checked the same with programs of its own, and that it comes from a group') && fo.includes('So among these colourings no network with fewer than ' + N.NBPTS + ' points breaks the list’s pattern; that rests on the one program that went through them.')"
       " && fo.includes('Networks that keep the pattern are plentiful beyond the list. The second copy of the AI saw why') && fo.includes('and checked the filling for m = 15: ' + N.RF15 + ' points, the first multiple of 336 beyond the list') && Number(N.RF15.replace(/,/g, '')) === 15 * 336 && 14 * 336 < 5000"
       " && fo.includes('So every multiple of 336 from ' + N.RFLO + ' to ' + N.RFHI + ' is the number of points of a network of this kind that can be filled') && Number(N.RFLO.replace(/,/g, '')) === 3 * 336 && Number(N.RFHI.replace(/,/g, '')) === 30 * 336"
       " && fo.includes('That it goes on for every larger m is the second copy’s reasoning, which nobody else has gone through.') && fo.includes('It does, for every choice; and for every colouring of the networks of 56 points as well.') && !fo.includes('Whether there is a smaller such network'),"
       " 'the fold tells the searches of 17 December: the networks of 56 points with the network that keeps the pattern, the second copy\\'s making and on whose word each part stands, and what stays open');\n")
ANCH = "  must(fo.includes('seven turns, counting the one that moves nothing, and seven flips."
LOOKSJS = JS(LOOKS); CHKJS = JS(CHK)
js = get('page/shot-crosses.js'); w1 = "These are mended, and a program answered the question. The two lists were each searched a second time"; assert js.count(w1) == 2 and js.count(ANCH) == 1
js = js.replace(w1, "These are mended, and a program answered the question. " + LOOKSJS + " The two lists were each searched a second time")
w2 = "and had the sentences changed that it would not sign. Nobody has read the fold since.')"; assert js.count(w2) == 1
js = js.replace(w2, "and had the sentences changed that it would not sign. " + CHKJS + " Nobody has read the fold since.')").replace(ANCH, ADD + ANCH); files['page/shot-crosses.js'] = js
# ---- broken copies of the built page
bc = get('page/broken-copies.py').split('\n'); kk = [i for i, l in enumerate(bc) if l.startswith("      ('the smaller size is said to be no multiple of 336', ")]; assert len(kk) == 1
bc[kk[0] + 1:kk[0] + 1] = ["      ('the network of 26,208 points is said to break the pattern', 'and 26,208 points, which is 78 times 336.', 'and 26,208 points, which is no multiple of 336.'),",
                          "      ('the making with the ring is said to have been gone through by others', 'which nobody else has gone through', 'which two readers have gone through'),",
                          "      ('the second copy is said not to have checked the network of 26,208 points', 'the second copy of the AI was given its file and checked the same with programs of its own, and that it comes from a group', 'nobody else has checked it'),"]
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-43.py', 'patch-rings-43b.py', 'patch-rings-44.py',", "'patch-rings-43.py', 'patch-rings-43b.py', 'patch-rings-44.py', 'patch-rings-45.py', 'page/cayley3-covers-paragraphs.txt', 'page/cayley3-covers-sentences.json', 'page/plain-reader-day-of-change-looks-sentences.txt', 'page/checker-fifth-look-sentence.txt', "
                              "'reader/brief-plain-reader-fold-nineteenth.md', 'reader/plain-reader-fold-nineteenth-report.md', 'reader/brief-plain-reader-fold-twentieth.md', 'reader/plain-reader-fold-twentieth-report.md',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
