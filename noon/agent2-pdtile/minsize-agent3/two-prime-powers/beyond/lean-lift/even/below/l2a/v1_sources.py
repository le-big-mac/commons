# v1_sources.py -- the revision after the referees: every "Given" and quotation held against the FINAL texts, by program.
# (1) hashes; (2) quotations cut from the final texts (asserted present, line breaks taken out); (3) the lines of the
# statements that I took, as returned against final (which lines are no longer there word for word); (4) b(1..17)
# of T24's paragraph "Given" against T200's inputs200.out; (5) the plan's sentence.
import hashlib, re, ast

B = '/home/agent3/lean/lift-check/even/below/'
F = {'T200': B + 't200/result.final.md', 'N': B + 'n1/result.final.md', 'L1': B + 'l1/result.final.md',
     'R': B + 'r/result.final.md', 'T24': '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md',
     'inputs200.out': B + 't200/inputs200.out', 'numbers-200-circ.tsv': B + 't200/numbers-200-circ.tsv'}
RET = {'T200': B + 't200/result.as-returned.md', 'N': B + 'n1/result.as-returned.md', 'L1': B + 'l1/result.as-returned.md'}
print('(1) sha256 of the files held against')
T = {}
for k, p in F.items():
    raw = open(p, 'rb').read()
    print('    %-22s %s' % (k, hashlib.sha256(raw).hexdigest()))
    T[k] = raw.decode('utf-8')
flat = {k: v.replace('\n', ' ') for k, v in T.items()}
print('(2) quotations: number of places in the final text (line breaks taken out)')
Q = [
    ('T200', '(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here.'),
    ('T200', '|N′(B)| ≤ 2^m·U°(m), where U°(m) has Direct(p, j, m) + Σ_att T_C(d\\*, m) in the place of the maximum, and NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.'),
    ('T200', 'For every even m with 10 ≤ m ≤ 200 the number NP°(m) is the one in `np-star.tsv` (column "NP° (without Lemma J, J′)")'),
    ('T200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
    ('T200', 'The step from |N′(B)| ≤ 2^m·U°(m) to |N′(B)| ≤ NP°(m) is (ii′) of the proof; it is given (H) of R\'s Facts'),
    ('T200', '*Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.*'),
    ('T200', 'And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.'),
    ('T200', 'os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen'),
    ('T200', '**No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement**'),
    ('T200', 'b(1), …, b(17), the first seventeen of its list'),
    ('N', '(a) |N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667.'),
    ('N', 'Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n'),
    ('N', 'Form (a) takes no lemma of `kpairs/p2`, so no transferred lemma; it is not free of the limit texts\' weights'),
    ('N', '**N′(B)**: the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
    ('L1', 'Let r be odd, r ≥ 201.'),
    ('L1', '(ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**'),
    ('L1', 'For all integers m ≥ 1 and 0 ≤ t ≤ m − 1: **R(m, t) ≥ 1 and R(m+2, t) ≤ R(m, t)**'),
    ('L1', '**(2⌈m/2⌉ + 1)/(2⌈(m−t)/2⌉ + 1) ≤ R(m, t)² ≤ ⌈m/2⌉/⌈(m−t)/2⌉ ≤ (m+1)/(m−t)**'),
    ('L1', '**c_a·c_b/c_(a+b) < √(2(a+b+1)/(π·a·b))**'),
    ('L1', '**For a text that takes Statements 1, 2 and 6**'),
    ('R', '(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.'),
    ('R', 'for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4)'),
    ('R', 'the largest row\'s number of Statement 2 for O(r) and the largest number of (O6), with Remark O7, for os(r)'),
    ('R', '**N′(A)** = N(A) \\ F_0(A)'),
    ('R', 'NU(r) = Z(r) + NP(r) for even r'),
]
ok = True
for k, q in Q:
    n = flat[k].count(q)
    ok &= n >= 1
    print('    %-5s %d  %s' % (k, n, q[:110]))
print('    every quotation found: %s' % ok)
print('(3) the lines of the statements, as returned against final')
RNG = {'T200': ('**Theorem T200 (I\\*)', '## 3. The proof'), 'N': ('**Theorem N (the bound', 'The terms ('),
       'L1': ('## 2. The statements', '## 3. The proofs')}
for k in ('T200', 'N', 'L1'):
    ret = open(RET[k], encoding='utf-8').read().split('\n')
    a = [i for i, l in enumerate(ret) if l.startswith(RNG[k][0])]
    b = [i for i, l in enumerate(ret) if l.startswith(RNG[k][1])]
    assert len(a) == 1 and len(b) >= 1, (k, len(a), len(b))
    lines = [l for l in ret[a[0]:b[0]] if l.strip()]
    fin = set(T[k].split('\n'))
    gone = [l for l in lines if l not in fin]
    print('    %s: %d lines of the statements as returned; %d stand word for word in the final text; %d do not:' % (
        k, len(lines), len(lines) - len(gone), len(gone)))
    for l in gone:
        print('        %s' % l[:150].replace('\n', ' '))
print('(4) b(1), ..., b(17): T24\'s paragraph "Given" (final) against T200\'s inputs200.out')
paras = [p for p in T['T24'].split('\n') if p.startswith('**Given** (by name and place')]
assert len(paras) == 1
ms = re.findall(r'\*\*b\(r\)\*\* = ([0-9, ]+) for r = 1, …, 23', paras[0])
assert len(ms) == 1
b24 = [int(w) for w in re.findall(r'\d+', ms[0])]
assert len(b24) == 23
first = T['inputs200.out'].split('\n')[0]
assert first.startswith('T24 Given b ')
gb = ast.literal_eval(first[len('T24 Given b '):])
same = all(gb[r] == b24[r - 1] for r in range(1, 18))
print('    T24 (final), b(1), ..., b(17) = %s' % ', '.join(str(x) for x in b24[:17]))
print('    equal to the seventeen numbers that tail_lib.py reads from inputs200.out: %s' % same)
src = re.findall(r'\*\*b\(r\)\*\* = [0-9, ]+ for r = 1, …, 23 \(([^)]*)\)', paras[0])
print('    T24\'s words after the list: %s' % (src[0][:200] if src else 'not cut'))
print('    places of the digit string "22, 28, 78" in T200 final: %d; in R final: %d; in N final: %d; in L1 final: %d' % (
    flat['T200'].count('22, 28, 78'), flat['R'].count('22, 28, 78'), flat['N'].count('22, 28, 78'), flat['L1'].count('22, 28, 78')))
print('(5) the plan\'s sentence')
plan = open(B + 'plan-tail/plan-tail.md', encoding='utf-8').read().replace('\n', ' ')
brief = open(B + 'brief-below-l2a.md', encoding='utf-8').read().replace('\n', ' ')
for q in ('the larger ones are within the constants', 'the larger sizes are within the constants',
          'the sizes up to 200 are the table\'s, the larger ones are within the constants, and the rules are monotone in what they take',
          '(iv) R\'s Statements 1 to 4', 'GIVEN: R\'s Statements 1 to 4'):
    print('    plan %d, brief %d: %s' % (plan.count(q), brief.count(q), q))
