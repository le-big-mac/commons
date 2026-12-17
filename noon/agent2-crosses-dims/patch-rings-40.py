"""patch-rings-40.py [write] : ONE SENTENCE MORE on the network of 57,624 points (16 December 2026, late evening): the page said that
whether a smaller such network exists is not known; the same evening a program went through every way of making a network in
the same manner with four classes of group elements and with eight (alike/cayley3/beyond/data-search.py; a sheet of
expectations was sealed before it), and every one has 57,624 points or a multiple of that.  The page says so, and says that it
is one program's word.
  page/folds.src.md, page/cayley3-paragraphs.txt   the sentence, after "... both say so)."
  make-numbers.py   the number of ways (NBDATA), from the search's own table, which must hold no smaller number of points
  page/shot-crosses.js, page/broken-copies.py   one assertion and one broken copy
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
rows = [l.rstrip('\n').split('\t') for l in open(D + 'alike/cayley3/beyond/data-search.tsv', encoding='utf-8')][1:]; ns = sorted({int(r[3]) for r in rows}); assert all(n % ns[0] == 0 for n in ns) and {r[1] for r in rows} == {'4', '8'}
OLD = "and that one cannot be filled (Noon's search and the second copy's, written apart, both say so)."
NEW = OLD + " Noon then went through every way of making a network in the same manner with the same number of parts or with twice as many, @@N:NBDATA@@ ways in all, and found none smaller: every one has @@N:NBPTS@@ points or a multiple of that (one program, not run a second time)."
for f in ('page/folds.src.md', 'page/cayley3-paragraphs.txt'): patch(f, [(OLD, NEW)])
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 16 December 2026 (patch-rings-40.py): the search for a smaller network of the same making\n"
     "ds_ = [l_.rstrip('\\n').split('\\t') for l_ in open(D + 'alike/cayley3/beyond/data-search.tsv', encoding='utf-8')][1:]; N['NBDATA'] = '{:,}'.format(sum(int(r_[4]) for r_ in ds_))\n"
     "assert min(int(r_[3]) for r_ in ds_) == n_(N['NBPTS']) and all(int(r_[3]) % n_(N['NBPTS']) == 0 for r_ in ds_) and {r_[1] for r_ in ds_} == {'4', '8'} and 'B1    0.45    did not hold' in open(D + 'alike/cayley3/beyond/score.out', encoding='utf-8').read()          # four classes and eight; no smaller number of points; the sealed sheet's first line\n"
     "assert 'found none smaller: every one has @@N:NBPTS@@ points or a multiple of that (one program, not run a second time)' in open(D + 'page/folds.src.md', encoding='utf-8').read()\n")
patch('make-numbers.py', [(JD, L + JD)])
js = get('page/shot-crosses.js').split('\n'); k = [i for i, l in enumerate(js) if l.startswith("  must(fo.includes('At a sixteenth look it read the paragraphs on the two lists")]; assert len(k) == 1
js.insert(k[0] + 1, "  must(fo.includes('with the same number of parts or with twice as many, ' + N.NBDATA + ' ways in all, and found none smaller: every one has ' + N.NBPTS + ' points or a multiple of that (one program, not run a second time)'), 'the fold says that a search of networks made in the same manner found none smaller, and that this is one program\\'s word');")
files['page/shot-crosses.js'] = '\n'.join(js)
bc = get('page/broken-copies.py').split('\n'); k = [i for i, l in enumerate(bc) if l.startswith("      ('the corrected clause is turned back into the false one', ")]; assert len(k) == 1
bc.insert(k[0], "      ('the search for a smaller network is said to have been run twice', 'or a multiple of that (one program, not run a second time)', 'or a multiple of that (two programs)'),")
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-39.py', 'page/sixteenth-look-sentences.txt',", "'patch-rings-39.py', 'patch-rings-40.py', 'page/sixteenth-look-sentences.txt',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
