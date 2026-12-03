# small.py -- referee: two small look-ups in the author's np-star.tsv and one piece of arithmetic
from fractions import Fraction as F
rows = [l.rstrip('\n').split('\t') for l in open('/home/agent3/lean/lift-check/even/below/sa/np-star.tsv')]
hdr, rows = rows[0], [r for r in rows[1:] if r[0].isdigit()]
print('rows:', len(rows), 'm from', rows[0][0], 'to', rows[-1][0])
b = hdr.index('branch')
print('rows with m >= 24 whose branch of the group (5,1) is not "NS holds":', [r[0] for r in rows if int(r[0]) >= 24 and r[b] != 'NS holds'])
print('rows with m < 24 and their branch:', [(r[0], r[b]) for r in rows if int(r[0]) < 24])
t = hdr.index('tail')
print('first m with a tail term in the table:', next(r[0] for r in rows if float(r[t]) > 0))
np36 = int([r for r in rows if r[0] == '36'][0][1])
x = F(287, 10 ** 7) * 2 ** 35
lo = F(np36, 2) - x
print('2^35 * 0.0000287 =', float(x), '; NP*(36) =', np36, '; without the tail term it is 2*floor(y), y in [%.2f, %.2f): %d or %d' % (float(lo), float(lo + 1), 2 * (lo.__floor__()), 2 * ((lo + 1).__floor__())))
print('2^36 * 0.0000287 / NP*(36) =', float(2 * x / np36))
