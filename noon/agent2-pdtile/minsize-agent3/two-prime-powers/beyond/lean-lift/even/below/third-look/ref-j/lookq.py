# Looks quoted strings of the changed sentences up at their sources (line breaks and runs of blanks taken out).
import re
E = '/home/agent3/lean/lift-check/even/'
F = {
    't24': E + 'round24e/t24/result.final.md',
    'comb': E + 'kpairs/combination-pairs.final.md',
    'p3': E + 'kpairs/p3/result.final.md',
    'plan': E + 'below/plan/plan-below.md',
    'ja2': E + 'below/report-referee-ja-2.md',
    'jb2': E + 'below/report-referee-jb-2.md',
    'ja1': E + 'below/report-referee-ja.md',
    'jb1': E + 'below/report-referee-jb.md',
    'old': E + 'below/j/result.as-at-second-look.md',
    'new': E + 'below/j/result.final.md',
    'q3': E + 'quarter/three/result.md',
    'q2': E + 'quarter/two/result.md',
}
def norm(s):
    return re.sub(r'\s+', ' ', s)
T = {}
for k, p in F.items():
    with open(p, encoding='utf-8') as f:
        T[k] = norm(f.read())
Q = [
    ('t24', 'sets of bad signings, and N(A), are closed under negating all signs'),
    ('t24', '2·(NU(a+1)/2)·(NU(c+1)/2)'),
    ('t24', 'NU(x+z)/2'),
    ('t24', 't_X = NP(x+y)·NP(x+z)/2'),
    ('t24', 'M(z) + NP(y+z)/2'),
    ('t24', 'for even r: NU(r) = Z(r) + NP(r) with |N′| ≤ NP(r)'),
    ('t24', '(8.2): a bad signing of two elements has opposite signs'),
    ('t24', '(8.4): a bad signing of four elements has sum 0'),
    ('t24', 'Z(r) = C(r, r/2)'),
    ('t24', 'Z(r)'),
    ('t24', 'a + c + 1'),
    ('t24', 'a+c+1'),
    ('q3', 'A bad signing of four elements on an odd modulus has signs adding up to 0'),
    ('comb', 'the four values that P3\'s text does not have'),
    ('comb', 'The first line is P3\'s Theorem 6 as it states it'),
    ('comb', 'Taken, not rewritten: from last night\'s programs (W3\'s `layer.py`, my `combine_all.py`) ξ, X_n^B, U_2, U_1*, W1\'s table for 10 to 30 elements, Φ, the 121 rows above 240 and h*; from P3\'s `parts.out` the four constants.'),
    ('comb', 'the referee itself worked out the rows (2, 2), (6, 10), (6, 6) and (2, 10) by hand at s = 0.009271'),
    ('comb', 'After the reading of section 29'),
    ('comb', 'This text\'s referee has not seen them.'),
    ('comb', 'Numbers that differ: none.'),
    ('comb', 'The program, the five lines and the comparison are its copy\'s and are carried on that copy\'s report'),
    ('comb', '1.186869'),
    ('comb', 'Theorem V′'),
    ('comb', '0.182174603146'),
    ('p3', '0.182174603146'),
    ('p3', '0.1821746'),
    ('p3', '0.009271'),
    ('plan', 'every multiset with an element of multiplicity at least 0.89·m is below 1/√m (23 of 26, 35 of 40, 89 of 100, 889 of 1000: `small1.out`)'),
    ('plan', 'The descent stays inside the divisors of e: `quarter/two`\'s Lemma 2 (lines 99 to 107, read by me after the runs) shows "bad at d and no cell of d is p-full ⟹ bad at d/p", so the least divisor of e at which a signing is bad is 1 or fully live'),
    ('plan', 'my remark, not checked by anyone'),
    ('ja2', 'The revised text stands in the mathematics and in every number I formed again.'),
    ('jb2', 'The mathematics stands and no number of a statement is wrong.'),
    ('ja2', 'only for 4 or 5 other elements'),
    ('ja1', '8.2'), ('ja1', '8.4'), ('jb1', '8.2'), ('jb1', '8.4'),
    ('ja1', 'from 5 other'), ('jb1', 'from 5 other'), ('jb1', 'from 5 others on'),
    ('ja1', 'r ≤ 24'), ('jb1', 'r ≤ 24'),
    ('ja1', 'N1'), ('jb1', 'N1'), ('jb1', 'four roots'), ('jb1', 'vanishing'),
    # strings of the old state searched in the final text
    ('new', 'second footing'), ('new', 'from 5 other'), ('new', 'share nothing'), ('new', 'one value of s'),
    ('new', 'r ≤ 24'), ('new', 'smaller numbers'), ('new', 'only the signings of sum 0'), ('new', 'Three of the additions'),
    ('new', 'part7-sure.md'), ('new', 'Nothing for odd m beyond the identity'), ('new', 'and so is the step'),
    ('new', 'read by nobody but its referee and me'), ('new', 'read by nobody but their referee and me'),
    ('new', 'read by nobody'), ('old', 'read by nobody'),
    ('new', 'Neither program'), ('new', 'this revision'), ('new', 'the revision'), ('new', 'What this revision added'),
    ('new', 'Nothing of what follows'), ('new', 'has been read by nobody'),
    ('old', '0.9003'), ('old', '1028'), ('old', '0.79'), ('old', '2.00'), ('old', '23 counts'), ('new', '23 counts'),
    ('new', 'the share 1.182175'), ('new', 'both are 0'),
]
for k, q in Q:
    t = T[k]
    c = t.count(norm(q))
    print('%-5s %3d  %s' % (k, c, q[:140]))
    if k in ('ja1', 'jb1', 'new', 'old') and 0 < c <= 6 and len(q) < 60:
        for m in re.finditer(re.escape(norm(q)), t):
            print('            … ' + t[max(0, m.start() - 110): m.end() + 110] + ' …')
