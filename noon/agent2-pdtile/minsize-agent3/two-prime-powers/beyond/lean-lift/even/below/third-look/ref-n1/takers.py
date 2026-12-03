# (1) Which other final texts of the round take role N's numbers, and in which form.
# (2) sa's proof of the count of cells (for the new clause on (T5)).
# (3) The author's last account: the "12 and 15 minutes".
# (4) u(d*; M0) for the twelve patterns: which of the three numbers gives each term.
import re, sys
from fractions import Fraction as F
from math import isqrt
B = '/home/agent3/lean/lift-check/even/below/'
def flat(s):
    return re.sub(r'\s+', ' ', s)
roles = ['r', 'j', 't26', 'sa', 'sb', 'l1', 't200', 'l2a', 'l2b', 'e']
stems = ['N9', 'n1-table', '10⁻⁹', 'raised by', '656', '658', '652', '654', '0.015667', '0.011351', '0.016281', '0.011654',
         '0.015891', '0.011465', 'Theorem N ', 'larger of the', '0.015666157077', '0.011350653079', 'ν̄']
T = {}
for r in roles:
    try:
        T[r] = flat(open(B + r + '/result.final.md', encoding='utf-8').read())
    except OSError as e:
        print('cannot open', r, e); T[r] = ''
print('counts of stems in the other final texts (line breaks taken out):')
print('%-18s' % 'stem' + ''.join('%6s' % r for r in roles))
for s in stems:
    print('%-18s' % s + ''.join('%6d' % T[r].count(s) for r in roles))
def show(r, pat, width, before, maxn=4):
    n = 0
    for m in re.finditer(pat, T[r]):
        n += 1
        if n > maxn: break
        print('  [%s @%d] …%s…' % (r, m.start(), T[r][max(0, m.start() - before):m.start() + width]))
for r in roles:
    for pat in (r'N9', r'n1-table', r'10⁻⁹', r'65[2468]\b'):
        show(r, pat, 420, 260, 3)

print('\n--- sa: the count of cells')
sa = T['sa']
for m in re.finditer(r'\(0\) \*The count of cells', sa):
    print('  [sa @%d] %s' % (m.start(), sa[m.start():m.start() + 1500]))
for m in re.finditer(r'\*\*FL\(B\)\*\*|FL\(B\)\b[^.]{0,40}fully live', sa):
    print('  [sa @%d] %s' % (m.start(), sa[max(0, m.start() - 200):m.start() + 300])); break

print('\n--- the author\'s last account: minutes')
acc = flat(open(B + 'report-n1-last.md', encoding='utf-8').read())
for m in re.finditer(r'minutes', acc):
    print('  [@%d] …%s…' % (m.start(), acc[max(0, m.start() - 220):m.start() + 120]))

print('\n--- u(d*; M0) for the twelve patterns, with the number that gives it')
def ceil_frac(x):
    return -((-x.numerator) // x.denominator)
def sqrt_up(x, dec=15):
    # least multiple of 10^-dec that is >= sqrt(x), x a Fraction
    s = 10**dec
    n = isqrt(x.numerator * s * s // x.denominator)
    while F(n, s)**2 < x:
        n += 1
    return F(n, s)
PAT = {'{5,7}': [(5, 1), (7, 1)], '{25,7}': [(5, 2), (7, 1)], '{5,11}': [(5, 1), (11, 1)], '{11}': [(11, 1)],
       '{5,49}': [(5, 1), (7, 2)], '{5,13}': [(5, 1), (13, 1)], '{7,11}': [(7, 1), (11, 1)], '{125,7}': [(5, 3), (7, 1)],
       '{13}': [(13, 1)], '{5,7,11}': [(5, 1), (7, 1), (11, 1)], '{25,11}': [(5, 2), (11, 1)], '{25,49}': [(5, 2), (7, 2)]}
TXT202 = {'{5,7}': '0.005017996', '{25,7}': '0.000324349', '{5,11}': '0.000313123', '{11}': '0.000012652', '{5,49}': '0.000082535',
          '{5,13}': '0.000078838', '{7,11}': '0.000076299', '{125,7}': '0.000021016', '{13}': '0.000000860', '{5,7,11}': '0.000011307',
          '{25,11}': '0.000020237', '{25,49}': '0.000082535'}
def u(pat, M0):
    g = 1; phi = 1; s = 0
    for p, j in pat:
        g *= p; phi *= p - 1; s += p - 2
    G = max(1 + (j - 1) * (p - 1) for p, j in pat)
    P = max(p for p, j in pat)
    best = (F(0), None)
    for k in range(G, G + 60):
        if len(pat) == 1:
            om = F(1, 2**(k - 1)) * F(1, 4**(pat[0][0] - 2))
        else:
            om = F(1, 2**(k - 1)) * F(1, 2**s)
        for N in range(k - 1 + P, k * g + 1):
            c = ceil_frac(F(N * phi, g))
            E = max(c, k + s)
            # squares of the three numbers
            sq = [(N * om * om, 1), (N * F(1, 4**(c - 1)), 2)]
            den = F(phi * M0, g) - 2 * (E - 1)
            if den >= 1:
                sq.append((F(1, 4**(E - 1)) * F(M0 + 1) / (den + F(1, 2)), 3))
            v = min(sq)
            if v[0] > best[0]:
                best = (v[0], (k, N, v[1]))
    return sqrt_up(best[0]), best[1]
third = {}
for M0 in (202, 400, 1002):
    cnt3 = 0
    for name, pat in PAT.items():
        val, wh = u(pat, M0)
        cnt3 += (wh[2] == 3)
        extra = ''
        if M0 == 202:
            extra = ' ; the text has %s ; agrees to nine decimals: %s' % (TXT202[name], abs(val - F(TXT202[name])) <= F(1, 10**9))
        print('  M0 = %4d  %-9s u = %.9f at (k, N, number) = %s%s' % (M0, name, float(val), wh, extra))
    print('  M0 = %d: terms given by the third number: %d of %d' % (M0, cnt3, len(PAT)))
