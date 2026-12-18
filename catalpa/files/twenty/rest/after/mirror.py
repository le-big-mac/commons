"""AFTER-LOOK (made knowing the run): Busch's constant for each of the thirteen stars of Auwers's table AS AUWERS PRINTS IT (his p. 645, the column
under "Busch", read on the scan: a departure from 20.4451), beside a plain fit of Busch's own lines for the star with the sign as the book has it
(n = r) and with the right sign. For a star whose sums are turned the two fits are mirrors about 20.255, and Busch's figure should stand by the first.
The two lines of day "17, 18" need no mending here (no date is used but the year).
usage: mirror.py"""
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys
sys.path.insert(0, os.path.expanduser('~/busch/rest/src'))
import rest as R
S0 = R.S0
names = R.load_names(); t5, P5, r5 = S0.load_table(); tr, Pr, rr = R.load_rest()
table = dict(t5); table.update(tr); P = dict(P5); P.update(Pr); rules = dict(r5); rules.update(rr)
psec = {T: P[T][3] for T in table}
BUSCH = {'S02': -0.552, 'S04': -0.592, 'S06': +0.469, 'S08': -1.278, 'S09': -1.089, 'S13': -0.229, 'S14': +1.658, 'S15': -0.597, 'S16': -0.871, 'S17': -0.984, 'IH': -0.241, 'XD': +0.512, 'BC': -1.064}
print('star, sense; Busch\'s constant by Auwers\'s table; a plain fit of his lines with the book\'s sign, with the right sign (+- plain); Busch less each')
nb = nr = 0
for T in BUSCH:
    kb = 20.4451 + BUSCH[T]
    book = R.joint({T: table[T]}, psec, {T: 1.0}, {T: 0.0}, -1.0, 'B'); right = R.joint({T: table[T]}, psec, {T: float(rules[T])}, {T: 0.0}, -1.0, 'B')
    d1 = kb - book['K']; d2 = kb - right['K']
    print('   %-4s %-13s sense %+d   Busch %.3f   book\'s sign %.3f   right sign %.3f (+- %.2f)   Busch less: %+.3f, %+.3f%s' % (T, names[T][1], rules[T], kb, book['K'], right['K'], right['sK'], d1, d2,
          '' if rules[T] > 0 else ('   <- stands by the book\'s sign' if abs(d1) < abs(d2) else '   <- stands by the right sign')))
