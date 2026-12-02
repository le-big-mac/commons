# Referee, second look: words and numbers that the revised text quotes, looked up at their sources with the
# line breaks taken out (the texts are wrapped).
import re
E = '/home/agent3/lean/lift-check/even/'


def flat(path):
    return re.sub(r'\s+', ' ', open(path, encoding='utf-8').read())


def look(name, path, needles, ctx=0):
    t = flat(path)
    for nd in needles:
        k = t.count(nd)
        line = '%s: %r: %d time(s)' % (name, nd, k)
        if k and ctx:
            i = t.index(nd)
            line += ' | ...' + t[max(0, i - ctx):i + len(nd) + ctx] + '...'
        print(line)


look('N24', E + 'round-n24/n24/result.final.md', ['the thirteen heavy lists are the thirteen lists of five even sizes with sum 24',
                                                     'B is heavy if it is one full group at a level of 5 with one of them'])
look('H24', E + 'round24b/h24/result.final.md', ['Let B be a multiset of twenty-four elements on an odd modulus that is not heavy. Then **|N′(B)| ≤ 17440'])
look('T22', E + 'round22/t22/result.final.md', ['(R4′) is T20\'s third referee\'s.', 'ADDED AFTER THE REPORTS: the third referee\'s (its (d)',
                                                 'read since, as new, by the first referee at its second look ("Remark P1010′ (22): holds as written.")',
                                                 'type A at most 40·m(C) + 2·292', 'because m(C) ≤ 156 < 292 for every 3-split of ten (the largest product is b(8)·b(2))'])
look('N1', E + 'nine/n1/result.final.md', ['Sum 15 + 4 + 1 = 20'], 330)
look('R1264', E + 'round22/r1264/result.final.md', ['R1064\'s proof of its Lemma A, with twelve for ten', 'η is bad at e (X1): η ∈ N(X), at most 924 + |N′(X)| signings'], 120)
look('T16 (proof of S8)', E + 'seventeen/t16/result.final.md', ['(4,2,2): j = j_8: the pairs have equal sums (8.4), and the four the same sum (8.6): three equal sums, all 0 (6·2·2 = 24 signings) or all ±2; j > j_8: three sums 0, among the same 24. M ≤ 24.'])
look('T18 (K6)', E + 'round19/t18/result.final.md', ['(4,1,1): |O| ≤ 2, a signing of O is bad only at d with v_3(d) = j, Z_≥ = ∅. (2,2,2): |O| ≤ 2, a signing of O is bad only at d with v_3(d) = j, |Z_≥| ≤ 8.'])
# T12's rows of the proof of Theorem A, for the credits of Lemma M12
t = flat(E + 'twelve/t12/result.final.md')
i0 = t.index('**Proof of Theorem A.**') if '**Proof of Theorem A.**' in t else t.index('Proof of Theorem A')
seg = t[i0:i0 + 14000]
for row in ('(7,5)', '(7,3,2)', '(5,5,2)', '(5,4,3)', '(9,3)', '(8,2,2)', '(10,1,1)', '(6,3,3)'):
    hits = [m.start() for m in re.finditer(re.escape('- ' + row), seg)] or [m.start() for m in re.finditer(re.escape(row + ':'), seg)] or [m.start() for m in re.finditer(re.escape(row), seg)]
    if hits:
        print('T12 proof of Theorem A, row %s: ...%s...' % (row, seg[hits[0]:hits[0] + 620]))
    else:
        print('T12 proof of Theorem A, row %s: NOT FOUND in the first 14000 characters of the proof' % row)
print('T12: "in F_0(B) by (γ)" occurs', t.count('in F_0(B) by (γ)'), 'times;', '"by (γ)" occurs', t.count('by (γ)'), 'times')
# the other referee's report: which of the two numbers of Remark 10 are there
r = flat(E + 'round24e/report-referee-p24b.md')
for nd in ('46428', '44028', '48668', '52848', '146·m(K)', 'Remark P1010′'):
    print('report of referee p24b: %r: %d time(s)' % (nd, r.count(nd)))
# the revised text: places where the step of Remark P1010' is named, and where Lemma M12 is said not to carry a number
x = flat(E + 'round24e/p24/result.as-at-second-look.md')
for nd in ('52848', 'P1010′', 'does not rest on Lemma M12', 'not the lemma’s number and not the rows', "not the lemma's number and not the rows",
           'for the last sentence H24', 'forms and asserts them', 'forms and asserts all these numbers', 'one look each'):
    print('revised text: %r: %d time(s)' % (nd, x.count(nd)))
print('refsrc2.py done')
