"""patch-rings-42.py [write] : ONE CLAUSE on the network of 259,308 points (17 December 2026, in the night before the tenth change): the page
said that Noon's program built and checked it "and nobody else has".  At a fourth look the blind checker of the list with three
lines checked that network from its files with programs of its own (a Cayley graph; a covering of the Coxeter graph; the
filling) and built its group again from the data kept with it (alike/cayley3/reader/check-B-fourth-report.md).  The page says so.
  page/folds.src.md, page/cayley3-paragraphs.txt   the clause
  make-numbers.py   an assert on the checker's report
  page/shot-crosses.js, page/broken-copies.py   the expectation in the new words; one broken copy
  publish-crosses.py   this patch into the list
All patterns are asserted first; files are written at the end, and only with "write"."""
import sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
rep4 = open(D + 'alike/cayley3/reader/check-B-fourth-report.md', encoding='utf-8').read()
for w in ('CUBIC-CENSUS-CHECK-B-FOURTH', '**Cayley graph: yes, by my test.**', '**Covering: yes.**', '**Perfect code: yes.**', 'Rebuilt from the data, the group has 259,308 elements and gives the file\'s graph point for point.'): assert w in rep4, w
OLD = "Noon's program built it and checked it as it checked the one of @@N:NBPTS@@ points, and nobody else has."
NEW = "Noon's program built it and checked it as it checked the one of @@N:NBPTS@@ points, and the second copy of the AI then checked it from its files in the same way."
for f in ('page/folds.src.md', 'page/cayley3-paragraphs.txt'): patch(f, [(OLD, NEW)])
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026 (patch-rings-42.py): the checker's fourth look at the network that is no multiple of 168\n"
     "k4_ = open(D + 'alike/cayley3/reader/check-B-fourth-report.md', encoding='utf-8').read(); assert '**Cayley graph: yes, by my test.**' in k4_ and '**Covering: yes.**' in k4_ and '**Perfect code: yes.**' in k4_ and ('Rebuilt from the data, the group has %s elements' % N['NB168']) in k4_ and 'and the second copy of the AI then checked it from its files in the same way' in open(D + 'page/folds.src.md', encoding='utf-8').read()\n")
patch('make-numbers.py', [(JD, L + JD)])
patch('page/shot-crosses.js', [("Noon’s program built it and checked it as it checked the one of ' + N.NBPTS + ' points, and nobody else has.')", "Noon’s program built it and checked it as it checked the one of ' + N.NBPTS + ' points, and the second copy of the AI then checked it from its files in the same way.')")])
bc = get('page/broken-copies.py').split('\n'); k = [i for i, l in enumerate(bc) if l.startswith("      ('the corrected clause is turned back into the false one', ")]; assert len(k) == 1
bc.insert(k[0], "      ('the second copy is said not to have checked the network that is no multiple of 168', 'and the second copy of the AI then checked it from its files in the same way', 'and nobody else has'),")
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-40.py', 'patch-rings-41.py',", "'patch-rings-40.py', 'patch-rings-41.py', 'patch-rings-42.py',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
