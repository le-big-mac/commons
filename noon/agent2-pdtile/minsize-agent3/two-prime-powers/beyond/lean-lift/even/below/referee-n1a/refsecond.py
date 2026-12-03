# refsecond.py -- referee n1a, second look: quotations of the revised text looked up in the final texts,
# and the numbers that the revision added, formed again.  Usage: refsecond.py
import json, re, math
from math import lgamma, log, exp, comb, ceil
from fractions import Fraction as F

B = '/home/agent3/lean/lift-check/even/below/'
T = {
    'n1': open(B + 'n1/result.as-at-second-look.md').read(),
    'sa': open(B + 'sa/result.final.md').read(),
    'sb': open(B + 'sb/result.final.md').read(),
    'sb2': open(B + 'sb/result.as-at-second-look.md').read(),
    'p2': open(B + '../kpairs/p2/result.final.md').read(),
    'plan': open(B + 'plan-tail/plan-tail.md').read(),
}


def where(t, x, ctx=0):
    out = []
    for i, line in enumerate(T[t].split('\n'), 1):
        j = line.find(x)
        while j >= 0:
            out.append((i, line[max(0, j - ctx):j + len(x) + ctx]))
            j = line.find(x, j + 1)
    return out


def look(t, x, label, ctx=0):
    w = where(t, x, ctx)
    print('  [%s] %-58s: %d time(s)%s' % (t, label, len(w), (' at line(s) ' + ', '.join(str(i) for i, _ in w)) if w else ''))
    return w


print('(A) quotations of the "Given" of Theorem N and of the remarks, as substrings of one line of the final texts')
qs = [
 ('sb', 'A_d(B)/C(m, m/2) is at most √N·ω(d*, k), at most √N·2^(1−⌈Nφ/g⌉), and, if φM₀/g − 2(E−1) ≥ 1, at most 2^(−(E−1))·√((M₀ + 1)/(φM₀/g − 2(E−1) + 1/2)) (the quotient (m + 1)/(φm/g − 2(E−1) + 1/2) decreases in m); u(d*; M₀) is the largest over (k, N) of the least of the three', 'the three numbers and u(d*; M0)'),
 ('sb', '*Listed patterns, m ≥ M₀:* A_d(B)/C(m, m/2) is at most', 'head "Listed patterns, m >= M0" before it'),
 ('sb', '*Other patterns, every m:*', 'head "Other patterns, every m"'),
 ('sb', 'The lemmas of `kconst/one` are stated for every decoration D on every odd modulus divisible by d', 'proof of Lemma 2, the lemmas of kconst/one'),
 ('sb', 'between 0.000278169464 and 0.000278169465', 'first sum'),
 ('sb', 'between 0.000002513192 and 0.000002513193', 'second sum'),
 ('sb', 'between 0.000118212650 and 0.000118212651', 'third sum'),
 ('sb2', 'between 0.000278169464 and 0.000278169464', 'first sum with two equal ends, copy at second look'),
 ('sb2', 'between 0.000278169464 and 0.000278169465', 'first sum as a bracket, copy at second look'),
 ('sb', 'for h ≥ m/N with N ≥ 2 this is at most √N', 'the step with sqrt N'),
 ('sb', 'For integers a_1, …, a_E ≥ 1 with sum A: ∏ c_(a_j) ≤ 2^(−(E−1))·c_(max(1, A − 2(E−1)))', 'the product lemma'),
 ('sb', '(This is the count A_d, in which a signing of sum 0 is still counted: half of these signings have sum 0.)', 'half of these signings (part 4)'),
 ('sb', 'in the example with two cells of singles half of the signings counted at 25 have sum 0, so the count of N′ is half the term', 'half of the signings counted at 25 (part 8)'),
 ('sb', 'half of these signings have sum 0', 'the words "half of these signings have sum 0"'),
 ('sb', 'half of', 'stem "half of"'),
 ('sa', 'N′(B) is the union, over d ∈ FL(B), of the sets { ε : ε bad at d and at no proper divisor of d }. So', 'Lemma A1'),
 ('sa', '`quarter/two`\'s Lemma 1, for "a cell of one element is not 0" in m ≥ 2(k − 1) + P; the count of cells k ≥ G needs nothing', 'Given of A7, for (0)'),
 ('sa', 'If NSB(p, v_p(d)) holds, NS(p, v_p(d)) holds for D′_d (Lemma A4), and `kpairs/p2`\'s Lemma J (ii) (for p = 5, q = 7: Lemma J′), applied to the decoration D′_d on Z_d, gives P(N_d(D′_d), v_d ≡ r_d) ≤ W(k) as well', 'proof of A7 (b), "as well"'),
 ('sa', 'if NSB(p, v_p(d)) holds, n_d(B) ≤ 2^m·T_J(d\\*, m)', 'statement of A7 (b), T_J'),
 ('sa', 'if every occupied subclass has the sum of signs u, and u = 0 unless all p subclasses are occupied', 'flat with value u'),
 ('sa', 'Π° keeps the signings of sum 0', 'the lead of Remark A9 (vi)'),
 ('sa', 'half of', 'stem "half of"'),
 ('p2', 'W_α(k) := (p − 1)·2^(−(p−2))·4^(−(q−2))·2^(−(k−1))·( 1 + [k ≥ 2]·ε + (k − 1)(1 + ε)/2 )', 'W_alpha'),
 ('p2', 'W′_α(k) := (1/2)·( H_6·2^(−(k−1))·(1 + [k ≥ 2]/8) + (9/8)(k − 1)·H_7·2^(−(k−2)) ), with H_6 = 4097/8388608, H_7 = 16385/134217728', 'W\'_alpha'),
 ('p2', 'ε := 2^(−(p−2))', 'epsilon := 2^(-(p-2))'),
 ('p2', 'ε = 2^(−(p−2))', 'epsilon = 2^(-(p-2))'),
 ('p2', 'p = 5, ε = 1/8', 'p = 5, epsilon = 1/8'),
 ('plan', '*Model:* sb\'s Theorem 5 (iii) for (N1)', 'the plan\'s Model line'),
 ('n1', 'E = max', 'E defined in the text before me ("E = max")'),
 ('n1', 'E := max', '... ("E := max")'),
 ('n1', 'max(⌈N', '... ("max(⌈N")'),
]
for t, x, label in qs:
    look(t, x, label)
for x in ('ε := 2', 'ε = 2', 'ε :='):
    for i, c in where('p2', x, 60):
        print('     p2 line %d: ...%s...' % (i, c))
print('  sa, around the lead:')
for i, c in where('sa', 'Π° keeps the signings of sum 0', 520):
    print('     sa line %d: ...%s...' % (i, c))
print('  sb, every place with "kpairs" or "P2" in its parts 1 to 3 (lines 24 to 119):')
for key in ('kpairs', 'P2'):
    for i, c in where('sb', key, 110):
        if 24 <= i <= 119:
            print('     sb line %d [%s]: ...%s...' % (i, key, c.replace('\n', ' ')))

# ---------------------------------------------------------------- (B) numbers
print('\n(B1) the table of part 4 against the author\'s file of floats: is every entry the value rounded up at six decimals?')
rows = {r['m']: r for r in json.load(open(B + 'n1/n1-table-150-1000.json'))}
tab = []
inside = False
for line in T['n1'].split('\n'):
    if line.startswith('| m | ν°(m)'):
        inside = True
        continue
    if inside:
        if not line.startswith('|'):
            break
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if c[0].isdigit():
            tab.append(c)
keys = ['nu1', 'nu2', 't5', 't25', 't7', 'u57', 'w57', 'saCirc', 'saStar', 'saD5']
nent = nok = 0
bad = []
for c in tab:
    m = int(c[0])
    for k, x in zip(keys, c[1:]):
        if x == '':
            continue
        nent += 1
        v = rows[m][k]
        up = ceil(v * 10 ** 6 - 1e-9) / 10 ** 6
        if abs(float(x) - up) < 1e-12:
            nok += 1
        else:
            bad.append((m, k, x, '%.9f' % v))
print('   rows %d, entries %d, equal to the value rounded up at six decimals: %d; others: %s' % (len(tab), nent, nok, bad))

print('\n(B2) Remark N9: where the table falls to the number from 1002 on')
mine = json.load(open('refcheck_a3.json'))
tsv = {}
head = None
for line in open(B + 'n1/n1-table-150-1000.tsv').read().splitlines():
    c = line.split('\t')
    if head is None:
        head = c
        continue
    tsv[int(c[0])] = (float(c[1]), float(c[2]))
for name, col, consts in (('nu_circ', 0, (('exact upper value', 0.015666157077), ('rounded', 0.015667))), ('nu_star', 1, (('exact upper value', 0.011350653079), ('rounded', 0.011351)))):
    for lab, const in consts:
        last_file = max(m for m in range(202, 1001, 2) if tsv[m][col] > const)
        last_mine = max(m for m in range(202, 1001, 2) if mine['rows'][str(m)][col] > const)
        print('   %s, constant %.12f (%s): the table is above it up to m = %d by the file, %d by my own rows; file at that m and the next: %.9f, %.9f' % (
            name, const, lab, last_file, last_mine, tsv[last_file][col], tsv[last_file + 2][col]))
    f = [max(tsv[m][col], consts[1][1]) for m in range(202, 1001, 2)] + [consts[1][1]]
    print('   %s: the larger of the file\'s value and the rounded constant, 202..1000 and then the constant: rises %d time(s)' % (name, sum(1 for a, b in zip(f, f[1:]) if b > a)))
    t = [tsv[m][col] for m in range(202, 1001, 2)]
    print('   %s: the file\'s column alone rises %d time(s) on 202..1000; the file followed by the constant rises at 1002: %s' % (name, sum(1 for a, b in zip(t, t[1:]) if b > a), consts[1][1] > t[-1]))
    below = sum(1 for m in range(202, 1001, 2) if tsv[m][col] < mine['rows'][str(m)][col])
    print('   %s: rows from 202 to 1000 at which the file\'s nine decimals are BELOW my own value of the sum: %d of %d (largest gap %.2e)' % (
        name, below, len(t), max(mine['rows'][str(m)][col] - tsv[m][col] for m in range(202, 1001, 2))))

print('\n(B3) against sa at 150 to 200, from the author\'s file')
sizes = [m for m in range(150, 201, 2) if 'nu1_over_saCirc' in rows[m]]
print('   sizes %d; nu_circ below sa\'s at %d; nu_star below sa\'s at %d' % (len(sizes), sum(1 for m in sizes if rows[m]['nu1_over_saCirc'] < 1), sum(1 for m in sizes if rows[m]['nu2_over_saStar'] < 1)))


def lc(r):
    return lgamma(r + 1) - 2 * lgamma(r // 2 + 1) - r * log(2.0)


print('\n(B4) where sa\'s sums would pass 0.02 with the other terms held at their shares at 200')
np_tsv = {}
h2 = None
for line in open(B + 'sa/np-star.tsv').read().splitlines():
    c = line.split('\t')
    if h2 is None:
        h2 = c
        continue
    np_tsv[int(c[0])] = c
Z200 = comb(200, 100)
exact_star = float(F(int(np_tsv[200][1]), Z200))
exact_circ = float(F(int(np_tsv[200][h2.index('NP° (without Lemma J, J′)')]), Z200))
print('   NP*(200)/C = %.9f, NP°(200)/C = %.9f (from sa\'s final table)' % (exact_star, exact_circ))
c200 = exp(lc(200))
for lab, const in (('two-digit 0.0000055 + 0.0000287', 0.0000342), ('three-prime sum whole 0.0000054636 + 0.0000287', 0.0000054636 + 0.0000287)):
    for nm, tot_list in (('U ', (('0.01169', 0.01169), ('exact', exact_star))), ('U°', (('0.016384', 0.016384), ('exact', exact_circ)))):
        res = []
        for tl, tot in tot_list:
            other = tot - const / c200
            m = 200
            while other + const / exp(lc(m)) < 0.02:
                m += 2
            res.append('%s: %d' % (tl, m))
        print('   %s, %s: first even m with the sum at 0.02 or above, the share at 200 taken as %s' % (nm, lab, '; as '.join(res)))

print('\n(B5) which of sb\'s three numbers gives each of the twelve terms (my own run)')
for m0 in ('202', '400', '1002'):
    kinds = mine['terms'][m0]['kind']
    twelve = [k for k in kinds if k not in mine['terms'][m0]['K']]
    third = [k for k in twelve if kinds[k] == 'III']
    print('   m0 = %s: twelve terms: %d; by the third number: %d; the others: %s' % (m0, len(twelve), len(third), [(k, kinds[k]) for k in twelve if kinds[k] != 'III']))

print('\n(B6) my terms "with W" (formulas typed from P2\'s text) against the author\'s output, nine decimals')
out = open(B + 'n1/n1num-150-1000.out').read()
blocks = re.split(r'=== every even m >= (\d+) ===', out)
ncmp = nbad = 0
for i in range(1, len(blocks), 2):
    m0 = blocks[i]
    for line in blocks[i + 1].split('\n'):
        mm = re.match(r'\s+(\{[0-9,]+\})\s+sb-type term ([0-9.]+).*?with W: ([0-9.]+)', line)
        if mm:
            nm, u, w = mm.group(1), float(mm.group(2)), float(mm.group(3))
            ncmp += 1
            if abs(mine['terms'][m0]['uw'][nm] - w) > 6e-10 or abs(mine['terms'][m0]['u'][nm] - u) > 6e-10:
                nbad += 1
                print('      differs:', m0, nm, u, w, mine['terms'][m0]['u'][nm], mine['terms'][m0]['uw'][nm])
    for mm in re.finditer(r'nu([12])\((\d+)\) = ([0-9.]+)\s+\(upper bound, exact rational (\d+)/(\d+)\)', blocks[i + 1]):
        ex = F(int(mm.group(4)), int(mm.group(5)))
        up12 = F(-((-ex.numerator * 10 ** 12) // ex.denominator), 10 ** 12)
        print('   nu%s(%s): exact rational of the author\'s output = %.15f; rounded up at twelve decimals: %.12f; my own: %.12f' % (
            mm.group(1), mm.group(2), float(ex), float(up12), mine['terms'][m0]['nu' + mm.group(1)]))
assert ncmp == 27 and nbad == 0, (ncmp, nbad)
print('   terms "with W" compared at the three thresholds: %d, differing: %d (asserted)' % (ncmp, nbad))

print('\n(B7) Remark N10 (4), "what it would give": (52/103)^(G-1) * max(q^_e(102), q^_o(102)/2), with the numbers of my own first run')
for p, G, qe, qo, now in ((5, 5, 0.008537604320, 0.016272924091, 0.001057134), (5, 9, 0.008537604320, 0.016272924091, 0.000068674), (5, 13, 0.008537604320, 0.016272924091, 0.000004461), (7, 7, 0.000558086281, 0.001039290496, 0.000017208)):
    v = (52 / 103) ** (G - 1) * max(qe, qo / 2)
    print('   p = %d, G = %2d: %.9f (now %.9f; difference %.9f)' % (p, G, v, now, now - v))
print('   sum of the four differences: %.9f' % sum(now - (52 / 103) ** (G - 1) * max(qe, qo / 2) for p, G, qe, qo, now in (
    (5, 5, 0.008537604320, 0.016272924091, 0.001057134081), (5, 9, 0.008537604320, 0.016272924091, 0.000068674349), (5, 13, 0.008537604320, 0.016272924091, 0.000004461276), (7, 7, 0.000558086281, 0.001039290496, 0.000017208130))))
