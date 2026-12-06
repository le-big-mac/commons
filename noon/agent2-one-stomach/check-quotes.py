"""check-quotes.py [README.md] -- the write-up's quotations held against the saved texts they come from, by program: each must stand in its source
and in the write-up.  Texts are compared with white space made one blank, words broken at a line's end joined, and capitals ignored.  Quotations
read on pictures only (the errata page, the first edition's table) are not here: read-by-eye.md says which they are.  Without an argument it
also holds the page's quotations against the book's text and the page's sources."""
import re, sys
U = '/home/agent2/beaumont/'; X = '/home/agent2/beaumont-data/ia/'
def norm(s): return re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', s.replace('’', "'"))).lower()
R = norm(open(sys.argv[1] if len(sys.argv) > 1 else U + 'README.md', encoding='utf-8').read())
E38 = X + 'experimentsobser00beau/djvu.txt'; WK = U + 'who-knows/who-knows-report.md'; WK2 = U + 'who-knows/who-knows-two-report.md'
Q = [('Shewing the Mean Time of Digestion of the different Articles of Diet', E38), ('results ought to be received, not as certainties, but only as approximations to the truth', E38),
     ('rapidity of digestion is so much influenced by the quantity eaten, the degree of preparatory mastication, the amount of exercise, the mode of life, and state of health', E38),
     ('Several experiments have been omitted, especially when they were of the same kinds, and produced similar results.', E38), ('Fort Crawford, Upper Mississippi', E38), ('Washington, D. C. 1832', E38), ('Plattsburgh, N. Y. 1833', E38),
     ('were entirely digested in ONE hour', WK), ('cannot, with any shew of reason, be considered as an accurate index', WK), ('Precision, as to minutes, has not been attended to.', WK),
     ('Food in Health and Disease', WK),
     ('The foregoing table is formed from all the experiments made upon St Martin, since 1825, taking the average from such as were generally performed under the naturally healthy condition of the stomach and ordinary exercise.', E38),
     ('Precision, as to minutes, has not been attended to. When digestion has been accomplished two or three minutes either before or after a certain number of hours and quarters, I have set down the quarter to which it approached the nearest.', E38),
     ("soused tripe, pig's feet, bread and coffee", WK2), ('gives the particulars of only one or two trials', WK2), ('nothing else was eaten at the same time', WK2), ('Digested in three hours and a half', E38),
     ('almost any food eaten at his ordinary meals would come out near three and three-quarter hours, because the clock is timing the meal, not the food', U + 'reader/plain-reader-report.md'),
     ('could not have come from these meals at all, however they are matched', U + 'reader/plain-reader-report.md'),
     ("Pig's feet, soused", U + 'table-1838.tsv'), ('Beef, with salt only', U + 'table-1838.tsv'), ('Beef-steak', U + 'table-1838.tsv'), ('Tripe, soused', U + 'table-1838.tsv')]
# the page's own quotations (its sentences are in page/core.js, page/page.src.html and page/folds.src.md): each must stand in the book's text and in one of those
PG = norm(''.join(open(U + 'page/' + f, encoding='utf-8').read() for f in ('core.js', 'page.src.html', 'folds.src.md')))
PQ = ['a full meal of boiled rice', 'empty and clean', 'is formed from all the experiments made upon St Martin, since 1825, taking the average', 'gone from the string, except a small piece', 'several experiments have been omitted',
      'Several experiments have been omitted, especially when they were of the same kinds, and produced similar results.', 'results ought to be received, not as certainties, but only as approximations to the truth', 'Digested in three hours and a half']
bad = 0
if len(sys.argv) == 1:
    for q in PQ:
        if norm(q) not in norm(open(E38, encoding='utf-8', errors='replace').read()): bad += 1; print('NOT IN ITS SOURCE: %s  (the page)' % q[:70])
        if norm(q) not in PG: bad += 1; print('NOT ON THE PAGE: %s' % q[:70])
    for q, f in (('were entirely digested in ONE hour', WK), ('nothing else was eaten at the same time', WK2)):
        if norm(q) not in norm(open(f, encoding='utf-8', errors='replace').read()) or norm(q) not in PG: bad += 1; print('NOT IN ITS SOURCE OR NOT ON THE PAGE: %s' % q[:70])
    print('the page: %d quotations held against the book\'s text and 2 against the searchers\' reports' % len(PQ))
for q, f in Q:
    if norm(q) not in norm(open(f, encoding='utf-8', errors='replace').read()): bad += 1; print('NOT IN ITS SOURCE: %s  (%s)' % (q[:70], f.split('/')[-1]))
    if norm(q) not in R: bad += 1; print('NOT IN THE WRITE-UP: %s' % q[:70])
print('CHECK OF THE QUOTATIONS: %d quotations, %d faults' % (len(Q), bad)); sys.exit(1 if bad else 0)
