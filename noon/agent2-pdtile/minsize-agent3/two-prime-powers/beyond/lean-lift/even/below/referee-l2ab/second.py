# second.py -- referee l2ab, second look: sources, counts and stale sentences (text work; no row is formed here)
import hashlib, re
B = '/home/agent3/lean/lift-check/even/below/'
P = {'T200': B + 't200/result.final.md', 'N': B + 'n1/result.final.md', 'L1': B + 'l1/result.final.md',
     'R': B + 'r/result.final.md', 'T24': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
     'REV': B + 'l2a/result.as-at-second-look.md', 'PLAN': B + 'plan-tail/plan-tail.md'}
RET = {'T200': B + 't200/result.as-returned.md', 'N': B + 'n1/result.as-returned.md', 'L1': B + 'l1/result.as-returned.md'}
T = {k: open(v, encoding='utf-8').read() for k, v in P.items()}
flat = {k: ' '.join(v.split()) for k, v in T.items()}
print('(1) sha256, first sixteen places')
for k in P:
    print('    %-5s %s' % (k, hashlib.sha256(open(P[k], 'rb').read()).hexdigest()[:16]))
print('    inputs200.out %s' % hashlib.sha256(open(B + 't200/inputs200.out', 'rb').read()).hexdigest()[:16])

print('(2) b(1..17)')
seven = '0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394'
for k in ('T24', 'T200', 'R', 'N', 'L1', 'REV'):
    print('    %-5s places of the seventeen numbers as one string: %d; of "22, 28, 78": %d; of "4046, 4654": %d' % (
        k, flat[k].count(seven), flat[k].count('22, 28, 78'), flat[k].count('4046, 4654')))
i = flat['T24'].find(seven)
print('    T24, around the list: …%s…' % flat['T24'][max(0, i - 160):i + len(seven) + 330])

print('(3) lines of the statements, as returned against final (the author\'s ranges; my own loop)')
RNG = {'T200': ('**Theorem T200 (I\\*)', '## 3. The proof'), 'N': ('**Theorem N (the bound', 'The terms ('),
       'L1': ('## 2. The statements', '## 3. The proofs')}
for k in ('T200', 'N', 'L1'):
    ret = open(RET[k], encoding='utf-8').read().split('\n')
    a = [j for j, l in enumerate(ret) if l.startswith(RNG[k][0])]
    b = [j for j, l in enumerate(ret) if l.startswith(RNG[k][1])]
    assert len(a) == 1 and len(b) >= 1
    lines = [l for l in ret[a[0]:b[0]] if l.strip()]
    fin = set(T[k].split('\n'))
    gone = [l for l in lines if l not in fin]
    print('    %s: %d lines, %d stand, %d do not' % (k, len(lines), len(lines) - len(gone), len(gone)))
    for l in lines:
        print('        %s %s' % ('stands ' if l in fin else 'DIFFERS', l[:95].replace('\n', ' ')))
# the numbers of T200's (4), as returned and final
for name, txt in (('as returned', open(RET['T200'], encoding='utf-8').read()), ('final', T['T200'])):
    l4 = [l for l in txt.split('\n') if l.startswith('- *(4) Of the paragraph "Given" of T24')]
    assert len(l4) == 1
    lists = re.findall(r'(?:NP|NU|os)\(r\) = ([0-9, ]+) for r = ([0-9, …]+)', l4[0])
    print('    T200 (4) %s: %d words; lists: %s' % (name, len(l4[0].split()), lists))

print('(4) quotations (places, line breaks taken out)')
Q = [('R', 'f increases with T and with T′ (the quotient of differences in T is (T′ + o′)/2), and with o as long as o′ ≤ T′, with o′ as long as o ≤ T.'),
     ('R', 'f increases with each of the four'),
     ('R', 'for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4)'),
     ('T200', 'the smaller number is taken, as (O5) says'),
     ('T200', 'the numbers are those of (I\\*)'),
     ('T200', 'And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.'),
     ('T200', '|N′(B)| ≤ 2^m·U°(m), where U°(m) has Direct(p, j, m) + Σ_att T_C(d\\*, m) in the place of the maximum, and NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.'),
     ('T200', 'sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here'),
     ('T200', '*Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.*'),
     ('T200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
     ('T200', 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement'),
     ('T200', 'os(r) = 0, 2, 8, 30, 124, 626, 4384 for r = 3, 5, …, 15'),
     ('N', 'Form (a) takes no lemma of `kpairs/p2`, so no transferred lemma; it is not free of the limit texts\' weights'),
     ('N', 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
     ('L1', 'keeping the parities apart, each family with the check at the first size of its own parity, is safe'),
     ('L1', 'Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R\'s Statement 3'),
     ('PLAN', 'the larger ones are within the constants'),
     ('PLAN', 'only if ν < 0.033614')]
for k, q in Q:
    print('    %-5s %d  %s' % (k, flat[k].count(q), q[:100]))
# every quotation of the revised text's (G-T) paragraph that is in double quotes, against T200 final
gt = [l for l in T['REV'].split('\n') if l.startswith('- *(G-T)')]
assert len(gt) == 1
qs = re.findall(r'"([^"]{12,})"', gt[0])
for q in qs:
    print('    (G-T) quote, places in T200 final %d, in T24 final %d: %s' % (flat['T200'].count(q), flat['T24'].count(q), q[:90]))

print('(5) sentences of the old state in the revised text (places, line breaks taken out)')
OLD = ['at its referees', 'at their referees', 'not revised', 'back last night', 'sa\'s Theorem B (b)', 'Theorem B (b)',
       'every odd m > 200', 'of every odd m', '6.16', '7.01', '7.73', '8.38', '10.03', '0.010423', '0.030393',
       '≥ 301', 'read by nobody', 'the largest exact row', 'the largest exact heavy row', 'asserted as (U0)', 'the larger sizes',
       'lighter footing', '0.012946', '0.237054', 'in all my runs', '(I°) (a), (b),', '(I°) (a), (b) ', 'result.as-returned.md',
       'I did not open T24', 'eighteen constants', 'exactly one', 'No numbered', 'nine parts', 'part 9', 'part 10',
       'two referees', 'three referees', 'Theorem T200 (I°) (a)', 'rise with m', 'rises to it', 'FALLS']
for q in OLD:
    n = flat['REV'].count(q)
    print('    %3d  %s' % (n, q))
    if 0 < n <= 6 and q not in ('read by nobody',):
        for m in re.finditer(re.escape(q), flat['REV']):
            print('           …%s…' % flat['REV'][max(0, m.start() - 110):m.end() + 90])
