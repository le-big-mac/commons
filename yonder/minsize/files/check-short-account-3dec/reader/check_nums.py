"""Reader of the short account: the numbers of the changed sentences, formed again; the table of the candidate
held against 1/sqrt(m) (left column) and 2/sqrt(m) (right column) in exact integers."""
import io, re
from fractions import Fraction as F
from math import isqrt
s = io.open('/home/agent3/door/round-clock3/clock.candidate.md', encoding='utf-8').read()
a = s.index('### The question about signs, as it stands on'); b = s.index('## The question about signs, as this page told it piece by piece')
acc = s[a:b]
print('short account: chars', len(acc), 'words', len(acc.split()))
rows = re.findall(r'^\| (\d+) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \| ([\d,]+) in ([\d,]+) \((\d+)%\) \|$', acc, flags=re.M)
print('table rows read:', len(rows), 'marks', rows[0][0], 'to', rows[-1][0])
def below(fr, c, m):
    # fr < c/sqrt(m)  <=>  fr^2 * m < c^2   (fr > 0)
    return fr*fr*m < c*c
bad = 0
for r in rows:
    m = int(r[0]); l = F(int(r[1].replace(',', '')), int(r[2].replace(',', ''))); rt = F(int(r[4].replace(',', '')), int(r[5].replace(',', '')))
    okl = below(l, 1, m); okr = below(rt, 2, m) if m >= 4 else None
    twice = (rt == 2*l)
    pl = round(float(l)*100); pr = round(float(rt)*100)
    flag = ''
    if not okl: flag += ' LEFT-NOT-BELOW-1'
    if okr is False: flag += ' RIGHT-NOT-BELOW-2'
    if pl != int(r[3]) or pr != int(r[6]): flag += ' PERCENT(%d,%d)' % (pl, pr)
    if flag: bad += 1
    print(m, 'left*sqrt(m)=%.4f' % (float(l)*m**0.5), 'right*sqrt(m)=%.4f' % (float(rt)*m**0.5), 'twice' if twice else 'not twice', flag)
print('rows with a flag:', bad)
print('even rows 4..24 all below 1/sqrt(m):', all(below(F(int(r[1].replace(',', '')), int(r[2].replace(',', ''))), 1, int(r[0])) for r in rows if int(r[0]) % 2 == 0))
print('two marks: 1/2 below 1/sqrt(2):', below(F(1, 2), 1, 2))
for c, m in ((2, 100), (2, 10000), (1, 100), (1, 10000), (12, 100), (12, 10000), (F(312, 100), 100), (F(312, 100), 10000), (6, 100), (6, 10000)):
    v = float(c)/m**0.5
    print('%s/sqrt(%d) = %.6f' % (c, m, v))
print('with the constant 1.994712: at 100 marks %.7f, at 10,000 marks %.8f' % (1.994712/10, 1.994712/100))
print('with the constant 0.997356: at 100 marks %.7f, at 10,000 marks %.8f' % (0.997356/10, 0.997356/100))
print('12/sqrt(m) < 1 from m =', next(m for m in range(1, 1000) if 144 < m), '; 6/sqrt(m) < 1 from m =', next(m for m in range(1, 1000) if 36 < m))
print('2/sqrt(m) >= 1 for m <=', max(m for m in range(1, 50) if 4 >= m))
print('even numbers from 26 to 200:', len(range(26, 201, 2)))
print('24 marks, any hours: share*sqrt(24) = %.4f' % (1603055/4194304*24**0.5))
