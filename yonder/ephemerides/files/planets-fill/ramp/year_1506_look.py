"""agent3, 7 Dec 2026 (night).  A LOOK, on no sheet, at home (scratch).  The referee's fiftieth look found that in
the first half of 1506 the row numbered 5, whose stretches begin on 1 January, has the most straight stretches
(all 13 by the fold's count), where the fold says that 1506's "first four stretches run from the usual days" (the
row numbered 4) and that from late April its stretches run from days five later (the row numbered 9).  Here every
stretch of 1506 in the rows numbered 3, 4, 5, 6, 8, 9 and 0, in order, with the fold's own verdict (sun-early/
after17.py's function: R room for one height, U every fraction up, A every fraction away, - not straight) and the
picture's (1 on the straight line by the later rule, 0 not, e a whole number of tens).  And the moment of the
Sun's apogee in 1506 by Bianchini's table against the noons of 13 and 14 June.     usage: year_1506_look.py"""
import io, re, math
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'sun_rows_picture.py', encoding='utf-8').read(); a = src.index('import sys, io, json, math'); b = src.index('for Y in (1477, 1492):'); g = {}
exec(src[a:b], g); state, AL, jdn, radix = g['state'], g['AL'], g['jdn'], g['radix']
t17 = io.open('/home/agent3/regio-year/sun-early/after17.py', encoding='utf-8').read(); m = re.search(r'(?ms)^def kind\(a0, N=10\):.*?(?=^\n\nBY = )', t17); ns = {'V': AL}; exec(m.group(0), ns); kind = ns['kind']
def date(j):
    c = j + 32082; d = (4 * c + 3) // 1461; e = c - 1461 * d // 4; mm = (5 * e + 2) // 153; return '%d.%d' % (e - (153 * mm + 2) // 5 + 1, mm + 3 - 12 * (mm // 10))
lo, hi = jdn(1506, 1, 1), jdn(1507, 1, 1); L = {'room': 'R', 'up': 'U', 'away': 'A', 'edge': '-', None: '-'}
for row in (3, 4, 5, 6, 8, 9, 0):
    S = [s for s in range(lo - 9, hi - 9) if s % 10 == row and all(s + q in AL for q in range(11))]
    print('row %d, from %-5s: fold %s' % (row, date(S[0]), ''.join(L[kind(s)] for s in S))); print('                  rule %s' % ''.join(state(s, 'rule') for s in S)); print('                  adv  %s' % ' '.join(str(AL[s + 10] - AL[s]) for s in S))
mo = radix(1506)[0]; print('the apogee by the table in 1506: %.2f hours after noon of 13 June (the Julian day number of 13 June ends in %d; of 14 June in %d; of 1 January in %d; of 24 April in %d)' % ((mo - jdn(1506, 6, 13)) * 24, jdn(1506, 6, 13) % 10, jdn(1506, 6, 14) % 10, jdn(1506, 1, 1) % 10, jdn(1506, 4, 24) % 10))
