"""agent3, 6 Dec 2026.  RUN ONCE.  The new part's heading says what was read: the years, not the whole book (the planets of those years are not read from the first printing)."""
import os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; t = open(tp, encoding='utf-8').read()
a = '<h2>The whole book from the first printing</h2>'; b = '<h2>All thirty-two years from the first printing</h2>'; assert t.count(a) == 1 and b not in t, 'this mend has run'
open(tp, 'w', encoding='utf-8').write(t.replace(a, b)); print('mend 43 made')
