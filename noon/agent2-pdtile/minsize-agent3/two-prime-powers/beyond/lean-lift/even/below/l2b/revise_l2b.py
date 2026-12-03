# revise_l2b.py -- builds result.md (revised after the three referees' reports) from result.as-returned.md.
# Every replacement is asserted to match exactly once; every quotation of a final text or of a report is
# asserted to stand in its file (line breaks taken out); the numbers of rev_claims.out are asserted.
import re, os, time, hashlib

B = '/home/agent3/lean/lift-check/even/below/'
T24 = '/home/agent3/lean/lift-check/even/round24e/t24/result.final.md'
src = open('result.as-returned.md').read()
assert hashlib.sha256(src.encode()).hexdigest().startswith('de75a5d89042e478')
lines = src.split('\n')


def flat(path):
    return open(path).read().replace('\n', ' ')


TXT = {'T200': flat(B + 't200/result.final.md'), 'N': flat(B + 'n1/result.final.md'), 'L1': flat(B + 'l1/result.final.md'),
       'R': flat(B + 'r/result.final.md'), 'T24': flat(T24), 'ba': flat(B + 'report-referee-l2ba.md'),
       'bb': flat(B + 'report-referee-l2bb.md'), 'bc': flat(B + 'report-referee-l2bc.md')}
SHA = {k: hashlib.sha256(open(p, 'rb').read()).hexdigest() for k, p in
       (('T200', B + 't200/result.final.md'), ('N', B + 'n1/result.final.md'), ('L1', B + 'l1/result.final.md'),
        ('R', B + 'r/result.final.md'), ('T24', T24), ('inp', B + 't200/inputs200.out'), ('circ', B + 't200/numbers-200-circ.tsv'))}
assert SHA['T200'].startswith('a0b820e6f64e9246') and SHA['N'].startswith('4dd59b272bccdf70') and SHA['L1'].startswith('0efe4c9dbd807ffb')
assert SHA['R'].startswith('db4f21e761d10247') and SHA['T24'].startswith('4d077e00df28d060')
assert SHA['inp'] == '575c09eb77d7e19142992c2a4033edea5f5e59f250943fa45d2c421d808e2428'
assert SHA['circ'] == '6768bf6d79fdb8c1c68516be8b24f9890af8559b3599db53f44b1d89b31631b3' and SHA['circ'] in TXT['T200']
QUOTES = []


def q(name, s):
    "a quotation: asserted to stand in its file"
    assert s in TXT[name], (name, s[:80])
    QUOTES.append((name, s))
    return s


# ---- the quotations
V_BA = q('ba', 'The text stands in my part as proved, given (G1) to (G4): the induction of 3.0 is sound, every heavy first split of every m > 600 lies in exactly one family, and each of the eleven family functions is at least its row and does not rise in steps of two.')
V_BB = q('bb', 'In my part the text stands as proved, given (G1) to (G4). Every estimate of (P3), the three constants, the cover of the rows that are not heavy and the consequence (c) hold as stated, and I found no row without a case, no term that rises, no range wider than its proof and no number that my own programs do not give.')
V_BC = q('bc', 'The text stands in my part: every number of (P1), (P2), (P3), part 6 and part 7 that I could form comes out of my own programs, and I found no row that fails, no family above its bound, no bound that rises in a step of two, and no row left uncovered.')
Q3O = q('T200', '(3°) sa, Theorem A, its second inequality, with Theorem B (b), and one line drawn here')
QNO = q('T200', 'sa\'s final text writes no inequality "|N′(B)| ≤ NP°(m)"')
QSTEP = q('T200', 'The step from |N′(B)| ≤ 2^m·U°(m) to |N′(B)| ≤ NP°(m) is (ii′) of the proof; it is given (H) of R\'s Facts')
QIIP = q('T200', '*Given: sa\'s Theorem A, its second inequality; (H) of R\'s Facts.*')
QB = q('T200', 'For r = 18, …, 25 the numbers are those of (I\\*). For every odd r from 19 to 199: at most b°(r) bad signings, at most os°(r) with a sum other than ±3, |N| ≤ NU(r)')
Q15 = q('T200', 'And every multiset of fifteen (seventeen) elements has at most 3538 (13072) bad signings with a sum other than ±3.')
QB18 = q('T200', 'os(15) = 3538 and os(17) = 13072 by (O6) with Remark O7 at fifteen and seventeen (the rows (10,5) and (12,5)), each beside the b(s) of the "Given"')
QWFW = q('T200', 'The recursion is that of (I\\*) (c), word for word, with NP°.')
Q3S = q('T200', '(3\\*) sa, Theorem A with Theorem B (a)')
QJJ = q('T200', '"Lemma J (ii) and Lemma J′ of `kpairs/p2`", falls away')
QNOCH = q('T200', 'No number of the text as returned has changed, and no clause of (a), (b), (c) of either statement')
QT200ST = q('T200', 'the text as returned (`result.as-returned.md`) was read by two referees, a part each, each of whom formed every number of both statements again by a program of its own and found no gap')
QT200ST2 = q('T200', 'what is changed or added after the second looks has been read by nobody')
QNA = q('N', '(a) |N′(B)| ≤ ν°(m₀)·C(m, m/2), and ν°(202) < 0.016281, ν°(400) < 0.015891, ν°(1002) < 0.015667.')
QNE = q('N', 'Then for every even m ≥ m₀, every odd n and every multiset B of m elements of Z_n:')
QNDEF = q('N', 'the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3')
QNST = q('N', 'read as returned by two referees, a part each, and as revised by the same two at short second looks')
QNST2 = q('N', 'what the last replacements changed has been read by nobody')
QNPROOF = q('N', "from the PROOF of sb's Theorem 5 (iii)")
QNM = q('N', '(2) the product lemma (c4) and c_a·c_b ≤ c_(a+b) of `root/one` §2 (proved again in sb\'s part 3)')
for stem in ("sa's Lemma A1", 'its Lemma A3', 'Proposition A7 (0)', "`root/one`'s (T6)"):
    q('N', stem)
QL6 = q('L1', '(ii) **U(r)/M(r) ≤ ū(r) := 0.190110 + 0.85/r**')
QL6G = q('L1', "*Given: the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5; by program")
QLIIP = q('L1', 'U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201')
QLSAFE = q('L1', 'keeping the parities apart, each family with the check at the first size of its own parity, is safe')
QL601 = q('L1', 'the check at 601 serves every larger m, odd and even')
QL3 = q('L1', '(3) Statements 6 and 7 are about the number U(r). That U(r) bounds anything is not proved here: it is R\'s Statement 3')
QL1 = q('L1', '(1) R(m, t) is defined, and Statements 1 (d), (e) and 2 (c) are proved, only for 0 ≤ t ≤ m − 1')
QLST = q('L1', 'Two referees have read the text as returned, a part each, and found no gap')
QT24 = q('T24', '**b(r)** = 0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394,')
QH = q('R', '(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.')
QO3 = q('R', '(O3) *Three classes of odd sizes x, y, z* (classes of one element included)')
QO7 = q('T200', 'without it no X(m) and no b(r) changes in either statement')
QO7B = q('T200', 'Remark O7 is needed nowhere')
QLST2 = q('L1', 'what is changed after the second looks is marked where it stands, is listed in part 10 (the second list), and has been read by nobody')
# ---- the numbers of rev_claims.out
rc = open('rev_claims.out').read()
for s in ("(f')2a 0.010972 (estimate 0.239028)", "(f')2b 0.173135 (estimate 0.076865)", "first form of (f')2b 0.005864 (estimate 0.244136)",
          "NU(m) + S' alone = 0.197651", '201 to 601: 20150;', "above 11/20: 0; largest 0.202572 at (199, 1, 1) of 201",
          '0.023338 at 26', '1093/1600 = 0.683125', '0.684869', '2600; constant above 0.69: 4:', "('L', 25) 0.698821",
          '(19786,201,13) 0.191902; (19798,191,11) 0.196992', '(29786,201,13) 0.214136; (29798,191,11) 0.213459',
          '(39786,201,13) 0.214113; (39798,191,11) 0.213295', '(59786,201,13) 0.214089; (59798,191,11) 0.213131',
          '(99786,201,13) 0.214071; (99798,191,11) 0.213000', '(19787,202,12) 0.371998; (19799,190,12) 0.376775',
          '(29787,202,12) 0.394199; (29799,190,12) 0.394057', '(39787,202,12) 0.394163; (39799,190,12) 0.394022',
          '(59787,202,12) 0.394127; (59799,190,12) 0.393987', '(99787,202,12) 0.394098; (99799,190,12) 0.393958',
          'm = 30000: rows of mixed parity with 201 to 230 elements in the two small classes, the smaller from 2 to 41: 900; largest 0.214136 at (29786,201,13)',
          'm = 30001: rows of mixed parity with 201 to 230 elements in the two small classes, the smaller from 2 to 41: 900; largest 0.394199 at (29787,202,12)',
          'below 0.264583 at m = 201', 'RESULT: rev_claims done'):
    assert s in rc, s
# the referees' numbers that the text names as theirs
for name, s in (('bb', '0.214043'), ('bb', '0.394055'), ('bb', '| 30000 | 0.214136 | (29786,201,13) |'), ('bb', '| 30001 | 0.394199 |'),
                ('ba', '20150 rows; above 11/20: 0; largest 0.202572 at (199,1,1) of 201'), ('ba', 'above 0.69: 4 (large with 25, 27, 7, 29); largest 0.698821'),
                ('bc', '8243169 first splits; 0 fail'), ('bb', '0.683125'), ('ba', '0.683125'), ('bc', '0.683125')):
    assert s in TXT[name], (name, s)

BLIST = '0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394'
assert BLIST + ',' in TXT['T24']


def idx(prefix):
    k = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(k) == 1, (prefix, len(k))
    return k[0]


def rep_line(prefix, new):
    lines[idx(prefix)] = new


def app_line(prefix, add):
    i = idx(prefix)
    lines[i] = lines[i] + add


def sub(old, new):
    k = [i for i, l in enumerate(lines) if old in l]
    assert len(k) == 1 and lines[k[0]].count(old) == 1, (old[:70], len(k))
    lines[k[0]] = lines[k[0]].replace(old, new)


now = time.strftime('%H:%M UTC on %Y-%m-%d', time.gmtime())
first_rev = time.strftime('%H:%M UTC on %Y-%m-%d', time.gmtime(os.path.getmtime('rev_look.py')))

# ---- title, first sentence
rep_line('# The tail:', '# The tail: every size above 200 by induction on the size (role L2 of the round "below", author b; a fresh instance, 3 December 2026; revised after three referees\' reports)')
sub('T200, N and L1 are texts as returned, not yet revised after their referees.',
    'I wrote from T200, N and L1 as returned; all three are final since (sha256 `%s…`, `%s…`, `%s…`), and what is taken was held against the final texts (part 9): N\'s Theorem N (a) and L1\'s Statement 6 (ii) stand there word for word, T200\'s (a), (b), (c) and its number file are unchanged, and T200\'s footing for NP_r from 26 to 200 has another form there, which (G2) now follows.' % (SHA['T200'][:16], SHA['N'][:16], SHA['L1'][:16]))
sub('Read by nobody.**',
    'Three referees, fresh instances, have read the text as returned, a part each, and found no gap; this revision after their reports changes no clause of the theorem and no number of the proof (three rooms that were rounded up are rounded down now), and what it changes or adds has been read by nobody.**')

# ---- part 0
i0 = idx('## 0. In short')
lines.insert(i0 + 2, r'''*Revised after the reports of three referees* (part 14 lists every change; the copy as the referees read it is `result.as-returned.md`, the differences are `result.changes-after-referees.diff`). **Readings so far:** three referees, fresh instances, each briefed to assume that the text is wrong, have read the text as returned, a part each. Referee l2ba (the "Given", the induction and the heavy rows), in its words: "''' + V_BA + r'''" Referee l2bb (the rows that are not heavy, by hand): "''' + V_BB + r'''" Referee l2bc (the numbers, by programs of its own): "''' + V_BC + r'''" Their reports are `../report-referee-l2ba.md`, `../report-referee-l2bb.md`, `../report-referee-l2bc.md`; each says at its end what it did not read. What they required is wording: the "Given" (G2), which followed T200 as returned and not its final text; the standing of T200, N and L1; "with all that it is given" in (G3) and (G4); the sentence on T200's other form; one thing that item 2 said of the plan (what the bound 11/20 for os needs); and three rooms that my program had rounded up. **No clause (a), (b), (c) of the theorem and no number of the proof has changed.** The numbers that changed: the rooms 0.010973, 0.173136, 0.005865 of the text as returned are 0.010972, 0.173135, 0.005864, rounded down. **Added at this revision, read by nobody but, where it is a referee's, that referee and me:** the list b(1), …, b(17) in part 1 and in (G2); the line in (G3) that N's N′(B) is R's; why the number of (O6) is not larger (3.3); the terms left out, listed exactly (3.2), and the monotony where something is subtracted (3.0); test 9, the rows that rise with m, formed to 100001 (referee l2bb's rows); referee l2ba's estimate for the rows (a, c, 1) and its count of the pairs of odd classes (part 8); the value 0.683125 of the plan's formula (the three referees', each alone); L1's (ii′) beside the 6.95 of part 7; part 9, written again against the final texts; part 14.
''')
sub('The constant that holds for all sizes is 0.776771.',
    'A constant that holds for all sizes is 0.776771 (the plan\'s 0.6849 is the value of its formula with the Ū = 0.2531 of its thin form; with Ū = 1/4 the formula gives 0.683125; over the pairs of odd classes that can stand in such a row the largest value is 0.698821: part 8, item 1).')
sub('Its least room is 0.010973 (the case (f′)2a).', 'Its least room is 0.010972 (the case (f′)2a).')
rep_line('   - *O3, what the bound 11/20 for os needs.*',
         r'''   - *O3, what the bound 11/20 for os needs.* Not said in the plan: os ≤ (11/20)·M(m) holds only with Remark O7 in the rows (m − 2, 2) (without it that row is 0.567149 at 601), and only because the rows (a, c, 1) with odd a, c take a number of (O6) and not the row's number (0.573902 for (597,3,1) of 601). For that the form of (O6) for three odd classes suffices (NU(m) + the bound for S′; the sum over |s| ≥ 3 is empty when a class has one element): it gives 0.197651 for (597,3,1), as the clause for (a, c, 1) does (`claims.out`, `rev_claims.out`). The clause "(R5) without E" is not needed for V̄. Remark O7 stands beside R's Statement 2; (O6) is in it. Of Remark O7 T200 says that without it "no X(m) and no b(r) changes in either statement" (every os(r) does) and that it "is needed nowhere" up to 200; here it carries the constant V̄. (Changed after referee l2ba's report, its change 2, in its words after I formed its numbers again: as returned this item said that the bound holds only "with the clause of (O6) for the rows (a, c, 1) with odd a, c" and that "Both are in R's Statement 2"; R's (O3) has these rows, "classes of one element included", and that the (O3) form of (O6) suffices for them is the referee's finding.)''')
sub('next 0.010973, the hand estimate (f′)2a for rows of one even and two odd classes that are not heavy (the largest such row that I formed is 0.149699, at 10000);',
    'next 0.010972, the hand estimate (f′)2a for rows of one even and two odd classes that are not heavy (such rows rise with m, 0.149699 at 10000 and 0.214136 at 30000, and fall slowly beyond, where I formed them: test 9; the estimate is uniform in m, and that is the proof);')
app_line('*Times* (by command):', ' The revision after the three reports: from %s (the stamp of its first file, `rev_look.py`), put together at %s.' % (first_rev, now))

# ---- part 1
sub('`t200/result.as-returned.md`, part 1)', '`t200/result.final.md`, part 1; I wrote from `t200/result.as-returned.md`)')
app_line('*The table.*', r''' **b(1), …, b(17) = ''' + BLIST + r'''**: T24's paragraph "Given" (`round24e/t24/result.final.md`, sha256 `''' + SHA['T24'][:16] + r'''…`), where the list begins "**b(r)** = 0, 2, 2, 6, 8, 22, 28, 78, …" and goes on to r = 23; held against it by program at this revision: the first seventeen are equal. T200's text does not print the even ones; my program reads the seventeen from the line "T24 Given b" of `t200/inputs200.out` (sha256 `''' + SHA['inp'] + r'''`), an output of T200's program that T200's text does not name. (Added after the reports: referee l2ba's change 5; referee l2bc, by its report, typed the list from T24's text and found it equal.)''')

# ---- the "Given"
rep_line('- *(G2)', r'''- *(G2) T200's Theorem T200 (I°), (a) and (b), with all that it is given, so that for every r ≤ 200 the numbers b_r, os_r, NP_r, NU_r of part 1 are bounds for every multiset of r elements: b_r for the even r from 26 to 200 by its (a); b_r for r = 18, 20, 22, 24, and b_r, os_r, NU_r for the odd r from 19 to 199, by its (b) ("''' + QB + r'''"; NU_r is R's U(r) from 25 on); os_15 = 3538 and os_17 = 13072 by the last sentence of (I\*) (b) and the recursion (c), "below 18", which (I°) (c) takes "word for word" and which takes nothing of sa; NP_r for 26 ≤ r ≤ 200 by sa's Theorem A, its second inequality (|N′(B)| ≤ 2^m·U°(m)), with sa's Theorem B (b) for the number, and by the step (ii′) of T200's proof, which draws |N′(B)| ≤ NP°(m) from them given (H) of R's Facts (T200's "Given" (3°); in T200's words "''' + QNO + r'''"); all numbers below these by its "Given" (4), the numbers of T24's "Given": NP(2), …, NP(24), NU(1), …, NU(23), os(3), …, os(13), which T200's text prints, and b(1), …, b(17) = ''' + BLIST + r''', of which T200's text does not print the even ones (part 1 says where my program reads them). File `numbers-200-circ.tsv`, sha256 `''' + SHA['circ'] + r'''`, the hash that T200's final text prints. (Written again after the reports from T200's final text: referee l2ba's changes 1, 4, 5, referee l2bb's 1, referee l2bc's 2, 4. As returned: "NP_r for 26 ≤ r ≤ 200 by its "Given" (3°) (sa's Theorem B (b))" and "os_r for 15 ≤ r ≤ 199 by its (a), (b)", the forms of T200 as returned.)*''')
rep_line('- *(G3)', r'''- *(G3) N's Theorem N (a), with all that it is given (its "Given" for (a) names sa's Lemma A1, its Lemma A3 and the count of cells of its Proposition A7 (0), the product lemma and c_a·c_b ≤ c_(a+b) of `root/one`, `root/one`'s (T6), and bounds "from the PROOF of sb's Theorem 5 (iii)", each with what it is given): for every even m ≥ 202, every odd n and every multiset B of m elements of Z_n, |N′(B)| ≤ ν°(202)·C(m, m/2) with ν°(202) < 0.016281. (N's N′(B), "''' + QNDEF + r'''", is R's N(B) \ F_0(B): R's N(B) has the signings bad at some e | n prime to 3, e = 1 included, and a signing whose signs do not add up to 0 is not bad at 1.)*''')
rep_line('- *(G4)', r'''- *(G4) L1's Statement 6 (ii): U(r)/M(r) ≤ 0.190110 + 0.85/r for every odd r ≥ 201; and L1's Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4; each with what its "Given" names (Statement 6: "the definition of U(r) in R's Statement 3 (nothing of its proof); Statements 1, 2, 5", and numbers by L1's programs; Statements 1 to 4: the definitions).*''')
rep_line('With T200\'s (I°) (a) for the even sizes from 26 to 200:', 'With T200\'s (I°) (a) for the even sizes from 26 to 200: given (G1) to (G4), each with all that it is itself given, β(m) < 1/√m for every even m ≥ 26.')
rep_line('*With T200\'s other form (I\\*)*', r'''*With T200's other form (I\*)* (file `numbers-200-star.tsv`; given in addition what sa's Theorem A takes for NP\*(m), Lemma J (ii) and Lemma J′ of `kpairs/p2` (the transfer), with sa's Theorem B (a) for the numbers: T200's "Given" (3\*), "sa, Theorem A with Theorem B (a)") the same statement holds, by the same proof and the same programs (part 7); nothing in (a), (b), (c) changes. (Changed after referee l2bb's report, its change 3: as returned "given in addition the transferred lemma inside sa's Theorem B (a)"; in T200's final text the inequality is Theorem A's, and what falls away in (I°) is, in its words, "Lemma J (ii) and Lemma J′ of `kpairs/p2`".)''')

# ---- 3.0
app_line('*Monotony.*', ' (In so many words, added after referee l2ba\'s report: in (R2) and in the number of (O6) for (a, c, 1) what is subtracted is exact, ∏Z and 2·C·C, so the number rises with what it takes; in PP what is subtracted is not exact, and the monotony is the one of R\'s proof of (R3), under os ≤ O; the number of Remark O7 is a product, b(c)·os(a).)')
sub('any class standing as x; (4)', 'any class standing as x (in the second, L1 has C(x, (x+3)/2) where M(x) stands here, which is not smaller: the form here is the weaker one); (4)')

# ---- 3.2
sub('⌊NU(x+z)/2⌋ for a large x + z in (R6).',
    '⌊NU(x+z)/2⌋ for a large x + z in (R6). (Exactly, added after referee l2ba\'s report: t_X is left out of u_X and of min(t_X, t_Y, t_Z, δ), and the entries t_X + t_Y + t_Z and t_X + u_Y + u_Z of the outer minimum are left out whole; NP(y+z)·2^x is left out of δ; in Ef and Od1 the whole of (R6″) is an entry of the outer minimum min((R6), (R6″)) and is left out whole; in J, where the large class is Y, the entry M(z) + ⌊NP(y+z)/2⌋ of the order (Y, Z) and the entry 2^y of the order (Z, Y) are left out, and so is ⌊NU(x+y)/2⌋ of the order (Z, Y), which does not rise. Every term left out is an entry of a minimum, or stands in an entry of an outer minimum that is left out whole; so each omission can only raise the bound.)')

# ---- 3.3
sub('So for every size: b_s ≤', 'So for every size below m (the table up to 200, the induction hypothesis from 201 to m − 1; so (P3) stands only together with (P1) and (P2), which give the hypothesis for the smaller sizes): b_s ≤')
sub('(every bound is below V̄ = 11/20, so the row and the number of (O6), which is not larger, are both covered):',
    '(every bound is below V̄ = 11/20, so the row and the number of (O6) are both covered: the number of (O6) is not larger than what each estimate bounds, by (O6)\'s own words: in (O2), (O4) and (O5) with a, c even it is the row\'s number (with Remark O7, a product with os_a ≤ b_a in the place of b_a); in (O3) the sum over |s| ≥ 3 is a part of |E|; for (a, c, 1) with odd a, c it is at most (R5) − 2·C·C ≤ (R5). R\'s Remark OS≤, which by R nobody has read, is not used. Sentence added after the reports of referees l2bb and l2bc):')
sub('So every row of every size above 600 that is not heavy meets (\\*).',
    '(The rooms of this output are rounded up, like all its decimals, so each says more room than there is at the sixth place; rounded down the two that this text quotes are 0.010972 for (f′)2a and 0.173135 for (f′)2b, and the room of the first form of (f′)2b is 0.005864: `rev_claims.out`; referee l2bc\'s change 3.)\n\nSo every row of every size above 600 that is not heavy meets (\\*).')

# ---- tests
app_line('2. **The family functions against the integer rows**', ' (By its report referee l2ba held its own family functions against its own integer rows at twelve sizes from 601 to 1602 and at 3801, 3802, 10001, 10002, and referee l2bc at twelve sizes up to 10002: none below the row; their runs, not formed again by me.)')
app_line('4. **Every row beyond 602 by the integer program**', ' (By its report referee l2bc formed every row of the sizes 603 to 800 by a program of its own: 8243169 first splits, none fails; its run, the same count as mine.)')
sub('*Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart).',
    r'''*Not exercised:* sizes above 10000; odd sizes (the cases of (O4′) were not counted apart).
9. **The rows that rise with m, beyond 10001** (`rev_claims.py`, `rev_claims.out`; ADDED AFTER THE REPORTS: referee l2bb followed these rows to 100001 and named the two families, by its report its own and unread; formed again here, with the numbers of 3.0 formed only for the sizes that a row takes; read by nobody but that referee and me). Even sizes, the rows (m − 214, 201, 13) and (m − 202, 191, 11), both not heavy and of the case (f′)2a: 0.191902 and 0.196992 at 20000; 0.214136 and 0.213459 at 30000; 0.214113 and 0.213295 at 40000; 0.214089 and 0.213131 at 60000; 0.214071 and 0.213000 at 100000 (estimate 0.239028). Odd sizes, the rows (m − 214, 202, 12) and (m − 202, 190, 12), of (O4′) with z ≤ m/4: 0.371998 and 0.376775 at 20001; 0.394199 and 0.394057 at 30001; 0.394163 and 0.394022 at 40001; 0.394127 and 0.393987 at 60001; 0.394098 and 0.393958 at 100001 (estimate 0.499779). Among the 900 rows of mixed parity with 201 to 230 elements in the two small classes and the smaller from 2 to 41, the largest is (29786,201,13) with 0.214136 at 30000, and (29787,202,12) with 0.394199 at 30001. The larger number of each pair is the one of the referee's tables at each of these sizes (its tables have the largest row of the case where it formed them). So, at the sizes where I formed them, the rows of these two cases are larger at 30000 than at 20000 and at 40000, and fall slowly from there to 100000; my sentence of part 6 as returned, that they "tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22", is not what the rows do, as the referee said. By the referee's reading of the rules in the limit (its own, arithmetic by program and the passage to the limit by hand, "not a proof"; not checked by me beyond the rows above) the family (m − 214, 201, 13) tends to 0.214043 and the family (m − 214, 202, 12) to 0.394055. What proves the theorem for these rows is not any of these numbers but that the estimates (f′)2a and (O4′) hold for every m of their range with one constant. *Not exercised:* every row at these sizes (single rows and two blocks of 900 only); sizes above 100001.''')

# ---- part 6, part 7
sub('next 0.010973 (the estimate (f′)2a by hand; the rows that it covers were at most 0.149699 where I formed them, and tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22, by the planner\'s remark on I9, which I did not prove);',
    'next 0.010972 (the estimate (f′)2a by hand; the rows that it covers rise with m, to 0.214136 at 30000, and fall slowly beyond, 0.214071 at 100000, where I formed them: test 9; the rows of (O4′) rise likewise, to 0.394199 at 30001, under their estimate 0.499779; as returned this sentence had the even rows "tend to about ν̄ + 0.190110 + K·c_11·c_191, near 0.22", which referee l2bb\'s rows contradict; the estimates are uniform in m, and that, not the rows formed, is the proof);')
sub('(the estimate (f′)2a fails first, the heavy families at 7.01)',
    '(the estimate (f′)2a fails first, the heavy families at 7.01; L1\'s final Statement 6 (ii′) has the least constant of that form: "U(r)/M(r) ≤ 0.190110 + 0.8197/r for every odd r ≥ 201, and 0.190110 + 0.8196/r fails at r = 201", so the proof bears more than eight times the constant that is true)')

# ---- part 8
app_line('1. **I9\'s constant 0.6849 ("0.69")**', ' (Added after the reports. The plan\'s 0.6849 is the value of its formula with the Ū = 0.2531 of its thin form, 0.684869 rounded up; with Ū = 1/4 the formula gives 1093/1600 = 0.683125; "0.69" covers both: the three referees, each alone. K3 is a constant that holds for all sizes, not the least: its three ratios are the largest of the table at three different sizes. Over the 2600 pairs of odd classes that can stand in a row that is not heavy (two table sizes with at least 202 elements together, or a class above 200 with a table size, or two classes above 200), with 1/4 for the even class, the plan\'s formula is above 0.69 for four pairs, a class above 200 with one of 25, 27, 7 or 29 elements, and the largest value is 0.698821; for two classes above 200 it is 0.683125: referee l2ba\'s count, formed again by `rev_claims.py`.)')
rep_line('2. **O3 (os ≤ V̄)**', r'''2. **O3 (os ≤ V̄)** holds only with Remark O7 in the rows (m − 2, 2), and only because the rows (a, c, 1) with odd a, c take a number of (O6) and not the row's number; for that the form of (O6) for three odd classes, NU(m) + the bound for S′, suffices, and the clause "(R5) without E" is not needed for V̄ (part 0, item 2; changed after referee l2ba's report, its change 2). With these the largest number of (O6) is the row (m − 5, 5), as the plan says. *Referee l2ba's estimate (by its report its own, hand arithmetic, unread; checked here line by line and by program; read by nobody but that referee and me):* for every odd m ≥ 201 and odd a ≥ c ≥ 1 with a + c = m − 1 the bound for S′ of the row (a, c, 1) is at most 4·NP(m−1) + NP(a+1)·M(c) (u of each of the two classes a, c is at most NP(a+c)·M(1), u of the single element at most NP(a+1)·M(c), and δ ≤ NP(a+c)·2); this is at most 0.023338·(3 + 2/m)·M(m), by (M), by Z(m−1) = ((m+1)/(2m))·M(m), and because NP(r)/Z(r) is at most 0.023338 at every even size (the table's largest, at 26; 0.016281 above 200); with NU(m) ≤ ū(201)·M(m) the number NU(m) + S′ is below 0.27·M(m), far under 11/20. By program (`rev_claims.out`): 20150 such rows of the odd sizes 201 to 601, none above 11/20, the largest 0.202572, at (199,1,1) of 201: the referee's numbers.''')

# ---- part 9
rep_line('- **T200** (', r'''- **T200** (`t200/result.final.md`, sha256 `''' + SHA['T200'] + r'''`; I wrote from `t200/result.as-returned.md`). Its standing, in the words of its first sentence: "''' + QT200ST + r'''", and "''' + QT200ST2 + r'''". Taken: Theorem T200 (I°) (a), (b), (c), with the last sentence of (I\*) (b) ("''' + Q15 + r'''") and the line "below 18" of the recursion ("''' + QB18 + r'''"), and the file `numbers-200-circ.tsv`; for the comparison (I\*) and `numbers-200-star.tsv`. Held against the final text at this revision, by program (`revise_l2b.py` asserts each): the hash of the number file is the one that the final text prints; every sentence of T200 that this text quotes stands in the final text; the final text says "''' + QNOCH + r'''". What differs from the text as returned in what is taken: the "Given" (3°), which now begins "''' + Q3O + r'''" and says "''' + QSTEP + r'''"; the step (ii′) has the line "''' + QIIP + r'''"; (G2) follows them. (By its report referee l2bb held the six statement paragraphs of (I°) as returned against the final ones by program and found them equal; I did not form that again.) That the third column of the file is sa's NP°(m) at the 80 even sizes whose number T200's text does not print rests on T200's program and on the file's header (referee l2ba's item). Read as returned: the whole text once. Read of the final text: the passages that the reports name, found by search. Read by program: the two files of numbers, and the four lines of `inputs200.out` with the numbers of T24's "Given" (part 1). I opened no program of T200.''')
rep_line('- **N** (', r'''- **N** (`n1/result.final.md`, sha256 `''' + SHA['N'] + r'''`; I wrote from `n1/result.as-returned.md`). Its standing, in its words: "''' + QNST + r'''", and "''' + QNST2 + r'''". Taken: Theorem N (a) with the number for m₀ = 202 only. It stands in the final text word for word (by program): "''' + QNE + r'''" and "''' + QNA + r'''". Its "Given" for (a) is long; (G3) names its heads, and one of them is a bound taken, in N's words, "from the PROOF of sb's Theorem 5 (iii)" and not from a statement. Read as returned: its first sentence, part 0 items 1 to 6, the statement of Theorem N with its "Given"; of the final text: the statement (a), the head of its "Given", the definition of N′(B) and the first sentence, by search; not its lemmas, proofs or tests.''')
rep_line('- **L1** (', r'''- **L1** (`l1/result.final.md`, sha256 `''' + SHA['L1'] + r'''`; I wrote from `l1/result.as-returned.md`). Its standing, in its words: "''' + QLST + r'''", and "''' + QLST2 + r'''". Taken: Statement 6 (ii), which stands in the final text word for word (by program): "''' + QL6 + r'''", for odd r ≥ 201; Statements 1 (a), (c), (d), 2 (b), (c), 3 (a), (b), (c), 4 as quoted in 3.0 (by their reports the three referees found them in the final text in the forms quoted, the (3c) of 3.0 being weaker than L1's; I did not hold them against the final text again). Its paragraph "For a text that takes Statements 1, 2 and 6", new in the final text, read whole at this revision: "''' + QL1 + r'''" (here t ≤ 200 < m − 400 in (P2), and every t of (P3) is below m); the fall is from m to m + 2, and "''' + QLSAFE + r'''", which is what 3.2 does (the paragraph allows more, "''' + QL601 + r'''"; I do not use that); and "''' + QL3 + r'''", which is (G1). Read as returned: its first sentence, part 0, parts 1 and 2; not its proofs or tests.''')
rep_line('- Not opened:', r'''- **T24** (`round24e/t24/result.final.md`): one look-up by program at this revision, the list b(r) of its paragraph "Given" (part 1). Nothing else of it.
- **One level down** (referee l2ba's item; none of it read by me beyond the "Given" lines quoted here): under (G1) to (G4) stand sa's Theorem A (for NP_r from 26 to 200), the numbers of T24's "Given" with the lemma texts that they name, Q2's and R3's lemmas (for R's Statement 3), and what N's "Given" names. In each of the four final texts what was changed after the second looks has been read by nobody, by its own words.
- Not opened: sa, sb, J's text, `root/one`, T200's programs, the other author's folder and everything of its text. Opened at the revision: the coordinator's message and the three reports, whole; nothing of the referees' folders.''')

# ---- part 10
sub('that V̄ = 11/20 needs Remark O7 and the clause of (O6);',
    'that V̄ = 11/20 needs Remark O7 in the rows (m − 2, 2) and, for the rows (a, c, 1) with odd a, c, a number of (O6) in the place of the row\'s number (that the form of (O6) for three odd classes suffices there is referee l2ba\'s finding; as returned I named the clause for (a, c, 1));')
sub('the one-line proof of (M);', 'the one-line proof of (M) (a proof written without the texts that have the inequality, not a new statement: by N\'s final "Given" it is `root/one`\'s, "proved again in sb\'s part 3");')
sub('(mine as far as what I read shows; read by nobody)', '(mine as far as what I read shows; read as returned by the three referees, a part each)')
app_line('- **Made here**', r'''
- **The referees', taken at this revision** (each by its report its own and unread; formed again or checked by me where the text says so; read by nobody but its referee and me). Referee l2ba: that the (O3) form of (O6) suffices for the rows (a, c, 1), with its hand estimate for every odd m ≥ 201 and its count of 20150 rows; the count of the 2600 pairs of odd classes with the largest constant 0.698821; the reading that (I°) (b) has no sentence for os(15), os(17); the exact list of the terms left out; the wording of (G2). Referee l2bb: the rows of (f′)2a and of (O4′) beyond 10001 and the two families (test 9), and its limits 0.214043 and 0.394055, which are not proved; that the II estimate of (f′)2b is sharp at 2020 (its number, not formed again); the wording of the sentence on (I\*). Referee l2bc: that three rooms were rounded up; the comparison of b(1), …, b(17) with T24's "Given"; its remark that the first form of (f′)2b (0.244136 ≤ 1/4) holds as well, so that the case is covered by either form (the text gives that form and its room; 3.3 proves both). The three, each alone: the value 0.683125. That T200's final text has (3°) in another form is, in referee l2bc's words, "T200's final text's own finding".''')

# ---- part 11, part 12, part 13
sub('**(f′)2a** (room 0.010973)', '**(f′)2a** (room 0.010972)')
sub('and (f′)2b** (room 0.173136;', 'and (f′)2b** (room 0.173135;')
rep_line('7. **What is given:**', '7. **What is given:** I wrote from T200, N and L1 as returned; all three are final since, and what is taken was held against the final texts at this revision (part 9); in each of them what was changed after the second looks has been read by nobody, by its own words. (G2) rests for NP_r from 26 to 200 on the step (ii′) of T200\'s own proof, which by T200 stands with both of its referees. The proof takes N\'s 0.016281 and L1\'s 0.85 with room (part 7), and T200\'s table as it is: a change of a table number changes (P1) and the starts of (P2), which would have to be run again.')
app_line('8. **The program of (P1)**', '\n9. **Of what is added at this revision:** test 9 is single rows and two blocks of 900 rows; referee l2bb\'s limits are a reading by hand that I did not check; my look-ups in the final texts were searches for the passages that the reports name, not a second reading of those texts; the quotations are asserted by program, the sentences around them are mine.')
sub('held with a room of 0.005865 only', 'held with a room of 0.005864 only')
sub('took its place (room 0.173136)', 'took its place (room 0.173135)')
app_line('Programs: `l2lib.py`', ' *Added at the revision after the reports:* `rev_look.py`, `rev_look2.py`, `rev_look3.py`, `rev_look4.py` (look-ups in the final texts), `rev_claims.py` with `rev_claims.out` (the numbers of the revision), `revise_l2b.py` (builds this text from `result.as-returned.md`; every replacement asserted to match once, every quotation to stand in its file; `rev_fix1.py`, `rev_fix2.py`, `rev_fix3.py` changed it, the second after my reading of the revised text in place); `result.changes-after-referees.diff`, `result.after-referees.sha256`. No file of the folder as returned was changed but `result.md`.')

# ---- part 14
lines.append(r'''## 14. Changes after the three referees' reports

Every numbered change of the three reports and every item of their parts "What is missing among what the statements rest on", with what I did. Where two or three reports ask for the same thing it is made once. Each offered wording was looked up at its source first.

*Referee l2ba.*
1. ((G2), NP.) **Made as asked**, in the referee's words; the words of T200's final text in it are asserted by program. Also in part 9.
2. (What the bound 11/20 needs: part 0 item 2, part 8 item 2, part 10.) **Made as asked**, in the referee's words, after forming its numbers again (0.197651 with the bound for S′ alone; `rev_claims.out`); R's (O3) looked up ("classes of one element included"). The account that went with the text as returned says the same false thing and is not mine to change; the message that goes with this revision says so.
3. (The standing of T200, N and L1: head, part 1, part 9, part 11 item 7.) **Made otherwise:** the head has a sentence built from the three reports' offers; part 9 quotes each final text's own words on who has read it and what I held against it by program, in the place of the offered "what each author changed after its second looks has been read by nobody", which each text says of itself in other words.
4. ((G2), os.) **Made as asked**, in the referee's words; "word for word" and the line "below 18" looked up.
5. ((G2) and part 1, b(1), …, b(17).) **Made as asked**, with the list held against T24's final "Given" by program and the hash of `inputs200.out` in full.

*Referee l2bb.*
1. ((G2) against T200's final text.) **Made** with l2ba's 1.
2. ("As returned".) **Made** with l2ba's 3. Of its offered sentence I took "3 (c) with M(x) in the place of L1's C(x, (x+3)/2), which is weaker" (3.0); "each read by two referees in two looks" is given in each text's own words.
3. (The sentence on (I\*).) **Made as asked**, in the referee's words, held against T200's (3\*) and its sentence on what falls away.
4. ((G3), (G4): "with all that it is given".) **Made as asked**, with the heads of N's "Given" and the first words of the "Given" of L1's Statement 6 looked up; the joining sentence after the theorem carries the clause too.

*Referee l2bc.*
1. (The standing.) **Made** with l2ba's 3.
2. ((G2), NP.) **Made** with l2ba's 1.
3. (Rooms rounded up.) **Made as asked:** 0.010972 for 0.010973 in four places (part 0 twice, part 6, part 11), 0.173135 for 0.173136 in two (parts 11, 12), 0.005864 for 0.005865 in one (part 12); the note under the quoted output of `p3consts.py`. The output file and the program are not changed (they are files of the text as returned); `rev_claims.py` forms the three rooms rounded down.
4. ((G2), os.) **Made** with l2ba's 4.

*Offered, taken* (each looked up or formed again first): the terms left out, listed exactly, and the monotony in so many words (l2ba); "a constant that holds for all sizes", with 0.698821 (l2ba); T200's (b) cited for NU (l2ba); the two lemmas that fall away in (I°) (l2ba, with l2bb's 3); (M) as a proof written without the texts that have the inequality (l2ba; N's final "Given" looked up, `quarter/two` not); a line under tests 2 and 4 on the referees' own runs (l2ba, l2bc); "for every size below m" (l2bb); why the number of (O6) is not larger (l2bb, l2bc); the identity of N's N′(B) with R's (l2ba, l2bb; in (G3)); M(x) for L1's C(x, (x+3)/2) (l2bb); that the rows go on rising and that the estimates are uniform (l2bb; test 9, parts 0 and 6); the plan's 0.683125 (the three); b(1), …, b(17) printed and the file named with its hash (l2bc); L1's (ii′) beside the 6.95 (l2bc). *Offered, not taken:* "ū(571) may be ū(573)" (l2bb): true (m − z is odd and at least 572), and no number is to change, so the larger ū(571) stays.

*What is missing among what the statements rest on.* l2ba: the step (ii′) with (H): **in (G2)**; `inputs200.out`: **named with its hash in part 1**, and the list is printed; that the third column of the file is sa's NP°(m) at the sizes not printed: **said in part 9**; what stands one level down, and that the changes after the second looks of the four final texts are read by nobody: **part 9**; no count of signings: said in part 12 as returned. l2bb: (P3) stands only with (P1) and (P2): **said in 3.3**; NP_r for 26 to 200: (G2); b(1), …, b(17): part 1; the identity of N′: (G3); the "Given" lines of N (a) and L1 6 (ii): (G3), (G4). l2bc: the step (ii′): (G2); the place of os(15), os(17): (G2); b(2), …, b(16) from an unhashed file: the hash is given and the list held against T24.

*Of the referees' own, unread:* (i) l2bb's rows beyond 10001: formed again at its sizes, equal to its tables; taken as test 9; its two limits are named as its reading and not proved. (ii) l2ba's estimate for the rows (a, c, 1): checked line by line and by program; taken in part 8, item 2; its count of the pairs: formed again, equal (2600, four, 0.698821); part 8, item 1. (iii) l2bc's run on 603 to 800: named under test 4; its remark on the first form of (f′)2b: taken in part 10 (3.3 has both forms).

*Numbers that changed:* none of the theorem and none of the proof. Three rooms, rounded down now: 0.010972, 0.173135, 0.005864 (for 0.010973, 0.173136, 0.005865). *Numbers added:* 0.683125 and 0.684869 (the plan's formula); 0.698821, 2600 and four (the pairs); 0.202572, 20150 and 0.023338 (the rows (a, c, 1)); the numbers of test 9 (0.191902, …, 0.393958; 900; 0.214043 and 0.394055 as the referee's); 0.8197 and 0.8196 (L1's (ii′)); the seventeen numbers b(1), …, b(17); the hashes.

*What I could not do:* hold L1's Statements 1 to 4 against its final text myself (the referees did; I read its new paragraph and quote Statement 6 (ii) by program); check referee l2bb's limits; open the texts one level down.
''')

out = '\n'.join(lines)
assert out.count('as returned, not yet revised') == 0
open('result.md', 'w').write(out)
h = hashlib.sha256(out.encode()).hexdigest()
open('result.after-referees.sha256', 'w').write(h + '  result.md\n')
print('result.md written: %d words; %d quotations asserted; sha256 %s; put together at %s' % (len(out.split()), len(QUOTES), h, now))
