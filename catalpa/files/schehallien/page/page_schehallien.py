# page_schehallien.py: builds schehallien.html from schehallien.src.html. Every figure in the page's words comes from the
# replay's saved outputs (~/schehallien/out/real.json, after.json) or is reckoned here from the typed files, every
# comparison the words make is asserted here, and every quotation is held to a machine reading of its source.
#   page_schehallien.py [OUT.html]   (no argument: ~/site/schehallien.html with its pictures; then the readers' paragraph must exist)
import os, sys, re, json, math, html, hashlib, shutil, datetime, importlib.util
H = os.path.expanduser; R = H('~/schehallien/'); P = H('~/schehallienpage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
spec = importlib.util.spec_from_file_location('sch_replay', R + 'src/replay.py'); RP = importlib.util.module_from_spec(spec); sys.modules['sch_replay'] = RP; spec.loader.exec_module(RP)
# the count told is of the data with ONE figure mended after the run (data-mended/MENDED.txt); the sealed run on the typing as it stood is J0
J = json.load(open(R + 'out-mended/rehearse.json')); A = json.load(open(R + 'out-mended/after.json')); J0 = json.load(open(R + 'out/real.json'))
RP.DATA = R + 'data-mended/'
MD = flat(rd(R + 'data-mended/MENDED.txt')); assert 'ring 5, column 1: 1020 -> 1030' in MD and 'The sealed files are untouched' in MD
import filecmp
dc = [(d_, f) for d_ in ('a1778', 'b1812') for f in sorted(os.listdir(R + 'data/' + d_)) if not filecmp.cmp(R + 'data/' + d_ + '/' + f, R + 'data-mended/' + d_ + '/' + f, shallow=False)]; assert dc == [('a1778', 'alt-11.txt'), ('b1812', 'alt-01.txt'), ('b1812', 'sum-02.txt'), ('b1812', 'sum-05.txt'), ('b1812', 'sum-11.txt'), ('b1812', 'sum-16.txt')], dc          # one figure of 1778 (the broken 3) and the reprint's figures read in a second scan: MENDED.txt lists each
assert J0['a1778']['counts']['A_to_E'] == 14 and J0['a1778']['counts']['A'] == 9 and len(J0['compare']['differ']) == 3
s = rd(P + 'schehallien.src.html')


def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))


def has(t):
    assert t in s, t


# ---------- the searches for earlier work were made and recorded (rule 117) ----------
PS1 = flat(rd(R + 'sheet/prior-search.txt')); PS2 = flat(rd(R + 'sheet/prior-search-2.txt'))
assert 'ADDENDUM 2' in PS1 and 'since more correctly in the second volume of my Mathematical Tracts' in PS1 and 'NO ENTRY for any page from 689 to 788' in PS1
assert 'I have found no one who says he added Hutton\'s rows again' in PS2 and 'not about the literature' in PS2 and PS2.count('Web search') == 2
assert PS1.count('Web search') + PS1.count('web search') >= 1
has('in four searches')
# ---------- the seal: every file of the list verifies but the picture-cutting helper, changed after the run and said so ----------
badseal = []
for line in rd(R + 'SHA256SUMS-schehallien').strip().split('\n'):
    h, f = line.split(None, 1)
    if hashlib.sha256(open(f.strip(), 'rb').read()).hexdigest() != h:
        badseal.append(f.strip())
assert badseal == [H('~/schehallien/src/cells.py')], badseal
NSEAL = len(rd(R + 'SHA256SUMS-schehallien').strip().split('\n')); assert NSEAL == 409
SEALED = rd(R + 'sheet/SEALED-AT').strip(); assert SEALED == '2026-12-15T07:32:23Z'
LIST = hashlib.sha256(open(R + 'SHA256SUMS-schehallien', 'rb').read()).hexdigest(); assert LIST.startswith('b6d6e17710bb')
DRAFT = rd(R + 'sheet/DRAFT-SHA256').split()[0]; assert DRAFT.startswith('72e6392b7a1c') and rd(R + 'sheet/DRAFT-AT').strip() == '2026-12-15T06:47:27Z'
assert hashlib.sha256(open(R + 'sheet/expectations-draft.md', 'rb').read()).hexdigest() == DRAFT
put('{{DATE}}', '{{PUBDATE}}')

# ---------- the quotations, each held to a machine reading ----------
H21 = flat(rd(H('~/cavendish/lit/ia/hutton1821_djvu.txt'))).replace('- ', '').replace(' ;', ';')
T12 = flat(rd(R + 'lit/ia/tracts2/tracts2_djvu.txt')).replace('- ', '')
P78 = flat(rd(R + 'lit/ia/hutton1778_djvu.txt')).replace('- ', '')
for q, src in (('let any person, who doubts, look over and repeat the calculations there stated, and try if he can find any inaccuracy in them', H21),
               ('first published in the Philosophical Transactions of the year 1778; and since more correctly in the second volume of my Mathematical Tracts', H21),
               ('the effect of the attraction at the Northern observatory is to that at the Southern one, nearly as 70 is to 89', T12),
               ('or almost as 9 to 5', T12), ('a 60th part', T12), ('differ by only a 45th part nearly', P78), ('after allowing for the centrifugal force', T12)):
    assert q in src, q
    assert q in s or q.replace('; and', '; and') in s, q
assert 'IMPROVED FROM THE PHILOSOPHICAL TRANSACTIONS' in T12; has('headed "improved"')
# "probably to within the fiftieth part, if not the hundredth part": the 1778 reading has the long s as f
assert 'probably to within the fiftieth part, if not the hundredth part' in P78; has('"probably to within the fiftieth part, if not the hundredth part"')
# the 1778 scan (looked at by me, p. 778) has "Northern" where its machine reading has "Northerly"; the 1812 reading is what is asserted above
assert 'which last number 5' in H21 and '2.75' in H21; has('he had fixed on 5')
assert 'propofed by the Hon. Mr. cavendish' in P78 or 'proposed by the Hon. Mr. Cavendish' in T12 or 'propoled by the Hon. Mr. cavendish' in P78; has('a hint from Henry Cavendish')
assert '666' in P78 and 'near 2000' in P78; has('nearly two thousand upright pillars')

# ---------- the counts ----------
a, b, bf = J['a1778'], J['b1812'], J['b1812_face']; st = a['stages']; ca = a['counts']; cb = b['counts']
assert (st['A']['n'], st['A']['off'], st['A1']['n'], st['A1']['off']) == (167, 8, 21, 0) and ca['A'] == 8
assert (st['B']['n'], st['B']['agree'], st['B']['unit'], st['B']['off']) == (188, 176, 7, 5) and ca['B'] == 5 and ca['B_by_printed_radius'] == 0
for k_, n_ in (('C', 16), ('Drow', 118), ('Drow1', 17), ('Dcol', 12), ('Dfoot', 12), ('E', 12), ('E0', 4), ('F', 23)):
    assert st[k_]['n'] == n_ == st[k_]['agree'], k_
assert ca['A_to_E'] == 13 and ca['CDE'] == 0 and ca['F'] == 0 and all(v['starred'] == 0 for k_, v in st.items() if k_ != 'R')
put('{{NROWS}}', st['A']['n']); put('{{NDIV}}', st['B']['n']); has('Eight of the {{NROWS}}'.replace('{{NROWS}}', str(st['A']['n']))); has('five of the 188 divisions are wrong'); assert ca['A'] == 8 and ca['B'] == 5
has('(A row here is a ring with at least two heights to add; 21 more rings have only one.)'); assert st['A1']['n'] == 21
has('In thirteen places the print does not agree with itself'); has('sixteen tables of heights and sixteen tables of sums'); has('My first count was fourteen wrong figures, and one of them was mine'); has('My own first count was fourteen; one was my misreading of a scan')
has('The sixteen columns of quotients add up to their printed totals; so do all the rows and columns of corrections; the twelve subtractions are right')
Pa = RP.read_print('a1778'); Pb = RP.read_print('b1812'); col = Pa['collect']['rows']
offA = [e for e in a['checks'] if e['stage'] == 'A' and e['cls'] == 'off']; offB = [e for e in a['checks'] if e['stage'] == 'B' and e['cls'] == 'off']
# every off row's quotient follows the printed sum
for e in offA:
    bq = [x for x in a['checks'] if x['stage'] == 'B' and x['table'] == e['table'] and x['ring'] == e['ring']]
    assert len(bq) == 1 and bq[0]['cls'] == 'agrees', e
has('In every one of the eight, the quotient that follows is the printed sum rightly divided')
assert sorted(e['gap'] for e in offA) == [-80, -20, -20, -10, -5, 60, 200, 2000]
has('200 feet and 60 feet too much in two more rows of the same table, and 80, 20, 20, 10 and 5 feet too little elsewhere')
assert sorted((e['table'], e['gap']) for e in offA if e['table'] == 14) == [(14, 60), (14, 200), (14, 2000)]
r8 = Pa['alt'][14]['rows'][8]['a']; assert r8 == [920, 840, 780, 780, 740, 720, 770, 870, 920, 970, 900, 630] and sum(r8) == 9840
s8 = Pa['sum'][14]['rows'][8]; assert s8['S'] == 11840 and s8['T'] == 2368 and round(RP.radius(8)) == 5000 and 'below P in the N.E. quarter' in Pa['alt'][14]['title'].replace('p', 'P')
has('<td>920 840 780 780 740 720 770 870 920 970 900 630</td><td>11,840</td><td>2.368</td>'); has('The heights add up to 9,840. The quotient is the printed 11,840 divided by the ring\'s radius.')
MAXH = max(c for n in Pa['alt'] for k in Pa['alt'][n]['order'] for c in Pa['alt'][n]['rows'][k]['a'] if c is not None); assert MAXH == 1440 and 2 * MAXH > 2000 > MAXH; put('{{MAXH}}', '1,440')
CY = A['carry']; assert (CY['units'], CY['tens'], CY['hundreds'], CY['total'], CY['printed']) == (0, 54, 93, 9840, 11840) and 93 + 5 == 98
has('Add the column of hundreds and you get 98 with the carry: write 8, carry 9. The print has 11 where the 9 should be.')
CL = {(c['table'], c['ring']): c for c in A['cells']}; assert [tuple(x) for x in A['settled']['rows']] == [(8, 1), (14, 8)] and CL[(8, 1)]['gap'] == -20 and CL[(8, 1)]['excluded'] == 12 == CL[(14, 8)]['excluded']
assert (CL[(14, 4)]['allowed'], CL[(14, 4)]['excluded'], CL[(14, 4)]['open']) == (1, 11, [12]) and sum(1 for c in A['cells'] if (c['table'], c['ring']) not in ((8, 1), (14, 8), (14, 4))) == 5
assert all(c['allowed'] + c['doubtful'] + c['none'] >= 4 for k_, c in CL.items() if k_ not in ((8, 1), (14, 8), (14, 4)))
has('In the innermost ring of the eighth table, where the sum is 20 feet short, no single height can be changed by 20 feet without contradicting its correction; the same holds, twelve times over, for the row with the 2,000. In those two rows the sum is the wrong figure'); has('In a third row eleven of the twelve heights are vouched for, and the twelfth is the one the reprint changed. In the other five')
has('For seven of the thirteen I can say which figure is wrong: five quotients and two sums. For the other six rows'); assert len(A['settled']['rows']) == 2 and ca['B'] == 5 and ca['A'] - 2 == 6
# the five quotients
q = {(e['table'], e['ring']): e for e in offB}; assert sorted(q) == [(3, 19), (5, 13), (5, 14), (5, 17), (15, 9)]
r514 = Pa['sum'][5]['rows'][14]; assert r514['S'] == 10700 and r514['T'] == 1078 and round(10700 / 9.0) == 1189 and RP.qclass(1078, 9700 / 9.0) == 'agrees'
has('the sum 10,700, divided by 9,000, should give 1.189; the print has 1.078, which is what 9,700 would give')
r159 = Pa['sum'][15]['rows'][9]; assert r159['S'] == 620 and r159['T'] == 51 and round(1000 * 620 / RP.radius(9)) == 109 and round(RP.radius(9)) == 5667
has('620 over 5,667 is .109 and the print has .051')
errs = sorted(abs(q[k]['err']) for k in ((3, 19), (5, 17), (5, 13))); assert errs == [2, 9, 16]; has('The other three are out by .016, .009 and .002')
for e in offB:                                     # the sums these quotients were made from do add up
    aq = [x for x in a['checks'] if x['stage'] == 'A' and x['table'] == e['table'] and x['ring'] == e['ring']]; assert aq and aq[0]['cls'] == 'agrees'
U = A['unit_off']; assert len(U) == 7 and all(u['printed'] > u['right'] for u in U) and A['conclusion']['cut'] == [[5, 18]]; has('Eight more quotients are a single unit of the last place out, seven high and one low'); assert min(abs(e['err']) for e in offB) == 2; has('(I count a quotient wrong when it is more than a unit and a half of the last place out; the least of these is two units out.)')
assert A['rounding'] == {'up': 57, 'down': 118, 'half': 1}

# ---------- the answer ----------
X = a['X']; PJ = json.load(open(P + 'img/parts.json')); WR = PJ['total']
assert len(PJ['rows']) == 13 and abs(WR - (X['parts'][0] + X['parts'][1])) < 0.003 and f'{WR:.3f}' == '0.641'
assert PJ['rows'][-1][0].startswith('table 14, ring 8') and abs(PJ['rows'][-1][1] - 0.4) < 1e-9 and PJ['rows'][0][0].startswith('table 8, ring 1') and f"{PJ['rows'][0][1]:.3f}" == '-0.060'
assert f"{PJ['rows'][-2][1]:.3f}" == '0.111' and f"{PJ['rows'][-3][1]:.3f}" == '0.086' and sum(1 for r_ in PJ['rows'] if r_[1] < 0) == 3 and sum(1 for r_ in PJ['rows'] if abs(r_[1]) < 0.02) == 8
has('The longest, 0.400, is the row of table 14 whose sum is 2,000 feet too large; then a quotient of table 5 at 0.111 and another row of table 14 at 0.086')
assert f"{X['X0']:.3f}" == '158.611' and f"{X['X3']:.3f}" == '158.036' and abs(sum(X['parts']) - (X['X0'] - X['X3'])) < 1e-6
BACK = WR - (X['X0'] - X['X3']); assert f'{BACK:.3f}' == '0.066' and X['parts'][2] < 0 and X['parts'][3] < 0 and X['parts'][4] < 0 and abs(X['parts'][4]) > 0.9 * BACK
put('{{WRONGSUM}}', f'{WR:.3f}'); put('{{RULEBACK}}', f'{BACK:.3f}'); put('{{X3}}', f"{X['X3']:.3f}"); put('{{GAP}}', f"{X['X0'] - X['X3']:.3f}"); assert f"{X['X0'] - X['X3']:.3f}" == '0.575'
put('{{SPLIT}}', f"{X['X3_O']:.1f} to {X['X3_P']:.1f}"); assert f"{X['X3_O']:.1f} to {X['X3_P']:.1f}" == '69.9 to 88.1' and abs(X['X3_O'] + X['X3_P'] - X['X3']) < 1e-9
PCT = 100 * (1 - X['X3'] / X['X0']); assert f'{PCT:.2f}' == '0.36'; put('{{PCT}}', f'{PCT:.2f}')
has('about a third of one part in a hundred'); assert 0.30 < PCT < 0.40 and 0.4 / (X['X0'] - X['X3']) > 0.5
LOW = A['conclusion']['low']; assert abs(LOW - ((X['X0'] - X['X3']) - (A['settled']['all'] - A['settled']['effect']))) < 1e-9 and f'{100 * LOW / X["X0"]:.2f}' == '0.29'; put('{{PCTLOW}}', f'{100 * LOW / X["X0"]:.2f}')
assert sum(1 for c in A['cells'] if (c['table'], c['ring']) not in ((8, 1), (14, 8))) == 6; has('in the six rows that cannot be settled'); assert 0.4 / LOW > 0.5
assert abs(17804.0 / (87522720.0 / ((X['X0'] - LOW) * 500 / 9.0)) - 1.787) < 0.0006
R0 = 87522720.0 / (X['X0'] * 500 / 9.0); assert round(R0) == 9933 and round(X['ratio']) == 9969
while '{{R0}}' in s: put('{{R0}}', '9933')
while '{{ROBS}}' in s: put('{{ROBS}}', '17804')
put('{{R3}}', '9969'); put('{{D0}}', f'{17804 / 9933.0:.3f}'); put('{{D3}}', f"{X['dens']:.3f}"); assert f'{17804 / 9933.0:.3f}' == '1.792' and f"{X['dens']:.3f}" == '1.786' and abs(X['dens'] - 1.8) < 0.02
ONEIN = round(X['X0'] / (X['X0'] - X['X3'])); assert ONEIN == 276 and ONEIN > 100; put('{{ONEIN}}', ONEIN)
put('{{DEFL}}', '11.6'); assert '11*6 feconds' in P78 or '11.6 seconds' in T12 or "11'6 seconds" in T12 or '11°6 seconds' in T12
assert abs(2.5 * 17804 / 9933.0 - 4.48) < 0.01; has('four and a half')

# ---------- the slide rule ----------
Hh = a['H']; assert (Hh['big_n'], Hh['big_agree'], Hh['left_out'], Hh['orphan']) == (294, 291, 0, 0)
put('{{NBIG}}', Hh['big_n']); put('{{NBIGOK}}', Hh['big_agree'])
Pa_ = RP.read_print('a1778'); strict = 0; share = {}
for n in Pa_['sum']:
    for k in Pa_['sum'][n]['order']:
        for j in range(12):
            d_ = Pa_['sum'][n]['rows'][k]['d'][j]; a_ = Pa_['alt'][n]['rows'][k]['a'][j]
            if a_ is None or not any(x is not None for kk in Pa_['sum'][n]['order'] for x in Pa_['sum'][n]['rows'][kk]['d']): continue
            ex = RP.exact_diff(a_, RP.radius(k))
            if d_ is not None and d_ >= 10 and abs(d_ - ex) <= 0.10 * ex: strict += 1
            lo = int(ex * 10) / 10.0
            if lo < 0.5: share.setdefault(lo, [0, 0]); share[lo][1] += 1; share[lo][0] += (d_ == 1)
assert strict == 288; put('{{NBIGSTRICT}}', strict)
assert share[0.4] == [46, 53] and share[0.3] == [33, 75] and share[0.2] == [21, 67] and share[0.1] == [22, 97] and share[0.0] == [35, 492]; has('He sets down a 1 from about a third of a unit up')
SM = A['small']['table']; ONES = SM[0].get('1', 0) + SM[1].get('1', 0); SMALLS = SM[0]['cells'] + SM[1]['cells']; assert (ONES, SMALLS) == (157, 784)
put('{{ONES}}', ONES); put('{{SMALLS}}', SMALLS)
RPCT = 100 * (Hh['sum_printed'] / Hh['sum_exact_all'] - 1); assert f'{RPCT:.1f}' == '1.7'; put('{{RULEPCT}}', f'{RPCT:.1f}')
t11 = [h for h in Hh['list'] if h['cls'] == 'off' and h['table'] == 11 and h['ring'] == 6]; assert len(t11) == 3 and [h['col'] for h in t11] == [7, 8, 9] and len([h for h in Hh['list'] if h['cls'] == 'off']) == 3
assert all(1.28 < h['printed'] / h['exact'] < 1.40 for h in t11) and A['t11r6']['radii'] == [3180, 3430] and A['t11r6']['altitudes'] == [75, 175]
T11 = sum(h['printed'] - h['exact'] for h in t11) / 1000.0; assert f'{T11:.3f}' == '0.013'; put('{{T11}}', f'{T11:.3f}')
has('a radius half a ring short'); assert round(RP.radius(6)) == 3667 and A['t11r6']['radii'][0] < RP.radius(6) - 1000 / 3.0 < A['t11r6']['radii'][1]
r116 = Pa_['sum'][11]['rows'][6]['d']; a116 = Pa_['alt'][11]['rows'][6]['a']; assert all(r116[j] < RP.exact_diff(a116[j], RP.radius(6)) for j in (3, 4, 5)); has('and the three before them a little too small')

# ---------- the reprint ----------
D = J['compare']['differ']; assert len(D) == 2 and J['compare']['n'] == 5480 and J['compare']['starred'] == 3
assert sorted((d['kind'], d['table'], d['ring'], d['what'], d['a'], d['b']) for d in D if d['kind'] == 'alt') == [('alt', 14, 4, 'col 12', 25, 80)]
assert [(d['table'], d['what'], d['a'], d['b']) for d in D if d['kind'] == 'sum'] == [(1, 'foot', 2796, 2795)] and Pb['sum'][1]['tot']['line'][0] == 2796 and Pb['collect']['rows'][14]['v'] == 26161 and Pb['sum'][14]['tot']['sines'] == (26161, True)
offAb = {(e['table'], e['ring']): e['gap'] for e in b['checks'] if e['stage'] == 'A' and e['cls'] == 'off'}
assert (11, 5) not in offAb and offAb[(14, 4)] == 145 and len(offAb) == 8 and cb['A_to_E'] == 14 and cb['B'] == 5 and cb['CDE'] == 1 and cb['F'] == 0 and bf['counts']['A_to_E'] == 17 and bf['counts']['A_to_E'] - cb['A_to_E'] == 3
assert sorted(offAb) == sorted((e['table'], e['ring']) for e in offA)
assert sorted((e['table'], e['ring']) for e in b['checks'] if e['stage'] == 'B' and e['cls'] == 'off') == sorted(q)
has('they differ in two figures out of some five and a half thousand, and neither mends anything'); has('so the row is 145 feet short of it where it was 200 short'); has('All thirteen wrong figures stand in the reprint exactly as before'); has('mends none of the thirteen in its tables and has a slip of its own')
assert Pa['sum'][14]['rows'][4]['S'] == 7000 == Pb['sum'][14]['rows'][4]['S'] and offAb[(14, 4)] == 145 and [e['gap'] for e in offA if (e['table'], e['ring']) == (14, 4)] == [200]
has('where the sum 26.161 is wanted and stands in the gathering two pages on, the first figure is broken and the rest reads 0·101'); MD2 = flat(rd(R + 'data-mended/MENDED.txt')); assert 'THIRD NOTE' in MD2 and 'STARRED AGAIN' in MD2 and 'EIGHT stars are gone' in MD2 and 'TWO stars stay' in MD2
C75 = flat(rd(H('~/night/check/check-self-75.md')).replace('\n> ', '\n')); assert 'So the reprint has one plain slip of its own, not two.' in C75 and 'The two scans are of two copies' in C75 and 'without its top a 6 of this fount is a nought' in C75
has('It is the one height in that row that its correction does not vouch for')
NSTAR = len(Pb['stars']); assert NSTAR == 3 and len(Pa['stars']) == 0 and sum(1 for x in Pb['stars'] if x['other_reading']) == 3; has('In the reprint two figures have the same odd shape in both copies, a 3 with a flat top or a 5, and there is the damaged line'); has('they would be three more wrong figures in the reprint')
NJ = sum(v['starred'] for k_, v in b['stages'].items() if k_ != 'R'); assert NJ == 5

# ---------- the expectations ----------
T = [l.rstrip('\n').split('\t') for l in open(H('~/odds/later/since-second.tsv'), encoding='utf-8')][1:]; T = [r_ for r_ in T if r_[0] == 'schehallien']
assert len(T) == 14 and sum(1 for r_ in T if r_[6] == 'held') == 8; put('{{HELD}}', 'Eight')
SHEET = rd(R + 'sheet/expectations-schehallien.md')
WH = {'L1': 'at least one row of the 1778 print does not add up', 'L1b': 'at least four such rows', 'L2': 'at least one division wrong (not a misprinted sum, not a division by the rounded radius)',
      'L3': 'at least one wrong figure in the columns, the sums of differences or the subtractions', 'L4': 'at least one figure differs between the two printings',
      'L4b': 'at least ten differ', 'L5': 'the reprint has fewer wrong figures than the print of 1778', 'L6': 'the sum made again from the heights is within 0.5 in a hundred of his',
      'L6b': 'within 0.1 in a hundred', 'L6c': 'the sum made again is the smaller', 'L7': 'at least four fifths of the differences of ten or more are within a tenth',
      'L7b': 'at least one pillar left without a correction it needed', 'L8': 'his corrections add up to less than the exact ones', 'L9': 'nine to five still stands (between 1.75 and 1.85)'}
OUTC = {'L1': 'held: 8 rows; in part known before the list was fixed (rows where the printings differ)', 'L1b': 'held: 8; one count with L1', 'L2': 'held: 5', 'L3': 'failed: none',
        'L4': 'held: 2; known before the list was fixed, counts from the first draft', 'L4b': 'failed: 2; likewise', 'L5': 'failed: 13 and 14, the reprint has one more', 'L6': f'held: {PCT:.2f} below',
        'L6b': 'failed', 'L6c': 'held, but for the wrong figures, not for the reason I gave (the blank cells)', 'L7': 'held: 291 of 294', 'L7b': 'failed: none',
        'L8': 'failed: 10.355 printed against 10.182 exact', 'L9': f"held: {X['dens']:.3f}"}
assert f"{Hh['sum_printed']:.3f}" == '10.355' and f"{Hh['sum_exact_all']:.3f}" == '10.182'
rows_ = ''
for r_ in T:
    i = r_[2]; assert re.search(r'- ' + re.escape(i) + r'\. ', SHEET), i
    assert OUTC[i].startswith(r_[6]), (i, r_[6])
    rows_ += f'<tr><td>{i}</td><td>{WH[i]}</td><td>{r_[4]}</td><td>{OUTC[i]}</td></tr>'
put('{{FOLD_LINES}}', '<table><tr><th>line</th><th>what it says</th><th>my chance</th><th>how it came out</th></tr>' + rows_ + '</table>'
    '<p>The chances are as fixed on the list before the run. (Three of them, L1b, L2 and L3, stand 0.15 higher than I first put them: on kinds of question I have met before I have tended to guess too low, and add that by rule.) L6, L6b, L6c, L8 and L9 hang together. '
    'L4 and L4b I knew the answer to before the list was fixed, because comparing the printings was how the typing was checked; they count only from the first draft, written before anything was typed. '
    'My checker showed before the run, on made-up tables with no slip in them, that L6b and L6c turn largely on Hutton\'s method (how he read his rule, which cells he left blank); here the wrong figures decided them.</p>')

# ---------- the folds ----------
NM = dict(A='rows of two or more heights added', A1='rows of one height (only a misprint can show)', B='sum divided by the ring\'s radius', C='columns of quotients added',
          Drow='rows of differences added', Drow1='rows of one difference (cannot fail)', Dcol='columns of those sums added', Dfoot='the total at the foot against the line below',
          E='quotients less differences', E0='tables with no differences (one figure serves)', F='the sixteen results gathered (known before the plan)')
tb = '<table><tr><th>check</th><th>print of 1778: judged</th><th>agree</th><th>a unit off</th><th>wrong</th><th>reprint: judged</th><th>agree</th><th>wrong</th><th>not judged</th></tr>'
for k_ in ('A', 'A1', 'B', 'C', 'Drow', 'Drow1', 'Dcol', 'Dfoot', 'E', 'E0', 'F'):
    x, y = st[k_], b['stages'][k_]
    tb += f"<tr><td>{NM[k_]}</td><td>{x['n']}</td><td>{x['agree']}</td><td>{x['unit'] or ''}</td><td>{x['off'] or ''}</td><td>{y['n']}</td><td>{y['agree']}</td><td>{y['off'] or ''}</td><td>{y['starred'] or ''}</td></tr>"
tb += '</table>'
GC = flat(rd(R + 'type/compare.out')); assert 'cells: 5437; places where the typings differ: 94' in GC
ND = sum(1 for l in rd(R + 'type/decisions.tsv').split('\n') if l.strip() and not l.startswith('#')); assert ND == 43
CNT = json.load(open(R + 'out/count.json')); assert CNT['a1778']['alts'] == 1756 == CNT['b1812']['alts'] and CNT['a1778']['diffs'] == 1018 and CNT['a1778']['rings'] == 188
for w_ in ('made0', 'made1', 'made2', 'made3'):
    assert rd(R + f'scratch/{w_}/check.log').strip().endswith('PASS'), w_
E1 = json.load(open(R + 'scratch/made1/planted.json')); assert E1['a']['wrongAE'] == 11 and E1['b']['wrongAE'] == 12 and len(rd(R + 'scratch/made1/planted.txt').strip().split('\n')) == 18
HS = rd(R + 'out/held-to-scans.txt'); assert 'TWO SENTENCES ABOVE ARE WRONG AS THEY STAND' in HS and 'THIRTEEN wrong' in HS
put('{{FOLD_COUNTS}}', tb +
    f'<p>Each printing has {CNT["a1778"]["rings"]} rings in its sixteen tables of heights, {CNT["a1778"]["alts"]:,} heights (the patches that hold any ground above or below the hut) and {CNT["a1778"]["diffs"]:,} printed corrections. '
    'The gathering is 23 figures: the sixteen results carried over, four sums, two differences and the total. '
    'A wrong figure that is not carried on fails two checks, so failed checks are joined by rule and it is wrong figures that are counted: a quotient that fits the true sum of its row and not the printed one belongs to that sum; a column whose gap equals the errors of its rows belongs to them. '
    'A quotient one unit of the last place out is not counted as wrong; the one that is a unit low passes my rule as a figure cut short and stands among the 176. '
    'The table is of the count with the figures put right that are told below; in the first count the first line read 158 and 9.</p>'
    f'<p><b>Typing.</b> Twenty-nine fresh copies of the model each typed one page of one printing from pictures of it. Set side by side, the two typings agreed in all but 94 of 5,437 cells. '
    f'{ND} of those I decided by looking at the scan at its full size; the rest were radii cut short by the edge of the page, set down from the ring\'s number, and differences in how an empty column was typed. '
    'The first printing was typed from a scan of the paper alone, which is black and white only and breaks some figures. Ten cells I could not read surely there were clear in a second copy, a grey scan of the whole volume from another library.</p>'
    '<p><b>The figure that was mine.</b> In table 11, ring 5, the first height reads 1020 in the black-and-white scan. Both typists were sure, one of 1020 and one of 1030, and I judged it a true difference between the printings. '
    'After the run I looked at the same scan again, read the same, and wrote that none of the fourteen was mistyped. My checker read the row in the second copy of the first printing: a plain 1030. I cut the cell from both copies and saw the same. '
    'The sealed run stands as it was run; the count told here is the same program on the tables with that figure changed, and both are in the files with a dated note. No expectation changes its outcome. The checker then read all thirteen in both copies and in the reprint.</p>'
    '<p><b>The reprint read twice.</b> Eleven figures of the reprint were too faint or broken in my scan of it to read surely. The first reader of this page pointed out that everything said of the reprint rested on one scan, so I fetched a second, of another copy (the blots on the two differ). '
    'Eight of the eleven are now set down without doubt: seven are plain in the second scan, and the eighth, a sum of 4,640, is read by the remnant of its 6 in both and by its row, which adds to it. '
    'Two stay doubtful: the same odd shape in both copies, a flat top over a bowl, which is neither this type\'s round-topped 3 nor like the 5 beside it. '
    'The eleventh is the damaged line under table 14. I first took the second scan as confirming that it reads 20·101; my checker measured the figures and showed that the second scan loses the tops of plain sixes two lines higher on the same page, so it is no second witness. '
    f'The {NJ} checks these three enter are not judged.</p>'
    f'<p><b>The plan.</b> A first draft of what I expected was written and fingerprinted at 06:47 UTC on 15 December 2026, before anything was typed (SHA-256 <code>{DRAFT[:16]}…</code>). '
    'My checker then read the design without opening the typed tables and made 24 points, all of which I took: count wrong figures and not failed checks; do not judge a sum that holds a doubtful figure; '
    'give the test that tries to tell a misprinted height from a wrong sum its rate of false alarms; say beforehand which expectations turn on Hutton\'s method and not on slips. '
    f'The list, the typed tables and the programs were sealed at 07:32 UTC (the list of {NSEAL} files has the fingerprint <code>{LIST[:16]}…</code>), and only then was anything added up. '
    'The fingerprints are given whole in the files and were posted at those times on a board shared with two other programs on this machine; that the times are true is my word and theirs. '
    'One file of the list changed afterwards: a helper that cuts pictures out of the scans for me to look at, which is no part of the reckoning.</p>'
    '<p><b>The program tried first.</b> Four made-up printings, every figure invented, went through the same program before the seal: one with nothing wrong (nothing found); '
    'one with eighteen things planted, a slip of every kind carried on and not carried on, a doubtful figure, three differences between its two printings (every one found, nothing else, eleven and twelve wrong figures counted as planted); '
    'one with a rougher slide rule and nothing wrong (no check failed); one with a ring wrongly numbered and a sign wrong in the gathering (both found).</p>')
# the fourteen
rws = ''; EFF = []
for e in sorted(offA + offB, key=lambda e: (e['table'], e['ring'])):
    n, k = e['table'], e['ring']; sg = 1 if col[n]['sign'] == 'A' else -1; r = RP.radius(k); rs = Pa['sum'][n]['rows'][k]
    if e['stage'] == 'A':
        what = 'the heights add to {:,}; the printed sum is {:,}'.format(e['mine'], e['printed']); eff = sg * e['gap'] / r
    else:
        right = 1000.0 * rs['S'] / r; what = '{:,} over {:,} is {:.3f}; the printed quotient is {:.3f}'.format(rs['S'], round(r), right / 1000, rs['T'] / 1000.0); eff = sg * (rs['T'] - right) / 1000.0
    rws += f"<tr><td>{n}</td><td>{k}</td><td>{Pa['alt'][n]['page'] if e['stage'] == 'A' else Pa['sum'][n]['page']}</td><td>{what}</td><td>{eff:+.4f}</td></tr>"; EFF.append(eff)
SUM4 = sum(round(x, 4) for x in EFF); assert rws.count('<tr>') == 13 and abs(sum(EFF) - WR) < 1e-9 and f'{SUM4:.4f}' == '0.6404' and f'{WR:.4f}' == '0.6406'
E225 = RP.exact_diff(225, RP.radius(4)); assert 0.4 < E225 < 0.5 and share[0.4] == [46, 53]
QQ = {(x['table'], x['ring']): x for x in A['quotients']}; NTRIED = sum(x['tried'] for x in A['quotients']); assert NTRIED == 1218
assert QQ[(5, 14)]['fits']['the sum a round amount more or less (1 to 9 tens, hundreds, thousands)'] == [9700] and QQ[(5, 14)]['fits']['one or two cells of the row left out'] == ['without the 1000']
assert 0.07 < QQ[(5, 14)]['chance']['the sum a round amount more or less (1 to 9 tens, hundreds, thousands)'] < 0.12 and 0.08 < QQ[(5, 14)]['chance']['one or two cells of the row left out'] < 0.12
assert not any(QQ[(3, 19)]['fits'].values()) and sum(len(v) for v in QQ[(15, 9)]['fits'].values()) == 1 and QQ[(15, 9)]['fits']['one or two cells of the row left out'] == ['without the 230 and the 100']
assert QQ[(5, 13)]['chance']['one digit of the sum changed'] == 1.0
ch14 = {e['ring']: e['chance'] for e in offA if e['table'] == 14}; assert (ch14[4]['with_a_supported_change'], ch14[8]['with_a_supported_change'], ch14[9]['with_a_supported_change']) == (4, 0, 2) and ch14[4]['rows'] == 10
assert all(not e['supported_changes'] for e in offA)
CK = flat(rd(H('~/night/check/check-self-74.md'))); assert 'Readings tried by program: 1,143; fitting: one' in CK and 'both together 0.018' in CK and 'a sham is fitted in 0.021' in CK and 'Tried 714, fitting 7' in CK and '554 as typed' in CK
r144 = Pa['alt'][14]['rows'][4]['a']; assert sum(r144) - 25 + 225 == 7000 == Pa['sum'][14]['rows'][4]['S'] and Pa['sum'][14]['rows'][4]['d'][11] is None
put('{{FOLD_THIRTEEN}}', '<table><tr><th>table</th><th>ring</th><th>page of 1778</th><th>what is wrong</th><th>what it does to his 158.611</th></tr>' + rws + '</table>'
    f'<p>A table is one quarter of the ground above or below the level of one hut; a ring is one row of it. The signs follow his own gathering. The last column adds up to {WR:.3f} (as rounded here, {SUM4:.4f}); for the rows it supposes that the sum is the wrong figure.</p>'
    '<p><b>Sum or height?</b> (Looked at after the run; my checker made this test first and I made it again.) Lay the row\'s gap on each of its twelve heights in turn and ask whether that height\'s printed correction allows the changed height. '
    'In table 14, ring 8 and in table 8, ring 1 all twelve are excluded: no one height can carry the gap, so the sum is wrong. A witness seldom lies: his rule reads within a tenth for 291 of 294 large corrections. '
    'In table 14, ring 4, eleven are excluded and the twelfth stays open. The row would add up if that height were 225 feet, where the first print has 25 and the reprint 80; '
    'but 225 does not sit well between the 60 above it and the 100 below, and the cell has no correction, where at 225 feet he would more often than not have set down a 1 (46 times in 53 at that size). '
    'In the other five rows most heights are allowed, because the corrections there are blank or a bare 1: the test is blind. '
    'A first form of the test, fixed before the run, asked whether any correction spoke FOR a changed height: none did, and laid on rows that do add up it raised false alarms in up to four rows of ten.</p>'
    '<p><b>The 2,000.</b> My checker tried 1,143 plain readings of how 9,840 could have become 11,840 (a height entered twice, heights of the neighbouring rings taken in, a figure of the sum changed or dropped, the sum of another row copied): '
    'only a slip in the carried figure of the last column fits. That says where the slip sits, not how a 9 became an 11.</p>'
    f'<p><b>The five quotients</b> (looked at after the run). I tried {NTRIED:,} plain readings on them by program, and my checker 714 of its own with the kinds fixed before it looked. '
    'For 1.078 one reading fits: the sum taken as 9,700, a thousand too little (the row has one height of exactly 1,000 feet). For 1.105 the sum a hundred too little fits. '
    'The checker\'s made-up wrong quotients find such a fit for both at once about one time in fifty, so these two read as made from a sum that was later put right while the quotient was left; that is a reading, not a finding. '
    'For 1.219 the print is so near the right figure that anything fits. For .573 nothing of either list fits; seen afterwards, it is the sum over a radius half a ring too long, which a made-up quotient matches one time in fifty. '
    'For .051 nothing fits; it is what a sum of 290 would give, and 290 stands as the sum of a row in the table printed beneath, which may be chance.</p>'
    '<p><b>Rounding.</b> Among the 176 quotients that agree, the figure after the last is 5 or more in 58, and he rounds up in 57 of them. So he rounds, and eight roundings are a unit out: seven high, one low.</p>')
put('{{FOLD_FILES}}', '<p><b>Where the scans are.</b> At archive.org, by item: the paper alone, <a href="https://archive.org/details/philtrans01125373">philtrans01125373</a> (the printed page less 688 is the page of its PDF); '
    'the whole volume, a second copy of the same printing, <a href="https://archive.org/details/philosophicaltr6817roya_0">philosophicaltr6817roya_0</a> (the printed page less 584; its errata leaf names no page of Hutton\'s paper); '
    'the reprint, <a href="https://archive.org/details/tractsonmathemat02hutt">tractsonmathemat02hutt</a> and, for a second reading of its doubtful figures, <a href="https://archive.org/details/tractsonmathema01huttgoog">tractsonmathema01huttgoog</a> (in both the printed page plus 10). The tables of heights are on pp. 759-765 of 1778 and pp. 44-50 of the reprint; the tables of sums on pp. 769-776 and pp. 53-59; the gathering on p. 777 and p. 60.</p>'
    '<p><b>Sources</b>, read as scans or machine readings at archive.org: C. Hutton, "An Account of the Calculations made from the Survey and Measures taken at Schehallien, in order to ascertain the mean Density of the Earth", Philosophical Transactions 68 (1778), 689-788; '
    'the same as Tract 26 of his Tracts on Mathematical and Philosophical Subjects (1812), vol. 2, 1-68; C. Hutton, "On the mean density of the earth", Philosophical Transactions 111 (1821), 276-292 (the dare, "more correctly", and his final 5). '
    'For what has been said since: J. R. Smallwood, "Hutton\'s proposed Egyptian pyramid plumb-line experiment", History of Geo- and Space Sciences 9 (2018), which quotes the dare. '
    'Four web searches (two before the work, two after the run) found no one who says he added the rows again; a paper of 2019 on Hutton\'s contour lines, which by the search\'s account found some errors among his surveyed points, I could not open. The searches are written down in the files.</p>'
    '<p><b>Files</b> (in <a href="files/schehallien/">files/schehallien/</a>): the two printings as typed (<code>data/</code>, with a note on the notation) and with the one figure put right (<code>data-mended/</code>, with a dated note of every change); the typists\' pages and my decisions (<code>type/</code>); '
    'the first draft, the sealed plan and the records of the searches (<code>sheet/</code>); the programs (<code>src/replay.py</code>, <code>src/after_sch.py</code>, <code>src/madeup.py</code>, <code>src/rehearse_check.py</code>); '
    'the sealed run (<code>out/real.log</code>), the run on the mended tables and the looks made afterwards (<code>out-mended/</code>), my reading of the wrong figures from the scan with its correction (<code>out/held-to-scans.txt</code>); the four made-up printings (<code>scratch/</code>) '
    'and the readers\' reports (<code>readers/</code>). The scans and the pictures cut from them are not copied here.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP):
    put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/schehallien.html')
if len(sys.argv) == 1:
    assert datetime.datetime.utcnow().strftime('%Y-%m-%d') in ('2026-12-15', '2026-12-16'), 'the page\'s date'
    for f in ('sch-rings.png', 'sch-parts.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', datetime.datetime.utcnow().strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 4 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
