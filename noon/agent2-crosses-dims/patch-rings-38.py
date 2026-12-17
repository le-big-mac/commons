"""patch-rings-38.py [write] : THE TENTH CHANGE (17 December 2026): TWO PUBLISHED LISTS OF NETWORKS THAT COME FROM A GROUP, searched
on 15 and 16 December, the rest of the first list, and a network beyond the lists that shows their pattern to be no law.
  alike/cayley4/   the search of the list with four lines to 1025 points (made by ~/cayley-census/make-public4.py)
  alike/cayley3/   the search of the list with three lines to 5000 points, one filling for each filled network, the blind
                   recount's three looks, and the network of 57,624 points (made by ~/cayley-census/cubic/make-public.py)
                   Both folders are copied here WHOLE with "write", in place of what stood there.
  page/folds.src.md   fold f-other: the sentence "searched it as far as ... and no further" is no longer so and is changed; five
                      paragraphs after it (page/cayley3-paragraphs.txt); one paragraph after "... the first size not settled."
                      (page/cayley4-paragraph.txt); fold f-files: a sentence on the two folders (page/cayley-files-sentence.txt)
  make-numbers.py     the page's new figures, each read from a file of the two folders and held against a second place
  page/shot-crosses.js, page/broken-copies.py   the page's test asks for the new sentences with their conditions; ten broken copies
  stops.src.md        (the write-up's section 14) a loose phrase mended ("for h <= 6 that is always so" needs two neighbours or
                      more at every point: the checker of the first list found it with two points joined), and a paragraph on
                      the two lists that points to the two folders
  publish-crosses.py  the two folders (every file of them, by a walk), the three texts and this patch into its lists
The paper is not changed.  Every figure below is read from the two folders' write-ups (themselves made by programs from the
print-outs); none is typed.  All patterns are asserted first; files are written at the end, and only with "write"."""
import lzma, os, re, shutil, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
# ---- the two folders as made, and their figures
S3 = '/home/agent2/cayley-census/cubic-public/'; S4 = '/home/agent2/cayley-census/quartic-public/'
r3 = open(S3 + 'README.md', encoding='utf-8').read(); r4 = re.sub(r'\s+', ' ', open(S4 + 'README.md', encoding='utf-8').read())
assert 'this is its folder `alike/cayley3/`' in r3 and 'this is its folder `alike/cayley4/`' in r4 and 'DRAFT' not in r3 and os.path.getmtime(S3 + 'README.md') >= os.path.getmtime('/home/agent2/cayley-census/cubic/README.public.md')
num = lambda x: int(x.replace(',', ''))
m = re.search(r'on up to 5000 vertices: ([\d,]+) graphs\..*?a multiple of 14: ([\d,]+) graphs in 357 files', r3, re.S); assert m; C3ALL, C3AT = m.groups()
m = re.search(r'\*\*(\d+) of them can be filled; every filling is checked from the definition\.\*\* (\d+) have at most 2016 points, (\d+) have more\. \*\*For each of the other ([\d,]+) at least one of two counts says that it cannot; for (\d+) of them only one does\*\*', r3); assert m
FILLED, LOW, REST, SINGLE = m.group(1), m.group(2), m.group(4), m.group(5); assert num(C3AT) - int(FILLED) == num(REST) and int(LOW) + int(m.group(3)) == int(FILLED)
m = re.search(r'It does not: (\d+) filled graphs have 2184 points, and of the (\d+) filled graphs above 2016 points that my own ways found, (\d+) do not cover the Coxeter graph\. (\d+) of those cover a filled graph on 364 points with [\d,]+ symmetries, (\d+) cover one on 728 points with as many, and (\d+) cover none of the three', r3); assert m
AT2184, NOTCOX, S364, S728, NONE3 = m.group(1), m.group(3), m.group(4), m.group(5), m.group(6); assert int(S364) + int(S728) + int(NONE3) == int(NOTCOX)
m = re.search(r'Of the (\d+) graphs above 2016 points that cover it, (\d+) do so in one way', r3); assert m and ('Of the %s filled Cayley graphs up to 2016 points every one covers the Coxeter graph' % LOW) in r3; COX = str(int(LOW) + int(m.group(1))); assert int(COX) + int(NOTCOX) == int(FILLED)
m = re.search(r"Above 2016 points \(\w+…\): \d+ of \d+ lines that are not void held; Brier score (0\.\d+), WORSE than a coin's (0\.\d+)", r3); assert m; BRIER, COIN = m.groups(); assert float(BRIER) > float(COIN)
m = re.search(r'lists its elements: ([\d,]+) = 24 × 7⁴', r3); m2 = re.search(r'([\d,]+) is ([\d.]+) times 336', r3); m3 = re.search(r'So the graph on ([\d,]+) points is not filled \(the word of two programs written apart', r3); assert m and m2 and m3 and m2.group(1) == m.group(1)
NBPTS, NBTIMES, NBQ = m.group(1), m2.group(2), m3.group(1); assert num(NBPTS) % 336 and num(NBPTS) % 2184 and abs(num(NBPTS) / 336 - float(NBTIMES)) < 1e-9
m = re.search(r'has (\d+) filled graphs by my search \((\d+) of them above 494 points', r3); assert m; VTALL, VTMORE = m.groups(); assert int(VTALL) - int(VTMORE) == 13
assert 'The checker\'s check (its third look' in r3 and '**Cayley graph: yes.**' in open(S3 + 'reader/check-B-third-report.md', encoding='utf-8').read()
assert len([l for l in lzma.open(S3 + 'fillings.tsv.xz', 'rt', encoding='utf-8').read().split('\n') if l]) == int(FILLED)
m = re.search(r"R\. J\. Evans and P\. Potočnik's census, ([\d,]+) graphs\. \*\*None of them can be filled in three, four or five layers\*\*", r4); m2 = re.search(r'at those 87 numbers of points the census has ([\d,]+) graphs', r4); m3 = re.search(r'leaves ([\d,]+) of them, and every one of these was then ruled out by a search that is exhaustive', r4); assert m and m2 and m3
C4ALL, C4AT, C4PASS = m.group(1), m2.group(1), m3.group(1); assert 'no finite network with four lines can be filled in six layers or more' in r4 and 'on at most 1025 points' in r4 and '5 December 2025' in r4
# ---- the page's words
P3 = open(D + 'page/cayley3-paragraphs.txt', encoding='utf-8').read().strip(); P4 = open(D + 'page/cayley4-paragraph.txt', encoding='utf-8').read().strip(); PF = open(D + 'page/cayley-files-sentence.txt', encoding='utf-8').read().strip()
TOKENS = {'VTALL': VTALL, 'VTMORE': VTMORE, 'C3ALL': C3ALL, 'C3AT': C3AT, 'C3FILLED': FILLED, 'C3REST': REST, 'C3SINGLE': SINGLE, 'C3MORE': str(int(FILLED) + 1), 'C3COX': COX, 'C3S364': S364, 'C3S728': S728, 'C3NONE': NONE3, 'C3LOW': LOW,
          'C3AT2184': AT2184, 'C3NOTCOX': NOTCOX, 'C3BRIER': BRIER, 'C3COIN': COIN, 'NBPTS': NBPTS, 'NBTIMES': NBTIMES, 'NBQ': NBQ, 'C4ALL': C4ALL, 'C4AT': C4AT, 'C4PASS': C4PASS}
used = set(re.findall(r'@@N:([A-Z0-9]+)@@', P3 + P4 + PF)); assert used - {'CENSUSTO'} == set(TOKENS), (sorted(used - set(TOKENS)), sorted(set(TOKENS) - used))
assert len(P3.split('\n\n')) == 5 and '\n' not in P4 and '\n' not in PF and '"' not in P3 + P4 + PF
for t in (P3, P4): assert 'No person has checked any of' in t
assert 'no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more' in P4 and 'If the list is what its makers say' in P4          # (the "no network" sentence with its hypotheses)
OLD43 = 'Noon searched it as far as @@N:CENSUSTO@@ points and no further. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest.'
NEW43 = 'Noon searched it at first as far as @@N:CENSUSTO@@ points. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest.'
OLD110 = 'with more than four lines it stands where the wider kind stands: 110 points is the first size not settled.'
OLDF = 'and the searches of two published lists for networks that look the same from every point.'
patch('page/folds.src.md', [(OLD43, NEW43 + '\n\n' + P3), (OLD110, OLD110 + '\n\n' + P4), (OLDF, OLDF + ' ' + PF)])
# ---- the figures
lines = ["# 17 December 2026 (patch-rings-38.py): two lists of networks that come from a group (alike/cayley3/, alike/cayley4/), the rest of the first list, the network beyond the lists",
 "c3_ = open(D + 'alike/cayley3/README.md', encoding='utf-8').read(); c4_ = re.sub(r'\\s+', ' ', open(D + 'alike/cayley4/README.md', encoding='utf-8').read()); n_ = lambda x_: int(x_.replace(',', ''))",
 "m_ = re.search(r'on up to 5000 vertices: ([\\d,]+) graphs\\..*?a multiple of 14: ([\\d,]+) graphs in 357 files', c3_, re.S); assert m_; N['C3ALL'], N['C3AT'] = m_.groups()",
 "m_ = re.search(r'\\*\\*(\\d+) of them can be filled; every filling is checked from the definition\\.\\*\\* (\\d+) have at most 2016 points, (\\d+) have more\\. \\*\\*For each of the other ([\\d,]+) at least one of two counts says that it cannot; for (\\d+) of them only one does\\*\\*', c3_); assert m_",
 "N['C3FILLED'], N['C3LOW'], N['C3REST'], N['C3SINGLE'] = m_.group(1), m_.group(2), m_.group(4), m_.group(5); N['C3MORE'] = str(int(m_.group(1)) + 1); assert n_(N['C3AT']) - int(N['C3FILLED']) == n_(N['C3REST'])",
 "import lzma as lz_; fl_ = [l_.split('\\t') for l_ in lz_.open(D + 'alike/cayley3/fillings.tsv.xz', 'rt', encoding='utf-8').read().split('\\n') if l_]; assert len(fl_) == int(N['C3FILLED']) and sum(1 for r_ in fl_ if int(r_[2]) <= 2016) == int(N['C3LOW']) and min(int(r_[2]) for r_ in fl_) == 336          # one kept filling for each; the smallest have 336 points",
 "assert all(int(r_[2]) % 336 == 0 or int(r_[2]) == 2184 for r_ in fl_); N['C3AT2184'] = str(sum(1 for r_ in fl_ if int(r_[2]) == 2184))          # the pattern of the list, from the kept fillings",
 "m_ = re.search(r'It does not: (\\d+) filled graphs have 2184 points, and of the (\\d+) filled graphs above 2016 points that my own ways found, (\\d+) do not cover the Coxeter graph\\. (\\d+) of those cover a filled graph on 364 points with [\\d,]+ symmetries, (\\d+) cover one on 728 points with as many, and (\\d+) cover none of the three', c3_); assert m_ and m_.group(1) == N['C3AT2184']",
 "N['C3NOTCOX'], N['C3S364'], N['C3S728'], N['C3NONE'] = m_.group(3), m_.group(4), m_.group(5), m_.group(6); m_ = re.search(r'Of the (\\d+) graphs above 2016 points that cover it, (\\d+) do so in one way', c3_); N['C3COX'] = str(int(N['C3LOW']) + int(m_.group(1)))",
 "assert int(N['C3COX']) + int(N['C3S364']) + int(N['C3S728']) + int(N['C3NONE']) == int(N['C3FILLED']) and int(N['C3S364']) + int(N['C3S728']) + int(N['C3NONE']) == int(N['C3NOTCOX'])",
 "cs_ = open(D + 'alike/cayley3/high/covers.out', encoding='utf-8').read(); assert ('cover the source on 364 points: %s; the source on 728 points: %s; neither: %s ' % (N['C3S364'], N['C3S728'], N['C3NONE'])) in cs_          # (the same three numbers in the covering search's own print-out)",
 "sc_ = open(D + 'alike/cayley3/high/score.out', encoding='utf-8').read(); m_ = re.search(r'Brier score \\(lower is better\\): mine (0\\.\\d+); saying 0\\.5 every time (0\\.\\d+)', sc_); assert m_ and float(m_.group(1)) > float(m_.group(2)); N['C3BRIER'], N['C3COIN'] = m_.groups()          # the sealed sheet's score, from the scorer's print-out",
 "assert 'M1    0.92    did not hold' in sc_ and 'M2    0.90    did not hold' in sc_          # (the page says: about nine chances in ten each to two things)",
 "m_ = re.search(r'lists its elements: ([\\d,]+) = 24 × 7⁴', c3_); N['NBPTS'] = m_.group(1); N['NBTIMES'] = '%g' % (n_(N['NBPTS']) / 336); assert n_(N['NBPTS']) % 336 and n_(N['NBPTS']) % 2184 and n_(N['NBPTS']) > 5000",
 "s4_ = open(D + 'alike/cayley3/beyond/star4.out', encoding='utf-8').read(); assert s4_.count('the group has %d elements' % n_(N['NBPTS'])) == 8 and s4_.count('IS A COVERING') == 8 and s4_.count('is A PERFECT PACKING by the definition') == 8          # the construction's own print-out",
 "k3_ = open(D + 'alike/cayley3/reader/check-B-third-report.md', encoding='utf-8').read(); assert '**Cayley graph: yes.**' in k3_ and '**Covering: yes.**' in k3_ and '**Perfect code: yes.**' in k3_ and '**(d) The quotient on 8,232 points: my exact search agrees, none.**' in k3_          # the second copy's check, in its own words",
 "m_ = re.search(r'So the graph on ([\\d,]+) points is not filled \\(the word of two programs written apart', c3_); N['NBQ'] = m_.group(1); assert N['NBQ'] == '8,232'",
 "m_ = re.search(r'has (\\d+) filled graphs by my search \\((\\d+) of them above 494 points', c3_); N['VTALL'], N['VTMORE'] = m_.groups(); assert int(N['VTALL']) - int(N['VTMORE']) == 13 and int(N['CENSUSTO']) == 490 and ('filled %s ' % N['VTMORE']) in open(D + 'alike/cayley3/vt/score.out', encoding='utf-8').read()",
 "m_ = re.search(r\"R\\. J\\. Evans and P\\. Potočnik's census, ([\\d,]+) graphs\\. \\*\\*None of them can be filled in three, four or five layers\\*\\*\", c4_); N['C4ALL'] = m_.group(1); m_ = re.search(r'at those 87 numbers of points the census has ([\\d,]+) graphs', c4_); N['C4AT'] = m_.group(1)",
 "m_ = re.search(r'leaves ([\\d,]+) of them, and every one of these was then ruled out by a search that is exhaustive', c4_); N['C4PASS'] = m_.group(1); t4_ = open(D + 'alike/cayley4/tally.out', encoding='utf-8').read(); assert N['C4PASS'].replace(',', '') in t4_ and N['C4AT'].replace(',', '') in t4_          # (both numbers stand in the tally's own print-out)",
 "fs38_ = open(D + 'page/folds.src.md', encoding='utf-8').read(); assert 'and no further' not in fs38_ and 'no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more' in fs38_ and 'That is a pattern of the list and not a law.' in fs38_",
 "assert ('none of its %s graphs can be packed in three, four or five layers' % N['C4ALL']) in ss_ and ('%s graphs can be packed in three layers' % N['C3FILLED']) in ss_ and ('a Cayley graph of degree 3 on %s vertices' % N['NBPTS']) in ss_ and 'for h ≤ 6 that is always so when every point has two neighbours or more' in ss_          # the write-up's paragraph on the two lists",
]
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
patch('make-numbers.py', [(JD, '\n'.join(lines) + '\n' + JD)])
# ---- the write-up (section 14)
WP = ('*Two published lists of Cayley graphs, searched (15 and 16 December 2026).* The census of R. J. Evans and P. Potočnik (arXiv 2512.05406) has the connected Cayley graphs of degree 4 on at most 1025 vertices and those of degree 3 on at most 5000. '
      'Degree 4: none of its %s graphs can be packed in three, four or five layers (`alike/cayley4/README.md`); with the count above for six layers or more, a Cayley graph of degree 4 that can be packed in three layers or more has more than 1025 vertices, if the census is what its authors say. '
      'Degree 3: %s graphs can be packed in three layers, the smallest on 336 vertices, and one kept packing of each is checked against the census by `alike/cayley3/check-fillings.py`; for each of the other %s graphs at the multiples of 14 at least one of two counts says that it cannot, and for %s of them only one does. '
      'Every one of the %s has a multiple of 336 vertices or has 2184. That is a pattern of the census and no law: a Cayley graph of degree 3 on %s vertices covers the Coxeter graph and so can be packed, and %s is no multiple of 336 (`alike/cayley3/README.md`, its last section, with the argument for the multiples of 336 where it holds). '
      'Each search was counted again blind by a fresh copy of the same AI, which also read the two write-ups and checked the graph on %s vertices from its files; the paper\'s referee has not read any of this, and no person has.'
      % (C4ALL, FILLED, REST, SINGLE, FILLED, NBPTS, NBPTS, NBPTS))
patch('stops.src.md', [
 ('(for h ≤ 6 that is always so; the paper\'s Remark 12(i) has the proof;', '(for h ≤ 6 that is always so when every point has two neighbours or more; the paper\'s Remark 12(i) has the proof;'),
 ('\n\n**What this does not show.** For which groups the theorem holds beyond the abelian ones', '\n\n' + WP + '\n\n**What this does not show.** For which groups the theorem holds beyond the abelian ones'),
])
# ---- the page's test and its broken copies
JS = lambda x: x.replace("'", '’').replace('`', '')
patch('page/shot-crosses.js', [
 ("fo.includes('Noon searched it as far as ' + N.CENSUSTO + ' points and no further. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest.')",
  "fo.includes('Noon searched it at first as far as ' + N.CENSUSTO + ' points. Thirteen networks in that part can be filled in three layers, and the Coxeter graph is the smallest.') && !fo.includes('and no further')"),
 ("  must(!(await p.evaluate(() => document.body.textContent.includes('**')",
  "  must(fo.includes(N.VTALL + ' of its networks can be filled in three layers: the thirteen, and ' + N.VTMORE + ' on more than ' + N.CENSUSTO + ' points (these by one program, not counted a second time)') && fo.includes('every network of this kind with three lines at each point on up to 5000 points: ' + N.C3ALL + ' networks') && fo.includes(N.C3FILLED + ' of these can be filled in three layers, and the smallest of them have 336 points') && fo.includes('For each of the other ' + N.C3REST + ' at least one of two counts says that it cannot be filled; for ' + N.C3SINGLE + ' of them only one of the two says so, and a filling of one of those would make ' + N.C3MORE + '.') && Number(N.C3MORE) === Number(N.C3FILLED) + 1, 'the fold on other networks tells the rest of the first list and the list of networks from groups with three lines: how many can be filled, and that for some of the others only one count says no');\n"
  "  must(fo.includes(N.C3COX + ' of the ' + N.C3FILLED + ' cover the Coxeter graph. ' + N.C3S364 + ' cover a network of 364 points and ' + N.C3S728 + ' one of 728 points; these two are in the first list, can be filled, and cover no smaller network of that list that can. The last ' + N.C3NONE + ' cover none of the three, and Noon does not know what fills them.') && Number(N.C3COX) + Number(N.C3S364) + Number(N.C3S728) + Number(N.C3NONE) === Number(N.C3FILLED) && fo.includes('It was wrong where it was surest.') && fo.includes(N.C3AT2184 + ' have 2184 points, and ' + N.C3NOTCOX + ' do not cover it. By the score fixed beforehand the sheet did worse than a coin (' + N.C3BRIER + ' against ' + N.C3COIN + '; lower is better).') && Number(N.C3BRIER) > Number(N.C3COIN), 'it says what the filled networks cover, with numbers that add up, and that the sealed sheet did worse than a coin');\n"
  "  must(fo.includes('That is a pattern of the list and not a law.') && fo.includes('has three lines at each point and ' + N.NBPTS + ' points, which is ' + N.NBTIMES + ' times 336, and it covers the Coxeter graph, so it can be filled') && Number(N.NBPTS.replace(/,/g, '')) % 336 !== 0 && Number(N.NBPTS.replace(/,/g, '')) / 336 === Number(N.NBTIMES) && fo.includes('a network of ' + N.NBQ + ' points that is made from it cannot be filled. No person has checked any of this.'), 'it says that the pattern is no law, with the network that shows it, and that no person has checked it');\n"
  "  must(fo.includes('If the list is what its makers say, no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more.') && fo.includes('up to 1025 points, ' + N.C4ALL + ' networks') && fo.includes('The count of the layers leaves ' + N.C4AT + ' of the networks') && fo.includes('all but ' + N.C4PASS + ' of these fail the test told above; and each of the ' + N.C4PASS + ' was ruled out by a search that tries everything') && fo.includes('has more than 1025 points; with three lines the smallest have 336. No person has checked any of it.'), 'the sentence on the list with four lines keeps its conditions: of this kind, four lines, at most 1025 points, if the list is what its makers say');\n"
  "  must(ff.includes('alike/cayley3/ and alike/cayley4/ have the searches of the two lists of networks that come from a group') && ff.includes('fillings.tsv.xz holds a filling for each of the ' + N.C3FILLED + ' networks and check-fillings.py checks them against the list') && ff.includes('The lists themselves are their makers’ and are not copied'), 'the fold on the files names the two new folders and says that the lists are not copied');\n"
  "  must(!(await p.evaluate(() => document.body.textContent.includes('**')"),
])
B = [('the number of networks of the list with three lines that can be filled is another', '%s of these can be filled in three layers' % FILLED, '%d of these can be filled in three layers' % (int(FILLED) - 1)),
     ('fewer networks are said to rest on one count', 'for %s of them only one of the two says so' % SINGLE, 'for %d of them only one of the two says so' % (int(SINGLE) - 1)),
     ('the networks that cover the Coxeter graph are miscounted', '%s of the %s cover the Coxeter graph' % (COX, FILLED), '%d of the %s cover the Coxeter graph' % (int(COX) + 1, FILLED)),
     ('the sealed sheet is said to have done better than a coin', 'the sheet did worse than a coin', 'the sheet did better than a coin'),
     ('the pattern of the list is called a law', 'That is a pattern of the list and not a law.', 'That is a law.'),
     ('the network beyond the list is given a multiple of 336 points', 'and %s points, which is %s times 336' % (NBPTS, NBTIMES), 'and %s points, which is %d times 336' % (format(336 * int(float(NBTIMES)), ','), int(float(NBTIMES)))),
     ('the sentence on four lines loses its bound on the points', 'no network of this kind with four lines, on at most 1025 points, can be filled in three layers or more', 'no network of this kind with four lines can be filled in three layers or more'),
     ('the sentence on four lines loses its condition on the list', 'If the list is what its makers say, ', 'As is certain, '),
     ('the fold on the files says that the lists are copied', 'and are not copied (the write-ups say where they are)', 'and are copied here'),
     ('the rest of the first list is said to be counted twice', '(these by one program, not counted a second time)', '(these by two programs)')]
for d, a, b in B: assert "'" not in d + a + b and a != b
ANCHOR = "      ('the corrected clause is turned back into the false one', "
bc = get('page/broken-copies.py'); assert bc.count(ANCHOR) == 1
patch('page/broken-copies.py', [(ANCHOR, ''.join("      ('%s', '%s', '%s'),\n" % x for x in B) + ANCHOR)])
# ---- what is copied
patch('publish-crosses.py', [
 ("PICTURES = ['three-layers.png', 'paper/crosses.pdf']",
  "# 17 December 2026 (the tenth change): the searches of two lists of networks that come from a group; every file of the two folders, by a walk\n"
  "CAY = sorted(os.path.relpath(os.path.join(r_, f_), SRC) for d_ in ('alike/cayley3', 'alike/cayley4') for r_, ds_, fs_ in os.walk(SRC + d_) for f_ in fs_); assert len(CAY) > 500 and SRC not in ''.join(CAY)\n"
  "CAYBIN = [f for f in CAY if f.endswith(('.xz', '.s6'))]          # packed files and graphs in sparse6: copied as they are, not read as text\n"
  "LIST += [f for f in CAY if f not in CAYBIN] + ['patch-rings-38.py', 'page/cayley3-paragraphs.txt', 'page/cayley4-paragraph.txt', 'page/cayley-files-sentence.txt']\n"
  "PICTURES = ['three-layers.png', 'paper/crosses.pdf'] + CAYBIN"),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
n3 = sum(len(fs) for r_, ds, fs in os.walk(S3)); n4 = sum(len(fs) for r_, ds, fs in os.walk(S4)); print('the two folders as made: %d and %d files' % (n3, n4))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for src, name in ((S3, 'alike/cayley3'), (S4, 'alike/cayley4')):
        if os.path.exists(D + name): shutil.rmtree(D + name)
        shutil.copytree(src, D + name)
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written; the two folders copied')
