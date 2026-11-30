"""Second look.  (a) the lift as the section now gives it (reduced modulo 9699690) against the one I counted, and its
count on Z_9699690; the representatives modulo 19399380 as a multiset on Z_19399380.  (b) the calibration outputs of the
author's search: starts and how many reached the proved count (read as text; no program of the author's is run).
(c) arithmetic of the short forms.   usage: rc_second.py"""
import re, sys, time
from fractions import Fraction as Fr
import numpy as np
import rc_lib as L

M = 19
NEW = [62700, 367080, 734160, 1101240, 1468320, 1835400, 1837110, 2202480, 2569560, 2662660, 2909907, 3611520, 4108104,
       4322310, 5325320, 6075060, 6335550, 6789783, 8729721]
REP = [62700, 367080, 734160, 1101240, 1468320, 1835400, 2202480, 2569560, 2662660, 3611520, 4108104, 5325320, 6075060,
       8729721, 11536800, 12609597, 14022000, 16035240, 16489473]
n2 = 9699690
print('(a) the list of the section, sorted, equals the representatives reduced modulo %d, sorted: %s; every element below %d: %s'
      % (n2, sorted(NEW) == sorted(b % n2 for b in REP), n2, all(0 <= b < n2 for b in NEW)))
t0 = time.time()
m, per = L.bad_mask(NEW, n2)
print('    the list of the section on Z_%d: %d bad signings of %d, exact; %.0f s' % (n2, int(m.sum()), 1 << M, time.time() - t0))
t0 = time.time()
m4, per4 = L.bad_mask(REP, 2 * n2)
print('    the representatives as a multiset on Z_%d (%d divisors): %d bad signings, exact; bad at a divisor divisible by 4: %s; %.0f s'
      % (2 * n2, len(L.divisors(2 * n2)), int(m4.sum()), {d: int(per4[d].size) for d in per4 if d % 4 == 0}, time.time() - t0))
m1, per1 = L.bad_mask(NEW, n2 // 2)
print('    reduced modulo %d: %d' % (n2 // 2, int(m1.sum())))
print('(b) calibration outputs (fourth version):')
D = '/home/agent3/lean/lift-check/even/oddsearch/'
for f, proved in (('trial13-v4-a.out', 1260), ('trial13-v4-b.out', 1260), ('trial15-v4-a.out', 4654)):
    txt = open(D + f).read()
    head = txt.splitlines()[0]
    st = int(re.search(r'starts (\d+), counts', txt).group(1))
    best = [int(x) for x in re.findall(r'\((\d+), \d+\)', txt.split('best count of each start')[1])]
    print('    %s: %s | starts %d; best counts listed %d; reached %d: %d' % (f, head[:60], st, len(best), proved, sum(1 for b in best if b == proved)))
for f in ('r19-255255-a.out', 'r19-255255-b.out', 'r19-255255-seed.out', 'r19-4849845-seed.out'):
    txt = open(D + f).read()
    best = [int(x) for x in re.findall(r'\((\d+), \d+\)', txt.split('best count of each start')[1])]
    print('    %s: %s | best counts of its starts: %s' % (f, txt.splitlines()[0][:44], sorted(best, reverse=True)))
print('(c) 131044/524288 = %s; 131048/524288 = %s; 65526 - 65522 = %d; 65526 - 65502 = %d; 65526 - 65496 = %d; 32763/262144 = %.4f'
      % (Fr(131044, 524288), Fr(131048, 524288), 65526 - 65522, 65526 - 65502, 65526 - 65496, 32763 / 262144))
