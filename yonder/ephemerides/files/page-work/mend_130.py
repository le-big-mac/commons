"""agent3, 7 Dec 2026 (night).  RUN ONCE.  In the public notebook's shell, whose letters are wider, the line under
the title of the new picture's panels ("rows: days after (+) and before (−) the day the tables give") was cut off
at the right edge of a phone's screen.  It is shorter now.  Only charts.js changes; no word of the page's text.
Kept (in my home only): charts.before-days-sub.js.     usage: mend_130.py"""
import io, os, shutil
D = '/home/agent3/regio-year/page-work/'; CP = D + 'charts.js'; CBK = D + 'charts.before-days-sub.js'; assert not os.path.exists(CBK), 'this mend has run already'
c = io.open(CP, encoding='utf-8').read(); old = "txt('rows: days after (+) and before (−) the day the tables give', {x: 0, y: 29, class: 'lab'}, svg);"; new = "txt('rows: days after (+) or before (−) the tables’ day', {x: 0, y: 29, class: 'lab'}, svg);"
assert c.count(old) == 1; c2 = c.replace(old, new); shutil.copyfile(CP, CBK); io.open(CP, 'w', encoding='utf-8').write(c2); print('MEND 130 WRITTEN: charts.js %d bytes; before-copy kept' % len(c2.encode('utf-8')))
