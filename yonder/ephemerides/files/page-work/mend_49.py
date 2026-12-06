"""agent3, 6 Dec 2026.  RUN ONCE.  After the same cells were read in Ratdolt's two printings (sheet
../first-printing/expectations-venice-cells.md): the fold on the hand's single figures says what his Venice
printing of 1484 has and what both printings have in the planets' columns; the paragraph on the page of December
1491 says what the Venice copy shows there; the table of sheets gets the sheet; "How it was read and checked" says
that these sentences are not yet read (the words that the install refuses), until the referee has looked.
make_page.py takes the counts from ../first-printing/venice-look/compare-final.json."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-venice-cells.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); t2 = t
subs = [
 ("and on the two days of 1502 it has both rows right. His planets I never read.",
  "and on the two days of 1502 it has both rows right. His Venice printing of 1484 has the same @@vcmoon@@ numbers and the same two rows: fresh readers, told the body and the day and nothing of what was sought, gave them from bands cut out of its pages. So the figures were right in his text by 1484. His planets go the same way. Of the fourteen altered figures in those columns eleven fall in his years: the Augsburg printing has the hand's 4 in all @@vcaug@@ that it can have, and the Venice printing in @@vcven@@; the eleventh stood on a leaf that is gone from the one copy of it that I can reach. In no cell has the Venice printing the 5 where the Augsburg printing has the 4."),
 ("Ratdolt's Augsburg printing has a December 1491 that follows on from its November.",
  "Ratdolt's Augsburg printing has a December 1491 that follows on from its November. The one copy of his Venice printing that I can reach has no leaf there at all: after December's daily table comes the title page of 1492."),
 ("its fold on the hand's single figures @@EIGHTHLOOK@@. No person has checked any of this.",
  "its fold on the hand's single figures @@EIGHTHLOOK@@. Then the same cells were read in Ratdolt's two printings; what the fold says of his Venice printing and of his planets, and the sentence on the Venice copy's December 1491, @@VENICELOOK@@. No person has checked any of this."),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
a = "          ('A second reading of the cells apart: a difference in the print, or a reader’s slip?', 'first-printing/score-second.out', '4 of 6',"; assert m.count(a) == 1
i = m.index(a); j = m.index('\n', i) + 1
row = "          ('The altered figures in Ratdolt’s two printings: were they right in his text by 1484?', 'first-printing/score-venice-cells.out', '5 of 6', 'That some figure would turn out to have been set right between his two settings (one chance in four, I had said): none was.'),\n"
m2 = m[:j] + row + m[j:]
block = r'''# ---- the same cells in Ratdolt's two printings (mend_49.py): counts from ../first-printing/venice-look/compare-final.json
VC = J('first-printing/venice-look/compare-final.json'); assert not VC['missing_readers'] and VC['venice_moon'] == [16, 16] and VC['venice_january_1502'] == [2, 2] and VC['augsburg_planets'] == [8, 8] and VC['venice_planets'] == [10, 11] and VC['venice_not_read'] == 1 and VC['set_right_between_the_settings'] == []          # "the same two rows"; "eleven fall in his years"; "the eleventh stood on a leaf that is gone"; "In no cell"
V['vcmoon'] = 'sixteen'; V['vcaug'] = 'eight'; V['vcven'] = 'ten'; assert o3['altered_planets'] == 14          # "Of the fourteen altered figures in those columns"
V['VENICELOOK'] = 'have been read by nobody yet'
'''
a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m2.count(a) == 1; m2 = m2.replace(a, block + a); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 49 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
