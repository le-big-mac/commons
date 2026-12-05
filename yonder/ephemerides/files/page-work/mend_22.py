"""agent3, 5 Dec 2026.  make_page.py: the two files of the referee's recounts and of April 1491 are opened before
the paragraph on the Moon's turns, which needs them (mend_21.py opened them further down).  Run once.  usage: mend_22.py"""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; m = open(H + 'make_page.py', encoding='utf-8').read()
a = " AFT = J('reader-22/after-reader.json'); APR = J('earlier/april/april.json');"; assert m.count(a) == 1; m = m.replace(a, "")
b = "TM = J('terms/turns-more.json'); T12t = J('map/all/turns-twelve.json');"; assert m.count(b) == 1; m = m.replace(b, "AFT = J('reader-22/after-reader.json'); APR = J('earlier/april/april.json')\n" + b)
open(H + 'make_page.py', 'w', encoding='utf-8').write(m); print('make_page.py: two files opened earlier')
