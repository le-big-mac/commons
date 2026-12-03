# asm200.py -- puts result.md together from text200.src.md: every table, list of numbers, hash and quotation is made
# here by program from the files of numbers, the outputs and the texts; numbers that the source text carries in its
# sentences are checked against the output file that holds them (TOKENS).  Asserts that no placeholder is left.
import re, hashlib, subprocess
from math import comb
import inputs200
from core200 import splits

BASE = inputs200.BASE


def load(tag):
    d = {}
    for line in open('numbers-200-%s.tsv' % tag).read().split('\n'):
        if not line or line.startswith('#') or line.startswith('size'):
            continue
        f = line.split('\t')
        d[int(f[0])] = f
    return d


S, C, L = load('star'), load('circ'), load('starlow')
EV = list(range(26, 201, 2))
TEN = list(range(50, 201, 10))
R = {}

# part 0 table
rows = ['| m | NP\\*(m) | X\\*(m) | share | largest row | NP°(m) | X°(m) | share | largest row |', '|---|---|---|---|---|---|---|---|---|']
for m in [26, 30] + list(range(40, 201, 10)):
    rows.append('| %d | %s | %s | %s | %s | %s | %s | %s | %s |' % (m, S[m][2], S[m][3], S[m][10], S[m][4], C[m][2], C[m][3], C[m][10], C[m][4]))
R['T0'] = '\n'.join(rows)
for tag, d, nm in (('STAR', S, 'X\\*'), ('CIRC', C, 'X°')):
    R['X2640' + tag] = ', '.join('%s(%d) = %s' % (nm, m, d[m][3]) for m in range(26, 41, 2))
    R['X10' + tag] = ', '.join('%s(%d) = %s' % (nm, m, d[m][3]) for m in TEN)
    R['ODD1939' + tag] = '; '.join('r = %d: %s, %s, %s' % (r, d[r][3], d[r][7], d[r][2]) for r in range(19, 40, 2))
    R['ODD10' + tag] = '; '.join('r = %d: %s, %s, %s' % (r, d[r][3], d[r][7], d[r][2]) for r in range(49, 200, 10))
    R['SHARES' + tag] = ', '.join('%d: %s' % (m, d[m][10]) for m in EV)
    R['NP2640' + tag] = ', '.join(d[m][2] for m in range(26, 41, 2))
    assert all(d[m][12] == 'yes' for m in EV)
    R['ROOM' + tag] = ', '.join('%d: %d' % (m, int(d[m][11]) - int(d[m][3])) for m in (26, 30, 40, 100, 200))
R['X26ONLY'] = S[26][3]
R['X40STAR'] = S[40][3]
R['X100STAR'] = S[100][3]
R['NPLOW'] = ', '.join(str(inputs200.sa_rows()[0][m]) for m in range(10, 25, 2))
R['B1824'] = ', '.join(S[m][3] for m in (18, 20, 22, 24))
assert [S[m][3] for m in range(18, 26)] == [C[m][3] for m in range(18, 26)]
# which numbers differ between the two statements
assert all(int(C[m][3]) > int(S[m][3]) for m in EV) and all(S[r][2] == C[r][2] for r in range(19, 200, 2))
R['DIFFX'] = str(sum(S[m][3] != C[m][3] for m in EV))
R['DIFFB'] = str(min(r for r in range(19, 200, 2) if S[r][3] != C[r][3]))
R['DIFFOS'] = str(min(r for r in range(19, 200, 2) if S[r][7] != C[r][7]))
R['NU41'] = S[41][2]
R['NU199'] = S[199][2]
for name in ('numbers-200-star.tsv', 'numbers-200-circ.tsv', 'numbers-200-starlow.tsv', 'rows-star.tsv.gz', 'rows-circ.tsv.gz',
             'rows-starlow.tsv.gz', 'u-odd.tsv'):
    R['SHA:' + name] = hashlib.sha256(open(name, 'rb').read()).hexdigest()
R['NROWS'] = str(sum(len(splits(s)) for s in range(18, 201)))
R['NROWSEVEN'] = str(sum(len(splits(s)) for s in range(26, 201, 2)))
R['NROWSODD'] = str(sum(len(splits(s)) for s in range(19, 200, 2)))
R['NROWS200'] = str(len(splits(200)))
R['NROWS100'] = str(len(splits(100)))
for tag in ('star', 'circ'):
    out = open('table200-%s.out' % tag).read()
    R['SECS' + tag] = re.findall(r'SECONDS PER SIZE \(both functions, with the file of rows\): (.*)', out)[0]
    R['TOT' + tag] = re.findall(r'sizes 18 to 200 formed; seconds ([0-9.]+)', out)[0]
# the lighter start (remark)
R['LOWX'] = ', '.join('%d: %s (%s)' % (m, L[m][3], L[m][10]) for m in (26, 28, 30, 32, 34, 36, 38, 40, 100, 200))
assert all(L[m][12] == 'yes' for m in EV)
R['LOWMAX'] = max((L[m][10], m) for m in EV)[0]
R['LOWB'] = ', '.join(L[m][3] for m in (18, 20, 22, 24))

# quotations, cut by program
t24 = open(inputs200.F_T24, encoding='utf-8').read()
g = [p for p in t24.split('\n') if p.startswith('**Given** (by name and place')][0]


def cut(text, a, z, what):
    i = text.index(a)
    assert text.count(a) == 1, (what, text.count(a))
    j = text.index(z, i)
    return text[i:j + len(z)]


R['Q24B'] = cut(g, 'β(2), …, β(17) and β(19)', 'as T22 lists them', 'b')
R['Q24NP'] = cut(g, '**NP(r)** = 0, 0, 0, 0, 2', "N24's Lemma N24**)", 'NP').replace('**', '')
R['Q24NU'] = cut(g, '**NU(r)** = 0, 0, 2, 8', "T23's Lemma B23)", 'NU').replace('**', '')
R['Q24OS'] = cut(g, '**os(r)** = 0, 2, 8, 30', "T22's Theorem A22 list them", 'os').replace('**', '')
assert g.replace('**', '').count('NU(r) = 0, 0, 2, 8, 26, 92, 330, 1202, 4448, 16668, 62838, 240278 for r = 1, 3, …, 23') == 1
q = 'two referees, fresh instances, each briefed to assume that the text is wrong, have read the text, a part each, two looks each'
assert t24.count(q) == 1
R['Q24READ'] = q
r = open(inputs200.F_R, encoding='utf-8').read()
q = ('Two referees have read Statements 1 to 3 as returned, a part each, and found no gap, and at short second looks the text as revised, '
     'where Statement 4 and Remark F4 stand with both; the last replacements, made after those looks and marked where they stand, have been read by nobody.')
assert r.count(q) == 1
R['QRREAD'] = q
R['QR3GIVEN'] = cut(r, "Q2's Lemma 1 (cells), its statement (1), the step of the proof of its Lemma 2", "its Lemma C with the paragraph \"Monotony\".", 'R3 given')
q = 'its "Given" and its clauses (Halves) and (At twenty-four) are changed after those looks, and the changes are read by nobody'
assert r.count(q) == 1
R['QR4HEAD'] = q
sa = open(BASE + '/below/sa/result.final.md', encoding='utf-8').read()
R['QSA1'] = cut(sa, 'GIVEN only Lemma 1 (cells) of `quarter/two`', "and Lemma J1 (i) and (F2) of J's text", 'sa1')
R['QSA2'] = cut(sa, 'GIVEN in addition: the additive form', 'and Lemma J (ii) and Lemma J′ of `kpairs/p2` (with what these two are themselves given)', 'sa2')
q = ('read as returned by three referees, a part each, and as revised (`result.as-at-second-look.md`) by the same three at short second looks '
     '(part 0, item 7); revised after their reports (part 10) and once more after their second looks (part 11), on the same day; what was changed '
     'after the second looks has been read by nobody; not in Lean, read by no person.')
assert sa.count(q) == 1
R['QSAREAD'] = q
q = 'Without `kpairs/p2`\'s Lemma J (ii) and Lemma J′ (and then without Lemma A4)'
assert sa.count(q) == 1
R['QSACIRC'] = q
q = '**N′(B)**: the signings of B whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3.'
assert sa.count(q) == 1
R['QSANP'] = q.replace('**', '')
pt = [l.split('\t') for l in open(BASE + '/below/plan-tail/table-a.tsv', encoding='utf-8').read().split('\n') if l and not l.startswith('#')]
assert all(f[3] == '0.032810' for f in pt if len(f) == 19 and int(f[0]) >= 202) and any(int(f[0]) == 202 for f in pt if len(f) == 19)
for q in ("the finding is referee sac's, formed again by `sanum2.py`", 'NP°(26) = 242720, which is above 0.0034766·2^26',
          'it is 1.21 to 1.27 times the searcher\'s counts at 26 to 60'):
    assert sa.count(q) == 1, q
for q in ('statements of refereed texts', 'D in 5016 (of which only 10 with three even and 9 with three odd classes)'):
    assert r.count(q) == 1, q
q = 'NOT covered: any m > 200.'
assert sa.count(q) == 1
plan = open(BASE + '/below/plan-tail/plan-tail.md', encoding='utf-8').read()
q = ('Sizes below 25: the numbers of T24\'s "Given", read from its paragraph by the program, b(24) = 3206110, and os(r) the smaller of T24\'s number '
     'and the largest number of (O6) with Remark O7.')
assert plan.count(q) == 1
R['QPLAN'] = q
q = 'With sa\'s Theorem B as returned: yes, at every even size up to 400'
assert plan.count(q) == 1
R['QPLAN2'] = q
import os, datetime
for k, fn in (('STAMPA', 'rowsa200.py'), ('STAMPB', 'rowsb200.py'), ('STAMP0', 'inputs200.py')):
    R[k] = datetime.datetime.fromtimestamp(os.path.getmtime(fn), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
R['DATE'] = subprocess.run(['date', '-u', '+%H:%M UTC on %Y-%m-%d'], capture_output=True, text=True).stdout.strip()


# ---- additions of the revision after the referees' reports
import json
for k, v in json.load(open('rev200.json', encoding='utf-8')).items():
    R['J:' + k] = v
ta = open(BASE + '/below/report-referee-t200-ta.md', encoding='utf-8').read()
tb = open(BASE + '/below/report-referee-t200-tb.md', encoding='utf-8').read()
jt = open(BASE + '/below/j/result.final.md', encoding='utf-8').read()
t26 = open(inputs200.F_T26, encoding='utf-8').read()


def once(text, q, least_only=False):
    n = text.count(q)
    assert (n >= 1 if least_only else n == 1), (n, q[:70])
    return q


R['QTA'] = once(ta, 'In my part the text stands as given: my own program (the one that gave the smaller table, carried on) gives every number of both statements from eighteen to two hundred, and X(m)²·m < 4^m holds in integers at each of the 88 even sizes in (I\\*) and in (I°).')
R['QTB'] = once(tb, 'The text stands in my part, as a GIVEN statement in both forms: my own program gives every number of both number files at every size from 18 to 200 and each of the 233836 rows of each row file, and no size fails to close.')
R['QTAROWS'] = once(ta, 'Every row of both number files and every one of the 233836 rows of each row file equals mine in the row\'s number; 2480 rows per statement differ only in how one number is split between E and "II other".')
once(ta, 'E + II is the same in each')
once(ta, 'My program is one more reading of R that agrees; it does not test R.')
once(ta, 'so a reader beyond 200 should expect the top row of (I\\*) to change')
once(tb, 'which only the transfer uses')
once(tb, 'sa does not say that', least_only=True)
once(tb, 'By sa, referee sac\'s own program gave the same numbers at every even m from 10 to 200')
once(tb, 'traced by nobody', least_only=True)
once(tb, '0.97459 to 0.98456')
R['QTBCAV'] = once(tb, 'T20\'s Lemma N20 and N24\'s Lemma N24 themselves name the smaller lemma numbers in their "Given" lines, so this is lighter in what the table takes, not in what stands under it.')
R['QSATHA1'] = cut(sa, "|N′(B)| being even (J's text, (J3)):", "**|N′(B)| ≤ NP\\*(m) := 2·⌊2^(m−1)·U(m)⌋.**", 'thA1').replace('**', '')
R['QSATHA2'] = cut(sa, "Without `kpairs/p2`'s Lemma J (ii) and Lemma J′ (and then without Lemma A4): **|N′(B)| ≤ 2^m·U°(m)**", "**NP°(m) := 2·⌊2^(m−1)·U°(m)⌋.**", 'thA2').replace('**', '')
R['QSATHB'] = cut(sa, "Theorem A; the program `sanum2.py` with `salib.py`", "asserts the strict inequalities of (a))", 'thB')
once(sa, 'by program, exact fractions', least_only=True)
R['QSATBB'] = once(sa, 'For every even m with 10 ≤ m ≤ 200 the number NP°(m) is the one in `np-star.tsv` (column "NP° (without Lemma J, J′)")')
R['QSATAIL'] = cut(sa, "the tail of the limit texts: the patterns with N(d\\*) > 33 have", "it is quoted by P1's Corollary 3 (ii) in the combination text", 'tail')
for q in ('rests on a constant x < 0.5783 of a text that I did not open', 'formed again here', 'stands in neither of the two texts', '[m ≥ 38]·0.0000287'):
    once(sa, q, least_only=True)
R['QSAJ3'] = once(sa, 'From (J3): that N′(B) is closed under negating all signs.')
once(sa, 'Its (F2). From (J3): that N′(B) is closed under negating all signs.')
R['QSANOV'] = once(sa, 'I do NOT use its Theorem J or Theorem V of the combination text: no constant of K_same enters this text.')
R['QSASAC'] = once(sa, "By its report referee sac's own program, written from the words of Theorem A and Proposition A7, gave the numbers of the text as returned at every even m from 10 to 200.")
R['QSASTAY'] = once(sa, 'those numbers stay; mine are bounds')
R['QSANONE'] = once(sa, 'the row NP°(m) rests on none of this')
R['QSAJJ'] = cut(sa, '**Lemma J (ii) and Lemma J′ carry their own "Given" lines**', 'not increasing from m = 4 on"', 'JJ').replace('**', '')
flat = sa.replace('\n', ' ')
R['NNPC'] = str(flat.count('NP°'))
R['NLENPC'] = str(flat.count('≤ NP°'))
assert R['NNPC'] == '36' and R['NLENPC'] == '0'
R['QRH'] = once(r, '(H) Bad(A), N(A), N′(A) are closed under negating all signs, and negation has no fixed point.')
R['QRHP'] = once(r, '(H): the sum changes its sign; −ε ≠ ε.')
R['QRHALVES'] = once(r, 'since |N(A)| and |N′(A)| are even ((H)), an odd NU(r) or NP(r) may also be lowered by one')
R['QR2'] = once(r, 'statements of refereed texts, each read by one referee by its own last part')
R['QJ3'] = once(jt, 'N′(B) is closed under negating all signs and no signing is its own negative, so |N′(B)| is even')
R['QJ3G'] = once(jt, "For the even number in (J3): that N′(B) is closed under negating all signs (T24's (H); proved again in a line in part 3).")
R['QT26J18'] = cut(t26, '"the values β(2), …, β(17), which T18 takes', '(none is joined; […])"', 'J18')
R['QT26CRED'] = cut(t26, 'Statement (I): by the coordinator\'s message the question which lighter "Given"', 'the restatement in two statements and its proof.', 'cred')
R['QT26TR'] = once(t26, 'none of the eight takes β(18), β(20), β(22), β(24) or a table\'s number for eighteen or more elements, by name or through a statement that its "Given" names')
R['QT26V'] = once(t26, 'GIVEN Theorem V (a) and (b) of the combination text of kpairs', least_only=True)
once(t26, 'its "Given" is referee tb\'s "form C"')
once(t26, 'Theorem V (a) under J\'s numbers, which is another footing altogether', least_only=True)
ret = open('result.as-returned.md', encoding='utf-8').read()
m0 = re.findall(r'this text was put together at ([0-9:]+ UTC on [0-9-]+)\.', ret)
assert len(m0) == 1
R['DATE0'] = m0[0]
R['STAMPREV'] = datetime.datetime.fromtimestamp(os.path.getmtime('look1.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
assert '0.97420' in open('numbers-200-circ.tsv').read()
NEWTOK = ['largest share 0.97802 at 30', 'largest share 0.98875 at 30', 'largest share 0.99049 at 40', 'largest share 0.99240 at 40',
          'largest share 0.99413 at 40', 'largest share 0.99528 at 30', 'largest share 0.99910 at 40', 'largest share 1.00323 at 40',
          'largest share 0.99455 at 36', 'largest share 1.00155 at 30', 'largest share 0.99440 at 40', 'largest share 0.99858 at 36',
          'largest share 1.00200 at 34', '0.254882', '0.6245', '0.2525', 'does NOT close at [40, 42]', 'does NOT close at [30]',
          'does NOT close at [34]', '0.200148', '0.94901', 'rec2 started at 18 gives the two files of numbers: asserted']
body = open('rev200.out', encoding='utf-8').read()
for t in NEWTOK:
    assert t in body, ('token not in rev200.out', t)
assert abs((0.254882 - 0.200149) - 0.0547) < 0.00005

# ---- additions of the last replacements after the second looks
for k, v in json.load(open('last200.json', encoding='utf-8')).items():
    R['K:' + k] = v
assert R['K:XMAX200'] == '0.254881' and R['K:XMAX150'] == '0.255404' and R['K:XMAXfalls'] == 'yes'
ta2 = open(BASE + '/below/report-referee-t200-ta-2.md', encoding='utf-8').read()
tb2 = open(BASE + '/below/report-referee-t200-tb-2.md', encoding='utf-8').read()
R['Q2TA'] = once(ta2, 'The step (ii′) is whole as written, every number that the revision added comes out by my program, and no number or clause of (a), (b), (c) changed.')
R['Q2TB'] = once(tb2, 'All five of my changes are made as asked, the new step (ii′) is whole at its sources, and no number has moved.')
R['Q2TBSAME'] = once(tb2, 'These are the same set for every multiset on an odd modulus')
R['Q2TBWIDE'] = once(tb2, 'My first report\'s "rests on least" was too wide.')
R['Q2TBN24'] = cut(tb2, 'for N24 the smaller lemma numbers stand not in', "T16's Lemma N16 (e)", 'N24').replace('\\|', '|')
R['Q2TAROUND'] = once(ta2, 'This is my own rounding to the nearest, carried over from my first report.')
R['Q2TAL'] = once(ta2, 'The new clauses of Remark L and the list in part 7 read rightly.')
R['Q2TAEXP'] = once(ta2, 'Every size from 202 to 300 closes in both.')
once(ta2, 'should be expected to change beyond 200 if NP\\*(m)/Z(m) stays near 0.0117')
once(ta2, 'In (I\\*) the row (m − 4, 2, 2) then takes the top at 244. In (I°) O/Z is 0.199915 at 300.')
once(ta2, '0.001285, 0.001058, 0.000885, 0.000704, 0.000553, 0.000436')
once(tb2, 'by 0.000001 (at 200) up to 0.000063 (at 174)')
R['Q1TAFACT'] = once(ta, 'Each closing value was confirmed by a full run to 200.')
R['QSATAIL1'] = once(sa, 'rests on a constant x < 0.5783 of a text that I did not open', least_only=True)
R['QSASAC2'] = once(sa, 'Its own program compared every column of my table at every even size from 10 to 200 and found no difference')
R['QSANONUM'] = once(sa, 'No number of `np-star.tsv` was changed after the second looks.')
R['QSACOMB'] = once(sa, 'read whole, used for nothing but item 6')
R['QJVX'] = once(jt, 'Of role P1, Theorem V needs Lemma X and Theorem 1 only')
R['QJVA'] = once(jt, "So (a) is a line of P2's statement that is read as an inequality by P2's referee at its second look, and its number is a sum made by P2's program")
R['QRNDEF'] = once(r, 'bad at some e | n prime to 3 (e = 1 included)', least_only=True)
look2 = open('result.as-at-second-look.md', encoding='utf-8').read()
m1 = re.findall(r'and put together again at ([0-9:]+ UTC on [0-9-]+)\.', look2)
assert len(m1) == 1
R['DATE1'] = m1[0]
R['STAMPLAST'] = datetime.datetime.fromtimestamp(os.path.getmtime('look4.py'), datetime.timezone.utc).strftime('%H:%M UTC on %Y-%m-%d')
lastout = open('last200.out', encoding='utf-8').read()
for t in ('least 0.000001 at 200, largest 0.000063 at 174', 'first size from 202 on with the top row (m − 4, 2, 2): 244', 'O(300)/Z(300) = 0.199915',
          '0.001285, 0.001058, 0.000885, 0.000704, 0.000553, 0.000436', 'does not fall: 164, 196'):
    assert t in lastout, ('token not in last200.out', t)
assert R['K:star:EXPFAILS'] == 'none' and R['K:circ:EXPFAILS'] == 'none' and R['K:star:EXPFIRST'] == '244' and R['K:FIXN'] == '16'
assert abs((0.254881 - 0.200149) - 0.0547) < 0.00005 and 0.254881 - 0.200149 >= 0.0547
# numbers that the sentences of the source carry: each must stand in the output named
TOKENS = {
    'more200-star.out': ['1.915960', '1.915961', '1.877235', '1.877236', '1.744876', '1.744877', '0.98010', '82 sizes, 38 to 200',
                         '87 sizes, 28 to 200', '1.00704', '1.02298', '3722, 13756', '165774', '1075683706', '1.2856', '2.4162',
                         '0.4671', '0.3546', 'X(m) changes at 83 even sizes', 'os(r) at 91'],
    'more200-circ.out': ['1.186464', '1.186465', '1.772756', '1.772757', '83 sizes, 36 to 200', '87 sizes, 28 to 200', '1.00514',
                         '1.02986', '68362', '666852626', '0.5301', '1.4979', '0.7802', '0.5451'],
    'cmp200.out': ['75 of the 88', '62 sizes (38 to 200)', '13 sizes (36 to 196)', '171700852', '3358799607898735616000',
                   '117524274 / 115552024', '25 of the 88', '0 of the 88', 'equal to my U(r) at 88 of 88', 'YES',
                   '62 of the 88', 'equal to sa as returned at 88 sizes, to sa final at 87 sizes'],
    'tests200.out': ['1744', 'TEST 1: PASSED', 'TEST 2: PASSED', '0 of 61', '305 cells', '(593440, (10, 8, 6))'],
    'ucalc200.out': ['18 of 18', 'm = 5, ..., 45', '26714090327686', '[]'],
    'extra200.out': ['0 differences of 98', '0.98524', '[30, 32, 34]', '1.01193', '1.6704', '1.4015'],
    'cmprows200.out': ['1744 of 1744'],
    'table200-star.out': ['at m = 30: 0.97802 (room 4309441)', 'number of such rows: 0', '0.94936'],
    'table200-circ.out': ['at m = 40: 0.99049 (room 1654408982)', 'number of such rows: 1', '40 (14,14,12) [R4+R2] share 0.99049', '0.95636'],
    'table200-starlow.out': ['at m = 30: 0.98524', '4144 at (11, 2, 2), 14994 at (12, 5)'],
    'more200-star.out ': ['one run with function A alone: 2.8 s', 'share 0.96719 against 0.97979', 'share 0.96733 against 0.98102',
                          'share 0.97802 against 0.99278', 'share 0.97508 against 0.99080', 'share 0.97284 against 0.98967',
                          'share 0.97366 against 0.99613', 'share 0.97428 against 0.99840', 'first 36, last 200'],
    'cmpr200-star.out': ['117801 of 117801', '116035 of 116035'],
    'cmpr200-circ.out': ['117801 of 117801', '116035 of 116035'],
    'osrule200.out': ['[0, 2, 18, 74, 268, 954, 3538, 13072]', 'X(m) changes at 0 even sizes of 18 to 200, b(r) at 0 odd sizes of 19 to 199, os(r) at 0'],
    'facts200.out': ["('R5', 4922)", '199:0.70261', '199:0.49665', '25:0.76463', '25:0.58446', '199:0.70497', '199:0.49886', '23:0.70552', '23:0.52735',
                     "('R4+R2', 28170)", "('R6', 79603)"],
}
src = open('text200.src.md', encoding='utf-8').read()
for fn, toks in TOKENS.items():
    body = open(fn.strip()).read()
    for t in toks:
        assert t in body, ('token not in output', fn, t)
        core = t if len(t) < 30 else None
for k, v in R.items():
    src = src.replace('@@' + k + '@@', v)
left = re.findall(r'@@[^@\n]{1,40}@@', src)
assert not left, left
open('result.md', 'w', encoding='utf-8').write(src)
print('result.md written: %d characters, %d words' % (len(src), len(src.split())))
