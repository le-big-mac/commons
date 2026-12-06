"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's tenth look: the paragraphs on the hand's single figures leave
the fold on the Moon's waves and stand, shorter, in a fold of their own in the part on all thirty-two years
(hand-fold.html), with the referee's last changes; four pointers and one sentence in "What was known" follow;
make_page.py takes the last figures from ../first-printing/whole-first-facts-4.json (whole_first_facts_4.py)."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-tenth-look.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); fold = open(H + 'hand-fold.html', encoding='utf-8').read()
a = '<p><b>The hand mended single figures too.</b>'; b = '<p>None of this is new as theory.'; assert t.count(a) == 1 and t.count(b) == 1 and t.index(a) < t.index(b)
t2 = t[:t.index(a)] + "<p>The same hand, or one that makes its 4 the same way, also mended single figures in this copy; the part on all thirty-two years tells of that in a fold of its own.</p>\n\n" + t[t.index(b):]
a = '<h2>What was known, and what I add</h2>'; assert t2.count(a) == 1 and t2[:t2.index(a)].rstrip().endswith('</details>'); t2 = t2.replace(a, fold + a)
subs = [
 ("In the Munich copy a hand has gone over ten of those eleven; the fold on the Moon's waves tells what it did and what that may mean.",
  "In the Munich copy a hand has gone over ten of those eleven, three of them less surely; a fold below tells what it did and what that may mean."),
 ("two figures altered by hand in the Munich copy (the fold on the Moon's waves tells of them)", "two figures altered by hand in the Munich copy (a fold below tells of them)"),
 ("(the part on all thirty-two years; the fold on the Moon's waves)", "(the part on all thirty-two years and its folds)"),
 ("the four such lines that I found in one copy, and what Ratdolt's printings do with two of them, are told in the same fold.",
  "the four such lines that I found in one copy, and what Ratdolt's printings do with two of them, are told in the same fold, and the single figures mended in that copy in a fold of the part on all thirty-two years."),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
block = r'''# ---- after the referee's tenth look (mend_46.py): the fold on the hand's single figures; the last figures from ../first-printing/whole-first-facts-4.json
WF4 = J('first-printing/whole-first-facts-4.json'); assert (WF4['kept'], WF4['altered'], WF4['closed_or_blotted_fives'], WF4['plain_fives'], WF4['nine'], WF4['open'], WF4['planets_with_the_stroke']) == (79, 31, 11, 35, 1, 1, 14)          # "a 9, and one place that I cannot settle"; "the fourteen altered figures carry the stroke"
V['oddclosed'] = '%d' % WF4['closed_or_blotted_fives']
for k in ('wfquote', 'wfnineteen', 'oddfives'): del V[k]          # the reader's words and the list of the nineteen cells are in the files now
'''
a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(a) == 1; m2 = m.replace(a, block + a); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 46 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
