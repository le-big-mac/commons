"""Reader of numbers: the bound of section 17's FIRST text (Theorem Q there: b(m) = tbar(m) + W'(m); for m >= 27 W' is replaced by 0.118569)
against the second text's T2(m) and the new table X(m)/2^m, even m from 26 to 46.  tbar from one/rec3-240.out ("c_m + xi") and one/table.out."""
import io, re
from fractions import Fraction as F
from math import sqrt
Q = '/home/agent3/lean/lift-check/even/quarter/'
tb = {}
for l in io.open(Q + 'one/rec3-240.out', encoding='utf-8'):
    m = re.match(r'm =\s*(\d+)\s+xi = .*c_m \+ xi = (?:\S+ = )?([0-9.]+)\s*$', l)
    if m: tb[int(m.group(1))] = float(m.group(2))
b1 = {}
for l in io.open(Q + 'one/table.out', encoding='utf-8'):
    m = re.match(r'\s*m =\s*(\d+)\s+tbar =\s*(\S+)\s+W =\s*(\S+)\s+W\' =\s*(\S+)\s+b =\s*(\S+) = ([0-9.]+)', l)
    if m: b1[int(m.group(1))] = (F(m.group(5)), 'exact, table.out')
    m = re.match(r'\s*m =\s*(\d+)\s+tbar = ([0-9.]+)\s+tbar \+ 0.118569 = ([0-9.]+)', l)
    if m: b1[int(m.group(1))] = (float(m.group(3)), 'table.out')
T2 = {}
for l in io.open(Q + 'two/lo2_exact_46.out', encoding='utf-8'):
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 6 and p[0].isdigit(): T2[int(p[0])] = F(p[4].split('=')[0].strip())
X = {}
for l in io.open('/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv', encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit(): X[int(r[0])] = int(r[3])
print('rec3-240.out: even sizes with "c_m + xi":', len([m for m in tb if m % 2 == 0]), 'largest', max(tb))
lower = []
for m in range(10, 47, 2):
    if m in b1 and not isinstance(b1[m][0], float): v, src = float(b1[m][0]), b1[m][1]
    elif m in tb: v, src = tb[m] + 0.118569, 'rec3-240.out + 0.118569'
    else: v, src = None, 'no row'
    if m in b1 and isinstance(b1[m][0], float) and m in tb and abs(b1[m][0] - (tb[m] + 0.118569)) > 2e-6: print('   table.out and rec3 differ at', m)
    t2 = float(T2[m]); new = X[m] / 2 ** m if m in X else None
    if v is not None and v < t2: lower.append(m)
    print('m = %2d  first text %.6f (share %.4f; %s)   second text T2 %.6f (share %.4f)   first below second: %s   new table share %s' % (m, v, v * sqrt(m), src, t2, t2 * sqrt(m), v < t2, '%.4f' % (new * sqrt(m)) if new else '-'))
print('even sizes 10..46 where the first text\'s bound is below the second\'s:', lower)
print('even sizes 26..46 where the first is below the second:', [m for m in lower if m >= 26])
