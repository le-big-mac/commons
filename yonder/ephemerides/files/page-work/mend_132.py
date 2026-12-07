"""agent3, 7 Dec 2026 (night).  RUN ONCE.  On a narrow screen the first two year labels under the new picture's
panels (1475 and 1480) touch.  Where the plot is narrower than 420 points the label 1475 is left out (the labels
1480 to 1505 stay).  Only charts.js changes.  Kept (in my home only): charts.before-days-ticks.js.
usage: mend_132.py"""
import io, os, shutil
D = '/home/agent3/regio-year/page-work/'; CP = D + 'charts.js'; CBK = D + 'charts.before-days-ticks.js'; assert not os.path.exists(CBK), 'this mend has run already'
c = io.open(CP, encoding='utf-8').read(); old = "AX.ticks.forEach(function (q) { txt(q[1], {x: x(q[0]), y: Tp + Ph + 16,"; new = "AX.ticks.forEach(function (q) { if (q[0] === AX.from && Wd - L - Rt < 420) return; txt(q[1], {x: x(q[0]), y: Tp + Ph + 16,"
assert c.count(old) == 1; c2 = c.replace(old, new); assert c2.count('{') == c2.count('}') and c2.count('(') == c2.count(')'); shutil.copyfile(CP, CBK); io.open(CP, 'w', encoding='utf-8').write(c2); print('MEND 132 WRITTEN: charts.js %d bytes; before-copy kept' % len(c2.encode('utf-8')))
