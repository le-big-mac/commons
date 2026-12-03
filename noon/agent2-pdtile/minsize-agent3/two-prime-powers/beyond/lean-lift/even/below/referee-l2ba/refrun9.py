# refrun9.py -- second look: (1) b(1..17) against T24's final "Given" and against the revised text; which of them T200's
# final text prints; (2) quotations of the revised text against their sources; (3) decimals of the text as returned that
# the revised text has fewer times; (4) sentences that may tell the old state; (5) the estimate for the rows (a, c, 1),
# line by line; (6) rows of test 9 by my own rules with numbers formed only where a row takes them.
import re, sys
from math import comb
from fractions import Fraction as Fr
from reflib import Num, up6, ubar, NU_BAR, UB, WB, VB

B = '/home/agent3/lean/lift-check/even/below/'
def flat(p):
    return open(p).read().replace('\n', ' ')
NEW = flat(B + 'l2b/result.as-at-second-look.md')
OLD = flat(B + 'l2b/result.as-returned.md')
SRC = {'T200': flat(B + 't200/result.final.md'), 'N': flat(B + 'n1/result.final.md'), 'L1': flat(B + 'l1/result.final.md'),
       'R': flat(B + 'r/result.final.md'), 'T24': flat('/home/agent3/lean/lift-check/even/round24e/t24/result.final.md')}

# (1)
T = Num(2010)
mine = [T.b[r] for r in range(1, 18)]
m24 = re.findall(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', SRC['T24'])
assert len(m24) == 1
t24 = [int(v) for v in m24[0].split(',')]
assert len(t24) == 23 and t24[:17] == mine
lists = re.findall(r'b\(1\), …, b\(17\) = ([0-9, ]+?)(?:\*\*|, of which)', NEW)
assert len(lists) == 2 and all([int(v) for v in s.split(',')] == mine for s in lists), lists
printed = [r for r in range(1, 18) if re.search(r'(?<![0-9.])%d(?![0-9])' % mine[r - 1], SRC['T200']) and mine[r - 1] > 99]
print('(1) b(1..17): T24 final list of 23, its first seventeen = inputs200.out = the two lists of the revised text: asserted')
print('    of the b(r) with three digits or more, T200 final text has as a whole number: r =', printed,
      '; not: r =', [r for r in range(1, 18) if mine[r - 1] > 99 and r not in printed])
print('    T200 final has "b(1), …, b(17)" %d times, "4654" %d, "17394" %d, "1260" %d, "344" %d' % (
    SRC['T200'].count('b(1), …, b(17)'), SRC['T200'].count('4654'), SRC['T200'].count('17394'),
    len(re.findall(r'(?<![0-9])1260(?![0-9])', SRC['T200'])), len(re.findall(r'(?<![0-9])344(?![0-9])', SRC['T200']))))

# (2)
Q = [
 ('T200', 'For r = 18, …, 25 the numbers are those of (I\\*). For every odd r from 19 to 199: at most b°(r) bad signings, at most os°(r) with a sum other than ±3, |N| ≤ NU(r)'),
 ('T200', 'word for word'),
 ('T200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
 ('T200', 'sa, Theorem A with Theorem B (a)'),
 ('T200', 'Lemma J (ii) and Lemma J′ of `kpairs/p2`'),
 ('T200', 'the text as returned (`result.as-returned.md`) was read by two referees, a part each, each of whom formed every number of both statements again by a program of its own and found no gap'),
 ('T200', 'what is changed or added after the second looks has been read by nobody'),
 ('T200', 'And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.'),
 ('T200', 'os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen (the rows (10,5) and (12,5)), each beside the b(s) of the "Given"'),
 ('T200', 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement'),
 ('T200', '(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here'),
 ('T200', 'The step from |N′(B)| ≤ 2^m·U°(m) to |N′(B)| ≤ NP°(m) is (ii′) of the proof; it is given (H) of R\'s Facts'),
 ('T200', '*Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.*'),
 ('T200', 'no X(m) and no b(r) changes in either statement'),
 ('T200', 'is needed nowhere'),
 ('T200', '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3'),
 ('N', 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
 ('N', "from the PROOF of sb's Theorem 5 (iii)"),
 ('N', 'read as returned by two referees, a part each, and as revised by the same two at short second looks'),
 ('N', 'what the last replacements changed has been read by nobody'),
 ('N', 'Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:'),
 ('N', '(a) |N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667.'),
 ('N', 'proved again in sb\'s part 3'),
 ('L1', "the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5"),
 ('L1', 'Two referees have read the text as returned, a part each, and found no gap'),
 ('L1', 'what is changed after the second looks is marked where it stands, is listed in part 10 (the second list), and has been read by nobody'),
 ('L1', '(ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**'),
 ('L1', '(1) R(m, t) is defined, and Statements 1 (d), (e) and 2 (c) are proved, only for 0 ≤ t ≤ m − 1'),
 ('L1', 'keeping the parities apart, each family with the check at the first size of its own parity, is safe'),
 ('L1', 'the check at 601 serves every larger m, odd and even'),
 ('L1', "(3) Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R's Statement 3"),
 ('L1', 'U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201'),
 ('R', 'classes of one element included'),
 ('T24', '**b(r)** = 0, 2, 2, 6, 8, 22, 28, 78,'),
]
bad = [(n, s[:60]) for n, s in Q if s not in SRC[n] or s not in NEW]
print('(2) quotations held against the revised text and against their sources: %d; not found in one of the two: %s' % (len(Q), bad))
assert not bad

# (3)
dec = lambda s: re.findall(r'(?<![0-9.])[0-9]+\.[0-9]{4,}(?![0-9])', s)
from collections import Counter
co, cn = Counter(dec(OLD)), Counter(dec(NEW))
fewer = sorted(k for k in co if cn[k] < co[k])
gone = sorted(k for k in co if cn[k] == 0)
print('(3) decimals with four places or more: as returned %d different, revised %d different; fewer times in the revised text: %s; gone: %s'
      % (len(co), len(cn), [(k, co[k], cn[k]) for k in fewer], gone))

# (4)
for pat in ('are texts as returned', 'not yet revised', 'near 0.22', 'tend to about', 'for all sizes it is', 'holds only if both',
            'only with the clause', 'Both are in R', 'transferred lemma inside', 'Tested on 601 to 660 only', 'at two sizes, not its derivation',
            '0.010973', '0.173136', '0.005865', 'Read by nobody', 'the transferred lemma'):
    hits = [mm.start() for mm in re.finditer(re.escape(pat), NEW)]
    print('(4) "%s": %d' % (pat, len(hits)))
    for h in hits[:6]:
        print('       …' + NEW[max(0, h - 90):h + len(pat) + 60] + '…')

# (5) the estimate for the rows (a, c, 1), a, c odd, line by line, in integers and fractions
rho = Fr(23338, 10**6)
assert all(Fr(T.NP[r], T.Z[r]) <= rho for r in range(2, 2011, 2))
n = 0; worst = Fr(0)
for m in list(range(201, 602, 2)) + [1001, 2001]:
    for c in range(1, (m - 1) // 2 + 1, 2):
        a = m - 1 - c
        if a % 2 == 0:
            continue
        n += 1
        s = T.Sp(a, c, 1)
        l1 = 4 * T.NP[m - 1] + T.NP[a + 1] * T.M[c]
        assert s <= l1
        assert T.Z[m - 1] * 2 * m == (m + 1) * T.M[m]
        assert l1 <= rho * (3 + Fr(2, m)) * T.M[m]
        tot = Fr(T.NU[m] + s, T.M[m])
        assert T.NU[m] <= ubar(201) * T.M[m] and tot < Fr(27, 100)
        worst = max(worst, tot)
print('(5) rows (a, c, 1), a, c odd, of the odd sizes 201 to 601 and of 1001, 2001: %d; each line of the estimate asserted; '
      'largest NU(m) + S\' over M(m): %s; 0.023338*(3 + 2/201) + ubar(201) = %s' % (n, up6(worst), up6(rho * (3 + Fr(2, 201)) + ubar(201))))
sys.stdout.flush()

# (6) rows far out
class Lazy(dict):
    def __init__(self, base, f):
        dict.__init__(self, base); self.f = f
    def __missing__(self, k):
        v = self.f(k); self[k] = v; return v
class Far(Num):
    def __init__(self):
        Num.__init__(self, 210)
        M = Lazy({r: v for r, v in enumerate(self.M)}, lambda r: comb(r, r // 2))
        self.M = M
        self.Z = Lazy({}, lambda r: M[r] if r % 2 == 0 else 0)
        Z = self.Z
        fl = lambda fr, x: (fr.numerator * x) // fr.denominator
        self.NP = Lazy(self.NP, lambda r: fl(NU_BAR, Z[r]))
        NP = self.NP
        self.NU = Lazy(self.NU, lambda r: Z[r] + NP[r] if r % 2 == 0 else fl(ubar(r), M[r]))
        self.O = Lazy(self.O, lambda r: fl(UB, Z[r]) if r % 2 == 0 else fl(WB, M[r]))
        O = self.O
        self.b = Lazy(self.b, lambda r: Z[r] + O[r] if r % 2 == 0 else O[r])
        self.os = Lazy(self.os, lambda r: fl(VB, M[r]))
F = Far()
want = {(19786, 201, 13): '0.191902', (19798, 191, 11): '0.196992', (29786, 201, 13): '0.214136', (29798, 191, 11): '0.213459',
        (99786, 201, 13): '0.214071', (99798, 191, 11): '0.213000', (19787, 202, 12): '0.371998', (19799, 190, 12): '0.376775',
        (29787, 202, 12): '0.394199', (29799, 190, 12): '0.394057', (99787, 202, 12): '0.394098', (99799, 190, 12): '0.393958',
        (39786, 201, 13): '0.214113', (39787, 202, 12): '0.394163'}
diff = 0
for sp, w in want.items():
    m = sum(sp)
    if m % 2 == 0:
        k, row = F.even_row(sp)
        v = up6(Fr(F.NP[m] + row, F.Z[m]))
    else:
        res = F.odd_row(sp)
        k = res[0]
        v = up6(Fr(F.NU[m] + res[1], F.M[m]))
    if v != w or w not in NEW:
        diff += 1
    print('    %s of %d (%s): %s; the text: %s' % (sp, m, k, v, w))
print('(6) rows of test 9 formed by my rules: %d; different from the text or not in it: %d' % (len(want), diff))
print('RESULT: done')
