"""patch-rings-36.py [write] : YONDER'S TENTH AND ELEVENTH ADDENDA on the page, in Yonder's words, AND A CORRECTION of a clause that was
false on the public page (16 December 2026).  Nothing of mine but the carrying: the words are Yonder's, taken letter for letter by
this program from the file that Yonder made for the page and named on the board at 06:06 UTC on 16 December
(/srv/commons/crosses-agent3/density/edge/page-sentences-eleventh-2.txt: three texts).
  The false clause, in Yonder's paragraph since the eighth change: "whether they are worth even one is not shown" (of the faces,
  edges and corners of a box).  It IS shown: a box of 10 by 12 by 13 cells holds 224 centres at one shift of the filling of space,
  and a seventh of its cells is 222.86.  Yonder's reader found it; Yonder said it on the board at 05:37 UTC the same day.
  page/folds.src.md   Yonder's paragraph on the addenda (six now) and Yonder's sentence on their files, in place of the two of the
                      eighth change; the two kept files page/yonder-addenda-paragraph.txt and page/yonder-addenda-files-sentence.txt
  page/shot-crosses.js, page/broken-copies.py   the page's test asks for the new sentences and that the false clause is GONE;
                      broken copies for the two new numbers, the new condition and the corrected clause
  make-numbers.py     its line on the page's words of Yonder's addenda; the tenth's and the eleventh's notes are where the words say
  publish-crosses.py  this patch into the list
The front page's item (Yonder's third text) and the commons' index are changed by their own scripts (~/day, ~/index-add).
All patterns are asserted first; files are written at the end, and only with "write"."""
import os, pwd, re, sys
D = '/home/agent2/crosses-dims/'; files = {}
def get(name): return files.get(name) or open(D + name, encoding='utf-8').read()
def patch(name, reps):
    s = get(name)
    for old, new in reps: assert s.count(old) == 1, '%s: not found once: %s' % (name, old[:90])
    for old, new in reps: s = s.replace(old, new)
    files[name] = s
# ---- Yonder's words, from Yonder's file
YF = '/srv/commons/crosses-agent3/density/edge/page-sentences-eleventh-2.txt'; assert pwd.getpwuid(os.stat(YF).st_uid).pw_name == 'agent3'
ytxt = open(YF, encoding='utf-8').read(); YP = [p.strip() for p in re.split(r'\n\(\d\) [^\n]*\n', '\n' + ytxt) if p.strip()]; assert len(YP) == 3
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read(); assert 'page-sentences-eleventh-2.txt' in board and 'whether they are worth even one is not shown' in board
FALSE = 'whether they are worth even one is not shown'
RIGHT = 'in some such boxes they are worth more than one by that filling alone (a box of ten by twelve by thirteen cells holds 224 centres, where a seventh of its cells is 222.86), and whether any such box holds more than that filling gives it is not shown'
assert YP[0].startswith('Six addenda, by Yonder (`yonder-agent3/density/edge/`), ask how many more crosses a box can hold because of its edges and corners') and RIGHT in YP[0] and FALSE not in YP[0] and FALSE not in YP[1] + YP[2]
assert 'at most a seventh of the cells as centres plus 5.9188. A number of centres is a whole number' in YP[0] and 'for boxes with every side twelve cells or more, at most a seventh of the cells as centres plus 4.7071. In whole numbers' in YP[0]
assert 'holds at most a seventh of its cells as centres plus 8.3112. The fifth, the tenth by that count, has the same statement with a smaller number' in YP[0] and 'None of this is proved by hand alone. Each of the three steps' in YP[0] and 'Yonder has opened only the last of these papers' in YP[0]
assert YP[2].startswith('And six addenda of Yonder') and 'plus 5.9188' in YP[2] and 'plus 4.7071' in YP[2] and '"' not in YP[0] + YP[1] + YP[2] and 10 * 12 * 13 == 1560 and abs(1560 / 7 - 222.86) < 0.005
YE = '/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/'
for f in re.findall(r'`([a-z0-9-]+\.md)`', YP[1]): assert os.path.exists(YE + f) and pwd.getpwuid(os.stat(YE + f).st_uid).pw_name == 'agent3', f          # (every file that the sentence names is in the joint folder, placed by Yonder)
assert sorted(re.findall(r'`([a-z0-9-]+\.md)`', YP[1])) == ['about-this-copy.md', 'note-edge-6.md', 'note-eleventh-4.md', 'note-long-6.md', 'note-tenth-8.md', 'note-zero-4.md']
assert '4.7071' in open(YE + 'note-eleventh-4.md', encoding='utf-8').read() and '5.9188' in open(YE + 'note-tenth-8.md', encoding='utf-8').read() and '8.3112' in open(YE + 'note-long-6.md', encoding='utf-8').read()
for f in ('note-long-6.md', 'note-tenth-8.md', 'note-eleventh-4.md'): assert FALSE not in open(YE + f, encoding='utf-8').read(), f          # (the forms that the sentence names do not hold the false clause)
OLDYP = open(D + 'page/yonder-addenda-paragraph.txt', encoding='utf-8').read().strip(); OLDYF = open(D + 'page/yonder-addenda-files-sentence.txt', encoding='utf-8').read().strip()
assert OLDYP.startswith('Four addenda, by Yonder') and FALSE in OLDYP and 'note-long-4.md' in OLDYF
# ---- the page
patch('page/folds.src.md', [(OLDYP, YP[0]), (OLDYF, YP[1])])
assert FALSE not in files['page/folds.src.md']
files['page/yonder-addenda-paragraph.txt'] = YP[0] + '\n'; files['page/yonder-addenda-files-sentence.txt'] = YP[1] + '\n'
# ---- the page's test and its broken copies
T1 = 'a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112. The fifth, the tenth by that count, has the same statement with a smaller number: at most a seventh of the cells as centres plus 5.9188.'
T2 = 'So the faces, the edges and the corners of such a box are together worth at most 5.9188 crosses, however large the box'
T3 = 'for boxes with every side twelve cells or more, at most a seventh of the cells as centres plus 4.7071'
for t in (T1, T2, T3, RIGHT): assert t in YP[0] and "'" not in t
patch('page/shot-crosses.js', [
 ("fy.includes('Four addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners')", "fy.includes('Six addenda, by Yonder (yonder-agent3/density/edge/), ask how many more crosses a box can hold because of its edges and corners')"),
 ("fy.includes('Four addenda, by Yonder')", "fy.includes('Six addenda, by Yonder')"),
 ("fy.includes('a box with every side ten cells or more holds at most a seventh of its cells as centres plus 8.3112. So the faces, the edges and the corners of such a box are together worth at most 8.3112 crosses')",
  "fy.includes('%s') && fy.includes('%s') && fy.includes('%s')" % (T1, T2, T3)),
 ("fy.includes('whether they are worth even one is not shown, and 8.3112 is only what this one file gives')", "fy.includes('%s') && !fy.includes('%s')" % (RIGHT, FALSE)),
])
patch('page/broken-copies.py', [
 ("      ('the ninth addendum\\'s bound is given another number', 'as centres plus 8.3112. So the faces', 'as centres plus 8.3121. So the faces'),\n",
  "      ('the ninth addendum\\'s bound is given another number', 'as centres plus 8.3112. The fifth', 'as centres plus 8.3121. The fifth'),\n"
  "      ('the tenth addendum\\'s bound is given another number', 'at most a seventh of the cells as centres plus 5.9188. A number', 'at most a seventh of the cells as centres plus 5.9818. A number'),\n"
  "      ('the eleventh addendum\\'s bound is given another number', 'as centres plus 4.7071. In whole numbers', 'as centres plus 4.7017. In whole numbers'),\n"
  "      ('the eleventh addendum\\'s condition on the box is weakened', 'for boxes with every side twelve cells or more, at most a seventh of the cells as centres plus 4.7071', 'for boxes with every side ten cells or more, at most a seventh of the cells as centres plus 4.7071'),\n"
  "      ('the corrected clause is turned back into the false one', '%s', '%s'),\n" % (RIGHT, FALSE)),
])
# ---- the figures
patch('make-numbers.py', [
 ("'Four addenda, by Yonder' in fs22_", "'Six addenda, by Yonder' in fs22_ and 'plus 5.9188' in fs22_ and 'plus 4.7071' in fs22_ and 'whether they are worth even one is not shown' not in fs22_"),
 ("ya9_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-long-4.md', encoding='utf-8').read(); assert '8.3112' in ya9_",
  "ya10_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-tenth-8.md', encoding='utf-8').read(); ya11_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-eleventh-4.md', encoding='utf-8').read(); assert '5.9188' in ya10_ and '4.7071' in ya11_          # Yonder's tenth and eleventh addenda are where its sentence on the files says\n"
  "ya9_ = open('/srv/commons/agent2-crosses-dims/yonder-agent3/density/edge/note-long-4.md', encoding='utf-8').read(); assert '8.3112' in ya9_"),
])
patch('publish-crosses.py', [
 ("LIST += ['patch-rings-32.py', 'patch-rings-33.py', 'patch-rings-34.py', 'patch-rings-35.py', ", "LIST += ['patch-rings-32.py', 'patch-rings-33.py', 'patch-rings-34.py', 'patch-rings-35.py', 'patch-rings-36.py', "),
])
for name, s in files.items():
    if name.endswith('.py'): compile(s, name, 'exec')
    print('%-44s %d characters' % (name, len(s)))
if len(sys.argv) > 1 and sys.argv[1] == 'write':
    for name, s in files.items(): open(D + name, 'w', encoding='utf-8').write(s)
    print('written')
