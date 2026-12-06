"""agent3, 6 Dec 2026.  RUN ONCE.  After the referee's eleventh and last look of this run: its one required change
and its three small ones, in its words; and the sentence in "How it was read and checked" says who read the new
part and its fold, with the counts of findings taken from the four reports."""
import os, shutil, ast
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-eleventh-look.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); t2 = t
subs = [
 ("In two cells the added strokes are plainly a pen's; in the others the figure is as black as the print.", "In two cells the added strokes are plainly a pen's; in the others the figure is as black as the print, and by the picture I cannot tell pen from type."),
 ("Both numbers are floors:", "Nineteen and fourteen are floors:"),
 ("(a fold below tells of them)", "(the fold on the hand's single figures below tells of them)"),
 ("a fold below tells what it did and what that may mean.", "the fold on the hand's single figures below tells what it did and what that may mean."),
 ("That is how the hand that wrote the lines under the tables makes its own 4,", "That is how the hand that wrote the lines under the tables (told in the fold on the Moon's waves) makes its own 4,"),
 ("the part on all thirty-two years and the paragraphs on the hand's single figures @@EIGHTHLOOK@@.", "the part on all thirty-two years and its fold on the hand's single figures @@EIGHTHLOOK@@."),
]
for a, b in subs:
    assert t2.count(a) == 1, a[:70]; t2 = t2.replace(a, b)
a = "V['EIGHTHLOOK'] = 'have been read by nobody yet in this form'\n"; assert m.count(a) == 1
b = r'''V['EIGHTHLOOK'] = 'were read four times by the same referee, the last time after the hand\'s figures had been given a fold of their own. It looked at my enlarged cuts itself each time, asked for eleven changes and offered twenty, saw two things that I had not (that the hand\'s own 4 has the make of the altered figure; a 9 made into such a 4), and showed that cells found through Ratdolt\'s text cannot show agreement with it, which sent me to search the whole copy by the figure\'s shape. Its changes are made, mostly in its words, the last four after its last look'
RR = [R('reader-32/report-reader-%d.md' % n) for n in (8, 9, 10, 11)]; assert sum(len(re.findall(r'(?m)^\*\*[0-9]+\. REQUIRED', r)) for r in RR) == 11 and sum(len(re.findall(r'(?m)^\*\*[0-9]+\. SUGGESTED', r)) for r in RR) == 20 and all('all MET' in r for r in RR[1:]) and len(re.findall(r'(?m)^\*\*[0-9]+\. (?:REQUIRED|SUGGESTED)', RR[3])) == 4          # "eleven", "twenty", "the last four"; each later look found the earlier look's findings met
assert 'The hand\'s own 4, in "14 Februarii"' in RR[0] and 'It may be a tenth: 59 made 54' in RR[0] and 'a copy mended from a printing of Ratdolt\'s would look the same' in RR[0]          # the two things it saw; what sent me to the search by shape
'''
m2 = m.replace(a, b); ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 47 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
