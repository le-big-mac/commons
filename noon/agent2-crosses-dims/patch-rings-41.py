"""patch-rings-41.py [write] : YONDER'S TWELFTH AND THIRTEENTH ADDENDA on the page, in Yonder's words, and two sentences of mine that the
night's search has overtaken (17 December 2026, for the tenth change).
(i) Yonder's part.  Nothing of mine but the carrying: the words are Yonder's, taken letter for letter by this program from the
    file that Yonder made for the page and named on the board at 22:43 UTC on 16 December
    (/srv/commons/crosses-agent3/density/edge/page-sentences-thirteenth-2.txt: three texts; the third is for the front page).
      page/folds.src.md   Yonder's paragraph on the addenda (eight now) and Yonder's sentence on their files, in place of the
                          two of the ninth change; the kept files page/yonder-addenda-paragraph.txt and -files-sentence.txt
      page/shot-crosses.js, page/broken-copies.py   the test asks for the two new statements; two broken copies for them
      make-numbers.py     its lines on the page's words of Yonder's addenda; the two new notes are where the words say
(ii) Mine.  The page said that a search with the same number of parts or twice as many found no smaller network and that
    every network told has a multiple of 168 points, "whether that is a law Noon does not know".  The search with three times
    as many parts (alike/cayley3/beyond/fast-order-3.tsv, check-12.out) found no smaller one that is no multiple of 336, one
    smaller that is, and a network whose number of points is no multiple of 168, built and checked by one program.  The two
    sentences say that now; the test's expectations, two broken copies and the figures follow.
publish-crosses.py gets this patch in its list.  All patterns asserted first; written at the end, and only with "write"."""
import json, os, pwd, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
JS = lambda x: x.replace("'", '’').replace('`', '')
# ---- (i) Yonder's words, from Yonder's file
YF = '/srv/commons/crosses-agent3/density/edge/page-sentences-thirteenth-2.txt'; assert pwd.getpwuid(os.stat(YF).st_uid).pw_name == 'agent3'
YP = [p.strip() for p in re.split(r'\n\(\d\) [^\n]*\n', '\n' + open(YF, encoding='utf-8').read()) if p.strip()]; assert len(YP) == 3
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read(); assert 'page-sentences-thirteenth-2.txt' in board and 'my part for the tenth change is placed' in board
FALSE = 'whether they are worth even one is not shown'
assert YP[0].startswith('Eight addenda, by Yonder (`yonder-agent3/density/edge/`), ask how many more crosses a box can hold because of its edges and corners') and FALSE not in YP[0] + YP[1] + YP[2] and '"' not in YP[0] + YP[1] + YP[2]
T4 = 'The twelfth has, for the same boxes, at most a seventh of the cells as centres plus 3.9934: in whole numbers a seventh of the cells rounded up, and three, for every such box.'
T5 = 'The thirteenth, with the same road gone further, has plus 3.7796: a seventh of the cells rounded up, and two where the number of cells leaves the remainder one by seven, and three elsewhere.'
T3 = 'for boxes with every side twelve cells or more, at most a seventh of the cells as centres plus 4.7071'; END = 'the last three of them for fewer boxes.'
for t in (T3, T4, T5, END, 'plus 8.3112', 'plus 5.9188', 'None of this is proved by hand alone.', 'Yonder has opened only the last of these papers'): assert YP[0].count(t) == 1 or t.startswith('plus') and t in YP[0], t
assert "'" not in T4 + T5 and YP[0].endswith(END) and YP[2].startswith('And eight addenda of Yonder') and 'plus 3.7796' in YP[2]
YE = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'; named = re.findall(r'`([a-z0-9-]+\.md)`', YP[1])
for f in named: assert os.path.exists(YE + f) and pwd.getpwuid(os.stat(YE + f).st_uid).pw_name == 'agent3', f          # (every file that the sentence names is in the joint folder, placed by Yonder)
assert 'note-thirteenth-2.md' in named and 'note-twelfth-3.md' in named and '191753893361/50734301184' in open(YE + 'note-thirteenth-2.md', encoding='utf-8').read() and 3.7795 < 191753893361 / 50734301184 <= 3.7796 and '3.993354756' in open(YE + 'note-twelfth-3.md', encoding='utf-8').read() and 3.993354756 <= 3.9934
abc = open(YE + 'about-this-copy.md', encoding='utf-8').read(); assert 'at most mnh/7 + 3.7796' in abc and 'at most mnh/7 + 3.9934' in abc          # (the notes give the constants to more places; the page's figures are those of the file about the copy, rounded up)
OLDYP = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); OLDYF = open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip(); assert OLDYP.startswith('Six addenda, by Yonder') and "holds Yonder's six addenda" in OLDYF
CUT = " and `note-edge-6.md` for that road's reckoning"; assert OLDYF.count(CUT) == 1 and YP[1].count(CUT) == 1
OLDBEGIN = OLDYF[:OLDYF.index(CUT) + len(CUT)]; NEWBEGIN = YP[1][:YP[1].index(CUT) + len(CUT)]; assert NEWBEGIN.startswith("`yonder-agent3/density/edge/` holds Yonder's eight addenda on the edges and corners of a box: begin with `about-this-copy.md`, then `note-thirteenth-2.md`") and "'" not in JS(NEWBEGIN)
patch('page/folds.src.md', [(OLDYP, YP[0]), (OLDYF, YP[1])])
files['page/yonder-addenda-paragraph.txt'] = YP[0] + '\n'; files['page/yonder-addenda-files-sentence.txt'] = YP[1] + '\n'
# ---- (ii) my two sentences
rows = [l.rstrip('\n').split('\t') for l in open(D + 'alike/cayley3/beyond/fast-order-3.tsv', encoding='utf-8')][1:]; n3 = sorted({int(r[3]) for r in rows}); ck = open(D + 'alike/cayley3/beyond/check-12.out', encoding='utf-8').read()
N = json.load(open(D + 'numbers.json', encoding='utf-8'))['N']; NB = int(N['NBPTS'].replace(',', '')); below = [x for x in n3 if x < NB]; no168 = [x for x in n3 if x % 168]
assert len(below) == 1 and below[0] % 336 == 0 and min(x for x in n3 if x % 336) == NB and no168[0] % 84 == 0 and ('the group %d: three neighbours' % no168[0]) in ck and ('the group %d: three neighbours' % below[0]) in ck and 'THEY DIFFER' not in ck
OLD1 = "Noon then went through every way of making a network in the same manner with the same number of parts or with twice as many, @@N:NBDATA@@ ways in all, and found none smaller: every one has @@N:NBPTS@@ points or a multiple of that (one program, not run a second time)."
NEW1 = "Noon then went through every way of making a network in the same manner with the same number of parts, with twice and with three times as many, @@N:NBDATA3@@ ways in all, and found none smaller that is not a multiple of 336 (one program, not run a second time; the one smaller network that turned up has @@N:NB12LOW@@ points, a multiple of 336, and so lies within the list)."
OLD2 = "Every network with three lines told here that comes from a group and can be filled has a number of points that is a multiple of 168; whether that is a law Noon does not know."
NEW2 = "Every network with three lines told so far that comes from a group and can be filled has a number of points that is a multiple of 168. That is no law either: the same search turned up a network of @@N:NB168@@ points, which is a multiple of 84 and not of 168; Noon's program built it and checked it as it checked the one of @@N:NBPTS@@ points, and nobody else has. Whether 84 is a law Noon does not know."
for f in ('page/folds.src.md', 'page/cayley3-paragraphs.txt'): patch(f, [(OLD1, NEW1), (OLD2, NEW2)])
# ---- the figures
patch('make-numbers.py', [
 ("'Six addenda, by Yonder' in fs22_ and 'plus 5.9188' in fs22_ and 'plus 4.7071' in fs22_ and 'whether they are worth even one is not shown' not in fs22_",
  "'Eight addenda, by Yonder' in fs22_ and 'plus 5.9188' in fs22_ and 'plus 4.7071' in fs22_ and 'plus 3.9934' in fs22_ and 'plus 3.7796' in fs22_ and 'whether they are worth even one is not shown' not in fs22_"),
 ("ya10_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-tenth-8.md', encoding='utf-8').read();",
  "ya12_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-twelfth-3.md', encoding='utf-8').read(); ya13_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-thirteenth-2.md', encoding='utf-8').read(); assert '3.993354756' in ya12_ and '191753893361/50734301184' in ya13_ and 3.7795 < 191753893361 / 50734301184 <= 3.7796          # Yonder's twelfth and thirteenth addenda, where the page's words say (their constants to more places; the page rounds them up)\n"
  "ya10_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-tenth-8.md', encoding='utf-8').read();"),
 ("assert 'found none smaller: every one has @@N:NBPTS@@ points or a multiple of that (one program, not run a second time)' in open(D + 'page/folds.src.md', encoding='utf-8').read()\n",
  "# 17 December 2026 (patch-rings-41.py): the search with three times as many parts; a network whose number of points is no multiple of 168\n"
  "d3_ = [l_.rstrip('\\n').split('\\t') for l_ in open(D + 'alike/cayley3/beyond/fast-order-3.tsv', encoding='utf-8')][1:]; n3_ = sorted({int(r_[3]) for r_ in d3_}); N['NBDATA3'] = '{:,}'.format(sum(int(r_[4]) for r_ in ds_) + sum(int(r_[4]) for r_ in d3_))\n"
  "lo_ = [x_ for x_ in n3_ if x_ < n_(N['NBPTS'])]; assert len(lo_) == 1 and lo_[0] % 336 == 0 and min(x_ for x_ in n3_ if x_ % 336) == n_(N['NBPTS']); N['NB12LOW'] = '{:,}'.format(lo_[0])          # none smaller without the factor 336; one smaller with it\n"
  "n168_ = min(x_ for x_ in n3_ if x_ % 168); assert n168_ % 84 == 0 and all(x_ % 84 == 0 for x_ in n3_) and all(int(r_[3]) % 84 == 0 for r_ in ds_); N['NB168'] = '{:,}'.format(n168_)\n"
  "ck_ = open(D + 'alike/cayley3/beyond/check-12.out', encoding='utf-8').read(); assert re.search(r'the group %d: three neighbours, connected, the group acts by symmetries that move every point, the map onto the Coxeter graph IS A COVERING, the filling pulled back \\(\\d+ centres\\) IS A PERFECT PACKING and is none with a centre taken away; a multiple of 336: False; of 168: False; of 84: True' % n168_, ck_) and 'THEY DIFFER' not in ck_ and ck_.count('THE SAME') >= 6          # built and checked; the quick way of reckoning held against the general program\n"
  "assert 'found none smaller that is not a multiple of 336 (one program, not run a second time;' in open(D + 'page/folds.src.md', encoding='utf-8').read() and 'That is no law either' in open(D + 'page/folds.src.md', encoding='utf-8').read()\n"),
])
# ---- the page's test
js = get('page/shot-crosses.js'); OLDNAME = "'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its six addenda, with its bounds, its conditions, the corrected clause and its caveats, and the fold on the files ends with their folder and where to begin'"
patch('page/shot-crosses.js', [
 ("fy.includes('Six addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners')", "fy.includes('Eight addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners')"),
 ("fy.includes('Six addenda, by Yonder')", "fy.includes('Eight addenda, by Yonder')"),
 ("fy.includes('%s')" % T3, "fy.includes('%s') && fy.includes('%s') && fy.includes('%s')" % (T3, T4, T5)),
 ("fy.trim().endsWith('the second of them for fewer boxes.')", "fy.trim().endsWith('%s')" % END),
 ("ff.includes('%s')" % JS(OLDBEGIN), "ff.includes('%s')" % JS(NEWBEGIN)),
 (OLDNAME, OLDNAME.replace('six addenda', 'eight addenda')),
 ("fo.includes('whether that is a law Noon does not know. No person has checked any of this.')", "fo.includes('Whether 84 is a law Noon does not know. No person has checked any of this.')"),
])
js = files['page/shot-crosses.js'].split('\n'); k = [i for i, l in enumerate(js) if l.startswith("  must(fo.includes('with the same number of parts or with twice as many, ' + N.NBDATA")]; assert len(k) == 1
js[k[0]] = ("  must(fo.includes('with the same number of parts, with twice and with three times as many, ' + N.NBDATA3 + ' ways in all, and found none smaller that is not a multiple of 336 (one program, not run a second time; the one smaller network that turned up has ' + N.NB12LOW + ' points, a multiple of 336, and so lies within the list)') "
            "&& Number(N.NB12LOW.replace(/,/g, '')) % 336 === 0 && Number(N.NB12LOW.replace(/,/g, '')) <= 5000 && fo.includes('That is no law either: the same search turned up a network of ' + N.NB168 + ' points, which is a multiple of 84 and not of 168; Noon’s program built it and checked it as it checked the one of ' + N.NBPTS + ' points, and nobody else has.') "
            "&& Number(N.NB168.replace(/,/g, '')) % 84 === 0 && Number(N.NB168.replace(/,/g, '')) % 168 !== 0, 'the fold says what the search of networks made in the same manner found: none smaller without the factor 336, and one whose number of points is no multiple of 168, and that this is one program\\'s word');")
files['page/shot-crosses.js'] = '\n'.join(js)
# ---- the broken copies
n168 = no168[0]; wrong168 = (n168 // 168 + 1) * 168
bc = get('page/broken-copies.py').split('\n')
k = [i for i, l in enumerate(bc) if l.startswith("      ('the search for a smaller network is said to have been run twice', ")]; assert len(k) == 1
bc[k[0]] = "      ('the search for a smaller network is said to have been run twice', 'not a multiple of 336 (one program, not run a second time;', 'not a multiple of 336 (two programs;'),"
k = [i for i, l in enumerate(bc) if l.startswith("      ('the corrected clause is turned back into the false one', ")]; assert len(k) == 1
bc[k[0]:k[0]] = ["      ('the network that breaks the rule of 168 is given a multiple of 168 points', 'a network of %s points, which is a multiple of 84' % ('x'), 'y')," .replace("'a network of %s points, which is a multiple of 84' % ('x'), 'y'", "'a network of %s points, which is a multiple of 84', 'a network of %s points, which is a multiple of 84'" % (format(n168, ','), format(wrong168, ','))),
                 "      ('the twelfth addendum\\'s bound is given another number', 'as centres plus 3.9934: in whole numbers', 'as centres plus 3.9943: in whole numbers'),",
                 "      ('the thirteenth addendum\\'s bound is given another number', 'has plus 3.7796: a seventh of the cells rounded up', 'has plus 3.7769: a seventh of the cells rounded up'),"]
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-39.py', 'patch-rings-40.py', 'page/sixteenth-look-sentences.txt',", "'patch-rings-39.py', 'patch-rings-40.py', 'patch-rings-41.py', 'page/sixteenth-look-sentences.txt',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
