"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's twelfth look: its three changes of wording, in its words (the
figures "stood" in his text; what I cannot tell of the Venice copy's missing leaf, and the coincidence named; three
cells with a plain stroke in years that no printing of his holds), and the sentence on who read these places."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-twelfth-look.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); t2 = t
subs = [
 ("So the figures were right in his text by 1484.", "So the figures stood in his text by 1484."),
 ("The one copy of his Venice printing that I can reach has no leaf there at all: after December's daily table comes the title page of 1492.",
  "The one copy of his Venice printing that I can reach has no leaf there at all: after December's daily table comes the title page of 1492. Whether that leaf was lost from the copy or never printed I cannot tell; the copy lacks the like leaf at the end of 1497 as well. So two witnesses fail at this same page, the Munich copy with a wrong page and the Venice copy with none, and that may be no chance. A second copy of either would tell."),
 ("and one altered cell with a plain stroke, of 11 December 1481, and that of 2 August 1475 if it is altered, lie in years that no printing of his holds, as far as the catalogue's list tells.",
  "and three altered cells with a plain stroke, the Moon's of 11 December 1481 and two of the planets' in 1479 and 1480, and that of 2 August 1475 if it is altered, lie in years that no printing of his holds, as far as the catalogue's list tells."),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
a = "V['VENICELOOK'] = 'have been read by nobody yet'\n"; assert m.count(a) == 1
b = r'''V['VENICELOOK'] = 'were read by the same referee, which looked at six of the bands itself, found the counts borne out and offered three changes of wording, made in its words'
R12 = R('reader-32/report-reader-12.md'); assert 'I checked bands 03, 15, 17, 19, 24 and 34' in R12 and len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', R12)) == 0 and 'So the figures stood in his text by 1484.' in R12 and 'Two witnesses now fail at this same page' in R12 and 'three altered cells with a plain stroke' in R12          # "six of the bands"; nothing required; the three wordings are its own
LOOK2 = R('first-printing/my-look-cells.md'); assert 'picture 351 is the daily table of December 1497, and picture 352 the title page of 1498' in LOOK2 and 'September 1479' in R('first-printing/odd/planets-look.md') and 'July 1480' in R('first-printing/odd/planets-look.md')          # "the like leaf at the end of 1497"; the two planets' cells of 1479 and 1480
'''
m2 = m.replace(a, b); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 50 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
