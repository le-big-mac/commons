# A recount, in floating point (a sanity check, not a proof), of the markings that the working note names
# as reaching the right-hand column, and of the same marks wound back onto the clock of the odd part.
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import numpy as np, re
from fractions import Fraction as F
cases = {3: (12, [0, 1, 2]), 4: (2, [0, 0, 0, 1]), 5: (30, [0, 1, 2, 3, 9]), 6: (6, [0, 0, 1, 2, 2, 4]),
         7: (210, [0, 3, 9, 12, 32, 141, 202]), 8: (6, [0, 0, 0, 0, 1, 2, 2, 4]),
         9: (210, [0, 0, 0, 90, 106, 107, 108, 144, 180]), 10: (90, [2, 18, 20, 22, 39, 54, 60, 66, 76, 78]),
         11: (2310, [0, 390, 774, 930, 1156, 1157, 1158, 1470, 1680, 1890, 2100]),
         12: (90, [5, 22, 22, 26, 26, 38, 38, 50, 72, 72, 74, 74]),
         13: (30030, [0, 3000, 6000, 9702, 11004, 11010, 11718, 14010, 22020, 25020, 26600, 26796, 28315])}
def bad(n, marks):
    m = len(marks); b = np.array(marks, dtype=np.int64)
    S = ((np.arange(2 ** m)[:, None] >> np.arange(m)[None, :]) & 1) * 2 - 1
    isbad = np.zeros(2 ** m, dtype=bool); mn = 9.0
    for d in range(1, n + 1):
        if n % d: continue
        v = np.exp(2j * np.pi * ((b % d) / d))
        a = np.abs(S @ v)
        isbad |= a < 1e-7
        nz = a[a >= 1e-7]
        if nz.size: mn = min(mn, nz.min())
    return int(isbad.sum()), mn
new = open('../signs-now.md', encoding='utf-8').read()
rows = {int(m): (F(int(a.replace(',', '')), int(b.replace(',', ''))), F(int(c.replace(',', '')), int(d.replace(',', '')))) for m, a, b, c, d in re.findall(r'^\| (\d+) \| ([\d,]+) in ([\d,]+) \| ([\d,]+) in ([\d,]+) \|$', new, flags=re.M)}
allok = True
for m, (n, marks) in cases.items():
    assert len(marks) == m
    k, mn = bad(n, marks)
    odd = n
    while odd % 2 == 0: odd //= 2
    k2, mn2 = bad(odd, [x % odd for x in marks])
    good = F(2 ** m - k, 2 ** m); lf = F(k2, 2 ** m)
    ok = (good == rows[m][1]) and (lf == rows[m][0])
    allok &= ok
    print(m, 'marks on the clock of', n, 'hours:', k, 'failing of', 2 ** m, '-> good', good, '| table right', rows[m][1], '|| wound back onto', odd, 'hours:', k2, 'failing -> share', lf, '| table left', rows[m][0], '|', 'AGREE' if ok else 'DIFFER', '| smallest nonzero |sum| met: %.3g' % min(mn, mn2))
print('all eleven lines agree with the table:', allok)
