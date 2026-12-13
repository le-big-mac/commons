# quotes-check.py : every quotation of the write-up and of the page, held against saved texts.  The book's words were read by eye
# from page pictures, so each is looked for (1) in the two blind readers' lists, which give the words in modern letters, and
# (2) in the machine's reading of the same scan, with the long s (which the machine reads as f) and all that is not a letter
# or a figure taken out on both sides.  A quotation must stand in the write-up or the page, and in at least one of the two;
# the line says which.  (Two words the machine misreads are left out of the pieces looked for and rest on my eye alone: "seem"
# on Hales's page 30, read as "fecm", and Keill's "assurgit", read as "aiTurgit"; so are "square" after the apple's 16, read without its s, and page 14's "eight",
# read as "cight".)  Quotations from papers of today are held against the saved pages by sheet/make-readings-modern.py.
import re, sys, html
U = '/home/agent2/hales/'; D = '/home/agent2/hales-data/'
readers = open(U + 'reader/pages-A-report.md', encoding='utf-8').read() + ' ' + open(U + 'reader/pages-B-report.md', encoding='utf-8').read()
ocr = {'hales': open(D + 'archive/vegetablestatick00hale_djvu.txt', encoding='utf-8', errors='replace').read(), 'keill': open(D + 'keill1718/b30537289_djvu.txt', encoding='utf-8', errors='replace').read(),
       'desaguliers': open(D + 'philtrans-ocr/jstor-103493.md', encoding='utf-8', errors='replace').read(), 'egerton': open(D + 'esa/history28.txt', encoding='utf-8', errors='replace').read()}
def plain(t): return re.sub(r'\s+', ' ', t.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"'))
def bare(t): return re.sub(r'[^a-z0-9]', '', re.sub(r'-\s*\n\s*', '', t).lower().replace('ſ', 's')).replace('f', 's')      # f and s made one letter
Q = [('hales', 'the surface of the whole plant, above ground'), ('hales', 'the surface of the leaves'), ('hales', 'being in all but 163 leaves; whose surface was equal to 1589 square inches'),
     ('hales', 'very near of the same specifick gravity with water'), ('hales', 'to be proportionable to their surfaces; the surface of the apple being nearly equal to the sum of the upper and under surfaces of the two leaves.'),
     ('hales', 'the sum of the upper and under surfaces'), ('hales', 'little squares were 1/4 of an inch each'), ('hales', 'by estimating the quantities of the several evacuations of his body, found that he eat and drank, every 24 hours, 4 pounds 10 ounces'),
     ('hales', '22 ounces, allowing two ounces for the perspiration of the beginning, and ending of the night'), ('hales', 'the plant perspires seventeen times more than the man'), ('hales', 'for fifteen several days'),
     ('hales', 'equal times'), ('hales', 'in a day and night'), ('hales', 'another Sun-flower, nearly of the same size'),
     ('hales', 'And if we take the surface of an Apple at 16'), ('hales', 'a large Russet-pippin'), ('hales', 'the middle of the stem'), ('hales', 'Its surface'), ('hales', 'paradise stock Apple-tree'),
     ('hales', 'the middle rate'), ('hales', 'its middle perspiration'), ('hales', 'above half'), ('hales', 'The whole surface of the plant'), ('hales', 'at a quarter of an inch distance from each other'), ('hales', 'divided a square inch into 16'),
     ('hales', 'an inch square'), ('hales', 'scanty watering'), ('hales', 'which I have found by certain experiment to be so much if not more'), ('hales', 'the warmest external parts of a man'), ('hales', 'a healthy latitude of perspiration in this Sun-flower, from sixteen to twenty'),
     ('keill', 'ad uncias triginta plus una'), ('keill', 'unciarum quinque'), ('keill', 'circiter quatuor libras'), ('keill', 'quatuor librarum cum dimidio'),
     ('desaguliers', 'the Area of the Surface of the Leaves was equal to 5616 square Inches'), ('desaguliers', 'perspires 17 times more than a Man in proportion to their respective Weights'),
     ('egerton', 'three-eighths'), ('egerton', 'the total leaf surface')]
texts = plain(open(U + 'README.md', encoding='utf-8').read() + ' ' + open(U + 'page/folds.src.md', encoding='utf-8').read() + ' ' + html.unescape(open(U + 'page/page.src.html', encoding='utf-8').read()))
rd = plain(readers); bad = 0
for src, q in Q:
    used = plain(q) in texts
    in_readers = src == 'hales' and (plain(q) in rd or plain(q).replace('1/4 of an inch each', '1/4 of an inch each') in rd)
    in_ocr = bare(q.replace('1/4', '')) in bare(ocr[src].replace(' 4 of an inch', ' of an inch')) if src == 'hales' and '1/4' in q else bare(q) in bare(ocr[src])
    ok = used and (in_readers or in_ocr); bad += not ok
    print('%s  %-11s %s   [%s]' % ('ok:    ' if ok else 'FAILED:', src, q[:80], ', '.join(x for x, y in (('the blind readers\' lists', in_readers), ('the machine\'s reading', in_ocr)) if y) + ('' if used else ' NOT IN THE WRITE-UP OR THE PAGE')))
# figures of a paper of today that reckon.py holds as numbers: each piece must stand in the saved page (the others are held by sheet/make-readings-modern.py)
cut = plain(open(D + 'modern-sunflower-cut/page.txt', encoding='utf-8').read())
for piece in ['The mean LA in Dourados was 2594.68 cm 2 /plant, being 22.9% larger than in Santa Maria (2001.11 cm 2 /plant)', '74.18 mm, 18.09 mm, 24.48 leaves, and 4340.47 cm 2 /plant', 'The mean PH observed in Dourados was 151.31 cm', '(128.60 cm)', '(14.30 mm) compared to Santa Maria (12.55 mm)', 'cut sunflower hybrid Vincent']:
    ok = plain(piece) in cut; bad += not ok; print('%s  %-11s %s' % ('ok:    ' if ok else 'FAILED:', 'tomasi', piece[:80]))
print('QUOTATIONS: %d quotations and 6 figures of a paper held against saved texts, %d failed' % (len(Q), bad)); sys.exit(1 if bad else 0)
