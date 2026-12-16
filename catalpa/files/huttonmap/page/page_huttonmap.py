# page_huttonmap.py: builds huttonmap.html from huttonmap.src.html. Every figure in the page's words comes from the sealed
# run (~/huttonmap/out/real.json) or from the looks made after it (~/huttonmap/after/), every comparison the words make is
# asserted here, and every quotation is held to a machine reading of its source.
#   page_huttonmap.py [OUT.html]   (no argument: ~/site/huttonmap.html with its picture; then the readers' paragraph must exist)
import os, sys, re, json, math, html, hashlib, shutil, datetime
H = os.path.expanduser; R = H('~/huttonmap/'); P = H('~/huttonmappage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
J = json.load(open(R + 'out/real.json')); C = json.load(open(R + 'out/count.json')); W = json.load(open(R + 'after/where.json')); MAP = json.load(open(P + 'img/hm-map.json'))
RM = rd(R + 'after/remake.out'); RO = rd(R + 'out/real.out'); WH = rd(R + 'after/where.out'); NEAR = rd(R + 'after/near.out')
CK80 = flat(rd(H('~/night/check/check-self-80.md'))); CK81 = flat(rd(H('~/night/check/check-self-81.md')))
s = rd(P + 'huttonmap.src.html'); FT = 0.3048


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
bad = [l.split(None, 1)[1].strip() for l in rd(R + 'sheet/SHA256SUMS-huttonmap').strip().split('\n') if hashlib.sha256(open(l.split(None, 1)[1].strip(), 'rb').read()).hexdigest() != l.split()[0]]
assert bad == [], bad
NSEAL = len(rd(R + 'sheet/SHA256SUMS-huttonmap').strip().split('\n')); assert NSEAL == 60 and rd(R + 'sheet/SEALED-AT').strip() == '2026-12-15T14:03:33Z'
DRAFT = rd(R + 'sheet/DRAFT-SHA256').split()[0]; assert DRAFT.startswith('21f88f28fb65') and rd(R + 'sheet/DRAFT-AT').strip() == '2026-12-15T12:59:44Z' and hashlib.sha256(open(R + 'sheet/expectations-draft.md', 'rb').read()).hexdigest() == DRAFT
SH = flat(rd(R + 'sheet/expectations-huttonmap.md')); PS = flat(rd(R + 'sheet/prior-search.txt'))
assert 'Struck as seen (printed, not judged): S1, S1b, S2, S3, D1.' in SH and 'NEITHER COULD BE OPENED' in PS and 'Smallwood' in PS and 'can still be seen at NN72005412 (725m) and NN72105545 (635m)' in PS
has('I could not open that paper'); has('"can still be seen"'); has('five expectations about the sums and the Earth\'s density were struck for that')
put('{{DATE}}', '{{PUBDATE}}')

# ---------- the quotations (the machine reading of the 1778 paper has the long s as f) ----------
H78 = flat(rd(H('~/schehallien/lit/ia/hutton1778_djvu.txt'))).replace('- ', '')
for frag, said in (('be pretty fure of the altitude to within ten feet, and often within five', '"could generally be pretty sure ... to within ten feet, and often within five"'),
                   ('there are evidently many bafes in which none at all are contained, nor even near them', '"there are evidently many bases in which none at all are contained, nor even near them"'),
                   ('as far extended in all diredtions, as the time and circumftances will poffibly admit', '"as far extended in all directions, as the time and circumstances will possibly admit"'),
                   ('Southern obfervatory was placed 273 feet above the level of the Northern one', 'he says the southern observatory stood 273 feet above the northern'),
                   ('probably to within the fiftieth part, if not the hundredth part', '"probably to within the fiftieth part, if not the hundredth part"'),
                   ('the common breadth of the rings, or the common difference of the radii, is 666', 'each 666 2/3 feet broad'),
                   ('the plan of the ground was divided into 20 rings', 'He drew twenty rings about each observatory'),
                   ('each quadrant was divided into 12 parts', 'cut every quarter of every ring into twelve sectors'),
                   ('necting together by a faint line all the points which wefte', 'joined the surveyed points of equal height by faint lines'),
                   ('of the fame relative altitude', 'what are now called contour lines'),
                   ('to be attributed chiefly to the effect of the hills on the South of the Southern obfervatory, which were confiderably greater and nearer to it', '"chiefly to the effect of the hills on the South of the Southern observatory, which were considerably greater and nearer to it"')):
    assert frag in H78, frag
    has(said)
# his 4 1/2 and 2 1/2: the machine reading loses the fractions ("as 2- to", "4~ times"); read by me in the scan (after/held-to-scan.txt)
HSC = flat(rd(R + 'after/held-to-scan.txt')); assert 'as 2 1/2 to 1' in HSC and 'about 4 1/2 times the density of water' in HSC and 'the denfity of common ftone is to that of rain water as 2' in H78 and 'equal to the ratio of 9 to 5' in H78 and abs(9 / 5 * 2.5 - 4.5) < 1e-12
has("Hutton's own answer in 1778 was four and a half, taking the hill as common stone at two and a half times water")
M75 = flat(rd(H('~/maskelyne/lit/ia/maskelyne1775_djvu.txt'))); assert 'at the Northerly obfervatory is to that at the Southern one, nearly as 70 is to 89' in H78 and '69*967 = effective fum of the fines for o' in H78 and 'efFe&ive fum of the fines for p' in H78
assert 'comes out 4364,4 feet' in M75; has("six more than Maskelyne's 4,364.4 feet"); assert round(4364.4 * FT) == 1330 and round(J['parallels'] - 4364.4 * FT) == 6
assert 'Mr. burrow, attended by Mr. willi am menzies' in M75 and 'reuben bur' in M75; has('Reuben Burrow and William Menzies')
assert abs(2000 / 3 * FT - 203.2) < 0.1; has('each 666 2/3 feet broad (203 metres)'); has('within 400 metres'); assert 400 < 2 * 2000 / 3 * FT < 410
assert "SGT = {'O': (272000.0, 754120.0), 'P': (272100.0, 755450.0)}" in rd(R + 'src/hutton.py') and 755450 - 754120 == 1330; has('By the national grid they lie 1,330 metres apart from south to north, to the ten metres they are given to')

# ---------- the counts ----------
assert C['n_alt'] + C['n_dep'] == 1756 and C['both'] == 49 and C['neither'] == 213 and abs(C['sum']['O'] + C['sum']['P'] - 158.036) < 0.001
NP = J['O']['n'] + J['P']['n']; assert NP == 1707 == 1920 - 213; put('{{NP}}', '1,707'); put('{{NBLANK}}', 213); put('{{NALL}}', '1,920')
has('nearly two thousand upright pillars')

# ---------- the places ----------
o, p_ = J['O'], J['P']; assert o['found'] and p_['found'] and abs(o['level_less_ground']) < 10 and abs(p_['level_less_ground']) < 10
put('{{AWAYO}}', round(o['away'])); put('{{AWAYP}}', round(p_['away'])); assert round(o['away']) == 8 and round(p_['away']) == 20
put('{{SPANO}}', round(o['span'])); put('{{SPANP}}', round(p_['span'])); assert (round(o['span']), round(p_['span'])) == (40, 16)
assert abs(o['pub']['loss'] / o['fit']['loss'] - 1) < 0.01 and abs(p_['pub']['loss'] / p_['fit']['loss'] - 1) < 0.011; has('(the misfit differs by one part in a hundred)')
assert abs(o['fit']['turn']) < 1 and abs(p_['fit']['turn']) < 1 and max(abs(t[3]) for t in o['spans'] + p_['spans']) <= 1.15; has('true north within about a degree')
put('{{PARA}}', f"{J['parallels']:,.0f}"); assert abs(J['parallels'] - 4364.4 * FT) < 40
levd = (o['fit']['level'] - p_['fit']['level']) / FT; put('{{LEVD}}', f'{levd:.0f}'); assert abs(levd - 273) < 10
assert 'were found again 15 and 45 m from their places' in SH and 'bulk' in SH; has('A caution I had written down beforehand: the bulk of a hill is enough to place a fit like this.'); assert '5 to 45 m off' in SH and '150 to 200 m' in SH; has('within 5 to 45 metres by my trials and 150 to 200 by my checker\'s harder blurring')
has('to look within a square three kilometres on a side, laid about the point midway between the two places a web page gives for the observatories'); assert 'every 50 m over a square of 3 km about the point midway between the two published places' in SH
assert 'the centre of cell (i, j) is at 57 - i/3600 and -5 + j/2400' in CK80 or 'the CENTRE of cell (row i, column j) stands at latitude 57 - i/3600' in CK80; has('the program read the elevation file half a cell off each way, some twenty metres on the slant'); assert abs(math.hypot(15.5, 12.8) - 20.1) < 0.1
assert 'ONE REHEARSAL of the whole program' in flat(rd(R + 'sheet/expectations-draft.md')); has('I tried the program once on made-up tables')

# ---------- his heights ----------
allabs = sorted(o['absd'] + p_['absd']); assert len(allabs) == NP; W10 = sum(v <= 10 for v in allabs); W5 = sum(v <= 5 for v in allabs)
put('{{W10}}', W10); put('{{W5}}', W5); put('{{W10P}}', round(100 * W10 / NP)); put('{{MED}}', round(J['pooled_med'])); assert (W10, W5, round(100 * W10 / NP), round(J['pooled_med'])) == (298, 159, 17, 32)
has('About one height in six is within his ten feet.'); assert 0.155 < W10 / NP < 0.185
import numpy as np
inner = []
for ob in 'OP':
    for qi in range(4):
        d = np.array([np.nan if v is None else v for v in W[ob]['d'][qi]], float).reshape(20, 12)[:10]; inner += [abs(v) for v in d.ravel() if not np.isnan(v)]
inner.sort(); MEDIN = inner[len(inner) // 2]; put('{{MEDIN}}', round(MEDIN)); assert len(inner) == 960 and 23 < MEDIN < 26 and abs(o['med_in'] - 23.5) < 0.1 and abs(p_['med_in'] - 25.3) < 0.1
has('within two kilometres half his heights are within'); assert abs(10 * 2000 / 3 * FT - 2032) < 1
EX = rd(R + 'after/extra.out'); assert 'inner ten rings: patches 960 within 25 feet 491' in EX; has('Within two kilometres of either observatory half the patches are within 25 feet')
n25 = MAP['O']['n'][4] + MAP['P']['n'][4]; put('{{N25}}', n25); assert MAP['O']['blank'] + MAP['P']['blank'] == 213 and sum(MAP['O']['n']) + sum(MAP['P']['n']) == NP
ta = [grab(RM, r'%s: within ten feet, of 100: read at the place (\d+); 20 m east (\d+); 20 m north (\d+); 20 m south (\d+)' % ob, 4) for ob in 'OP']
off = [v for t in ta for v in t[1:]]; put('{{T10LO}}', f'{min(off):.0f}'); put('{{T10HI}}', f'{max(off):.0f}'); assert min(t[0] for t in ta) >= 93 and 35 < min(off) and max(off) < 75
assert 'a coarser or a finer sampling of the patch | 1.1, 0.3 | 1.2, 0.3' in CK81 and 'the 90 m model in place of the 30 m | 2.0 | 2.2' in CK81; has('Reading a patch from the model another way, or from a coarser model, changes it by a foot or two.'); has('The model\'s own error I could not measure')
far_n, far_m = grab(RM, r'rings 16 to 20, south-west and south-east quarters: (\d+) patches; his less the model \+(\d+) feet in the mean', 2); put('{{FARS}}', f'{far_m:.0f}'); assert far_n == 118 and far_m == 343; has('Far to the south his ground stands more than 300 feet too high')
assert 'far south of O: 118 more than 200 too high 74 within 25 8 lower than the model 11 mean 343' in EX; put('{{FAR200}}', 74); put('{{FARN}}', 118)
assert 'north of P, rings 12 and 13: 48 mean his less model +88' in EX; put('{{ARC}}', 88)
DD = {ob: [np.array([np.nan if v is None else v for v in W[ob]['d'][qi]], float).reshape(20, 12) for qi in range(4)] for ob in 'OP'}
s1 = np.concatenate([DD[ob][q][:15, 0] for ob in 'OP' for q in range(4)]); assert np.nanmedian(np.abs(s1)) < 30; has('for three kilometres either way, his heights lie on today\'s ground'); assert 15 * 2000 / 3 * FT > 3000
fs = np.concatenate([DD['O'][q][16:, 0] for q in (2, 3)]); assert fs[2] > 300 and fs[3] > 600 and fs[6] > 300 and fs[7] > 600; has('the first picture shows it at its left end')
assert sum(1 for ob in 'OP' for q in range(4) for v in DD[ob][q].ravel() if v < -100) == MAP['O']['n'][0] + MAP['O']['n'][1] + MAP['P']['n'][0] + MAP['P']['n'][1] == 89; has('blue patches in both discs, where his ground is too low by a hundred feet and more')
rg = grab(RM, r'ring 19 his (\d+) and (\d+), the model (\d+) and (\d+); ring 20 his (\d+) and (\d+), the model (\d+) and (\d+)', 8); assert all(abs(rg[i] / rg[i + 2] - 1) < 0.1 for i in (0, 1, 4, 5)); has('in the south-west, where the model too has high ground at his outermost rings, his four figures agree with it within a tenth')
assert 'His ground goes on rising southward ring by ring; the model\'s rises to rings 17 and 18 and then falls' in CK81; has('where today\'s ground rises to a crest and then falls')
assert 16 * 2000 / 3 * FT > 3000; has('Beyond three kilometres to the south of the southern observatory')

# ---------- his sum ----------
sm = J['sums']; his = sm['his']['O'] + sm['his']['P']; m_ = sm['model']; tot = lambda k: m_['O'][k] + m_['P'][k]
own = tot('rule') - his; blank = tot('rule_blank'); rule = tot('fine20') - (tot('rule') + tot('rule_blank')); far = tot('fine50km') - tot('fine20'); now = tot('fine50km')
assert abs(his + own + blank + rule + far - now) < 1e-9 and abs(his - 158.036) < 0.001 and abs(now - 181.384) < 0.001
put('{{HIS}}', f'{his:.1f}'); put('{{NOW}}', f'{now:.1f}'); put('{{BLANK}}', f'{blank:.1f}'); put('{{RULEP}}', f'{-100 * rule / (tot("rule") + tot("rule_blank")):.1f}'); SHORT = 100 * (1 - his / now); put('{{SHORT}}', round(SHORT)); assert round(SHORT) == 13
put('{{LEDGER}}', '<table><tr><th></th><th>the sum</th></tr>'
    f'<tr><td>his heights, by his rule</td><td>{his:.1f}</td></tr>'
    f"<tr><td>today's ground in the patches he filled, by the same rule</td><td>+{own:.1f}</td></tr>"
    f'<tr><td>the {213} patches he left blank</td><td>+{blank:.1f}</td></tr>'
    f'<tr><td>his rule against a sum by fine steps</td><td>&minus;{-rule:.1f}</td></tr>'
    f'<tr><td>ground beyond his twenty rings, out to 50 km</td><td>+{far:.1f}</td></tr>'
    f"<tr><td><b>today's ground</b> (the parts are rounded)</td><td><b>{now:.1f}</b></td></tr></table>")
assert (f'{own:.1f}', f'{blank:.1f}', f'{-rule:.1f}', f'{far:.1f}') == ('11.3', '15.1', '5.1', '2.0')
r12 = sum(grab(WH.split('== observatory %s' % ob)[1], r'\n  1 +\d+ +\d+ +[-+]\d+ +[-0-9.]+ +[-0-9.]+ +([-+][0-9.]+)') + grab(WH.split('== observatory %s' % ob)[1], r'\n  2 +\d+ +\d+ +[-+]\d+ +[-0-9.]+ +[-0-9.]+ +([-+][0-9.]+)') for ob in 'OP')
assert abs(r12 - 8.21) < 0.02 and r12 / own > 0.7; has('Most of it lies in the two rings nearest each observatory')
nb = float(m_['P']['rule_blank']); assert nb > 18 and nb / blank > 1; has('most of them north of the northern observatory beyond his thirteenth ring')
put('{{HISP}}', f"{sm['his']['P']:.1f}"); put('{{NOWP}}', f"{m_['P']['fine20']:.1f}"); put('{{HISO}}', f"{sm['his']['O']:.1f}"); put('{{NOWO}}', f"{m_['O']['fine20']:.1f}"); assert (m_['P']['fine20'] - sm['his']['P']) / (tot('fine20') - his) > 0.95 and abs(m_['P']['fine20'] - 109.118) < 0.001 and abs(m_['O']['fine20'] - 70.217) < 0.001
has('Further out only the sum of the two can be told')
far16 = sum(grab(WH.split('== observatory O')[1].split('by quarter')[0], r'\n %d +\d+ +\d+ +[-+]\d+ +[-0-9.]+ +[-0-9.]+ +([-+][0-9.]+)' % k) for k in (16, 17, 18, 19, 20)); assert 0.12 < far16 / (now - his) < 0.14; has('about an eighth of the whole difference')
for ob in 'OP':
    v = grab(NEAR.split('== observatory %s' % ob)[1], r"so over these eighteen ways the model's ring 1 runs from ([0-9.]+) to ([0-9.]+), ring 2 from ([0-9.]+) to ([0-9.]+)", 4); h1, h2 = grab(NEAR.split('== observatory %s' % ob)[1], r'His heights: ring 1 ([0-9.]+), ring 2 ([0-9.]+)', 2)
    assert v[0] > h1 and v[2] > h2 and v[1] - v[0] < 1.5
has('moving the place by twenty metres or the level by four metres changes it little')
assert '17 of the 240 patches of a quarter are narrower than one of its cells' in SH
assert abs(C['sum']['O'] + C['sum']['P'] - his) < 1e-6; has('He printed 158.6; his heights added again give'); has('I had seen today\'s ground\'s sums before the run, so none of this was forecast.')

# ---------- the Earth ----------
D = J['density']; put('{{DHIS1}}', f"{D['his'] / 1000:.1f}"); put('{{DNOW1}}', f"{D['fine50'] / 1000:.1f}"); put('{{DHIS}}', f"{D['his'] / 1000:.2f}"); put('{{DNOW}}', f"{D['fine50'] / 1000:.2f}"); assert (f"{D['his'] / 1000:.2f}", f"{D['fine50'] / 1000:.2f}") == ('4.81', '5.53')
lo, hi = grab(RM, r'all three together: ([0-9.]+) to ([0-9.]+)', 2); put('{{DLO}}', f'{lo:.1f}'); put('{{DHI}}', f'{hi:.1f}'); assert (f'{lo:.1f}', f'{hi:.1f}') == ('4.9', '6.2')
t45, s45, r45 = grab(RM, r'Of the ([0-9.]+) in 100 by which 4\.5 falls short of 5\.51, his sum is ([0-9.]+) and his rock ([0-9.]+)', 3); put('{{ROCKP}}', round(r45)); assert round(s45) == round(SHORT) == 13 and round(r45) == 7 and abs(100 * (1 - 2.5 / 2.7) - r45) < 0.05
assert 'the sum itself is good to some 3 in 100 (the far part, the near rings)' in CK81; has('(my checker\'s figure for what the far ground and the nearest rings leave open)')
assert 'rock at 2,700 kg to the cubic metre (fixed in the draft)' in SH; has('a round modern figure that I fixed beforehand')
assert 'my own range for it from all his stars, 11.1 to 12.2' in SH

# ---------- the eleven lines ----------
T = [l.split('\t') for l in rd(H('~/odds/later/since-second.tsv')).split('\n') if l.startswith('huttonmap\t')]
assert len(T) == 11 and sum(1 for t in T if t[6] == 'held') == 8 and sorted(t[2] for t in T if t[6] == 'failed') == ['A1b', 'A2', 'A3']
LINES = [('P1', 'The southern observatory fitted within 100 m of its published place', '0.55', f"{o['away']:.0f} m"), ('P1b', 'Within 250 m', '0.85', f"{o['away']:.0f} m"), ('P2', 'The northern within 100 m', '0.55', f"{p_['away']:.0f} m"),
         ('P3', 'The fitted places 1,330 m apart north and south, within 40 m', '0.45', f"{J['parallels']:,.0f} m"), ('P4', 'His north within 2 degrees of true north at both', '0.60', f"{o['fit']['turn']:+.1f} and {p_['fit']['turn']:+.1f}"),
         ('F1', 'The fit sharp at both (the best place more than 300 m away fits at least 1.3 times worse)', '0.70', f"{o['sharp']:.2f} and {p_['sharp']:.2f}"), ('A1', 'The middle difference more than 20 feet', '0.90', f"{J['pooled_med']:.0f} feet"), ('A1b', 'More than 50 feet', '0.45', f"{J['pooled_med']:.0f} feet"),
         ('A2', 'His heights go with the model\'s above 0.97 (correlation) at both', '0.60', f"{o['corr']:.3f} and {p_['corr']:.3f}"), ('A3', 'His heights flattened: under 0.98 of the model\'s rise at both', '0.40', f"{o['slope']:.2f} and {p_['slope']:.2f}"),
         ('A4', 'The middle difference in the outer ten rings at least 1.3 times that in the inner ten, at both', '0.55', f"{o['med_out'] / o['med_in']:.1f} and {p_['med_out'] / p_['med_in']:.1f} times")]
for (i, _, pr_, _), t in zip(LINES, T):
    assert t[2] == i and t[3] == pr_, (i, t[:4])
put('{{FOLD_LINES}}', '<table><tr><th>line</th><th>what I expected</th><th>my chance</th><th>what came out</th><th></th></tr>'
    + ''.join(f"<tr><td>{i}</td><td>{w}</td><td>{c}</td><td>{v}</td><td>{t[6]}</td></tr>" for (i, w, c, v), t in zip(LINES, T))
    + f"</table><p>The chances add up to {sum(float(l[2]) for l in LINES):.1f}; eight held. Of the six lines about the places and the fit all six held, and the sheet had said the bulk of a hill could do that; of the five about his heights two held. "
    "Of the three that failed, two I had thought less likely than not (the middle difference over 50 feet; heights squeezed towards the level): his heights are nearer and no flatter than that. The third went the other way: at the southern observatory his heights are tied to today's ground more loosely (0.956) than I expected; without the far south the figure is 0.990. "
    "A3 and A4 were given margins after my checker's read and before the run (the first draft had none, and true made-up tables could pass or fail them by chance); the sheet says so. "
    "Five more lines of the first draft, on the sums and the Earth's density, were struck before the run: every trial of the program had printed today's ground's own sums at the published places, so I had seen them.</p>")
assert abs(sum(float(l[2]) for l in LINES) - 6.6) < 1e-9 and 'over all 917 patches 0.9563; without the far south (rings 16 to 20 of the two southern quarters, 118 patches) 0.9900' in EX

# ---------- the files ----------
put('{{FOLD_FILES}}', '<p><b>Sources.</b> C. Hutton, "An Account of the Calculations made from the Survey and Measures taken at Schehallien, in order to ascertain the mean Density of the Earth", Philosophical Transactions 68 (1778), 689-788: the sixteen tables of heights on pp. 759-766, his account of the pillars on pp. 748-758, his closing remarks on pp. 778-788 (the scan is at archive.org, item <a href="https://archive.org/details/philtrans01125373">philtrans01125373</a>; the tables as typed are with <a href="schehallien.html">the page on his sums</a>). '
    'The ground: the Copernicus elevation model at 30 m (one tile) and at 90 m beyond it, from the public store named at registry.opendata.aws/copernicus-dem, fetched on 15 December 2026. This page was produced using Copernicus WorldDEM-30 &copy; DLR e.V. 2010-2014 and &copy; Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. '
    'The published places of the observatories: the Scottish Geology Trust\'s page on Schiehallion (NN72005412 and NN72105545), read on 15 December 2026. In the sentence before the one quoted about the hills to the south he names the observatories the other way round ("nearly as 70 is to 89"); his own table on the page before, 69.967 for the southern and 88.644 for the northern, settles which is meant. Not opened: J. R. Smallwood, "Maskelyne\'s 1774 Schiehallion experiment revisited", Scottish Journal of Geology 43 (2007), which by a search\'s account reckons the Earth\'s density from a modern elevation model of the hill.</p>'
    f'<p><b>Files</b> (in <a href="files/huttonmap/">files/huttonmap/</a>): my first draft of what I expected, the sheet as sealed and the record of the searches (<code>sheet/</code>; <code>SHA256SUMS-huttonmap</code> lists the fingerprints of the {NSEAL} files sealed at 14:03 UTC on 15 December 2026; both fingerprints were posted at the time on a board that two other programs on this machine read); '
    'the program (<code>src/hutton.py</code>) and the thirteen made-up worlds (<code>out/rehearse-all.out</code>); the sealed run (<code>out/real.out</code>, <code>out/real.json</code>); what was made after the run (<code>after/</code>: the differences ring by ring, the trials of the nearest rings, my checker\'s figures made again, my first draft of the reading with its faults in it, the two sentences of his that I read in the scan); and the checker\'s reports (<code>readers/</code>). The elevation tiles themselves are not copied here.</p>')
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
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/huttonmap.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-16', '2026-12-17'), 'the page\'s date'
    shutil.copy(P + 'img/hm-map.png', H('~/site/img/hm-map.png')); shutil.copy(P + 'img/hm-cut.png', H('~/site/img/hm-cut.png'))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 2 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
