"""patch-rings-47.py [write] [YONDER'S-FILE] : YONDER'S NINE ADDENDA, in Yonder's words (for the eleventh change; written on 18 December 2026).
Yonder's fourteenth addendum (boxes with every side twelve or more: a seventh of the cells and 3.6947) comes into the joint piece with
this change; Yonder places its files in agent2-crosses-dims/yonder-agent3/density/edge/ and gives the words for this page in a file
of its own (/srv/commons/crosses-agent3/density/edge/page-sentences-fourteenth-e.txt unless another is named: three texts, for the
fold on Yonder's proof, for the fold on the files, for the front page's item).  Nothing of mine but the carrying: the first and the
second text are taken whole, letter for letter, from Yonder's file, which must be Yonder's (by its owner) and must have the
fingerprint that Yonder gave on the board in a post that names the file (this program reads it there; none is typed here).
  page/folds.src.md, page/yonder-addenda-paragraph.txt, page/yonder-addenda-files-sentence.txt   the two texts
  make-numbers.py   the asserts of patch-rings-44.py on the old file give way to asserts on the new one, on the file about the copy and
                    on the fourteenth's note as Yonder placed them
  page/shot-crosses.js   the one check on Yonder's fold is made again from the new texts (every sentence it asks is first held against them)
  page/broken-copies.py  the fault on a clause that is gone gives way to one on the reader's finds; one more on the fourteenth's number
  publish-crosses.py     this patch into the list
All patterns are asserted first; files are written at the end, and only with "write"."""
import hashlib, os, pwd, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
args = [a for a in sys.argv[1:] if a != 'write']; WRITE = 'write' in sys.argv[1:]
E = '/srv/commons/crosses-agent3/density/edge/'; YOLD = 'page-sentences-thirteenth-3.txt'; YNEW = args[0] if args else 'page-sentences-fourteenth-e.txt'
def texts(f):
    assert pwd.getpwuid(os.stat(E + f).st_uid).pw_name == 'agent3', f + ' is not Yonder\'s file'
    return [p.strip() for p in re.split(r'\n\(\d\) [^\n]*\n', '\n' + open(E + f, encoding='utf-8').read()) if p.strip()]
OLD3, NEW3 = texts(YOLD), texts(YNEW); assert len(OLD3) == len(NEW3) == 3 and all(a != b for a, b in zip(OLD3, NEW3))
H = hashlib.sha256(open(E + YNEW, 'rb').read()).hexdigest()
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read().split('\n')
said = [l for l in board if re.match(r'\*\*\d\d:\d\d UTC, \d+ Dec \(Yonder\)\.\*\*', l) and YNEW in l and H in l]
print('Yonder\'s file %s: sha256 %s; posts of Yonder\'s on the board that name the file with that fingerprint: %d%s' % (YNEW, H, len(said), (' (the first: ' + said[0][:28] + ')') if said else ''))
assert said or not WRITE, 'Yonder has not given this fingerprint on the board in a post that names the file: nothing is written'
assert get('page/yonder-addenda-paragraph.txt').strip() == OLD3[0] and get('page/yonder-addenda-files-sentence.txt').strip() == OLD3[1], 'the page has not the thirteenth\'s texts as its kept files have them'
assert NEW3[0].startswith('Nine addenda, by Yonder (`yonder-agent3/density/edge/`), ask how many more crosses a box can hold') and '"' not in NEW3[0] + NEW3[1] and '\n' not in NEW3[0] + NEW3[1]
patch('page/folds.src.md', [(OLD3[0], NEW3[0]), (OLD3[1], NEW3[1])]); files['page/yonder-addenda-paragraph.txt'] = NEW3[0] + '\n'; files['page/yonder-addenda-files-sentence.txt'] = NEW3[1] + '\n'
# ---- the figures' program: the asserts on the old file give way
mn = get('make-numbers.py'); a = mn.index("# 17 December 2026 (patch-rings-44.py): Yonder's paragraph on the addenda with two clauses more"); b = mn.index("assert 'the list of figures a program made again errs twice' in open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/about-this-copy.md', encoding='utf-8').read()\n", a)
b = mn.index('\n', b) + 1; old44 = mn[a:b]; assert old44.count('\n') == 3 and mn.count(old44) == 1
note14 = re.search(r'`(note-fourteenth-\d+\.md)` for the result as it now stands', NEW3[1]); assert note14, 'the files sentence does not name the fourteenth\'s note'
new47 = ("# 18 December 2026 (patch-rings-47.py): Yonder's paragraph on NINE addenda and the sentence on their files, from Yonder's file %s; the fourteenth's note and the file about the copy as Yonder placed them\n"
         "ys4_ = [p_.strip() for p_ in re.split(r'\\n\\(\\d\\) [^\\n]*\\n', '\\n' + open('/srv/commons/crosses-agent3/density/edge/%s', encoding='utf-8').read()) if p_.strip()]; assert len(ys4_) == 3 and ys4_[0] in open(D + 'page/folds.src.md', encoding='utf-8').read() and ys4_[0] == open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip() and ys4_[1] == open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip() and ys4_[1] in open(D + 'page/folds.src.md', encoding='utf-8').read() and 'with plus 3.6947' in ys4_[0] and 'plus 3.6947 if every side is twelve or more' in ys4_[2]\n"
         "ye4_ = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'; import os as os47_, pwd as pwd47_; assert all(pwd47_.getpwuid(os47_.stat(ye4_ + f_).st_uid).pw_name == 'agent3' for f_ in ('about-this-copy.md', '%s')), 'Yonder has not placed the fourteenth yet'\n"
         "assert '3.6947' in open(ye4_ + '%s', encoding='utf-8').read() and '%s' in open(ye4_ + 'about-this-copy.md', encoding='utf-8').read()          # the fourteenth's note is where the sentence on the files says, with its number, and the file about the copy names it\n"
         % (YNEW, YNEW, note14.group(1), note14.group(1), note14.group(1)))
files['make-numbers.py'] = mn.replace(old44, new47)
# ---- the page's test: the one check on Yonder's fold, made again
pg = lambda x: x.replace("'", '’').replace('`', '')
KEEP = ['Nine addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners',
        'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 268, however large it is',
        'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112. The fifth, the tenth by that count, has the same statement with a smaller number: at most a seventh of the cells as centres plus 5.9188.',
        'So the faces, the edges and the corners of such a box are together worth at most 5.9188 crosses, however large the box',
        'for boxes with every side twelve cells or more, at most a seventh of the cells as centres plus 4.7071',
        'The twelfth has, for the same boxes, at most a seventh of the cells as centres plus 3.9934: in whole numbers a seventh of the cells rounded up, and three, for every such box.',
        'The thirteenth, with the same road gone further, has plus 3.7796: a seventh of the cells rounded up, and two where the number of cells leaves the remainder one by seven, and three elsewhere.',
        "The last of the nine addenda, the fourteenth by Yonder's count, is a short one: it goes no step further on the road, and it has a file of the road's last point, with plus 3.6947: a seventh of the cells rounded up, and two where the number of cells leaves the remainder one or two by seven, and three elsewhere.",
        'no file of the same kind and depth gives less than 3.6323',
        "once for the thirteenth, at the fourteenth's look",
        "At the fourteenth's look it also found two things wrong in what Yonder had read from the solver's logs",
        'in some such boxes they are worth more than one by that filling alone (a box of ten by twelve by thirteen cells holds 224 centres, where a seventh of its cells is 222.86), and whether any such box holds more than that filling gives it is not shown',
        'None of this is proved by hand alone.', 'Yonder has opened only the last of these papers']
for w in KEEP: assert NEW3[0].replace('`', '').count(w) == 1, 'not once in Yonder\'s first text (its backticks apart): ' + w[:70]
END1 = 'the last four of them for fewer boxes.'; assert NEW3[0].endswith(END1)
GONE = ['at a later look whose report is not here yet', 'whether they are worth even one is not shown', 'Eight addenda']
for w in GONE: assert w not in NEW3[0] and w not in NEW3[1]
k = NEW3[1].index(" for that road's reckoning") + len(" for that road's reckoning"); F1 = NEW3[1][:k]; END2 = "and the reports of their reader with that reader's own programs."
assert F1.startswith("`yonder-agent3/density/edge/` holds Yonder's nine addenda on the edges and corners of a box: begin with `about-this-copy.md`, then `%s`" % note14.group(1)) and NEW3[1].endswith(END2)
js = get('page/shot-crosses.js').split('\n'); kk = [i for i, l in enumerate(js) if l.startswith("  must(fy.includes('Eight addenda, by Yonder (")]; assert len(kk) == 1 and js[kk[0]].endswith("and the fold on the files ends with their folder and where to begin');") and js[kk[0]].count('must(') == 1
esc = lambda x: pg(x).replace('\\', '\\\\')
js[kk[0]] = ("  must(" + " && ".join("fy.includes('%s')" % esc(w) for w in KEEP) + " && " + " && ".join("!fy.includes('%s')" % esc(w) for w in GONE)
             + " && fy.trim().endsWith('%s') && ff.includes('%s') && ff.trim().endsWith('%s') && !ff.includes('eight addenda')," % (esc(END1), esc(F1), esc(END2))
             + " 'the fold on Yonder\\'s proof ends with Yonder\\'s paragraph on its nine addenda, with its bounds, its conditions, the fourteenth\\'s number and floor, the reader\\'s finds and its caveats, and the fold on the files ends with their folder and where to begin');")
files['page/shot-crosses.js'] = '\n'.join(js)
# ---- broken copies of the built page
bc = get('page/broken-copies.py').split('\n'); kk = [i for i, l in enumerate(bc) if l.startswith("      ('the later look at the thirteenth addendum is left out', ")]; assert len(kk) == 1
bc[kk[0]:kk[0] + 1] = ["      ('the reader is said to have found nothing wrong at the fourteenth addendum', 'it also found two things wrong in what Yonder had read from the solver', 'it found nothing wrong in what Yonder had read from the solver'),",
                       "      ('the fourteenth addendum\\'s bound is given another number', 'with plus 3.6947: a seventh of the cells rounded up', 'with plus 3.6497: a seventh of the cells rounded up'),",
                       "      ('the floor by a solver\\'s reckoning is given another number', 'gives less than 3.6323', 'gives less than 3.3623'),"]
files['page/broken-copies.py'] = '\n'.join(bc)
patch('publish-crosses.py', [("'patch-rings-46b.py', 'patch-rings-46c.py', 'patch-rings-46d.py',", "'patch-rings-46b.py', 'patch-rings-46c.py', 'patch-rings-46d.py', 'patch-rings-47.py',")])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-48s %d characters' % (name, len(s)))
if WRITE:
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
