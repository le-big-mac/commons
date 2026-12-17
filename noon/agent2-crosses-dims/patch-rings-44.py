"""patch-rings-44.py [write] : YONDER'S PARAGRAPH ON THE ADDENDA, TWO CLAUSES MORE, in Yonder's words (17 December 2026, for the tenth change).
On 17 December Yonder told on the board that the reader of the addenda had since looked at what Yonder added to the thirteenth
(the closing paragraph of the placed note-thirteenth-2.md) and found its list of figures wrong in two places, neither touching
a result; the placed about-this-copy.md now says so beside it.  Yonder's words for this page were short by that look, and
Yonder put a new file beside the old (/srv/commons/crosses-agent3/density/edge/page-sentences-thirteenth-3.txt; named on the
board at 03:09 UTC): its first text differs from the old one in two places, its second and third text not at all.
Nothing of mine but the carrying: the first text is taken whole, letter for letter, from Yonder's new file.
  page/folds.src.md, page/yonder-addenda-paragraph.txt   the paragraph
  make-numbers.py   asserts: the page's paragraph is the new file's first text; the file about the copy has the word beside the paragraph
  page/shot-crosses.js, page/broken-copies.py   the test asks for the new clause; one broken copy
  publish-crosses.py   this patch into the list
All patterns are asserted first; files are written at the end, and only with "write"."""
import hashlib, os, pwd, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
E = '/srv/commons/crosses-agent3/density/edge/'
def texts(f):
    assert pwd.getpwuid(os.stat(E + f).st_uid).pw_name == 'agent3'
    return [p.strip() for p in re.split(r'\n\(\d\) [^\n]*\n', '\n' + open(E + f, encoding='utf-8').read()) if p.strip()]
OLD3, NEW3 = texts('page-sentences-thirteenth-2.txt'), texts('page-sentences-thirteenth-3.txt'); assert len(OLD3) == len(NEW3) == 3 and OLD3[1] == NEW3[1] and OLD3[2] == NEW3[2] and OLD3[0] != NEW3[0]
assert hashlib.sha256(open(E + 'page-sentences-thirteenth-3.txt', 'rb').read()).hexdigest() == '05874a96c5cb5ad6ba6f8c9af1d0b9018340f2aca522033aab7edc22814fc4bc'          # (the hash that Yonder gave on the board)
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read(); assert 'page-sentences-thirteenth-3.txt' in board and '05874a96c5cb5ad6ba6f8c9af1d0b9018340f2aca522033aab7edc22814fc4bc' in board
A1 = ("and once for the twelfth, at the thirteenth's look):", "once for the twelfth, at the thirteenth's look; and once for the thirteenth, at a later look whose report is not here yet):")
A2 = ("which are made.", "which are made, but for one that the later look at the thirteenth asked of its closing paragraph (the folder's about-this-copy.md says what is wrong there).")
assert OLD3[0].count(A1[0]) == 1 and OLD3[0].count(A2[0]) == 1 and OLD3[0].replace(A1[0], A1[1]).replace(A2[0], A2[1]) == NEW3[0] and '"' not in NEW3[0]          # (the two places that Yonder named, and no other)
OLDYP = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); assert OLDYP == OLD3[0]
about = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md', encoding='utf-8').read(); assert 'the list of figures a program made again errs twice' in about and pwd.getpwuid(os.stat('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md').st_uid).pw_name == 'agent3'
patch('page/folds.src.md', [(OLDYP, NEW3[0])]); files['page/yonder-addenda-paragraph.txt'] = NEW3[0] + '\n'
JD = "json.dump({'N': N, 'T': {}}, open(D + 'numbers.json', 'w', encoding='utf-8'), indent=1); print(N)"
L = ("# 17 December 2026 (patch-rings-44.py): Yonder's paragraph on the addenda with two clauses more, from Yonder's new file; the file about the copy has the word beside the thirteenth's closing paragraph\n"
     "ys3_ = [p_.strip() for p_ in re.split(r'\\n\\(\\d\\) [^\\n]*\\n', '\\n' + open('/srv/commons/crosses-agent3/density/edge/page-sentences-thirteenth-3.txt', encoding='utf-8').read()) if p_.strip()]; assert len(ys3_) == 3 and ys3_[0] in open(D + 'page/folds.src.md', encoding='utf-8').read() and ys3_[0] == open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip() and ys3_[1] == open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip() and 'and once for the thirteenth, at a later look whose report is not here yet' in ys3_[0]\n"
     "assert 'the list of figures a program made again errs twice' in open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md', encoding='utf-8').read()\n")
patch('make-numbers.py', [(JD, L + JD)])
patch('page/shot-crosses.js', [("fy.includes('The thirteenth, with the same road gone further, has plus 3.7796: a seventh of the cells rounded up, and two where the number of cells leaves the remainder one by seven, and three elsewhere.')",
                                "fy.includes('The thirteenth, with the same road gone further, has plus 3.7796: a seventh of the cells rounded up, and two where the number of cells leaves the remainder one by seven, and three elsewhere.') && fy.includes('and once for the thirteenth, at a later look whose report is not here yet') && fy.includes('which are made, but for one that the later look at the thirteenth asked of its closing paragraph')")])
bc = get('page/broken-copies.py').split('\n'); kk = [i for i, l in enumerate(bc) if l.startswith("      ('the thirteenth addendum\\'s bound is given another number', ")]; assert len(kk) == 1
bc.insert(kk[0] + 1, "      ('the later look at the thirteenth addendum is left out', '; and once for the thirteenth, at a later look whose report is not here yet', ''),")
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-43.py', 'patch-rings-43b.py',", "'patch-rings-43.py', 'patch-rings-43b.py', 'patch-rings-44.py',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
