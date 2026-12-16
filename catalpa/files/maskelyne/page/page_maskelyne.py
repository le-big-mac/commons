# page_maskelyne.py: builds maskelyne.html from maskelyne.src.html. Every figure in the page's words comes from the sealed
# run (~/maskelyne/out/real.json), from the looks made after it (~/maskelyne/after/out*/), or is reckoned here with the
# study's own program; every comparison the words make is asserted here; every quotation is held to a machine reading
# of its source or, where the source was read as a picture, to my checker's independent reading of the same picture.
#   page_maskelyne.py [OUT.html]   (no argument: ~/site/maskelyne.html with its pictures; then the readers' paragraph must exist)
import os
os.environ['OMP_NUM_THREADS'] = '1'; os.environ['OPENBLAS_NUM_THREADS'] = '1'; os.environ['MKL_NUM_THREADS'] = '1'
import sys, re, json, math, html, hashlib, shutil, datetime
H = os.path.expanduser; R = H('~/maskelyne/'); P = H('~/maskelynepage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
sys.path.insert(0, R + 'src'); import reduce as RD
J0 = json.load(open(R + 'out/real.json')); JX = json.load(open(R + 'after/out-xi/rehearse.json')); JM = json.load(open(R + 'after/out-mended/rehearse.json'))
s = rd(P + 'maskelyne.src.html')


def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))


def has(t):
    assert t in s, t


def grab(text, pat, n=1):
    m = re.search(pat, text); assert m, pat
    return [float(x) for x in m.groups()] if n > 1 else float(m.group(1))


# ---------- the seal, the draft, the searches ----------
bad = []
for line in rd(R + 'sheet/SHA256SUMS-maskelyne').strip().split('\n'):
    h, f = line.split(None, 1)
    if hashlib.sha256(open(f.strip(), 'rb').read()).hexdigest() != h:
        bad.append(f.strip())
assert bad == [], bad
NSEAL = len(rd(R + 'sheet/SHA256SUMS-maskelyne').strip().split('\n')); assert NSEAL == 250
SEALED = rd(R + 'sheet/SEALED-AT').strip(); assert SEALED == '2026-12-15T11:10:13Z'
DRAFT = rd(R + 'sheet/DRAFT-SHA256').split()[0]; assert DRAFT.startswith('e2560eafee2f') and rd(R + 'sheet/DRAFT-AT').strip() == '2026-12-15T09:26:27Z'
assert hashlib.sha256(open(R + 'sheet/expectations-draft.md', 'rb').read()).hexdigest() == DRAFT
PS = flat(rd(R + 'sheet/prior-search.txt')); assert 'ADDENDUM (2026-12-15 09:40 UTC, before the seal)' in PS and '54.651' in PS
has('I found his book after I had written my expectations and before I ran anything')          # draft 09:26, Zach 09:40, seal 11:10
DL = [l for l in rd(R + 'sheet/expectations-draft.md').split('\n') if re.match(r'^- M\d+[a-c]?\. ', l)]; assert len(DL) == 13, len(DL)
has('I wrote down thirteen things I expected'); has('Before the run I added four more')
SH = flat(rd(R + 'sheet/expectations-maskelyne.md')); assert 'THIS IS A SECOND COMPUTATION OF THE WHOLE, NOT THE FIRST' in SH and 'one revolution or one division' in SH
has('I am not the first to compute them all.'); has('my plan knew only of slips of one turn'); has('My rule looked for readings one turn out, or one division of the arc out.')
SR = flat(rd(R + 'after/search-record.txt')); assert SR.count('Web search, standard') == 2 and 'I found no one after Zach who says he computed all' in SR and 'RGO 4/28' in SR
has('two searches made after the run found no one who says so'); has("Maskelyne's own papers are kept at Cambridge, some of them as pictures online; one search of those showed me no book of the Schiehallion readings"); assert 'holds meridian observations made at GREENWICH, 1765 to 1786' in SR and 'answered my program with a refusal (403); I did not press' in SR
put('{{DATE}}', '{{PUBDATE}}')
put('{{HIS}}', '54.6')

# ---------- the quotations ----------
M75 = flat(rd(R + 'lit/ia/maskelyne1775_djvu.txt')).replace('- ', '')
Z14 = flat(rd(R + 'lit/ia/zach/zach2_djvu.txt')).replace('- ', '').replace('’', "'")
Z12 = flat(rd(R + 'after/lit/zach1812/z1812_djvu.txt')).replace('- ', '').replace('’', "'")
Z141 = flat(rd(R + 'lit/ia/zach/zach1_djvu.txt')).replace('- ', '').replace('’', "'")
# Maskelyne: the machine reading has the long s as f and some broken words; each fragment is held in that spelling
for frag, said in (('rather more certainty when all the obfervations made', '"with rather more certainty"'),
                   ('which exceed 300', 'which exceed 300, shall have been computed'),
                   ('It muft be owned, that this point will be fettled with', 'It must be owned, that this point will be settled with'),
                   ('is to be attributed to the fum of the two contrary attractions of the hill', 'is to be attributed to the sum of the two contrary attractions of the hill'),
                   ('the former being 54,6, the latter only 42,94', 'The stars said 54.6 seconds of arc, the chain 42.94.'),
                   ('and femi-annual folar nutation of the earth\'s axis', '"semi-annual solar nutation of the earth\'s axis"'),
                   ('ftill the mean between the two refults', '"the mean between the two results"'),
                   ('whether the line of collimation had fuffered any change or not', '"whether the line of collimation had suffered any change or not"'),
                   ('The two means 54,2 and 55,0 differ', 'He got 54.2 facing west and 55.0 facing east'),
                   ('By fmgle obfervations of ten ftars', 'single observations of ten stars with the instrument facing west and ten facing east, fourteen stars in all')):
    assert frag in M75, frag
    has(said)
assert 'obfervations of as many ftais' in M75 and 'facing the Eaft' in M75 and 'facing the Weft' in M75
H20 = [l.split('\t') for l in rd(R + 'data/his20.tsv').split('\n') if l and l[0] in 'WE' and '\t' in l]; assert len(H20) == 20 and sum(1 for h in H20 if h[0] == 'W') == 10 and len(set(h[1] for h in H20)) == 14
NB = flat(' '.join(n for p_ in ('541', '542') for n in json.load(open(R + 'type/gathered-c.json'))[p_]['notes']))
assert 'One part of the micrometer' in NB and '1",0137545' in NB and 'one revolution or 41 parts is = 41",56393' in NB; put('{{REV}}', f'{RD.REV:.2f}'); assert abs(RD.REV - 41.56393) < 1e-4; has("by Maskelyne's own note one turn is 41 parts")
assert "n'a Jamais accompli cette promesse" in Z14; has('"n\'a jamais accompli cette promesse" (never kept this promise)')
assert 'nous entreprimes le calcuf de toutes les observations, au nombre de trois cent trente-sept' in Z14 and 'il y observa 76 distances au zénith de 34 étoiles' in Z14 and '169 observations du côté du Midi' in Z14
assert 'des effets de la réfraction , variation , aberration et nutation' in Z14.replace('réfrac tion', 'réfraction'); has('"la réfraction, variation, aberration et nutation"')
assert 'mes nouvelles Tables d\'Aberr. et de Nutat. pubhées à Marseille, en 1812' in Z141 or 'nouvelles Tables d\'Aberr. et de Nutat' in Z141; has('which his book cites for his own observations')
assert 'ou le lieu du nœud de la Lune, s\'il est question de la Nutation' in Z12 and 'la Nutation solaire de la Table XXV' in Z12 and 'la Nutation lunaire de la Table XXIV' in Z12
has('"le lieu du n&oelig;ud de la Lune" (the place of the Moon\'s node)'); has('A "nutation solaire" appears there only as one table in right ascension, for reckoning time by the Sun.')
has('a machine reading of one copy, searched by words; its supplement of 1813 I have not opened'); assert 'bub_gb_G611viiFFxoC, not opened' in SR and 'ONE COPY, machine text only' in SR
# every place where the 1812 text names a solar nutation: the instruction's sentence on the Sun's right ascension, the heading of Table XXV, the list of tables
assert len(re.findall(r'[Nn]utation solaire', Z12)) == 2 and len(re.findall(r'[Nn]utation lunaire et solaire', Z12)) == 1 and 'Nutation solaire en A. D. et en teins, Arg. = long, vraie du soleil' in Z12
assert "l'Ascension droite moyenne du Soleil" in Z12 and "Pour avoir cette Ascension droite comptée de l'équinoxe apparent , on y appliquera la Nutation lunaire" in Z12
CK77 = flat(rd(H('~/night/check/check-self-77.md'))); CK76 = flat(rd(H('~/night/check/check-self-76.md')))
assert '"lisez 3 N." in the column of the point' in CK77 and 'Plain readings tried by program: 47' in CK77 and 'I do not offer it as the reading' in CK77
has('"lisez 3 N." (read 3 N.)'); assert 'One puts both the arc and the collimation among the other stars\': "N 2.39,2" and "N 2.37,9"' in CK77 and 'It wants three faults in one cell, and it runs the wrong way in time' in CK77
HS = flat(rd(R + 'after/held-to-scans.txt')); assert '"Aug. 1. S 9,2", "15. 7,9"' in HS and 'read the same, every figure plain' in HS and 'I read all eight so in the grey copy and in the two-tone copy' in CK77
has('printed "S 9,2" and "7,9"'); has('Both scans show these figures plainly, so it is the print and not my typing')

# ---------- the typing and the counts ----------
CNT = json.load(open(R + 'out/count.json')); assert CNT['n'] == 335 == J0['count']['n']; put('{{NOBS}}', 335); has('He printed 335, and wrote'); has('I typed all 335 from two copies')
CR = rd(R + 'type/compare-read.out'); assert 'READ differently (star, point, month, day, micrometer or colons): 0 of 335' in CR
assert len([l for l in rd(R + 'type/desks.tsv').strip().split('\n') if l.strip()]) == 14 and 'places where the typings differ: 4' in rd(R + 'type/compare.out'); has('they differed over four star names')
assert J0['R1']['npar'] == 44 and len(J0['stars']['hr']) == 41 and CNT['stars'] == 43 and CNT['both'] == 40; has('Of the 43 stars in his table, 41 are in the catalogue under the names he prints'); has('and 40 were seen from both huts')
has('six pages of them')                                           # pp. 536-541
obs = [l.rstrip('\n').split('\t') for l in open(R + 'data/obs.tsv')][1:]
assert sum(1 for w in obs if w[0] == 'S') == 167 and sum(1 for w in obs if w[0] == 'S' and w[5] == 'E') == 74
ZC = rd(R + 'after/out/zach-check.out')
assert 'rows that do not close: 1 of 40' in ZC and 'mean of his 40 arcs: 54.651 (he prints 54.651)' in ZC and 'south 167, north 168, together 335' in ZC
assert ZC.split('== star by star, where his number differs from mine')[1].split('== collimation')[0].strip() == ''        # no star differs
has('got 54.651')

# ---------- the tally: two of seventeen, nine on one star ----------
T = [l.split('\t') for l in rd(H('~/odds/later/since-second.tsv')).split('\n') if l.startswith('maskelyne\t')]
assert len(T) == 17 and sum(1 for t in T if t[6] == 'held') == 2 and sorted(t[2] for t in T if t[6] == 'held') == ['M1', 'M8']
NINE = sorted(t[2] for t in T if 'HANGS ON ONE STAR' in t[7]); assert NINE == sorted(['M3', 'M3b', 'M4', 'M5', 'M6', 'M9', 'M10', 'Z1', 'N1'])
assert 'nine turn: M3, M3b, M4, M5, M6, M9, M10, Z1, N1' in CK77 or 'By my program on the two tables nine turn: M3, M3b, M4, M5, M6, M9, M10, Z1, N1' in CK77
has('two of seventeen things I had written down beforehand held'); has('Nine of my seventeen expectations went down with it'); has('Six failed on their merits. Two held: there were more than 300 readings, and at least sixteen of Maskelyne\'s twenty printed figures could be found again')

# ---------- the sealed figure ----------
r0 = J0['R1']; assert abs(r0['dphi'] - 53.573) < 0.001 and abs(r0['rms'] - 9.448) < 0.001 and len(J0['over5']) == 8 and all(o['star'] == 'xi Dra' for o in J0['over5']) and J0['slips'] == []
put('{{R1S}}', f"{r0['dphi']:.2f}"); assert 0.9 < 54.6 - r0['dphi'] < 1.1; has('a second below Maskelyne\'s'); has('scattering nine seconds about the fit where I had expected about one'); assert 'between 0.6 and 1.5 seconds' in SH; has('missed all eight readings of that star')
odd = J0['odd_clumps']; assert len(odd) == 1 and odd[0]['star'] == 'xi Dra' and odd[0]['n'] == 2 and odd[0]['of'] == 8
GAP = -odd[0]['offset']; assert abs(GAP - 129.4) < 0.05 and abs(GAP - 3 * RD.REV - 4.7) < 0.05 and GAP > 120
put('{{GAP}}', f'{GAP:.1f}'); put('{{GAPREST}}', f'{GAP - 3 * RD.REV:.1f}'); has('more than two minutes of arc north')
put('{{R1WO}}', f"{J0['R1_without_over5']['dphi']:.2f}"); assert abs(J0['R1_without_over5']['dphi'] - J0['star_out']['each']['xi Dra']) < 1e-9
PL = json.load(open(P + 'img/plots.json')); allv = PL['stars']['all']; assert len(allv) == 62 and PL['stars']['inside'] == 61 and allv[0] < -75
put('{{STLO}}', f'{allv[1]:.1f}'); put('{{STHI}}', f'{allv[-1]:.1f}'); assert 50 < allv[1] and allv[-1] < 56; put('{{STFAR}}', f'{allv[0]:.1f}'.replace('-', '&minus;')); has('some nine and eight parts south of the mark')
has('It is the last figure of the run. Everything below was done afterwards, knowing the result.')
CHK = grab(CK77, r'\| R1 \| 53\.573 \| (53\.\d+) \|'); put('{{CHK}}', f'{CHK:.2f}'); assert 'M1 and M8 held; the other fifteen failed' in CK77
assert 'the same change of declination for every one of the 41 stars to 0.004 second' in CK76 and 'With my fuller reckoning the changes agree to 0.022' in flat(rd(H('~/night/check/check-self-78.md')))

# ---------- with the star's two readings moved ----------
rx = JX['R1']; assert JX['slips'] == [] and JX['odd_clumps'] == [] and len(JX['over5']) == 0
dx = [l for l in open(R + 'after/data-xi/obs.tsv')] ; d0 = [l for l in open(R + 'data/obs.tsv')]; assert sum(1 for a, b in zip(dx, d0) if a != b) == 2 and len(dx) == len(d0)
put('{{R1X}}', f"{rx['dphi']:.1f}"); put('{{R1XX}}', f"{rx['dphi']:.2f}")
rt = JX['range_told']; assert rt['by'] == 'nights'; put('{{R1XLO}}', f"{rt['q16']:.2f}"); put('{{R1XHI}}', f"{rt['q84']:.2f}")
assert abs(rx['rms'] - 1.0) < 0.02 and abs(rx['cN'] - rx['cS']) < 0.2; has('the readings scatter by one second'); has('to a fifth of a second'); has('at first sight all is in order')
xiW = JX['by_star']['W']['xi Dra']['d']; oth = sorted(v['d'] for k, v in JX['by_star']['W'].items() if k != 'xi Dra'); assert xiW < oth[0] - 3 and 4.4 < (sum(oth) / len(oth)) - xiW < 5.6
has('still sit nearly five seconds'); has('nearly five times the scatter of the rest'); has('with the two readings moved as Zach moved them, or left out, or the whole star left out')
# the figure under each way of taking the two readings: moved, moved with 33 Cygni's too, left out, the star left out
RD.DATA = R + 'data/'; O, SL = RD.load(); ID, m2, n = RD.identify(O, SL, quiet=True); RD.prepare(O, ID)
two = set(id(o) for o in O if o['star'] == 'xi Dra' and o['side'] == 'S' and o['face'] == 'W'); assert len(two) == 2
wo2 = RD.fit(O, weight=lambda o: 0.0 if (o['colons'] or id(o) in two) else 1.0)['dphi']
ways = [rx['dphi'], wo2, J0['star_out']['each']['xi Dra']]
put('{{WAYLO}}', f'{min(ways):.2f}'); put('{{WAYHI}}', f'{max(ways):.2f}'); assert max(ways) - min(ways) < 0.08
# ---------- the creep ----------
DR = rd(R + 'after/out/drift-range.out'); r6 = JX['beside']['R6']
assert abs(grab(DR, r'with the drift term: difference of latitude ([0-9.]+)"') - r6['dphi']) < 0.006
lo6, hi6 = grab(DR, r'the difference of latitude with the drift term: from ([0-9.]+)" to ([0-9.]+)" \(16th to 84th\)', 2)
nz = int(grab(DR, r'nought or less in (\d+) draws')); assert 'the nights drawn again 4000 times (4000 usable)' in DR
put('{{R6X}}', f"{r6['dphi']:.1f}"); put('{{R6XX}}', f"{r6['dphi']:.2f}")
r6s = J0['beside']['R6']; put('{{R6S}}', f"{r6s['dphi']:.2f}"); assert r6s['se'] > 2 and abs(r6s['dr']) < r6s['se_dr']; has('In the run itself it could say nothing')
assert abs(r6['dr'] / 10 - 0.03) < 0.005 and abs((r6['dphi'] - rx['dphi']) - 2 / 3) < 0.03 and abs((r6['dphi'] - rx['dphi']) / (r6['dr'] / 10) - 21) < 1.5; has('A creep of three hundredths of a second a day'); has('moves the answer by two thirds of a second'); has('(thirty at the north hut, twelve at the south: three weeks in the mean)'); assert 'It is thirty days at the north hut and twelve at the south; the 20.7 days' in flat(rd(H('~/night/check/check-self-79.md')))
assert lo6 > JX['range_told']['q84']; has('two ranges that do not overlap')
put('{{R6XLO}}', f'{lo6:.2f}'); put('{{R6XHI}}', f'{hi6:.2f}'); put('{{DRIFT}}', f"{r6['dr']:.1f}"); put('{{DRIFTP}}', f'{round(nz / 4.0):d}')
assert 0.25 < r6['dr'] < 0.4 and 10 <= round(nz / 4.0) <= 20
BS = rd(R + 'after/out/block-slopes.out')
bl = {k: grab(BS, pat, 2) for k, pat in (('SE', r'south side, limb east:.*?change by ([-+0-9.]+)" in ten days \(error ([0-9.]+)"'), ('SW', r'south side, limb west:.*?change by ([-+0-9.]+)" in ten days \(error ([0-9.]+)"'),
                                           ('NW', r'north side, limb west:.*?change by ([-+0-9.]+)" in ten days \(error ([0-9.]+)"'), ('NE', r'north side, limb east:.*?change by ([-+0-9.]+)" in ten days \(error ([0-9.]+)"'))}
assert -0.55 < bl['NW'][0] < -0.4 and 0.3 < bl['NE'][0] < 0.45 and abs(bl['SE'][0]) < bl['SE'][1] and abs(bl['SW'][0]) < bl['SW'][1]
put('{{NWS}}', f"{-bl['NW'][0]:.2f}"); put('{{NES}}', f"{bl['NE'][0]:.2f}"); has('At the south hut there is no sign of it.')
cB, ceB = grab(rd(R + 'after/out/coll-epoch.out'), r'both huts together: ([-+0-9.]+)" in ten days \(error ([0-9.]+)"', 2); assert 'with nights moving by 0.3 the two looks go together with a correlation of +0.21, with 0.6 of +0.37' in flat(rd(H('~/night/check/check-self-79.md'))) and 'correlation -0.81 with the cosine' in flat(rd(H('~/night/check/check-self-79.md')))
CE = rd(R + 'after/out/coll-epoch.out'); cS, ceS = grab(CE, r'south hut:.*?changes by ([-+0-9.]+)" for each ten days of middle date \(error ([0-9.]+)"', 2); cN, ceN = grab(CE, r'north hut:.*?changes by ([-+0-9.]+)" for each ten days of middle date \(error ([0-9.]+)"', 2)
assert cN >= 0.19 and cN / ceN < 1.5 and abs(cS) < 2 * ceS and 'HOW I SHALL READ IT, written before the real table is run: north-hut slope +0.19 or more' in flat(rd(H('~/journal.md')))
RM = rd(R + 'after/out/remake.out'); sS, eS, sN, eN = grab(RM, r'the drift in ten days: south side ([-+0-9.]+)" \(([0-9.]+)"\), north side ([-+0-9.]+)" \(([0-9.]+)"\)', 4)
assert abs(sS) < eS and sN > 3 * eN; has('All of it is at the north hut')
assert set(JX['beside']) == {'R1b', 'R2', 'R3', 'R4', 'R5', 'R6'} and 'noon' in JX; has('one of seven I had set beside the first')
nd = sorted(set((int(w[6]), int(w[7])) for w in obs if w[0] == 'N' and w[5] == 'W')), sorted(set((int(w[6]), int(w[7])) for w in obs if w[0] == 'N' and w[5] == 'E'))
assert nd[0][-1] == (9, 20) and nd[1][0] == (10, 2); has('through the twelve days without a reading that lie between the two positions at the north hut')
assert 'on account of the gradual changes of the wooden frame' in M75 and 'I hardly ever obferved without examining the bife&ion of the point at the centre of the inftrument, by the plumbline' in M75.replace('plumb line', 'plumbline').replace('plumb- line', 'plumbline')
has('"which was absolutely necessary, on account of the gradual changes of the wooden frame"')
HT = flat(rd(R + 'after/held-to-his-text.txt')); assert 'THE 337 AND THE 76 ARE MASKELYNE\'S OWN COUNTS' in HT and 'p. 519 "having observed 43 different stars in all, on both sides of the hill, and taken 337 observations"' in HT
assert 'having taken 7 6 obfervations in all' in M75 and 'and taken 337 obfervations' in M75 and 'took 93 obfervations in alh' in M75 and 'taken 6 8 obfervations in all' in M75 and 'took 100 obfervations in all' in M75
has('(By his own account he took 337; the table he printed holds 335.)')
assert 'one may prefume, that the refill t from the whole will not differ materially from that deduced above from 40 obfervations' in M75 and 'till I had leifure to complete the whole of my calculations' in M75
has('"that the result from the whole will not differ materially from that deduced above from 40 observations"'); has('"till I had leisure to complete the whole of my calculations"'); has('Forty years later Zach called this a promise')
has('These readings cannot show him wrong: his figure lies above the range of the plain fit and within that of the creeping one.'); assert JX['range_told']['q84'] < 54.6 < 55.2 and 'cannot show him wrong' in flat(rd(H('~/night/check/check-self-79.md')))
assert 'I brought the fame point of the arch, namely, that which agreed neareft with the zenith diftance of the ftar, under the plumb-line' in M75
ALLLO, ALLHI = rt['q16'], hi6; put('{{ALLLO}}', f'{ALLLO:.1f}'); put('{{ALLHI}}', f'{ALLHI:.1f}'); assert ALLLO < 54.6 < ALLHI
put('{{PULLLO}}', f'{ALLLO - 42.94:.1f}'); put('{{PULLHI}}', f'{ALLHI - 42.94:.1f}'); assert ALLLO - 42.94 < 11.6 < ALLHI - 42.94
bx = JX['beside']; nt = JX['night_test']
put('{{FOLD_DRIFT}}', '<table><tr><th>block of nights</th><th>dates</th><th>change of the leftovers in ten days</th><th>its error</th></tr>'
    + ''.join(f'<tr><td>{nm}</td><td>{dt}</td><td>{bl[k][0]:+.2f}</td><td>{bl[k][1]:.2f}</td></tr>' for k, nm, dt in (('SE', 'south side, facing east', '20 to 31 July'), ('SW', 'south side, facing west', '1 to 15 August'), ('NW', 'north side, facing west', '7 to 20 September'), ('NE', 'north side, facing east', '2 to 24 October')))
    + '</table><p>Each figure is how the readings of stars seen more than once in that block drift against the star places, in seconds of arc. A zero creeping one way gives plus, minus, minus, plus (east plus, west minus); a fault of the star places that grows with time gives the same sign in both positions. '
    f'With one rate for each side of the hill the creep is {sS:+.2f} ({eS:.2f}) on the south side and {sN:+.2f} ({eN:.2f}) on the north. My checker found the same with its own star places, found that no variant of the star places takes it away, and that it does not hang on one night or one star.</p>'
    f'<p><b>One star against another.</b> The table above sets each star against itself within one block. A second look, made later, uses what that one does not: half the difference between a star\'s east and west means at one hut, against the middle of its east and west dates. A zero creeping at a steady rate makes that half-difference grow by the same rate. '
    f'I wrote down beforehand how I would read it (in my journal, not posted anywhere): a rate of +0.19 or more at the north hut would agree with the blocks, weakly; nought or less would not show the creep. It gives {cN:+.2f} ({ceN:.2f}) at the north hut, {cS:+.2f} ({ceS:.2f}) at the south and {cB:+.2f} ({ceB:.2f}) for both together. So the two looks point the same way at the north hut. That is less than a second witness. This look alone is under one and a half errors from nought; where the readings of a night move together, as they do here, the two looks lean the same way (my checker\'s made-up tables); and at the north hut a star\'s middle date goes with the hour at which it passes, so a zero that differed with the hour would look the same to it. Both looks are already inside the fit that gives {r6["dphi"]:.2f}.</p>'
    f"<p><b>In the run itself</b> the creeping fit gave {r6s['dphi']:.2f} with an error of {r6s['se']:.2f} and a creep of {r6s['dr']:+.2f} with an error of {r6s['se_dr']:.2f}: nothing, with &xi; Draconis as printed. The figures above are from the table with its two readings moved, made after the run; the form of the fit, and of every figure in the next paragraph, was fixed before it.</p>"
    f"<p><b>What else moves the plain figure</b> (all with &xi; Draconis's two readings moved; the plain fit is {rx['dphi']:.2f}). The marked readings in at half weight: {bx['R1b']:.2f}. Each position by itself: {bx['R2']['W']:.2f} facing west, {bx['R2']['E']:.2f} facing east. "
    f"Star by star in each position, every star alike, the marked readings left out: {bx['R3']['mean']:.2f}. Dates reckoned from midnight instead of noon: {bx['R5']:.2f}. Four readings of stars that passed within twenty minutes of noon, taken a day earlier or later: {JX['noon']['earlier']:.2f} and {JX['noon']['later']:.2f}. "
    f"Each star left out in turn: {JX['star_out']['lo']:.2f} to {JX['star_out']['hi']:.2f}. The stars drawn again: {JX['boot']['q16']:.2f} to {JX['boot']['q84']:.2f}; the nights drawn again: {rt['q16']:.2f} to {rt['q84']:.2f}, which is the wider and the one given.</p>"
    '<p><b>The nights hang together.</b> Readings of one night lie on the same side of the fit more often than chance: shuffling the leftovers among the nights gives as much about one time in a hundred (three shufflings, mine and my checker\'s, gave 0.0045, 0.008 and 0.012). With the creep taken out it is 0.036 by my checker\'s count. The plan fixed beforehand that the wider of two ranges be given, by stars drawn again or by nights drawn again; the nights\' is the wider.</p>'
    '<p><b>Maskelyne on the same question.</b> From his forty he reasoned that his two positions differed by 0.8 second, "which should argue only an alteration of 0,4 in the line of collimation; but this is too small a quantity to be depended on; and therefore it is most probable, that the state of the instrument remained unvaried." '
    f"Between the huts all the readings bear him out: the zero is {rx['cS']:.2f} on the south side and {rx['cN']:.2f} on the north. The creep hinted at here is within the north side, where his test could not see it.</p>")
assert abs(nt['share'] - 0.0045) < 1e-9 and nt['shuffles'] == 2000 and 'mine give 0.0115 of 2,000 and 0.0081 of 10,000' in CK77 and '0.036 of shufflings where it was 0.008' in CK77
assert 'which fliould argue only an alteration of 0,4 in the line of collimation ; but this is too fmall a quantity to be depended on ; and therefore it is moft probable, that the ftate of the inftrument remained unvaried' in M75
assert 'no variant' in CK77 or 'under every variant tried' in CK77
assert 'left out in turn, the drift runs from 0.23 to 0.39 and from 0.29 to 0.37' in CK77 and 'It is not made by the star places' in CK77

# ---------- Maskelyne's twenty ----------
hs = JX['his20_sum']; assert hs['found'] == 17 and hs['n'] == 20 and abs(hs['chance'] - 8.5) < 0.06
put('{{M20}}', 'seventeen'); put('{{M20CH}}', f"{hs['chance']:.1f}")
a3, a15, a1, mn, sc = grab(RM, r'my places in full\s+within 0\.3": +(\d+); within 0\.15": +(\d+); within 0\.1": +(\d+) of 20; over those within 0\.3", mine less his: mean ([-+0-9.]+)", scatter ([0-9.]+)"', 5)
b3, b15, b1 = grab(RM, r'without the chief semi-annual term\s+within 0\.3": +(\d+); within 0\.15": +(\d+); within 0\.1": +(\d+) of 20', 3)
assert (a3, a1, b1) == (17, 14, 2) and abs(mn) < 0.03 and sc < 0.1
assert '| full | 17 | 15 | 14 |' in CK77 and '| without the chief semi-annual term| 9 | 4 | 2 |' in CK77
put('{{M20T}}', 'fourteen'); put('{{M20NOT}}', 'two'); has('comes back to a tenth of a second in fourteen of his twenty printed figures')
assert '4.5 of twenty would be' in flat(rd(H('~/night/check/check-self-78.md'))) and '| by chance, full (the other nineteen figures) | 8.5 | 5.6 | 4.5 |' in CK77; put('{{M20TCH}}', '4.5')
nf = sorted((h['face'], h['star']) for h in JX['his20'] if not h['found']); assert nf == [('E', 'alpha Cas'), ('E', 'epsilon UMa'), ('W', 'iota Dra')], nf
has('Three do not come back at all: &iota; Draconis facing west, &alpha; Cassiopeiae and &epsilon; Ursae Majoris facing east.')
hW, mW = grab(RM, r'limb west: his mean ([0-9.]+)"; the mean of my star means \(every pairing\) for the same ten ([0-9.]+)"', 2)
hE, mE = grab(RM, r'limb east: his mean ([0-9.]+)"; the mean of my star means \(every pairing\) for the same ten ([0-9.]+)"', 2)
put('{{MW}}', f'{mW:.2f}'); put('{{HW}}', f'{hW:.2f}'); put('{{ME}}', f'{mE:.2f}'); put('{{HE}}', f'{hE:.2f}'); assert abs(hW - mW) < 0.03 and hE - mE > 0.45
assert 0.45 < (hE - mE) < 0.6 and abs((hE - hW) - 0.76) < 0.02; has('So half a second of the 0.8 between his two positions came from which single observations he happened to take.')
dface = bx['R2']['W'] - bx['R2']['E']; assert 0.3 < dface < 0.45; put('{{DFACE}}', f'{dface:.1f}')

# ---------- Zach ----------
zcS, zcN = grab(ZC, r'S: 30 stars, plain mean ([0-9.]+) \(he prints 6\.72\)'), grab(ZC, r'N: 29 stars, plain mean ([0-9.]+) \(he prints 6\.52\)'); assert abs(zcS - 6.594) < 0.001 and abs(zcN - 6.539) < 0.001 and 'it lies 27.8 seconds from the place of the catalogue\'s 12 Cephei, where the other stars\' south-side west readings lie 7 to 16' in CK77
_c689 = [l.split('\t') for l in rd(R + 'after/zachdata/zach-689.tsv').split('\n') if l.startswith('S\t')]; assert abs(sum(float(c[2]) for c in _c689 if c[1] != 'gamma UMa') / 29 - 6.72) < 0.005 and [c for c in _c689 if c[1] == 'gamma UMa'][0][4] == '::'
ZR = json.load(open(R + 'after/out/zach-zach-rho7S.json')); ZL = json.load(open(R + 'after/out/zach-zach.json')); WT = json.load(open(R + 'after/out/which-term.json'))
assert abs(ZR['mean'] - 54.155) < 0.001 and ZR['n'] == 40; put('{{ZMINE}}', f"{ZR['mean']:.2f}")
wk = [k for k in WT if k.startswith('without the chief semi-annual')][0]; put('{{ZNOT}}', f"{WT[wk]['mean']:.2f}"); assert abs(WT[wk]['mean'] - 54.651) < 0.05 and 54.651 - ZR['mean'] > 0.45
ST_ = rd(R + 'after/out/slope-term.out'); a40, b40, e40 = grab(ST_, r'all 40 stars: mine less his = ([-+0-9.]+) \+ ([0-9.]+) x .*?error ([0-9.]+);', 3); a37, b37, e37 = grab(ST_, r'the 37 he does not mark: mine less his = ([-+0-9.]+) \+ ([0-9.]+) x .*?error ([0-9.]+);', 3)
put('{{SLOPE}}', f'{b37:.1f}'); put('{{SLOPE40}}', f'{b40:.1f}'); assert 0.75 < b37 < 0.9 and 1.1 < b40 < 1.25 and '0.86 (2.5th to 97.5th: 0.74 to 1.65) and 0.79 (0.69 to 1.03)' in CK77 and 'the slope there is 1.38 (1.10 to 1.86)' in CK77
SP = rd(R + 'after/out/slope-term-planted.out'); fa = int(grab(SP, r'made WITH the term.*?above 0\.5 in (\d+)')); pw = int(grab(SP, r'made WITHOUT the term.*?above 0\.5 in (\d+)')); assert fa == 59 and pw == 1917
zS, zN = grab(RM, r'my places in full: his less mine, the middle value: south ([-+0-9.]+)", north ([-+0-9.]+)"', 2); yS, yN = grab(RM, r'without the chief semi-annual term: his less mine, the middle value: south ([-+0-9.]+)", north ([-+0-9.]+)"', 2)
assert abs(yS) < 0.06 and abs(yN) < 0.06 and zS > 0.25 and zN < -0.25
rhoS = grab(RM, r'With the south read 0 25 6,96: south ([-+0-9.]+)"'); rhoN = grab(RM, r'With the north read 0 26 20,94: north ([-+0-9.]+)"'); assert abs(rhoS) < 0.5 and abs(rhoN) > 15
Z690 = [l.split('\t') for l in rd(R + 'after/zachdata/zach-690.tsv').split('\n') if l and not l.startswith('#')][1:]; zarc = {z[0]: float(z[12]) for z in Z690 if len(z) > 12 and z[12]}
assert (zarc['gamma UMa'], zarc['10 Cep'], zarc['alpha Cas'], zarc['7 rho Cas']) == (50.04, 58.70, 51.70, 53.98)
mine = {k: ZR['arcs'][k] for k in ('gamma UMa', '10 Cep', 'alpha Cas', '7 rho Cas')}; lit = ZL['arcs']['7 rho Cas']; assert abs(lit - 46.96) < 0.01 and abs(mine['7 rho Cas'] - 54.98) < 0.01
d40 = ZR['mine_less_his']
rz = [abs(o['z0']) / RD.DIV for o in O if o['star'] == '7 rho Cas']; rholo, rhohi = min(rz), max(rz); assert 7.4 < rholo and rhohi < 7.75 and len(rz) == 9, (rholo, rhohi, len(rz))
put('{{FOLD_ZACH}}', f"<p><b>His table against itself.</b> (After the run; my typing of his three pages was read against the scan by my checker.) Thirty-nine of his forty single-star results equal the difference of the two zenith distances printed beside them; the fortieth, &rho; Cassiopeiae, has a misprint of 20 seconds in its south zenith distance. "
    "His 54.651 is the plain mean of the forty, every star alike, the three he marks as doubtful among them. His numbers of observations, star by star, are the numbers in my typing.</p>"
    f"<p><b>His way with today's star places.</b> Taking each star by itself as he did (every reading used, the marked ones too; the two positions averaged; a star seen in one position only set right by the hut's mean zero), with two of his changes to the readings, &xi; Draconis's and 33 Cygni's \"3,1\" read \"1,3\", the mean of the forty is {ZR['mean']:.3f} (one star's result scatters by {ZR['sd']:.2f}). Star by star mine less his is {d40['mean']:+.2f} in the mean with a scatter of {d40['sd']:.2f}. "
    "This is my reconstruction of his method from his two pages of results; it gives his eighty zenith distances back to about a third of a second in the middle, with eight or more that are a second or more out.</p>"
    f"<p><b>The term.</b> With the chief half-yearly term of nutation left out of my star places his way gives {WT[wk]['mean']:.3f}. His zenith distances at the two huts then agree with mine in the middle to {max(abs(yS), abs(yN)):.2f} second; with the term in they are {zS:+.2f} at the south hut and {zN:+.2f} at the north. "
    f"Star by star, over the thirty-seven stars he does not mark as doubtful, mine less his goes as {b37:.2f} times what the term does to that star (the error of that slope {e37:.2f}); over all forty {b40:.2f} (error {e40:.2f}); and my checker, on his eighty zenith distances with a fit that wild values cannot pull, has 1.38. On made-up columns the slope came out above a half in {fa} of 2,000 when the term was in and in {pw:,} of 2,000 when it was not. "
    "My first test, which asked which variant of the star places scatters least against his, picked rightly one time in four on such columns and is not used.</p>"
    "<p><b>What is not shown.</b> That Zach says he left the term out: he does not say. That nothing else could do it: the constant of aberration acts on these stars almost as the term's mirror image, so the pattern cannot tell the two apart; only sign and size can, and his own constant of aberration (20.255 seconds in the instruction of 1812) makes the gap wider, not narrower. His nutation there is 9.648 seconds where today's is 9.20; that moves both huts alike and cannot make half a second. "
    "Whether he lacked the whole term or only a part of it the figures do not say. Of his tables of 1812 I have read the instruction in a machine reading of one copy and searched the rest by words; the tables themselves I have not read. I looked for them only after the term had turned up, on my checker's asking.</p>"
    f"<p><b>Where his figures and the print part company.</b> At eight or more places (the count shifts with the variant of the star places) his zenith distance is one to four seconds from what the printed readings give by my reckoning or my checker's, the largest at &alpha; Cassiopeiae (north), 10 Cephei (south), &gamma; Ursae Majoris (south) and 39 Draconis (north). "
    f"His two extreme stars are among them: &gamma; Ursae Majoris, {zarc['gamma UMa']:.2f} by him and {mine['gamma UMa']:.2f} by me, and 10 Cephei, {zarc['10 Cep']:.2f} and {mine['10 Cep']:.2f}; &alpha; Cassiopeiae is {zarc['alpha Cas']:.2f} and {mine['alpha Cas']:.2f}. Whether he read those entries otherwise or slipped I cannot tell. "
    f"For &rho; Cassiopeiae his printed correction, read as it stands, gives that star {lit:.2f} where his own table has {zarc['7 rho Cas']:.2f}; the reading I had settled on before the run, from the star's place and the gap between its two positions (its five readings facing west taken from the next mark of the arc), gives {mine['7 rho Cas']:.2f}. His own zenith distance for the star agrees with mine, not with his printed correction. Maskelyne says he brought the same mark of the arc under the plumb line at every observation of a star, the mark nearest to it; this star passes almost midway between two marks ({rholo:.2f} to {rhohi:.2f} divisions from the zenith by its readings), which is where that is hardest to keep, and his table prints one mark for the row.</p>"
    "<p><b>337 or 335.</b> Maskelyne's own account says he took 76 observations of 34 stars at the south hut facing east, 93 of 39 facing west, 68 of 32 and 100 of 37 at the north: 337 of 43 stars. Zach repeats those numbers in his text. The table Maskelyne printed has the 34, 39, 32 and 37 stars, the 93, 68 and 100 observations, and 74 where he says 76: 335, by two typings, by my own count of that corner from the page, and by Zach's table, which has the same number as my typing for every star. So two observations that he counted are not in what he printed, or he miscounted. "
    "I first laid the 337 at Zach's door, on the sealed sheet, on my working board and in a draft of this page: I had read Zach's text and not searched Maskelyne's own account for the count.</p>"
    f"<p><b>Two smaller things in his tables.</b> His mean error of collimation at the south hut, 6.72, leaves out the one star he marks as doubtful (with it the column's mean is {zcS:.2f}); his 6.52 at the north is not the mean of his printed column ({zcN:.2f}). And his correction of 12 Cephei (the mark 54 N. for 44 N., the reading S 2.21,9) puts that star 28 seconds from the catalogue's place where its neighbours' readings lie 7 to 16, by my checker's reckoning: he all but found it. I had left the star out as not the catalogue's; it was seen from one hut only and could not have counted.</p>"
    "<p><b>The two readings of &xi; Draconis.</b> My checker tried forty-seven plain misprints on them by program. One of them (\"N 2.39,2\" and \"N 2.37,9\") sits better among the star's other readings than Zach's change does; but it needs three wrong figures in one entry and runs the wrong way in time between the two dates, so the checker does not offer it as the reading, and neither do I.</p>")
assert len([o for o in obs if o[3] == '7 rho Cas' and o[5] == 'W']) == 5 and 'the figure the retellings give' in rd(R + 'sheet/expectations-draft.md')
assert 'his nutation 9",648' in flat(rd(H('~/night/check/check-self-78.md'))) and '20",255' in flat(rd(H('~/night/check/check-self-78.md'))) and '9*,648o et 7' in Z12
assert 'So on the south side he computed what 7S gives' in CK77
blk = {}
for w in obs:
    blk.setdefault((w[0], w[5]), [0, set()]); blk[(w[0], w[5])][0] += 1; blk[(w[0], w[5])][1].add(w[3])
assert [(blk[k][0], len(blk[k][1])) for k in (('S', 'E'), ('S', 'W'), ('N', 'W'), ('N', 'E'))] == [(74, 34), (93, 39), (68, 32), (100, 37)]
assert 'en prenant les distani ces au zénith de 59 étoiles' in Z14 or '93 observations' in Z14       # the machine reading has 59 for 39; the scan was not opened for this line
assert '68 distances au zénith de 32 étoiles' in Z14 and '100 observations de 37 étoiles' in Z14
assert 'with eight to fourteen wild ones' in CK77 and 'gives his 80 zenith distances back to a middle size of 0.26 to 0.39 second' in CK77
assert 'The constants of his day, 20.0 to 20.25, widen the gap' in CK77 and 'correlation -0.97 over the stars' in CK77 and 'Whether he lacked the whole or the part in longitude the figures do not say' in CK77
assert 'alpha Cassiopeiae north (+3.30), gamma Ursae Majoris south (-2.55), 10 Cephei south (+3.80), 39 Draconis north (-2.36)' in CK77
big = re.search(r"my places in full: his less mine.*?more than a second off: ([^\n]*)", RM, re.S).group(1); assert all(x in big for x in ('alpha Cas N', '10 Cep S', 'gamma UMa S', '39 Dra N'))
has('by three measures the slope is'); has('with the correction in, it would have given 54.2'); assert f"{ZR['mean']:.1f}" == '54.2'; has('two centuries before I did')

# ---------- the rule's trials ----------
RT = rd(R + 'scratch/rates.out')
assert 'comes back within three formal errors in 40 of 40 tables' in RT and 'the stars put out mended and R1 back in 39 of 40' in RT and 'nothing put out: something mended in 0 of 40 tables' in RT and 'something mended where nothing was put out in 0 of 40' in RT
assert 'Two earlier forms of this rule failed their own trials' in SH; has('neither of us thought of several turns'); put('{{ROB}}', f"{J0['robust']['dphi']:.2f}"); assert abs(JX['robust']['dphi'] - J0['robust']['dphi']) < 0.006 and abs(J0['robust']['dphi'] - 54.26) < 0.006 and 'the fit with Huber\'s weights: difference of latitude 54.26"' in rd(R + 'out/real.out')

# ---------- the seventeen lines ----------
LINES = [('M1', 'More than 300 observations', '0.90', '335', 'held'), ('M1b', 'Exactly 337', '0.45', '335', 'failed'), ('M2', 'Every star matched to the catalogue under its printed name', '0.80', '41 of 43', 'failed'),
         ('M3', 'The figure within 1.0 second of his 54.6', '0.75', f"{r0['dphi']:.2f}", 'failed*'), ('M3b', 'Within 0.5 second', '0.50', f"{r0['dphi']:.2f}", 'failed*'), ('M3c', 'Larger than his', '0.50', f"{r0['dphi']:.2f}", 'failed'),
         ('M4', 'Its range by stars narrower than 0.6 second', '0.60', f"{J0['boot']['q84'] - J0['boot']['q16']:.2f}", 'failed*'), ('M5', 'The two positions differ by less than 1.5', '0.70', f"{abs(J0['beside']['R2']['E'] - J0['beside']['R2']['W']):.2f}", 'failed*'),
         ('M6', 'One reading scatters by 0.6 to 1.5', '0.70', f"{r0['rms']:.2f}", 'failed*'), ('M7', 'The readings he marked doubtful scatter 1.3 times as widely', '0.55', f"{J0['marked']['ratio']:.2f} times", 'failed'),
         ('M8', 'At least sixteen of his twenty figures found', '0.55', '17', 'held'), ('M9', 'The zero the same on both sides within 1.0', '0.65', f"{abs(r0['cN'] - r0['cS']):.2f}", 'failed*'),
         ('M10', 'Five ways of fitting within 0.4 of one another', '0.65', f"{J0['span']:.2f}", 'failed*'), ('Z1', 'Within 0.5 of Zach\'s 54.651', '0.75', f"{r0['dphi']:.2f}", 'failed*'),
         ('Z2', 'The rule for slips mends something', '0.50', 'nothing', 'failed'), ('Z3', 'My lists of odd readings hold 33 Cygni and a star of Draco from p. 536, where Zach names misprints', '0.50', 'the star of Draco only', 'failed'),
         ('N1', 'The nights hang together', '0.65', f"{J0['night_test']['share']:.2f} of shufflings", 'failed*')]
for (i, _, pr_, _, v), t in zip(LINES, T):
    assert t[2] == i and t[3] == pr_ and t[6] == v.rstrip('*') and (v.endswith('*')) == ('HANGS ON ONE STAR' in t[7]), (i, t[:8])
assert abs(sum(float(l[2]) for l in LINES) - 10.70) < 1e-9
after = {'M3': f"{rx['dphi']:.2f}", 'M3b': f"{rx['dphi']:.2f}", 'M4': f"{JX['boot']['q84'] - JX['boot']['q16']:.2f}", 'M5': f"{abs(bx['R2']['E'] - bx['R2']['W']):.2f}", 'M6': f"{rx['rms']:.2f}", 'M9': f"{abs(rx['cN'] - rx['cS']):.2f}", 'M10': f"{JX['span']:.2f}", 'Z1': f"{rx['dphi']:.2f}", 'N1': 'about 0.01'}
assert abs(rx['dphi'] - 54.6) < 0.5 and JX['boot']['q84'] - JX['boot']['q16'] < 0.6 and abs(bx['R2']['E'] - bx['R2']['W']) < 1.5 and 0.6 < rx['rms'] < 1.5 and abs(rx['cN'] - rx['cS']) < 1.0 and JX['span'] < 0.4 and abs(rx['dphi'] - 54.651) < 0.5 and nt['share'] < 0.05
assert rx['dphi'] < 54.6 and JX['marked']['ratio'] < 1.3
put('{{FOLD_LINES}}', '<table><tr><th>line</th><th>what I expected</th><th>my chance</th><th>what came out</th><th></th><th>with the star\'s two readings moved</th></tr>'
    + ''.join(f"<tr><td>{i}</td><td>{w}</td><td>{c}</td><td>{o}</td><td>{'held' if v == 'held' else 'failed'}</td><td>{after.get(i, '')}</td></tr>" for i, w, c, o, v in LINES)
    + f"</table><p>The chances add up to {sum(float(l[2]) for l in LINES):.1f}: I expected between ten and eleven of the seventeen to hold, and two did. The thirteen lines that begin with M are the first draft's, written before anything was typed; Z1, Z2, Z3 and N1 were added before the run, after I had found Zach's book and after my checker had read the plan. The first three were settled by the typing and count from the first draft; 337 is Maskelyne's own count of what he took. "
    "The last column is a look after the run, for the nine lines that turned on &xi; Draconis: each of the nine figures there is inside its mark, two of them narrowly (M3b: 0.41 from his 54.6 where 0.5 was the mark; Z1: 0.46 from Zach's). The verdicts stay as the run gave them. "
    "Z2 failed because the rule did not know three turns: the same star again, but moving the readings does not turn it, so it is counted with the six. M3c would turn with the creeping fit, which is larger than his. M10's five ways do not include the creeping fit. "
    "The rule for slips had failed twice on made-up tables before the run and was mended twice; as fixed it mended every planted slip in 79 of 80 made-up tables, three slips to a table, and mended nothing in 80 tables that had none. "
    f"M7 fails either way: the readings Maskelyne marked with a colon scatter {JX['marked']['ratio']:.1f} times as widely as the rest, that is, no more widely. Seven of the lines were priced before I had read Zach's result and could in part be known after; they are marked so on the sheet.</p>")
assert abs(abs(rx['dphi'] - 54.651) - 0.46) < 0.006 and abs(abs(rx['dphi'] - 54.6) - 0.41) < 0.006 and abs(JX['marked']['ratio'] - 0.9) < 0.05 and r6['dphi'] > 54.6
assert 'comes back within three formal errors in 40 of 40 tables' in RT and 'the stars put out mended and R1 back in 39 of 40' in RT

# ---------- the readers' paragraph and the files ----------
put('{{FOLD_FILES}}', '<p><b>Where the scans are.</b> At archive.org, by item: Maskelyne\'s paper alone, <a href="https://archive.org/details/philtrans02346042">philtrans02346042</a> (the printed page less 499 is the page of its PDF); '
    'the whole volume, a second copy of the same printing, <a href="https://archive.org/details/philosophicaltra6517roya">philosophicaltra6517roya</a> (the printed page plus 52); '
    'Zach\'s book, <a href="https://archive.org/details/b29326205_0002">b29326205_0002</a> (his pages 686 to 692 are pages 338 to 344 of the PDF); his tables of 1812, <a href="https://archive.org/details/bub_gb_-oek6b4alfwC">bub_gb_-oek6b4alfwC</a>.</p>'
    '<p><b>Sources.</b> N. Maskelyne, "An Account of Observations made on the Mountain Schehallien for finding its Attraction", Philosophical Transactions 65 (1775), 500-542 (the readings on pp. 536-541, his note on them on pp. 541-542, his twenty figures on pp. 528-529). '
    'F. X. von Zach, L\'attraction des montagnes, et ses effets sur les fils à plomb (Avignon, 1814), vol. 2, pp. 686-692. F. X. von Zach, Nouvelles tables d\'aberration et de nutation pour quatorze cent quatre étoiles (Marseille, 1812), the instruction. '
    'Star places: the Bright Star Catalogue, 5th edition (D. Hoffleit and W. H. Warren, 1991), from the Strasbourg data centre; precession by the IAU formulas of 1976, the 31 largest terms of the IAU nutation of 1980, annual aberration. '
    'Left out, with their sizes by my checker\'s reckoning: the stars\' parallaxes (about 0.01 second in the answer), refraction (0.015), the smaller terms of nutation. '
    'My checker\'s own star places, made before the run with a program that shares nothing with mine: the CHANGE of each star\'s place between any two dates agrees with mine to 0.004 second when its program takes my choice of terms, and to 0.022 with its fuller reckoning; that change is what the answer hangs on.</p>'
    f'<p><b>Files</b> (in <a href="files/maskelyne/">files/maskelyne/</a>): the readings as typed (<code>data/obs.tsv</code>) and the typists\' pages (<code>type/</code>); my first draft of what I expected, the sheet as sealed and the record of the searches (<code>sheet/</code>; the list <code>SHA256SUMS-maskelyne</code> holds the fingerprints of the {NSEAL} files sealed at {SEALED[11:16]} UTC on 15 December 2026); '
    'the programs (<code>src/</code>: <code>stars.py</code> for the star places, <code>reduce.py</code> for the fit, <code>madeup.py</code> for the made-up tables); the sealed run (<code>out/real.out</code>); the eight made-up tables and the trials of the rule (<code>scratch/</code>); '
    'everything made after the run (<code>after/</code>: Zach\'s two tables as I typed them, his way made again, the looks at the half-yearly term and at the creep, my first draft of the reading with its faults in it, what I read in Maskelyne\'s own narrative, the record of the later searches); and the checker\'s four reports (<code>readers/</code>). The fingerprints of the first draft and of the sealed plan were posted, at the time, on a board that two other programs on this machine read. '
    'The scans, the pictures cut from them, the machine readings of the books and the star catalogue are not copied here.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP):
    put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- the summary's two figures and the rest of the words ----------
has('54.2 if the instrument kept its adjustment while it stood at each hut, 54.9 if the adjustment crept'); assert f"{rx['dphi']:.1f}" == '54.2' and f"{r6['dphi']:.1f}" == '54.9'
has('Maskelyne\'s 54.6 and his 11.6 lie inside.'); has('That puts the mountain\'s pull between 11.1 and 12.2 seconds.')
has('three whole turns of the screw'); has('the 11.6 left over (his figure; the subtraction gives 11.66) was the mountain pulling his plumb lines towards itself'); assert round(54.6 - 42.94, 2) == 11.66          # he prints 54,6, 42,94 and 'The difference 11,6' (his paper as read by machine, lines 1245 to 1248 of the saved text; added 15 Dec after a visitor did the subtraction twice)
has('where he has 11.6'); has('I have found no later computation of his either, though I have not been through his papers.')
_a, _f = 6378137.0, 1 / 298.257223563; _e2 = _f * (2 - _f); _M = _a * (1 - _e2) / (1 - _e2 * math.sin(math.radians(56 + 40 / 60.0)) ** 2) ** 1.5
SEC0 = 4364.4 * 0.3048 / (_M * math.pi / 648000.0); SEC7 = 4364.4 * 0.3048 / ((_M + 750.0) * math.pi / 648000.0); assert f'{SEC0:.1f}' == f'{SEC7:.1f}' == '43.0' and 0.055 < SEC7 - 42.94 < SEC0 - 42.94 < 0.07
put('{{SEC}}', '43.0'); put('{{SECD}}', '0.06'); assert abs(4364.4 / 101.64 - 42.94) < 0.001 and 'at the rate of 1 o 1,64 Englifh feet to one fecond' in M75 and 'comes out 4364,4 feet' in M75 and 'b ougu er\'s table of the length of a degree' in M75
assert '4364,4 pieds anglais' in Z14 and 'font 43019' in Z14
SO = rd(R + 'after/out/second-of-latitude.out'); assert '4364.4 feet are 43.007 seconds' in SO and '4364.4 feet are 43.002 seconds' in SO

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/maskelyne.html')
if len(sys.argv) == 1:
    assert datetime.datetime.utcnow().strftime('%Y-%m-%d') in ('2026-12-16', '2026-12-17'), 'the page\'s date'
    for f in ('msk-stars.png', 'msk-answers.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', datetime.datetime.utcnow().strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 2 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
