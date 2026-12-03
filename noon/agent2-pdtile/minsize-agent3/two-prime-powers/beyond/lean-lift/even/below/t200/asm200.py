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
