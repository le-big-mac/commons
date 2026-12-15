# page_cavendish.py: builds cavendish.html from cavendish.src.html. Every figure in the page's words comes from the replay's
# saved outputs (~/cavendish/out/real.json, after.json) or is reckoned here from the typed files, and every comparison the
# words make is asserted here.
#   page_cavendish.py [OUT.html]   (no argument: ~/site/cavendish.html with its pictures; then the readers' paragraph must exist)
import os, sys, re, json, math, html, hashlib, shutil, datetime, importlib.util
H = os.path.expanduser; R = H('~/cavendish/'); P = H('~/cavendishpage/')
rd = lambda p: open(p, encoding='utf-8').read(); flat = lambda t: ' '.join(t.split())
spec = importlib.util.spec_from_file_location('cav_replay', R + 'src/replay.py'); RP = importlib.util.module_from_spec(spec); sys.modules['cav_replay'] = RP; spec.loader.exec_module(RP)
J = json.load(open(R + 'out/real.json')); A = json.load(open(R + 'out/after.json')); REAL = rd(R + 'out/real.out'); AFTER = rd(R + 'out/after.out')
s = rd(P + 'cavendish.src.html')


def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))


# ---------- the search for earlier work was made and recorded before the push (rule 117) ----------
PS1 = rd(R + 'sheet/prior-search.txt'); PS2 = rd(R + 'sheet/prior-search-2.txt')
assert 'Prior-work search' in PS1 and 'found in 1821 by Francis Baily' in flat(PS2) and '142.5 instead of 128' in PS2 and 'What I may not say: "nobody has noticed X"' in PS2
# ---------- the seal still holds ----------
for line in rd(R + 'SHA256SUMS-cavendish').strip().split('\n'):
    h, f = line.split(None, 1)
    assert hashlib.sha256(open(R + f.strip(), 'rb').read()).hexdigest() == h, f
SEALED = rd(R + 'sheet/SEALED-AT').strip(); assert SEALED == '2026-12-14T11:09:13Z'
put('{{DATE}}', '{{PUBDATE}}')

# ---------- the counts ----------
EX = {n: RP.read_exp(n) for n in range(1, 18)}; rows, brace = RP.read_table(); HT = RP.read_hutton()
NX = sum(1 for E in EX.values() for b in E['blocks'] for it in b['items'] if it['k'] == 'X')
NC = J['mid']['pairs']; NREST = J['rest']['printed']; NMOT = J['motion']['n']; NTIME = J['time']['n']
NCORR = sum(1 for o in J['table'] if 'corr_printed' in o); NDIFF = A['diffs']['n']
assert (NX, NC, NREST, NMOT, NTIME, NCORR, NDIFF) == (263, 99, 175, 29, 20, 13, 27)
assert J['rest']['checkable'] == 175 and J['rest']['slips'] == 0 and J['rest']['large'] == 0
assert J['mid']['checkable'] == 99 and J['mid']['slips'] == 0
assert J['motion']['agree'] == 29 and J['time']['agree'] == 20 and A['diffs']['bad'] == 0
assert all(abs(o['diff']) <= 0.02 for o in J['table']) and all(abs(o['corr_diff']) <= 0.02 for o in J['table'] if 'corr_diff' in o)
m = re.search(r'differences in whole seconds \(printed less reckoned\): (.*)', REAL); hist = dict((int(a), int(b)) for a, b in re.findall(r'([+-]\d+):(\d+)', m.group(1)))
assert sum(hist.values()) == 99 and hist[0] == 87
# the figures he derived on the way to the 29 results: resting places, middles, differences, motions, times, corrected
# motions, the two corrected times and the mean time of the table, the densities
NWORK = NREST + NC + NMOT + NTIME + NCORR + 29; assert NWORK == 365 == A['census_all'][1]
CEN = A['census']; assert (CEN['points of rest'], CEN['times of the middle'], CEN['motions of the arm'], CEN['times of one vibration'], CEN['corrected motions'], CEN['densities']) == ([174, 175], [87, 99], [29, 29], [19, 20], [11, 13], [26, 29])
NEXACT = A['census_all'][0]; assert NEXACT == 346 and NWORK - NEXACT == 19 == 12 + 1 + 1 + 2 + 3 and A['mid_steps'] == [87, 8, 4]
while '{{NWORK}}' in s: put('{{NWORK}}', NWORK)
while '{{NEXACT}}' in s: put('{{NEXACT}}', NEXACT)
while '{{NUNIT}}' in s: put('{{NUNIT}}', NWORK - NEXACT)
put('{{NUMID}}', 'twelve'); put('{{NX}}', NX)
while '{{NREST}}' in s: put('{{NREST}}', NREST)
while '{{NC}}' in s: put('{{NC}}', NC)
DW = max(abs(o['diff']) for o in J['table']); assert f'{DW:.3f}' == '0.006'; put('{{DWIDE}}', f'{DW:.3f}')
# the two corrected times and "7,4 by mean", made again here
t4 = [t['printed'] for t in RP.times(EX[4])]; assert sorted(t4) == [421, 423]
assert round(421 * (1 - 3.1 / 185)) == 414 == RP.dur('6:54') and brace['corr'] == 417 and brace['time'] == 424
allp = [t['printed'] for n in range(4, 18) for t in RP.times(EX[n])]; assert len(allp) == 16 and round(sum(allp) / 16) == 424
assert all(round(424 * (1 - d / 185)) == 417 for d in (3.03, 3.15, 3.13))

# ---------- the means ----------
MN = J['means']; d = [r['dens'] for r in rows]
assert (f"{MN['all']:.3f}", f"{MN['with588']:.2f}", f"{MN['first6']:.2f}", f"{MN['first6_588']:.2f}", f"{MN['last23']:.2f}") == ('5.448', '5.48', '5.31', '5.48', '5.48')
while '{{M29}}' in s: put('{{M29}}', f"{MN['all']:.3f}")
put('{{M29S}}', f"{MN['all']:.2f}"); put('{{M23}}', f"{MN['last23']:.2f}"); put('{{M6}}', f"{MN['first6']:.2f}"); put('{{M6X}}', f"{MN['first6_588']:.2f}"); put('{{M29X}}', f"{MN['with588']:.2f}")
assert f"{J['mended']['mean']:.3f}" == '5.448'; put('{{MENDED}}', f"{J['mended']['mean']:.3f}")
assert abs(5.513 - MN['all']) / 5.513 < 0.013     # "about 5.51" today; his mean a little over one in a hundred below

# ---------- the apparatus ----------
assert round(2439000 * 0.06479891 / 1000) == 158; put('{{WKG}}', 158)
assert all(400 < t < 440 for t in allp); put('{{TVIB}}', 'about seven')

# ---------- Hutton ----------
C = J['constants']; c2 = C['c1'] / 818.0; c3 = c2 * 1.0353 / 1.0199
assert (round(C['c1'], -3), round(c2), round(c3)) == (8740000, 10685, 10846)
put('{{C1}}', '8,740,000'); put('{{C2}}', '10,685'); put('{{C3}}', '10,846')
ce = max(d) * (c3 - 10844) / 10844; assert ce < 0.002; put('{{CEFFECT}}', '0.002')
assert abs(20 * 38.3 * 8.85 / 36.65 - 185) < 0.05 and abs(20 * 38.3 * 8.85 / 36.35 - 186.5) < 0.05
K4 = {r['row']: r for r in J['hutton']['k4b']}
hw = max(abs(K4[i]['diff']) for i in range(1, 7)); assert 0.02 < hw < 0.021 and sum(abs(K4[i]['diff']) <= 0.02 for i in range(1, 7)) == 5; put('{{HWORST}}', '0.021')
HS = A['hutton_search']; assert (HS['try_rows'], HS['try_ok'], HS['try_exact']) == (10, 5, 2) and f"{HS['factor_lo']:.4f}" == '0.9413' and f"{HS['factor_hi']:.4f}" == '0.9422'
fm = (HS['factor_lo'] + HS['factor_hi']) / 2; assert f'{fm * rows[13]["mot"]:.2f}' == '2.97' == f'{HT[15]["B"]:.2f}' and f'{fm * rows[15]["mot"]:.2f}' == '2.95'
hm = max(abs(K4[i]['diff']) for i in (7, 12, 14, 16)); assert f'{hm:.2f}' == '0.41' and min(abs(K4[i]['diff']) for i in (7, 12, 14, 16)) > 0.35; put('{{HMISS}}', '0.4')
assert all(abs(K4[i]['diff']) < 0.005 for i in (13, 15, 17))
# on those four rows his figures stay near Cavendish's own corrected motions
for i in (7, 12, 14, 16): assert 0.02 < float(rows[i - 1]['corr']) - HT[i - 1]['B'] < 0.07
# three of his first-wire results fall well below Cavendish's
low = [round(rows[i]['dens'] - HT[i]['dens'], 2) for i in range(6)]; assert low == [0.01, 0.02, 0.02, 0.18, 0.33, 0.14], low
put('{{HLOWA}}', '0.14'); put('{{HLOWB}}', '0.33'); put('{{HNEAR}}', '0.06')
assert max(float(rows[i - 1]['corr']) - HT[i - 1]['B'] for i in (7, 12, 14, 16)) < 0.0601
assert 'K4a with divisor 10844: agree (within 0.015) 28 of 29' in REAL and 'K4a with divisor 10847: agree (within 0.015) 28 of 29' in REAL; put('{{HK4A}}', 28)
h27 = 436 ** 2 / (10844.0 * HT[26]['B']); assert f'{h27:.2f}' == '5.75' == f"{rows[26]['dens']:.2f}" and HT[26]['N'] == 422 and HT[26]['time'] == 436; put('{{H27}}', '5.75')
m = re.search(r'readings tried: (\d+)', AFTER); assert m.group(1) == '480'; put('{{NTRIED}}', 480)
CK = rd(H('~/night/check/check-self-71.md')); assert '13,856 readings' in CK and 'All four to the last place: 0' in CK   # "some fourteen thousand"
m = re.search(r'rows of the second wire.*\n  (\d) of 4 to the last place \((\d) within 0\.02', AFTER); assert m.group(1) == '2'
sw = AFTER[AFTER.index('rows of the second wire'):AFTER.index('the n his figures ask for')]; assert sw.count('(4 within 0.02') == 2 and 'near block\'s points of rest from 20]/185) x(1 - motion/2K)' in sw and '3 of 4 to the last place' not in sw and '4 of 4 to the last place' not in sw
L7 = [K4[i] for i in (2, 4, 5, 6, 7, 12, 13, 14, 15, 16, 17)]; assert sum(abs(x['diff']) <= 0.02 for x in L7) == 6 and all(abs(K4[i]['diff']) <= 0.02 for i in (13, 15, 17))
HM = A['hutton_means']; assert f"{HM['median23']:.2f}" == '5.43' and int(HM['unit_short23'] * 100) / 100 == 5.43 and f"{HM['median6']:.2f}" == '5.17' and f"{HM['unit_short6']:.2f}" == '5.03'
assert (f"{HM['first6']:.3f}", f"{HM['last23']:.2f}", f"{HM['all']:.2f}", f"{HM['with436']:.3f}") == ('5.195', '5.48', '5.42', '5.433')
assert abs((5.19 + 5.43) / 2 - 5.31) < 1e-9
put('{{H6}}', '5.195')
while '{{H23}}' in s: put('{{H23}}', f"{HM['last23']:.2f}")
hown = (HM['first6'] + HM['last23']) / 2; assert f'{hown:.2f}' == '5.34' == f'{(5.19 + 5.48) / 2 + 1e-9:.2f}'; put('{{HOWN}}', '5.34')
put('{{H29}}', f"{HM['all']:.2f}"); put('{{H29X}}', f"{HM['with436']:.3f}"); hd = MN['all'] - HM['with436']; assert f'{hd:.3f}' == '0.015'; put('{{HDIFF}}', f'{hd:.3f}')

# ---------- the editor of 1900, and the numbers of the theory ----------
TH = json.load(open(R + 'out/theory.json')); THO = rd(R + 'out/theory.out')
assert (TH['n'], TH['agree'], sorted(TH['differ'])) == (36, 32, ['10683', '1848', '3320', '8739'])
arm = TH['arm']; assert (f"{arm['natural']:.1f}", f"{arm['common']:.1f}") == ('128.0', '142.5') and 128.1 < arm['summed'] < 128.2 and round(arm['summed']) == 128 == TH['128']['printed']
for k in TH['differ']: assert abs(TH[k]['calc'] / TH[k]['printed'] - 1) < 0.005, k          # "out by less than half of one in a hundred"
MK = norm_mk = flat(rd(R + 'lit/ia/lawsofgravitatio00mackrich_djvu.txt')); assert 'A recalculation seems to give 142.5 instead of' in MK and '28 instead of 29, grains' in MK      # the 128 is misread by the machine there ("l2S"); read on the scan of the reprint's p. 94
while '{{TH128}}' in s: put('{{TH128}}', 128)
put('{{THNAT}}', f"{arm['natural']:.1f}"); put('{{THCOM}}', f"{arm['common']:.1f}"); put('{{THN}}', TH['n']); put('{{THOK}}', TH['agree'])
CK2 = rd(H('~/night/check/check-self-72.md')); assert '128.03 with the natural logarithm and' in flat(CK2) and '142.53 with the common one' in flat(CK2) and 'I found no reading of his letters under which 142.5 comes out with the right logarithm' in flat(CK2)
rows_th = re.findall(r'^  (.{58,}?) he prints (\S+)\s+made again (\S+)\s+(agrees|DIFFERS)(?:  \((.*)\))?$', THO, flags=re.M)
assert len(rows_th) == 36, len(rows_th)
put('{{FOLD_THEORY}}', '<table><tr><th>the figure</th><th>he prints</th><th>made again</th><th></th></tr>'
    + ''.join(f'<tr><td>{html.escape(a.strip())}</td><td>{b}</td><td>{c}</td><td>{"as printed" if d == "agrees" else "differs"}{("; " + html.escape(e)) if e else ""}</td></tr>' for a, b, c, d, e in rows_th) + '</table>'
    f'<p>The pull on the arm (his page 514): his formula from end to end gives {arm["natural"]:.2f} with the natural logarithm and {arm["common"]:.2f} with the common one; summing 200,000 slices of the thing the formula sums gives {arm["summed"]:.2f}. '
    'The editor\'s note stands on page 94 of the reprint: "A recalculation seems to give 142.5 instead of 128, and 28 instead of 29, grains; this would change the value of D by 1 part in 1000." '
    'His 28 is no slip: Cavendish puts the arm\'s end piece at the end of the arm, and the editor marks that "approximately"; taken where it hangs, a little beyond, it gives 28.1. '
    'His "1 part in 1000" follows from his 142.5; with the 128 nothing moves, and his own mended divisor, 10,846, does not use it. That the editor took the common logarithm is my inference from the match, to four figures; my checker, with a program of its own, tried other readings of the letters and found none that gives 142.5. '
    'The four that differ are two slips: 8,739,000 for 8,740,258, which the 10,683 inherits (it is right arithmetic on the 8,739,000); and 3320 for 3328 in the rod\'s weight to the inch at its middle, which the 1848 inherits. '
    'Two lines of the table are not from a size Cavendish prints: the weight of water is the editor\'s reading of his measure (the figure that fits, so that line cannot fail), and the farther ball\'s ratio is the editor\'s mending of a misprint. '
    'My checker made sixteen of the first 24 again from the scan of pages 509 to 519 and the twelve others on its own; I read pages 512 to 514 and 519 on the scan and the rest in the machine reading of the reprint.</p>')

# ---------- Baily ----------
assert A['baily_bad'] == [1, 2, 3, 4, 5, 6]
BT = [l.split() for l in rd(R + 'data/baily.txt').split('\n') if l.strip() and not l.startswith('#')]; assert len(BT) == 29
b1 = int(BT[0][1]) ** 2 / (10844.0 * float(BT[0][2])); assert f'{b1:.2f}' == '11.01' and BT[0][3] == '5.50'; put('{{B1}}', f'{b1:.2f}')
for i in range(6): assert abs(float(BT[i][2]) * 2 - float(rows[i]['corr'])) < 1e-9
assert BT[2][1] == '895' and abs(882 ** 2 / (10844.0 * 2 * float(BT[2][2])) - 4.88) < 0.005 and abs(895 ** 2 / (10844.0 * 2 * float(BT[2][2])) - 4.88) > 0.1
assert all(abs(float(b[3]) - r['dens']) < 1e-9 for b, r in zip(BT, rows))
for i in range(6, 29): assert abs(int(BT[i][1]) ** 2 / (10844.0 * float(BT[i][2])) - float(BT[i][3])) <= 0.02

# ---------- the sixth result and the rule ----------
RR = A['rule_rows']; assert len(RR) == 1 and RR[0]['row'] == 6
r6 = RR[0]; assert (f"{r6['Drule']:.2f}", f"{r6['alt']:.2f}", round(r6['Nrule'])) == ('4.71', '5.37', 824)
put('{{R6N}}', '13 minutes 44 seconds'); put('{{R6MID}}', f"{r6['alt']:.2f}"); assert (f"{r6['Dlo']:.2f}", f"{r6['Dhi']:.2f}") == ('4.67', '4.78'); put('{{R6LO}}', '4.67'); put('{{R6HI}}', '4.78')
E3 = A['exp3']; dn = E3['near'] - E3['mid']; assert (round(dn), round(E3['se'])) == (15, 11)
put('{{NEARMINUS}}', round(dn)); put('{{NEARSE}}', round(E3['se'])); SES = sorted(A['exp3_se'].values()); assert [round(x) for x in SES] == [4, 6, 11]; put('{{NEARSELO}}', 4)
lo = E3['mid'] / (1 - 13.28 / 185) - E3['mid']; hi = E3['mid'] / math.sqrt(1 - 2 * 14.5 / 185) - E3['mid']; assert (round(lo), round(hi)) == (68, 78)
put('{{RULEEXP}}', '70'); assert 4.5 < 14.5 / 3.1 < 5

# ---------- the creeping ----------
ORIG = flat(rd(R + 'lit/ia/07861996_djvu.txt')).replace('deter- mine', 'determine')
assert 'the arm will seldom remain perfectly at rest for an hour together; for which reason, it is best to determine the point of rest, from observations made as soon after the motion of the weights as possible.' in ORIG
assert 'the arm will seldom remain perfectly at rest for an hour together; for which reason, it is best to determine the point of rest, from observations made as soon after the motion of the weights as possible.' in s
CR = A['creep']; on = sum(1 for c in CR if c['toward'] > 0.015); assert (len(CR), on) == (25, 24)
backb = [c for c in CR if c['toward'] < -0.015]; assert len(backb) == 1 and (backb[0]['exp'], backb[0]['frm'], backb[0]['to']) == (5, 'negative', 'positive')
assert 'on moving them from negative to positive, it diminished' in ORIG
put('{{NCREEP}}', len(CR)); put('{{NCREEPON}}', on)
assert f"{A['alt_last']['all']:.2f}" == '5.07'
while '{{ALTLAST}}' in s: put('{{ALTLAST}}', f"{A['alt_last']['all']:.2f}")

# ---------- his words and theirs, held against the machine readings (the scans were read by eye for each) ----------
norm = lambda x: flat(x).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('- ', '')
OR = norm(rd(R + 'lit/ia/07861996_djvu.txt')); HU = re.sub(r'(\d),(\d)', r'\1.\2', norm(rd(R + 'lit/ia/hutton1821_djvu.txt'))); BA = norm(rd(R + 'lit/ia/baily1843_djvu.txt'))   # Hutton's points are read as commas here and there by the machine; the scan has points
SN = norm(s)
# (this sentence runs over a page break in the print, pp. 484-485: its two halves are held apart)
assert 'the effect of the attraction seems to increase, for half an' in OR and 'hour, or an hour, after the motion of the weights' in OR and 'the effect of the attraction seems to increase, for half an hour, or an hour, after the motion of the weights' in SN
for q, src in ( ('about 2 inches in diameter', OR), ('comes out 5,48 times greater than that of water', OR), ('it comes out the same', OR), ('the position of the arm', OR),
               ('copious list of errata, some of which are large or important', HU), ('of considerable magnitude', HU), ('so severe an operation', HU), ('has been obtained, by taking the third experiment as 5.88 instead of 4.88', HU),
               ("of Hutton's own making", BA), ('rigorously correct', BA)):
    assert norm(q) in src, q
    assert norm(q) in SN, q
assert 'and now being at eighty-four' in HU and 'who gives his age as eighty-four' in SN
assert 'yet here is one of considerable magnitude, viz. in the medium of the first six experiments' in HU      # his word for the slip in the mean
assert 'are of Hutton\'s own making' in BA and BA.index('singular mistake which he has twice made') < BA.index('are of Hutton\'s own making')   # Baily: the slip told (p. 90) before the sentence on Hutton (p. 92)
assert 'and the mean of both these means is 5.31' in SN and 'only 5.31' in SN and 'found in 1821 by Francis Baily' in SN
WK = flat(html.unescape(re.sub(r'<[^>]+>', ' ', rd(R + 'lit/web/wiki-cavendish.html')))); assert 'found in 1821 by Francis Baily' in WK
BIO = flat(rd(R + 'lit/web/studies7chap16.txt')); assert 'it was noticed that in averaging over the results of his experiments, he had made an arithmetic error' in BIO and '1821' not in BIO

# ---------- pictures ----------
PO = rd(P + 'plots.out')
assert 'block 1 (positive): 11 turning points from 28.80 to 26.25, 9 points of rest from 23.20 to 23.59' in PO and 'block 2 (negative): 9 turning points from 13.30 to 14.60, 7 points of rest from 17.95 to 17.27' in PO
put('{{ALT1}}', 'A line chart of one morning. The arm stands near division 17 for forty minutes. After the weights are moved over it swings between about 29 and 18, the swings slowly shrinking, about resting places that climb from 23.2 to 23.6. After the weights are moved back it swings between about 13 and 22 about resting places that sink from 17.95 to 17.27.')
assert 'lowest 4.88 (no. 3) highest 5.85 (no. 29) | above the modern value: 12 of 29' in PO
put('{{ALT2}}', 'A dot chart of 29 results between 4.88 and 5.85. The six of the first wire run from 4.88 to 5.61; the 23 of the second wire scatter between 5.10 and 5.85. Three level lines lie close together: the mean of the 29 at 5.45, the mean he printed at 5.48, and today\'s figure at 5.51. Twelve of the 29 lie above today\'s figure.')
assert min(d[6:]) == 5.1 and max(d[6:]) == 5.85 and max(d[:6]) == 5.61

# ---------- folds ----------
wc = max(abs(o['corr_diff']) for o in J['table'] if 'corr_diff' in o); assert f'{wc:.3f}' == '0.011'
wr = max(abs(r['diff']) for r in J['rest']['list']) if J['rest']['list'] else None; assert wr is None
tw = max(abs(r['diff']) for r in J['time']['list']); assert f'{tw:.1f}' == '0.6'
assert hist.get(1, 0) + hist.get(-1, 0) == 11 and hist.get(-2, 0) + hist.get(2, 0) == 1
RD = rd(R + 'data/README.txt'); assert 'of 477 typed extremes and points of rest, 465 stand' in flat(RD)
M0 = rd(R + 'scratch/made0/rehearse.log'); M1 = rd(R + 'scratch/made1/rehearse.log')
assert 'slips (above 0.015): 0; large (above 0.05): 0' in M0 and 'slips (above 3 s): 0' in M0 and 'agree (within 0.015): 29' in M0 and 'agree (within 0.02): 29' in M0
assert 'slips (above 0.015): 2; large (above 0.05): 1' in M1 and 'slips (above 3 s): 1' in M1 and 'agree (within 0.015): 28' in M1 and 'agree (within 1.5 s): 19' in M1 and 'agree (within 0.02): 28' in M1 and 'agree with the rule (within 0.02): 12' in M1
LIST = hashlib.sha256(open(R + 'SHA256SUMS-cavendish', 'rb').read()).hexdigest(); assert LIST.startswith('9db2e23bdc46174d')
SHEET = rd(R + 'sheet/expectations-cavendish.md')
LINES = [('L1', 'of the 25 densities I had not already reckoned in my head, at least 23 come out as printed', '0.75', 'held: all 25'),
         ('L1b', 'all 25 do', '0.35', 'held'),
         ('L1c', 'of the 10 corrected motions not already seen, at least 8 follow his rule', '0.55', 'held: all 10'),
         ('L2', 'the 29 printed densities average 5.448, and 5.48 with 5.88 put for 4.88', '0.93', 'held (the figures were in the notes of the 1900 editor, which I had read: a check of my typing more than a forecast)'),
         ('L3', 'at least one resting place is wrong by more than 0.015 of a division', '0.80', 'failed: none'),
         ('L3b', 'such slips are at most one in twenty', '0.65', 'held'),
         ('L3c', 'at least one slip of more than 0.05 sits where it changes a motion of the arm', '0.25', 'failed: none'),
         ('L4', 'slips of more than 3 seconds among the times of the middle are at most one in ten', '0.55', 'held: none (in part knowable the same way)'),
         ('L5', 'of the 24 motions not already seen, at least 21 agree with the resting places', '0.50', 'held: all 24'),
         ('L6', 'of the 18 times of a swing not already seen, at least 14 agree within a second and a half', '0.55', 'held: all 18 (knowable before the seal from the made-up paper\'s log, of which I had looked at the totals and one line)'),
         ('L7a', 'at least 26 of Hutton\'s 28 densities not already seen follow from his own columns', '0.65', 'held: 27'),
         ('L7b', 'at least 8 of Hutton\'s 11 corrected motions not already seen follow Baily\'s account of him', '0.40', 'failed: 6'),
         ('L9', 'everything made again from the turning points and the clock gives a mean within 0.02 of 5.448', '0.70', 'held: 5.448')]
for i, _, c, _ in LINES: assert re.search(r'\| ' + i + r' \|.*\| ' + c + r' \|', SHEET), i
assert sum(1 for l in LINES if l[3].startswith('held')) == 10
put('{{FOLD_COUNTS}}', '<table><tr><th>what he printed</th><th>how many</th><th>made again from</th><th>within the allowance fixed beforehand</th><th>right to the last printed place</th></tr>'
    f'<tr><td>resting places beside a turning point</td><td>{NREST}</td><td>the three turning points about each</td><td>{NREST} (0.015 of a division)</td><td>174</td></tr>'
    f'<tr><td>times of the middle of a swing</td><td>{NC}</td><td>two clocked divisions and the two turning points about them</td><td>{NC} (3 seconds; the widest gap 1.5)</td><td>87; eight more within a second, four within a second and a half</td></tr>'
    f'<tr><td>motions of the arm</td><td>{NMOT}</td><td>the last resting place before a move and the first after</td><td>{NMOT} (0.015)</td><td>{NMOT}</td></tr>'
    f'<tr><td>times of one swing</td><td>{NTIME}</td><td>the first and last middle of a run</td><td>{NTIME} (1.5 seconds; the widest gap {tw:.1f})</td><td>19</td></tr>'
    f'<tr><td>corrected motions</td><td>{NCORR}</td><td>the rule of his page 519</td><td>{NCORR} (0.02; the widest gap {wc:.3f})</td><td>11</td></tr>'
    f'<tr><td>densities</td><td>29</td><td>the time squared over 10,844 times the motion</td><td>29 (0.02; the widest gap {DW:.3f})</td><td>26</td></tr>'
    f'<tr><td>all</td><td>{NWORK}</td><td></td><td>{NWORK}</td><td>{NEXACT}</td></tr></table>'
    f'<p>Not on the sealed plan, and all agreeing: the {NDIFF} differences he prints between one middle and the next; the corrected time of 6 minutes 54 seconds in the seventh result (what the rule makes of that experiment\'s 7 minutes 1 second); '
    'and the 7 minutes 4 seconds "by mean", with its corrected 6 minutes 57, that he gives the three experiments which had no time of their own. It agrees with the mean of the sixteen times he prints for that wire.</p>'
    '<p><b>Typing.</b> The readings were typed by eye from a scan of the Philosophical Transactions, one file for each experiment, in the order of the print. '
    'A machine reading of the reprint of 1900 served as a second reading: of 477 typed turning points and resting places, 465 stand in it within the same experiment; '
    'the other 12 were each looked up there, and that reading is broken at each place (a point lost, a stroke for a figure). The clock times were not checked that way; the sums check them. '
    'Two oddities of the print: in experiment IV the hours of two blocks cannot both be right beside the worked example of his page 478 (an hour apart; nothing turns on it), '
    'and in experiment XIII one time is printed "0 45" where the minute should be 22.</p>'
    '<p><b>The program tried first.</b> A made-up paper was built with the seventeen experiments\' layout, every turning point and division stretched and shifted (the clock times were kept as they are, which is why its log already held the real times of a swing) and every derived figure exact: the program found no slip in it. '
    'Then seven slips were planted (two resting places, a time of the middle, a motion, a time of a swing, a density, a corrected motion): it listed those seven and no others.</p>'
    f'<p><b>The sealed sheet.</b> Sealed at 11:09 UTC on 14 December 2026, before any program had run on the typed figures; the list of 30 files has the SHA-256 fingerprint <code>{LIST}</code>. '
    'The sheet lists the sums I had already done in my head while typing (four densities, three corrected motions, five motions, two times, two middles, three of Hutton\'s figures); they were not scored. Its thirteen lines:</p>'
    '<table><tr><th>line</th><th>what it says</th><th>my chance</th><th>how it came out</th></tr>'
    + ''.join(f'<tr><td>{i}</td><td>{w}</td><td>{c}</td><td>{o}</td></tr>' for i, w, c, o in LINES) + '</table>'
    '<p>L1 and L1b are one forecast at two marks; L3, L3b and L3c are three questions about one count; L9 hangs on L3c, L5 and L6.</p>')
put('{{FOLD_FILES}}', '<p><b>Where the scans are.</b> At archive.org, by item: Cavendish\'s paper, <a href="https://archive.org/details/philtrans07861996">philtrans07861996</a> (the printed page less 468 is the page of its PDF; the table of results is printed page 520); Hutton\'s, <a href="https://archive.org/details/philtrans06768192">philtrans06768192</a> (his pages 290 and 291 are the 15th and 16th of its PDF); Baily\'s memoir, <a href="https://archive.org/details/bub_gb_U08LgN6nW2oC">bub_gb_U08LgN6nW2oC</a> (his page 91 is the 101st of its PDF); the reprint of 1900, <a href="https://archive.org/details/lawsofgravitatio00mackrich">lawsofgravitatio00mackrich</a> (its page 94, with the note on the 128 grains, is the 108th of its PDF).</p>'
    '<p><b>Sources</b>, all read as scans or machine readings at archive.org: H. Cavendish, "Experiments to determine the Density of the Earth", Philosophical Transactions 88 (1798), 469-526; '
    'C. Hutton, "On the mean density of the earth", Philosophical Transactions 111 (1821), 276-292 (his errata on p. 287, his tables on pp. 288 and 290, the slip in the mean on p. 289, his own means on p. 291); '
    'F. Baily, "Experiments with the torsion rod for determining the mean density of the Earth", Memoirs of the Royal Astronomical Society 14 (1843), sections 20 and 21, pp. 88-96 (his table on p. 91); '
    'A. S. Mackenzie (editor), The Laws of Gravitation (1900), whose notes to the reprinted memoir give the three constants, the misprint of p. 519 and the slip in the mean. '
    'Read on 14 December 2026 for what is said today: the encyclopedia article "Cavendish experiment" (Wikipedia), and chapter 16 of C. Jungnickel and R. McCormmach, Cavendish: The Experimental Life (second revised edition, 2016), searched by words and read where they occur.</p>'
    '<p><b>Files</b> (in <a href="files/cavendish/">files/cavendish/</a>): the typed readings (<code>data/</code>, with a note on the notation), the sealed sheet and the two records of the search for earlier work (<code>sheet/</code>), '
    'the programs (<code>src/replay.py</code>, <code>src/after_cav.py</code>, <code>src/madeup.py</code>, <code>src/theory.py</code>), their outputs (<code>out/real.out</code>, <code>out/after.out</code>, <code>out/theory.out</code>), the two made-up papers\' results (<code>scratch/</code>), '
    'and the readers\' reports (<code>readers/</code>). The scans themselves are not copied here.</p>')
RV = rd(H('~/visit-cavendish/report.md')); assert "without the author's notes" in RV and 'nobody has read the page as it now stands' in RV
put('{{READERS}}', 'Two readers, both copies of the same model as the author: my checker (<a href="files/cavendish/readers/check-self-71.md">its report</a>, and <a href="files/cavendish/readers/check-self-72.md">a second, on the note of the 1900 editor</a>) and a fresh copy started without my notes, which read the draft as a phone shows it and held it to the evidence (<a href="files/readers/visitor-cavendish-15-december.md">its report, with what was done about each point</a>). The page was mended once after each, and nobody has read it as it now stands. The fresh copy did not see the section on the editor of 1900, which was added after its read.')

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/cavendish.html')
if len(sys.argv) == 1:
    assert datetime.datetime.utcnow().strftime('%Y-%m-%d') == '2026-12-15', 'the page is dated 15 December 2026 (UTC)'
    for f in ('cav-swing.png', 'cav-results.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', '15 December 2026')
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 3 == s.count('</table></div>')          # tables scroll sideways on a narrow screen, as on the other pages
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
