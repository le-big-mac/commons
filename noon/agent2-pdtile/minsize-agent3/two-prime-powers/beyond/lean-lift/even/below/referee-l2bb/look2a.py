# look2a.py -- second look: quotations of the revised text held against the final texts (line breaks taken out),
# searches of the revised text for the old state, and the numbers of part 3 as returned against revised
import re
B = '/home/agent3/lean/lift-check/even/below/'
def flat(p):
    return ' '.join(open(p, encoding='utf-8').read().split())
T200 = flat(B + 't200/result.final.md'); N = flat(B + 'n1/result.final.md'); L1 = flat(B + 'l1/result.final.md'); R = flat(B + 'r/result.final.md')
REV = flat(B + 'l2b/result.as-at-second-look.md'); OLD = flat(B + 'l2b/result.as-returned.md')
Q = [
 ('T200', T200, 'For r = 18, …, 25 the numbers are those of (I\\*). For every odd r from 19 to 199: at most b°(r) bad signings, at most os°(r) with a sum other than ±3, |N| ≤ NU(r)'),
 ('T200', T200, 'word for word'),
 ('T200', T200, 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
 ('T200', T200, 'sa, Theorem A with Theorem B (a)'),
 ('T200', T200, 'Lemma J (ii) and Lemma J′ of `kpairs/p2`'),
 ('T200', T200, 'And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.'),
 ('T200', T200, 'os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen (the rows (10,5) and (12,5)), each beside the b(s) of the "Given"'),
 ('T200', T200, 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement'),
 ('T200', T200, '(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here'),
 ('T200', T200, 'The step from |N′(B)| ≤ 2^m·U°(m) to |N′(B)| ≤ NP°(m) is (ii′) of the proof; it is given (H) of R\'s Facts'),
 ('T200', T200, '*Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.*'),
 ('T200', T200, 'the text as returned (`result.as-returned.md`) was read by two referees, a part each, each of whom formed every number of both statements again by a program of its own and found no gap'),
 ('T200', T200, 'what is changed or added after the second looks has been read by nobody'),
 ('T200', T200, 'no X(m) and no b(r) changes in either statement'),
 ('T200', T200, 'is needed nowhere'),
 ('N', N, 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
 ('N', N, 'from the PROOF of sb\'s Theorem 5 (iii)'),
 ('N', N, 'Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:'),
 ('N', N, '(a) |N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667.'),
 ('N', N, 'read as returned by two referees, a part each, and as revised by the same two at short second looks'),
 ('N', N, 'what the last replacements changed has been read by nobody'),
 ('N', N, 'proved again in sb\'s part 3'),
 ('L1', L1, 'the definition of U(r) in R\'s Statement 3 (nothing of its proof); Statements 1, 2, 5'),
 ('L1', L1, '(ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**'),
 ('L1', L1, 'Two referees have read the text as returned, a part each, and found no gap'),
 ('L1', L1, 'what is changed after the second looks is marked where it stands, is listed in part 10 (the second list), and has been read by nobody'),
 ('L1', L1, '(1) R(m, t) is defined, and Statements 1 (d), (e) and 2 (c) are proved, only for 0 ≤ t ≤ m − 1'),
 ('L1', L1, 'keeping the parities apart, each family with the check at the first size of its own parity, is safe'),
 ('L1', L1, 'the check at 601 serves every larger m, odd and even'),
 ('L1', L1, '(3) Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R\'s Statement 3'),
 ('L1', L1, 'U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201'),
 ('L1', L1, 'So U(r)/M(r) ≤ 0.190110 + 0.8197/r; the bound 0.190110 + c/r holds for every odd r ≥ 201 exactly if c ≥ c₂₀₁; and 0.190110 + 0.8196/r fails at r = 201.'),
 ('R', R, 'classes of one element included'),
 ('R', R, 'any number such that'),
 ('R', R, 'Any two such bounds serve'),
 # L1's Statements 1 to 4 in the forms that 3.0 quotes (the formula of each)
 ('L1 (1a)', L1, 'c_(2k−1) = c_(2k)'), ('L1 (1c)', L1, 'c_(r+1) ≤ c_r for r ≥ 1'), ('L1 (1c)', L1, 'c_r ≤ 1/2 for r ≥ 1'),
 ('L1 (1d)', L1, 'For all integers m ≥ 1 and 0 ≤ t ≤ m − 1: **R(m, t) ≥ 1 and R(m+2, t) ≤ R(m, t)**'),
 ('L1 (2b)', L1, 'c_m < √(2/(πm))'), ('L1 (2b)', L1, '**c_m·√m < √(2/π)**'),
 ('L1 (2c)', L1, 'R(m, t)² ≤ ⌈m/2⌉/⌈(m−t)/2⌉ ≤ (m+1)/(m−t)**'),
 ('L1 (2c)', L1, 'the middle bound is m/(m−t) (m, t even), m/(m−t+1) (m even, t odd), (m+1)/(m+1−t) (m odd, t even)'),
 ('L1 (3b)', L1, '**|E| ≤ Z(x)·(Z(y+z) − Z(y)Z(z)) for three even classes.**'),
 ('L1 (3c)', L1, '**|E| ≤ M(x)·Z(y+z) for three odd classes.**'),
 ('L1 (3c)', L1, 'is at most C(x,(x+3)/2)·(Z(y+z) − 2·M(y)·M(z))'),
 ('L1 (4)', L1, '**c_a·c_b/c_(a+b) < √(2(a+b+1)/(π·a·b))**'),
]
zero = 0
for name, text, q in Q:
    c = text.count(q); inrev = REV.count(q)
    if c == 0: zero += 1
    print('%-8s in the final text: %d ; in the revised text: %d | %s' % (name, c, inrev, q[:95]))
print('quotations looked up: %d ; not found in the text named: %d' % (len(Q), zero))
print('--- T200 final: where numbers of the list b(1..17) stand')
for s in ('4046', '15218', '1078', '1260', '4654', '17394', ' 344', ' 292', 'b(1), …, b(17)'):
    idx = [m.start() for m in re.finditer(re.escape(s), T200)]
    print(repr(s), len(idx), [T200[max(0, i - 50):i + 30] for i in idx[:3]])
print('--- the revised text: stems of the old state')
for s in ('0.010973', '0.173136', '0.005865', '0.010972', '0.173135', '0.005864', 'tend to', 'near 0.22', '0.208647', '0.184139', 'not yet revised', 'as returned, not',
          'Read by nobody', 'the clause of (O6) for', 'Both are in R', 'holds only if both odd classes', 'for all sizes it is', 'The constant that holds for all sizes',
          'inside sa\'s Theorem B (a)', '(sa\'s Theorem B (b))', 'for 15 ≤ r ≤ 199', 'largest such row that I formed', '(I°), (a) and (b)', 'no clause of the theorem', 'which give the hypothesis'):
    idx = [m.start() for m in re.finditer(re.escape(s), REV)]
    print('%-40r revised %d (as returned %d)' % (s, len(idx), OLD.count(s)))
    for i in idx:
        print('      …' + REV[max(0, i - 110):i + len(s) + 70] + '…')
# numbers of part 3 (the proof), as returned against revised
def part3(t):
    i = t.index('## 3. The proof'); j = t.index('## 4. What is by program')
    return t[i:j]
from collections import Counter
num = re.compile(r'\d+\.\d+|\d+/\d+|\d{3,}')
a = Counter(num.findall(part3(OLD))); b = Counter(num.findall(part3(REV)))
print('--- part 3: numbers (decimals, fractions, integers of three digits or more): as returned %d, revised %d' % (sum(a.values()), sum(b.values())))
print('    gone from part 3:', dict(a - b)); print('    new in part 3:', dict(b - a))
# the theorem's clauses (a), (b), (c)
for s in ('- **(a) if r is even, B has at most (1/4)·Z(r) bad signings outside F_0(B)** (so at most (5/4)·Z(r) bad signings);',
          '- **(b) if r is odd, B has at most (3/4)·M(r) bad signings, and at most (11/20)·M(r) bad signings with a sum other than ±3.**',
          '- **(c) So β(m) ≤ (5/4)·c_m < (5/4)·√(2/π)/√m < 0.99736/√m < 1/√m for every even m > 200.** (And β(r) ≤ (3/4)·c_r for odd r > 200, which is not asked.)'):
    print('clause in both:', OLD.count(s), REV.count(s))
print('RESULT look2a done')
