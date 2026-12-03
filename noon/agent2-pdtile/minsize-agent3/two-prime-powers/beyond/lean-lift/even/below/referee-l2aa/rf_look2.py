# Second look, referee l2aa: (A) the "Given" (G-T) and the quotations of the revised text at the final texts;
# (B) the lines of the statements that differ between the texts as returned and final, and whether a part
# that the text takes stands in them; (C) the numbers that the revision added (parts 0, 5, 7).
import sys, hashlib, difflib, re
from fractions import Fraction as Fr
from rf_lib import *

B = '/home/agent3/lean/lift-check/even/below/'
TXT = open(B + 'l2a/result.as-at-second-look.md', encoding='utf-8').read()
flatT = TXT.replace('\n', ' ')
FIN = {'T200': B + 't200/result.final.md', 'N': B + 'n1/result.final.md', 'L1': B + 'l1/result.final.md', 'R': B + 'r/result.final.md',
       'plan': B + 'plan-tail/plan-tail.md'}
RET = {'T200': B + 't200/result.as-returned.md', 'N': B + 'n1/result.as-returned.md', 'L1': B + 'l1/result.as-returned.md'}
T = {k: open(p, encoding='utf-8').read() for k, p in FIN.items()}
flat = {k: v.replace('\n', ' ') for k, v in T.items()}
part = sys.argv[1]

if part == 'A':
    print('(A1) the seventeen numbers of (G-T) against the table as my reader has it')
    m = re.findall(r'b\(1\), …, b\(17\) = ([0-9, ]+) \("the first seventeen', flatT)
    assert len(m) == 1
    seq = [int(w) for w in m[0].split(',')]
    assert seq == [TB[r] for r in range(1, 18)], seq
    print('    equal to b(1), ..., b(17) of inputs200.out: asserted;', len(seq), 'numbers')
    h = hashlib.sha256(open(B + 't200/inputs200.out', 'rb').read()).hexdigest()
    assert h == '575c09eb77d7e19142992c2a4033edea5f5e59f250943fa45d2c421d808e2428'
    assert h in flatT
    print('    sha256 of inputs200.out is the one that the text names: asserted')
    for k in ('T200', 'R', 'N', 'L1'):
        assert flat[k].count('22, 28, 78') == 0
    print('    the digit string "22, 28, 78" in T200, R, N, L1 (final): 0 places each: asserted')
    for k, p in FIN.items():
        hh = hashlib.sha256(open(p, 'rb').read()).hexdigest()
        print('    sha256 %-5s %s ; its first sixteen digits in the revised text: %d places' % (k, hh, flatT.count(hh[:16])))
    print('(A2) quotations of the revised text: places in the text, places in the source (line breaks taken out)')
    Q = [
        ('T200', 'the numbers are those of (I\\*)'),
        ('T200', 'the first seventeen of its list'),
        ('T200', '|N′(B)| ≤ 2^m·U°(m), where U°(m) has Direct(p, j, m) + Σ_att T_C(d\\*, m) in the place of the maximum, and NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.'),
        ('T200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"'),
        ('T200', 'sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here'),
        ('T200', 'Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.'),
        ('T200', 'sa, Theorem B (b): for every even m from 26 to 200, |N′(B)| ≤ NP°(m)'),
        ('T200', 'b(1), …, b(17), NP(2), …, NP(24), NU(1), …, NU(23) and os(3), …, os(13)'),
        ('T200', 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement'),
        ('T200', 'the smaller number is taken, as (O5) says'),
        ('N', 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3'),
        ('N', 'Form (a) takes no lemma of `kpairs/p2`, so no transferred lemma; it is not free of the limit texts\' weights'),
        ('N', '|N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667'),
        ('N', 'for the texts that take the theorem: what rises and what does not'),
        ('N', 'Theorem N (a) and (b) give NP(r) ≤ ν̄(r)·Z(r) for every even r > 200'),
        ('L1', 'For a text that takes Statements 1, 2 and 6'),
        ('L1', 'keeping the parities apart, each family with the check at the first size of its own parity, is safe'),
        ('L1', 'Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R\'s Statement 3'),
        ('L1', 'or all integers m ≥ 1 and 0 ≤ t ≤ m − 1'),
        ('R', 'for the clause (os): Statement 2 with (O6), Remark O7 (with Remark F4)'),
        ('R', 'f increases with T and with T′ (the quotient of differences in T is (T′ + o′)/2), and with o as long as o′ ≤ T′, with o′ as long as o ≤ T.'),
        ('R', 'f increases with each of the four'),
        ('plan', 'the rules are monotone in what they take'),
        ('plan', 'the larger ones are within the constants'),
        ('plan', 'only if ν < 0.033614'),
        ('plan', 'needs a careful split in z'),
    ]
    for k, q in Q:
        print('    %-5s text %d, source %d: %s' % (k, flatT.count(q), flat[k].count(q), q[:90]))
        assert flatT.count(q) >= 1, q
    # R: where Statement 2 and its paragraphs name Remark O7
    lines = T['R'].split('\n')
    a = [i for i, l in enumerate(lines) if l.startswith('**Statement 2 (')][0]
    b = [i for i, l in enumerate(lines) if l.startswith('**Remark O7 (')][0]
    print('(A3) R: the lines from the head of Statement 2 to the head of Remark O7, with the places of "Remark O7" in each:')
    for i in range(a, b):
        if lines[i].strip():
            print('    line %d: %d  %s' % (i + 1, lines[i].count('Remark O7'), lines[i][:70]))
    s4 = [l for l in lines if l.startswith('**Statement 4 (')][0]
    print('    Statement 4, the head line with its "Given": %d places; the clause (os): %d' % (
        s4.count('Remark O7'), [l for l in lines if l.startswith('- (os) ')][0].count('Remark O7')))
    # the four final texts on who has read what was changed after the second looks, and on persons
    print('(A4) the final texts on their own standing: places of the stems (line breaks taken out)')
    for k in ('R', 'T200', 'N', 'L1'):
        print('    %-5s "read by nobody": %d; "after the second looks": %d; "second looks": %d; "no person": %d; "fresh instance": %d' % (
            k, flat[k].count('read by nobody') + flat[k].count('Read by nobody'), flat[k].count('fter the second looks') + flat[k].count('fter the second reports'),
            flat[k].count('second look'), flat[k].count('no person'), flat[k].count('fresh instance')))

if part == 'B':
    RNG = {'T200': ('**Theorem T200 (I\\*)', '## 3. The proof'), 'N': ('**Theorem N (the bound', 'The terms ('),
           'L1': ('## 2. The statements', '## 3. The proofs')}
    TAKEN = {'T200': ['b(1), …, b(17), the first seventeen of its list', 'NP(2), …, NP(24)', 'NU(1), …, NU(23)', 'os(3), …, os(13)',
                      'Statement 3: |N(B)| ≤ U(r) for every odd r, taken here for r = 25, 27, …, 199',
                      'Theorem B (b)', 'no os(15), os(17)'],
             'N': ['Let m₀ ∈ {202, 400, 1002}'],
             'L1': ['Let r be odd, r ≥ 201. Then:']}
    for k in ('T200', 'N', 'L1'):
        ret = open(RET[k], encoding='utf-8').read().split('\n')
        fin = T[k].split('\n')
        a = [i for i, l in enumerate(ret) if l.startswith(RNG[k][0])]
        b = [i for i, l in enumerate(ret) if l.startswith(RNG[k][1])]
        assert len(a) == 1 and len(b) >= 1
        lines = [l for l in ret[a[0]:b[0]] if l.strip()]
        fs = set(fin)
        gone = [l for l in lines if l not in fs]
        print('%s: %d lines of the statements as returned, %d stand, %d do not' % (k, len(lines), len(lines) - len(gone), len(gone)))
        fa = [i for i, l in enumerate(fin) if l.startswith(RNG[k][0])]
        fb = [i for i, l in enumerate(fin) if l.startswith(RNG[k][1])]
        flines = [l for l in fin[fa[0]:fb[0]] if l.strip()]
        new = [l for l in flines if l not in set(ret)]
        print('    lines of the same stretch of the FINAL text: %d; of them not in the text as returned: %d' % (len(flines), len(new)))
        for l in new:
            print('      new or changed in final: %s' % l[:100])
        for l in gone:
            best = max(flines, key=lambda f: difflib.SequenceMatcher(None, l[:400], f[:400]).ratio())
            hits = [(q, q in l, q in best) for q in TAKEN[k] if q in l or q in best]
            print('    differs: %s' % l[:80])
            print('        its line in the final text begins: %s' % best[:60])
            for q, x, y in hits:
                print('        taken by the text: "%s": as returned %s, final %s' % (q, x, y))

if part == 'C':
    N = Nums()
    print('(C1) the plan\'s 0.69: the factor with 201 standing for every size above 200')
    def sh(r):
        return (Fr(TB[r], M(r)), Fr(TOS[r], M(r))) if r <= 200 else (WB, VB)
    def fac(y, z):
        by, sy = sh(y); bz, sz = sh(z)
        return by * bz - (by - sy) * (bz - sz) / 2 + UB * by * bz
    pairs = [(y, z) for z in range(3, 202, 2) for y in range(z, 202, 2) if y + z >= 202]
    over = sorted(((fac(y, z), y, z) for y, z in pairs if fac(y, z) > Fr(69, 100)), reverse=True)
    tab = [(fac(y, z), y, z) for y, z in pairs if y <= 199]
    print('    pairs: %d; of two table sizes: %d; above 0.69: %s' % (len(pairs), len(tab), [(y, z, '%.9f' % float(f)) for f, y, z in over]))
    mt = max(tab)
    print('    the largest of two table sizes: %.9f at %s; above 0.69 among them: %d' % (float(mt[0]), (mt[1], mt[2]), sum(1 for t in tab if t[0] > Fr(69, 100))))
    f0 = over[0][0]
    print('    the largest factor exactly: %s = %.12f; is it above 0.698820: %s; at most 0.698821: %s' % (f0, float(f0), f0 > Fr(698820, 10**6), f0 <= Fr(698821, 10**6)))
    big = max(fac(y, z) for y, z in pairs if z >= 101)
    print('    both classes at least 101: the largest %.9f' % float(big))

    print('(C2) the row (m - 202, 190, 12): the row, and the form NU(m) + NU(m - 12)*2^12 + b(m - 202) b(190) b(12)')
    for m in (601, 1001, 10001, 100001):
        v, w = row_odd(N, (m - 202, 190, 12))
        form = N.NU(m) + N.NU(m - 12) * 2**12 + N.b(m - 202) * N.b(190) * N.b(12)
        assert v <= form and 20 * form <= 11 * M(m)
        print('    m = %6d: row %.6f, form %.6f' % (m, float(Fr(v, M(m))), float(Fr(form, M(m)))))
    lim = 2 * Fr(190110, 10**6) + WB * Fr(TB[190] * TB[12], 2**202)
    print('    limit 2*0.190110 + (3/4) b(190) b(12)/2^202 = %.9f' % float(lim))

    print('(C3) the thresholds of nu on the table (I-circ)')
    class NU2(Nums):
        def __init__(self, nu, ub):
            super().__init__(nu); self.ub = ub
        def O(self, r):
            if r > 200 and r % 2 == 0:
                return (self.ub.numerator * Z(r)) // self.ub.denominator
            return super().O(r)
    for (m, row, ub, lo, hi) in ((1182, (1156, 17, 9), Fr(1, 4), 29215, 29216), (1190, (1164, 17, 9), Fr(1, 4), 29226, 29227),
                                 (1182, (1156, 17, 9), Fr(253314, 10**6), 32445, 32450)):
        res = []
        for n in (lo, hi):
            NN = NU2(Fr(n, 10**6), ub)
            v = row_even(NN, row)
            res.append(v * ub.denominator <= ub.numerator * M(m))
        print('    row %s of %d, U = %s: within at nu = 0.%06d: %s; within at 0.%06d: %s' % (row, m, ub, lo, res[0], hi, res[1]))
        assert res == [True, False]
    # the limit of the family (11,11)
    pp = Fr((2 * TB[11] * TB[11] - (TB[11] - TOS[11]) ** 2) // 2, 2**22)
    k = min(Fr(1), Fr(2 * M(11) + TNP[22], 2**12))
    for ub in (Fr(1, 4), Fr(253314, 10**6)):
        t = ub - Fr(190110, 10**6) * k - pp - ub * beta(11) ** 2
        print('    limit of (11,11), U = %s: nu at most %.9f (k = %s)' % (ub, float(t), k))

    print('(C4) the largest exact heavy row at every even size from 1100 to 1300 (all 10000 families)')
    fe = fam_even()
    best = None; bykind = {}
    for m in range(1100, 1301, 2):
        Mm = M(m)
        for kind, fam in fe:
            row = fam_row(fam, m)
            v = row_even(N, row)
            q = Fr(v, Mm)
            if best is None or q > best[0]: best = (q, m, row, kind)
            if kind not in bykind or q > bykind[kind][0]: bykind[kind] = (q, m, row)
    print('    sizes: %d; the largest %.9f at %d, the row %s (%s); room against 1/4: %.9f' % (
        len(range(1100, 1301, 2)), float(best[0]), best[1], best[2], best[3], float(Fr(1, 4) - best[0])))
    for kind in sorted(bykind):
        print('      %-4s largest %.6f at %d, %s' % (kind, float(bykind[kind][0]), bykind[kind][1], bykind[kind][2]))

    print('(C5) the growths of part 7, exactly')
    # the family (11,11) at 602: F = nu + ubar_c(591) * k * R(602, 11) + (pp + beta^2/4) R(602, 22)
    F0 = F_even('F6a', (11, 11), 602)
    slope = k * Rm(602, 11) / 591
    g = (Fr(1, 4) - F0) / slope
    print('    (11,11) at 602: the 0.85 may grow by %.9f (to %.9f); the constant term by %.9f' % (float(g), float(g + Fr(85, 100)), float((Fr(1, 4) - F0) / (k * Rm(602, 11)))))
    print('    (U5): c at most 201*(6/25 - 0.190110) = %.9f' % float(201 * (Fr(6, 25) - Fr(190110, 10**6))))
    sys.path.insert(0, B + 'l2a')
    import hand_lib as hl
    c = hl.constants(hl.NU)
    r20 = hl.sq(Fr(20, 19)); r40 = hl.sq(Fr(40, 39)); rho1 = hl.sq(Fr(3 * 602, 2 * 601))
    print('    J4a: the 0.85 may grow by %.9f; H6a1: by %.9f' % (float((Fr(11, 20) - c['J4a']) / (Fr(1, 601) + rho1 / 401)), float((Fr(1, 4) - c['H6a1']) / (r20 / 573))))
    print('    the constant term: H6a2 allows %.9f; H6a1 %.9f; J4a %.9f' % (float((Fr(1, 4) - c['H6a2']) / r40), float((Fr(1, 4) - c['H6a1']) / r20),
                                                                          float((Fr(11, 20) - c['J4a']) / (1 + rho1))))
    for name, lo in (('H6a2', 29656), ('H6b2', 30177), ('H6a1', 31285)):
        a = hl.constants(Fr(lo, 10**6))[name] <= Fr(1, 4)
        b2 = hl.constants(Fr(lo + 1, 10**6))[name] <= Fr(1, 4)
        print('    %s within 1/4 at nu = 0.%06d: %s; at 0.%06d: %s' % (name, lo, a, lo + 1, b2))
