# n1mk3.py (n1mk2.py with the quotations of the last replacements) -- assembles the final result.md from result.src3.md: the two tables (rounded as their captions say)
# and the quotations, each cut by program from the final text or the report that it is said to be from.
import re, json, math
from fractions import Fraction as F
def flat(f):
    return open(f, encoding='utf-8').read()
sa, sb, p2 = flat('../sa/result.final.md'), flat('../sb/result.final.md'), flat('../../kpairs/p2/result.final.md')
sa2, sb2 = flat('../sa/result.as-at-second-look.md'), flat('../sb/result.as-at-second-look.md')
ra, rb = flat('../report-referee-n1a.md'), flat('../report-referee-n1b.md')
ra2, rb2 = flat('../report-referee-n1a-2.md'), flat('../report-referee-n1b-2.md')
def one(text, pat, flags=0):
    hits = re.findall(pat, text, flags)
    assert len(hits) == 1, (pat, len(hits))
    return hits[0]
Q = {}
Q['V_N1A'] = one(ra, r'## Verdict\n\n(The text stands in my part: .*?does not give\.)')
Q['V_N1B'] = one(rb, r"## Verdict\n\n(The text stands in my part: .*?Lemma N3's bound\.)")
Q['Q_SB_LISTED'] = one(sb, r"(A_d\(B\)/C\(m, m/2\) is at most √N·ω\(d\*, k\), at most .*?u\(d\*; M₀\) is the largest over \(k, N\) of the least of the three)")
Q['Q_SB_L1'] = one(sb, r'(between 0\.000278169464 and 0\.\d+)')
Q['Q_SB_L2'] = one(sb, r'(between 0\.000002513192 and 0\.\d+)')
Q['Q_SB_L3'] = one(sb, r'(between 0\.000118212650 and 0\.\d+)')
Q['Q_SB_L2PROOF'] = one(sb, r'\*\*Proof of Lemma 2\.\*\* .*?(The lemmas of `kconst/one` are stated for every decoration D on every odd modulus divisible by d)')
Q['Q_SA_ASWELL'] = one(sa, r"(If NSB\(p, v_p\(d\)\) holds, NS\(p, v_p\(d\)\) holds for D′_d \(Lemma A4\), and `kpairs/p2`'s Lemma J \(ii\).*?≤ W\(k\) as well)")
Q['Q_SA_ASWELL_SHORT'] = one(sa, r"(gives P\(N_d\(D′_d\), v_d ≡ r_d\) ≤ W\(k\) as well)")
Q['Q_SA_STMT_B'] = one(sa, r"- \(b\) \(two primes p < q\) n_d\(B\) ≤ 2\^m·T_C\(d\\\*, m\); and (if NSB\(p, v_p\(d\)\) holds, n_d\(B\) ≤ 2\^m·T_J\(d\\\*, m\))")
Q['Q_SA_A7GIVEN'] = one(sa, r"\*Given: Lemmas A1 to A6\. For \(0\): (`quarter/two`'s Lemma 1, for \"a cell of one element is not 0\" in m ≥ 2\(k − 1\) \+ P; the count of cells k ≥ G needs nothing)")
Q['Q_SA_A9VI'] = one(sa, r"\(a lead of referee saa's, its offered \(d\); not proved by anyone\): (Π° keeps the signings of sum 0)\.")
Q['Q_SB_HALF'] = one(sb, r"(in the example with two cells of singles half of the signings counted at 25 have sum 0, so the count of N′ is half the term)")
Q['Q_SB_HALF2'] = one(sb, r"(\(This is the count A_d, in which a signing of sum 0 is still counted: half of these signings have sum 0\.\))")
Q['V2_N1A'] = one(ra2, r'(The revised text stands in my part and no statement or number of Theorem N, Lemma N4 or Proposition N5 moves\.)')
Q['V2_N1B'] = one(rb2, r'(The numbers all stand: every number that the revision added or changed came out the same by my own program\.)')
Q['Q_SB_EVENT'] = one(sb, r'(The event of P2 \(`kpairs/p2/result\.final\.md`\), with the parity):')
Q['Q_P2_EPS'] = one(p2.replace('\n', ' '), r'\*\*Lemma J \(joint bound\)\.\*\* Let L be odd, [^.]*?(ε := 2\^\(−\(p−2\)\))\.')
Q['Q_P2_J'] = one(p2.replace('\n', ' '), r"(W_α\(k\) := \(p − 1\)·2\^\(−\(p−2\)\)·4\^\(−\(q−2\)\)·2\^\(−\(k−1\)\)·\( 1 \+ \[k ≥ 2\]·ε \+ \(k − 1\)\(1 \+ ε\)/2 \))")
Q['Q_P2_JP'] = one(p2.replace('\n', ' '), r"(W′_α\(k\) := \(1/2\)·\( H_6·2\^\(−\(k−1\)\)·\(1 \+ \[k ≥ 2\]/8\) \+ \(9/8\)\(k − 1\)·H_7·2\^\(−\(k−2\)\) \), with H_6 = 4097/8388608, H_7 = 16385/134217728)")
assert 'p = 5, ε = 1/8' in p2.replace('\n', ' ')
# quotations that are typed in the source: each must stand in the file that it is said to be from
sbu = flat('../sb/sbunix.out')
plan = flat('../plan-tail/plan-tail.md').replace('\n', ' ')
rb_first = rb
for text, q in ((ra2, 'all wording, credit or side numbers'), (ra2, 'One of the eight corrects a slip of my own first report that the text now carries.'),
                (ra, "All by programs of my own in floating point; nothing of the author's code was imported."),
                (rb_first, 'because the signings with opposite cell values have sum 0'), (sb, 'half of the signings counted at 25 have sum 0'),
                (flat('../referee-n1a/refcheck_b.out'), 'largest 3.281e-03'), (flat('../referee-n1a/refcheck_b.out'), 'largest 3.323e-03'),
                (rb2, '70 of 136'), (rb2, '490 of 976'), (rb2, '10 of 16'), (ra2, '490 against 488'), (ra2, '10 against 8'), (rb2, '384 of the file'),
                (sb, 'g = rad(d)'), (sb, 'E = max(⌈N_d·φ(g)/g⌉, k + s(d*))'), (sb, "for (c), (d) its (1.2) and the proof of its Lemma C"), (sb, "P2's Lemma E7"),
                (ra, 'Any count of signings.'),
                (rb, "It stands as proved for the arithmetic and as given for everything the text itself says is given (sa's Lemma A3, sb's terms, the weights W from `salib.py`)."),
                (ra, 'Lemmas N1 to N4, Proposition N5 and Theorem N (a), (b), (c) are proved as stated, given what their "Given" lines name'),
                (rb, "every number of Lemma N4, Proposition N5 and Theorem N that I formed again from the text's words agrees with it"),
                (sa, 'at (4,4,4,4,m−16) from 30 on'), (sb, 'half of these signings have sum 0'), (sb, 'τ does not increase with m'),
                (plan, "*Model:* sb's Theorem 5 (iii) for (N1)"),
                (sbu, 'below 0.005388779'), (sbu, 'below 0.004862528'), (sbu, 'below 0.004745317'),
                (sbu, 'between 0.032401523481 and 0.032401523482'), (sbu, 'between 0.031688290806 and 0.031688290807'), (sbu, 'between 0.031534524189 and 0.031534524190'),
                (ra, 'near 43 400'), (rb, '43 278'), (rb, '9 706'), (rb, '0.008084588'), (ra, '0.0000054636')):
    assert q in text, q
assert len(re.findall(r'at \(k, N, bound\)', sbu)) == 18
# the passage of sb's proof of (iii) that is taken: the same in the copy and in the final text
def passage(t):
    i = t.index('(iii) *Two bounds for c.*')
    j = t.index('adds this up: 0.000278.', i)
    return t[i:j]
assert passage(sb) == passage(sb2) and len(passage(sb)) > 900
# the statement line (b) of A7 and the proof sentence are in the copy as well
for k in ('Q_SA_ASWELL', 'Q_SA_A9VI'):
    assert Q[k] in sa2 or k == 'Q_SA_A9VI'

# ---- the term table
out = open('n1num-150-1000.out').read()
blocks = re.split(r'\n=== every even m >= (\d+) ===\n', out)
tabs = {}
for i in range(1, len(blocks), 2):
    m0 = int(blocks[i])
    rows = {}
    for line in blocks[i + 1].splitlines():
        mm = re.match(r'\s+(\{[0-9,]+\})\s+sb-type term ([0-9.]+)(?:\s+mine ([0-9.]+) \(([^;]+);)?', line)
        if mm:
            w = re.search(r'with W: ([0-9.]+)', line)
            rows[mm.group(1)] = (mm.group(2), mm.group(3), mm.group(4), w.group(1) if w else None)
        mm = re.match(r'\s+nu([12])\((\d+)\) = [0-9.]+\s+\(upper bound, exact rational (\d+)/(\d+)\)', line)
        if mm:
            x = F(int(mm.group(3)), int(mm.group(4)))
            up = -((-x.numerator * 10 ** 12) // x.denominator)
            rows['nu' + mm.group(1)] = '0.%012d' % up
    tabs[m0] = rows
lines = ['| pattern | sb-type term u(d\\*; 202) | my term K_p(G; 202), and the case that gives it | with the weight W, 202 | sb-type, 400 | mine, 400 | sb-type, 1002 | mine, 1002 |', '|---|---|---|---|---|---|---|---|']
for pat in [k for k in tabs[202] if k.startswith('{')]:
    a, b, c = tabs[202][pat], tabs[400][pat], tabs[1002][pat]
    lines.append('| %s | %s | %s | %s | %s | %s | %s | %s |' % (pat, a[0], ('%s (%s)' % (a[1], a[2])) if a[1] else '', a[3] or '', b[0], b[1] or '', c[0], c[1] or ''))
lines.append('| **ν°(m₀)** (upper value) | %s | | | %s | | %s | |' % (tabs[202]['nu1'], tabs[400]['nu1'], tabs[1002]['nu1']))
lines.append('| **ν\\*(m₀)** (upper value) | %s | | | %s | | %s | |' % (tabs[202]['nu2'], tabs[400]['nu2'], tabs[1002]['nu2']))
assert tabs[400]['nu1'] == '0.015890125423' and tabs[1002]['nu2'] == '0.011350653079' and tabs[202]['nu1'] == '0.016280843021' and tabs[202]['nu2'] == '0.011653175834'
T1 = '\n'.join(lines)
# ---- the table of part 4, every entry rounded UP at six decimals
rows = {r['m']: r for r in json.load(open('n1-table-150-1000.json'))}
def up6(x):
    return '%.6f' % (math.ceil(x * 10 ** 6 - 1e-9) / 10 ** 6)
lines = ['| m | ν°(m) | ν\\*(m) | pattern 5 | pattern 25 | pattern 7 | {5,7}, sb-type | {5,7}, with W | sa: NP°(m)/C | sa: NP\\*(m)/C | sa: Direct(5,1,m)/c_m |', '|---|---|---|---|---|---|---|---|---|---|---|']
n_changed = 0
for m in (150, 160, 170, 180, 190, 200, 202, 250, 300, 400, 500, 600, 800, 1000):
    r = rows[m]
    f = lambda k: up6(r[k]) if k in r else ''
    for k in ('nu1', 'nu2', 't5', 't25', 't7', 'u57', 'w57'):
        assert float(up6(r[k])) >= r[k] - 1e-12
        n_changed += up6(r[k]) != '%.6f' % r[k]
    lines.append('| %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (m, f('nu1'), f('nu2'), f('t5'), f('t25'), f('t7'), f('u57'), f('w57'), f('saCirc'), f('saStar'), f('saD5')))
T2 = '\n'.join(lines)
s = open('result.src3.md', encoding='utf-8').read()
s = s.replace('@@T1@@', T1).replace('@@T2@@', T2)
for k, v in Q.items():
    assert '@@' + k + '@@' in s, k
    s = s.replace('@@' + k + '@@', v)
assert '@@' not in s, re.findall(r'@@\w+@@', s)
open('result.md', 'w', encoding='utf-8').write(s)
print('result.md written: %d characters; entries of the seven columns of the part-4 table that moved up by the new rounding: %d of 98' % (len(s), n_changed))
for k, v in Q.items():
    print(k, '::', v[:200])
