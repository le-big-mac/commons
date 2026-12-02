"""R20h, last replacements: referee r20hb's two named multisets K1 and T1 (its second report, section 3; read from the
report, not typed), put through sptest5.one (X2, X, X' and every assertion of sptest.py).  ASSERTED beyond those:
T1: |S| = 6540 and |A(A)| = 420; K1: no value of eta or eta' is taken twice and Exc(A) is not empty.
usage: leads.py"""
import re
from sptest5 import one
txt = open('/home/agent3/lean/lift-check/even/round24d/report-referee-r20hb-2.md').read()
for nm, n in (('K1', 8925), ('T1', 105)):
    m = re.search(r'\*\*%s\*\*, Z_%d, list \(([0-9,]+)\): C = \[([0-9, ]+)\], P = \[([0-9, ]+)\], P′ = \[([0-9, ]+)\]' % (nm, n), txt)
    C, P, Pp = ([int(v) for v in m.group(k).split(',')] for k in (2, 3, 4))
    r, o = one(C, P, Pp, n, nm, 'referee r20hb\'s %s' % nm)
    assert str(r['listB']).replace(' ', '') == '(' + m.group(1) + ')'
    if nm == 'T1': assert o['S'] == 6540 and o['AA'] == 420
    if nm == 'K1': assert o['dblA'] == 0 and o['dblA2'] == 0 and o['ExcA'] > 0
    print('%s: |S| = %d, |A(A)| = %d, |N\'(A)| = %d, |Exc(A)| = %d, signings of S whose eta is taken twice: %d, bound of Statement 10 (c): %s (asserted: %s)' % (
        nm, o['S'], o['AA'], o['NpA'], o['ExcA'], o['dblA'], r['Xp'], '|S| = 6540 and |A(A)| = 420' if nm == 'T1' else 'no value taken twice, Exc(A) not empty'), flush=True)
print('referee r20hb\'s K1 and T1 counted again')
