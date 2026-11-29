# Second look: (1) the quotations of the referee's report in the present text, checked against the report file;
# (2) the example on Z_25 recounted with copy B's engine; (3) the fractions of the credits.
import sys, re
from fractions import Fraction as F
sys.path.insert(0, '/home/agent3/lean/lift-check/even/kpairs/referee-p2/copyB')
import engB
K = '/home/agent3/lean/lift-check/even/kpairs/'
norm = lambda s: re.sub(r'\s+', ' ', s.replace('**', '')).strip()
rep = norm(open(K + 'report-referee-p2.md').read())
txt = open(K + 'p2/result.md').read().split('\n')
head = [l for l in txt if l.startswith('**Status after the referee')][0]
i0 = next(i for i, l in enumerate(txt) if l.startswith('**By the referee'))
i1 = next(i for i, l in enumerate(txt) if i > i0 and l.startswith('## 4'))
part = '\n'.join(txt[i0:i1])
for name, block in (('head paragraph', head), ('section 3 item', part)):
    qs = re.findall(r'"([^"]{12,})"', block)
    bad = [q for q in qs if norm(q) not in rep]
    print(name, ': quotations of 12 characters or more:', len(qs), '; not found in the report file:', len(bad))
    for q in bad: print('   NOT FOUND:', q[:150])
# table rows of the section 3 item
rows = [l for l in part.split('\n') if l.startswith('| ') and '---' not in l]
print('table rows in the item:', len(rows), '; found in the report file:', sum(norm(r) in rep for r in rows))
D = [5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]
res = engB.analyse(D, 25)
print('Z_25 example, r =', len(D), ': K_same =', res['K_same'], '; share of v_5 existing =', res['E'][5], '; N_25 =', res['N'][25], '; C_25 (differs from every proper divisor) =', res['C'][25], '; NS(5,1) =', engB.NS(D, 25, 5, 1), 'NS(5,2) =', engB.NS(D, 25, 5, 2))
H6 = F(4097, 8388608); H7 = F(16385, 134217728)
print('W2 for 6, 7 sequences:', F(1025, 524288) / 4, F(1025, 524288) / 16, '; minus H_6, H_7:', F(1025, 524288) / 4 - H6, F(1025, 524288) / 16 - H7)
print('(9/16) H_6 =', F(9, 16) * H6, '> 1/8192:', F(9, 16) * H6 > F(1, 8192), '; 4 H_6 =', 4 * H6, '; 4*4^-5 =', F(4, 4 ** 5))
k5, k7, k11, k13 = [F(2, 4 ** (q - 1)) / (1 - F(1, 2 ** (q - 1))) for q in (5, 7, 11, 13)]
print('kappa_5, 7, 11, 13 =', k5, k7, k11, k13)
