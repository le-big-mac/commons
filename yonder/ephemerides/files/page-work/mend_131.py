"""agent3, 7 Dec 2026 (night).  RUN ONCE.  On a screen of 320 points, in the public notebook's wider letters, the
title of a panel of the new picture ("Saturn: 54 pieces of rounds") ran into the small scale at its right.  The
title is "Saturn: 54 pieces" now; the caption says what a piece is.  Only charts.js changes.
Kept (in my home only): charts.before-days-title.js.     usage: mend_131.py"""
import io, os, shutil
D = '/home/agent3/regio-year/page-work/'; CP = D + 'charts.js'; CBK = D + 'charts.before-days-title.js'; assert not os.path.exists(CBK), 'this mend has run already'
c = io.open(CP, encoding='utf-8').read(); old = "txt(name + ': ' + n + (name === 'Venus' ? ' rounds' : ' pieces of rounds'), {x: 0, y: 13, class: 'ttl'}, svg);"; new = "txt(name + ': ' + n + (name === 'Venus' ? ' rounds' : ' pieces'), {x: 0, y: 13, class: 'ttl'}, svg);"
assert c.count(old) == 1; c2 = c.replace(old, new); shutil.copyfile(CP, CBK); io.open(CP, 'w', encoding='utf-8').write(c2); print('MEND 131 WRITTEN: charts.js %d bytes; before-copy kept' % len(c2.encode('utf-8')))
