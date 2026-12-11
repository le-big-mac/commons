# page_neptune.py: builds neptune.html from neptune.src.html. Every figure in the page's words is held against an
# output line of the study (assertions below); the folded tables are made from the runs' tables.
#   page_neptune.py [OUT.html]     (no argument: ~/site/neptune.html with its two pictures, and then the readers'
#                                   paragraph must exist)
# It reads the study's outputs (~/neptune/out), the sealed sheet, the checker's three reports and one line of the
# text of Adams's memoir (the last two are not all in the published folder).
import os, re, sys, math, html, shutil
import numpy as np
H = os.path.expanduser; N = H('~/neptune/'); P = H('~/neptunepage/')
sys.path.insert(0, N + 'src'); import marks
rd = lambda p: open(p, encoding='utf-8').read()
MARKS, AFTER, THEIRS, AW, AWT, DIAG, JPL, EF = (rd(N + 'out/' + f) for f in ('real-marks.out', 'after.out', 'theirs.out', 'adams_watch.out', 'adams_weights.out', 'real-diag.out', 't_jpl.out', 'efree.out'))
SHEET = rd(N + 'sheet/expectations-neptune.md'); ck = lambda f: ' '.join(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/' + f))).split())
CK24, CK25, CK26 = ck('check-self-24.md'), ck('check-self-25.md'), ck('check-self-26.md')
s = rd(P + 'neptune.src.html')
def put(tag, val):
    global s
    assert tag in s, tag; s = s.replace(tag, str(val))
def has(text, *needles):
    for n in needles: assert n in text, n
def said(*phrases):                      # the page's own words must still be there when a figure behind them is checked
    for p in phrases: assert p in s, p

HI, FW, BK = marks.read(N + 'out/real-hist.tsv'), marks.read(N + 'out/real-fwd.tsv'), marks.read(N + 'out/real-back.tsv')
EH, EFW, EBK = (marks.read(N + f'out/efree-{k}.tsv') for k in ('hist', 'fwd', 'back'))
cell = lambda tab, lab, sh, fam: marks.summ(tab[(lab, float(sh), fam)], fam)
m36, m37, mlv, mte, mtc, mbo, mfr = (cell(HI, 'main', 0, f) for f in ('lv36', 'ad37', 'lv', 'truee', 'truec', 'bode', 'free'))
FS, BS = range(0, 171, 5), range(-170, 0, 5)

# ---- the box and the locked results ----
has(MARKS, 'H1: FAILED. lv36, the watch of 1845: found in 82 of 400 draws, 0.205', 'Without noise the answer is -6.99 degrees off; the middle of the draws -7.50, spread 3.08',
    'O1: HELD. lv36 without noise is -6.99 degrees off', 'H2: HELD. lv36: beyond 30 degrees (or the fit failed) in 0.000 of draws', 'H3: HELD. bode: middle size of off 26.8 degrees',
    'D1: HELD. lv36: the middle size of off is 9.0 degrees at the middle setting with a passing inside the watch, 25.2 at the middle setting without',
    'B1: HELD. lv36: the middle size of off is 9.7 degrees at the middle setting with a passing inside the watch, 27.2 at the middle setting without',
    'PO1: HELD. settings without a passing inside the watch: mean hit of truec 0.950, of w36c 0.000', 'PO2: FAILED. settings without a passing inside the watch: mean hit of truee 0.217, of lv36 0.111',
    'PO3: FAILED. settings without a passing inside the watch: mean hit of truer 0.141, of lv 0.122', 'lines: H1 failed; O1 held; S1 held; H2 held; H3 held; PH2 held; PH3 held; D1 held; D2 held; PO1 held; PO2 failed; PO3 failed; B1 held')
res = dict(x.split(' ') for x in [l for l in MARKS.splitlines() if l.startswith('lines: ')][0][7:].split('; '))
status = {}
for l in SHEET.splitlines():
    p = [x.strip() for x in l.split('|')]
    if len(p) >= 6 and p[1] in res: status[p[1]] = p[4]
assert len(status) == 13
blind = [k for k, v in status.items() if v.startswith('open')]; assert sorted(blind) == ['B1', 'O1', 'PH3', 'PO1', 'PO2', 'PO3']
assert sum(res[k] == 'held' for k in blind) == 4 and sum(res[k] == 'failed' for k in blind) == 2 and sum(v == 'held' for v in res.values()) == 10
said('the best-fitting orbit puts the planet 7.0 degrees behind where it was', 'Run 400 times with made-up errors', 'my mark for "found", in 82', 'ten held and three failed, and of the six that were truly blind, four held and two failed',
     'miss by about 25 degrees', 'The belief about the distance cost seven degrees',
     '9.0 degrees off in the middle of the tries; from the others, 25.2', 'the two figures are 9.7 and 27.2', '82 of 400 within five degrees of the planet, none more than 30 degrees off', 'is 27 degrees off',
     'in 95 tries of 100 (never fewer than 84 from any one starting year) and the second in none', 'in 22 tries of 100 against 11', 'in 14 against 12', 'I had given them chances of 0.50 and 0.30')
assert (m36['k5'], m36['n'], round(m37['hit'] * 400), round(mte['hit'] * 400), mtc['k5'], m36['kfar']) == (82, 400, 49, 355, 400, 0) and f"{m37['nn_off']:.2f}" == '-7.66'
said('the answer is 7.7 degrees behind, and 49 tries of 400 are within five', '355 tries of 400 are within five degrees', 'A circle at the true distance never misses', '(355 tries of 400 against 82)')
has(SHEET, '| PO2 | the same for truee less lv36 | 0.40, 0.50 | open |', '| PO3 | the same for truer less lv | 0.30, 0.30 | open |')
has(rd(N + 'out/adams_sizes.out'), 'early sightings: 8, years 1712 to 1771; root mean square of the leftovers 6.20 arcsec', 'three-year places: 21, years 1780 to 1840; root mean square of the leftovers 1.24 arcsec',
    'leftovers after a fit of 8 unknowns to 29 equations run smaller than the errors', 'the plan takes 7 and 1.5')
said('eight sightings from before 1781, and twenty-one figures for 1780 to 1840', '7 seconds of arc on an early sighting and 1.5 on a three-year figure', 'as a fit with eight unknowns calls for')
# the lean about the distance, and the circles
has(AFTER, 'the fitted distance is under 33 au in 0.67 of drawings', 'per drawing: middle +0.34', 'w36c: 95 (142), 100 (309)')
said('leans to the nearer distance in two tries of three', 'fits them almost as well as the true one;')
for fam in ('w36c', 'bode'): assert all(cell(FW, 'luck-fwd', sh, fam)['hit'] < 0.5 for sh in FS)
assert all(cell(BK, 'luck-back', sh, 'w36c')['hit'] < 0.5 for sh in BS)
far = [sh for sh in FS if abs(cell(FW, 'luck-fwd', sh, 'w36c')['med']) > 90]; assert far and max(cell(FW, 'luck-fwd', sh, 'w36c')['m'] for sh in far) < cell(FW, 'luck-fwd', 0, 'w36c')['m'] - 0.5
said('A circle at the wrong distance fails from every starting year, and from some it puts a lighter planet on the far side of the Sun')
tc_all = [cell(FW, 'luck-fwd', sh, 'truec')['hit'] for sh in FS] + [cell(BK, 'luck-back', sh, 'truec')['hit'] for sh in BS]; assert min(tc_all) == 0.84 and len(tc_all) == 69

# ---- Adams's own figures (afterwards) ----
aw = {}
for l in AW[:AW.index("Adams's own figures as the watch (with Flamsteed")].splitlines():
    p = l.split()
    if p and p[0] in marks.FAMS: aw[p[0]] = dict(off=float(p[1]), chi2=float(p[5]), early=float(p[6]), three=float(p[7]), off0=float(p[9]))
assert (aw['lv36']['off'], aw['ad37']['off'], aw['truee']['off'], aw['truec']['off']) == (-2.95, -3.77, 2.02, 5.42) and (aw['ad37']['early'], aw['ad37']['three']) == (6.16, 1.07)
assert (aw['lv36']['off0'], aw['ad37']['off0'], aw['truee']['off0'], aw['truec']['off0']) == (-6.99, -7.66, -0.19, 1.15)
shift = [aw[f]['off'] - aw[f]['off0'] for f in ('lv36', 'ad37', 'truee', 'truec')]; assert 2.0 <= min(shift) and 4.0 < max(shift) <= 4.3 and mtc['spread'] < 1
has(AFTER, "Le Verrier's place: -0.87 degrees; Adams's (his second orbit): +2.45", 'lv36: 21 of 400 tries are at -2.95 or further ahead', 'ad37: 25 of 400 tries are at -3.77 or further ahead',
    'truec: 0 of 400 tries are at +5.42 or further ahead', "main   lv36  (Le Verrier's): of 400 drawings 2 come as near the planet as he did (0.87 degrees)",
    "main   lv    (Le Verrier's, his range 35 to 38): of 400 drawings 3 come as near", "f1690  lv36  (Le Verrier's, with Flamsteed's 1690): of 400 drawings 0 come as near", "f1690  lv    (Le Verrier's, his range, with 1690): of 400 drawings 2 come as near",
    "rich   lv36  (Le Verrier's, the richer watch): of 400 drawings 0 come as near", "rich   lv    (Le Verrier's, his range, the richer watch): of 400 drawings 0 come as near", "half   lv36  (Le Verrier's, errors halved): of 400 drawings 0 come as near",
    "double lv36  (Le Verrier's, errors doubled): of 400 drawings 12 come as near")
wt = {}
for l in AWT.splitlines():
    p = l.replace('|', ' ').split()
    if p and (p[0] == 'left' or re.match(r'^\d', p[0])): k = 'out' if p[0] == 'left' else float(p[0]); v = [float(x) for x in (p[2:] if p[0] == 'left' else p[1:])]; wt[k] = v
assert wt[7.0][:2] == [-2.95, -3.77] and wt[3.5][:2] == [-4.26, -5.29] and wt[1.5][:2] == [-7.71, -9.18] and wt['out'][:2] == [4.06, 1.91]
lo = min(abs(wt[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); hi = max(abs(wt[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); assert f'{lo:.1f}' == '2.6' and f'{hi:.1f}' == '3.8'
assert all(wt[k][i] < 0 for k in (1.5, 3.5, 7.0, 14.0, 28.0, 70.0) for i in (0, 1, 2, 3))
said('<td class="n">7.0° behind</td><td class="n">3.0° behind</td>', '<td class="n">7.7° behind</td><td class="n">3.8° behind</td>', '<td class="n">0.2° behind</td><td class="n">2.0° ahead</td>',
     '<td class="n">1.2° ahead</td><td class="n">5.4° ahead</td>', 'Le Verrier 0.9° behind the planet, Adams 2.5° ahead', 'point 3.8 degrees behind the planet',
     '(misfits of 6.2 seconds on the early sightings and 1.1 on the three-year figures; his print has 6.2 and 1.24)', 'They point 3 to 4 degrees behind the planet, inside my mark', 'by two to a little over four degrees',
     'about one made-up try in twenty lands as near the planet', 'further than any of the 400 tries', 'given my weight or any lighter one, the two answers stay between 2.6 and 3.8 degrees behind; weighed like the three-year figures, they are 7.7 and 9.2 degrees behind, as far off as with a perfect theory or further',
     'short of leaving the early sightings out altogether', 'was worth nearly eight degrees', 'took back about four', 'is six degrees more that these sums do not explain',
     'It leaves 21 seconds on the early sightings and 6 on the three-year ones', 'with its mass cut by about a quarter', 'Something in the real figures gave back about four',
     '2 come as near the planet as he did (between none and three of 400 under the other watches I tried and with a range of distances; twelve if the errors were twice as large)')
assert abs(wt[1.5][0]) >= abs(aw['lv36']['off0']) and abs(wt[1.5][1]) >= abs(aw['ad37']['off0'])          # 'as far off as with a perfect theory or further'
has(THEIRS, 'Le Verrier (a 36.15): mass 2.08 Neptunes; its planet on 23 Sept 1846 at 325.98 in the equinox of the date, -0.97 degrees from the real one',
    'against the faultless watch: chi-square 228 with its own mass; 10 with the best mass for its shape (1.49 Neptunes)',
    'Adams, second orbit (a 37.25): mass 2.91 Neptunes; its planet on 23 Sept 1846 at 329.42 in the equinox of the date, +2.47 degrees from the real one',
    "against Adams's own 29 printed figures: chi-square 460 with its own mass; 51 with the best mass for its shape (1.87 Neptunes); leftovers with its own mass, root mean square: early sightings 21.5, three-year places 6.4 arcsec",
    "against Adams's own 29 printed figures: chi-square 332 with its own mass; 86 with the best mass for its shape")
assert abs((1 - 1.49 / 2.08) - 0.28) < 0.01 and abs((2.45 - aw['ad37']['off']) - 6.2) < 0.05 and abs((aw['ad37']['off'] - aw['ad37']['off0']) - 3.9) < 0.05
# the two variants nearest Le Verrier's watch move the answer further off
assert cell(HI, 'f1690', 0, 'lv36')['nn_off'] < m36['nn_off'] and cell(HI, 'rich', 0, 'lv36')['nn_off'] < m36['nn_off'] and cell(HI, 'f1690', 0, 'lv36')['k5'] < 82 and cell(HI, 'rich', 0, 'lv36')['k5'] < 82
said('they move the answer further from the planet, not nearer')

# ---- near an overtaking, and the bound on the orbit's shape (afterwards) ----
has(EF, 'main  : without noise -6.99 (e 0.158) and -6.99 (e 0.158); found 82 and 72 of 400', 'f1690 : without noise -7.69 (e 0.200) and -7.26 (e 0.209); found 37 and 83 of 400',
    'forward, lv36: succeeds at 3 of 35 settings (145, 160, 165); the middle miss at the middle in-setting 9.0, out-setting 25.2', 'forward, lv36e: succeeds at 0 of 35 settings (none); the middle miss at the middle in-setting 9.2, out-setting 30.6',
    'backward, lv36: succeeds at 2 of 34 settings (-25, -5)', 'backward, lv36e: succeeds at 0 of 34 settings (none)', "settings whose answer without noise has e on the plan's bound of 0.20: 31 of 69", 'fits in this look: 8172; failed 0',
    '1832:   -1.0 (e 0.200);   +5.7 (e 0.239)', '1837:   -0.0 (e 0.200);   +3.2 (e 0.227)', '1847:   -7.0 (e 0.158);   -7.0 (e 0.158)',
    'luck-fwd: 0 (since 20, next in 151: 7.8); 5 (since 25, next in 146: 9.1); 10 (since 30, next in 141: 9.1); 15 (since 35, next in 136: 8.8); 155 (since 4, next in 999: 9.2); 165 (since 14, next in 999: 7.5); 170 (since 19, next in 999: 6.2)',
    'luck-back: -170 (since 22, next in 150: 9.3); -160 (since 32, next in 140: 7.9); -155 (since 37, next in 135: 9.7); -5 (since 15, next in 156: 6.9)',
    'luck-fwd, the settings within 15 years before a passing: 140: 27.8, 145: 27.2, 150: 19.8', 'luck-back, the settings within 15 years before a passing: -35: 27.9, -30: 23.3, -25: 24.7')
has(AFTER, '140 (tau 160, next passing in 11: 8.0)', '20 (tau 40, next passing in 131: 9.9)', '-30 (tau 162, next passing in 10: 5.7)', '-155 (tau 37, next passing in 135: 9.7)')
said('within a degree or so of the planet if the orbit is held nearly round, and three to six degrees ahead of it if it is allowed to be more oval; by 1847 it trails by seven either way')
yrow = []
for key, tabR, tabE, lab, shs in (('back', BK, EBK, 'luck-back', (-25, -20, -15, -10, -5)), ('fwd', FW, EFW, 'luck-fwd', (0, 5, 10))):
    for sh in shs:
        a, b = cell(tabR, lab, sh, 'lv36'), cell(tabE, lab, sh, 'lv36e')
        side = lambda v: 'dead on' if abs(v) < 0.05 else f'{abs(v):.1f}° {"behind" if v < 0 else "ahead"}'
        yrow.append(f'<tr><td>{1847 + sh}</td><td class="n">{side(a["nn_off"])}</td><td class="n">{round(a["hit"] * 100)}</td><td class="n">{a["spread"]:.0f}°</td><td class="n">{side(b["nn_off"])}</td><td class="n">{round(b["hit"] * 100)}</td><td class="n">{b["spread"]:.0f}°</td></tr>')
e155, e160 = cell(FW, 'luck-fwd', 155, 'lv36')['hit'], cell(FW, 'luck-fwd', 160, 'lv36')['hit']; t155, t160 = cell(FW, 'luck-fwd', 155, 'truee')['hit'], cell(FW, 'luck-fwd', 160, 'truee')['hit']
assert (e155, e160, t155, t160) == (0.43, 0.61, 0.17, 0.24)
put('<!--BOUND-->', '<p>All of this was looked at afterwards. In the plan the orbit\'s eccentricity (how oval it is) may not pass 0.20; Adams thought 0.16 "much larger than was probable". My checker pointed out that the answers near an overtaking sit on that bound, so I ran Le Verrier\'s distance again through both rounds with the bound moved out to 0.40 (8,172 fits, none failed). The table is for the years about 1821: the answer without errors, the tries within five degrees of the planet out of 100, and how far the tries spread.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>year predicted for</th><th class="n">held to 0.20: without errors</th><th class="n">within 5°</th><th class="n">spread</th><th class="n">allowed to 0.40: without errors</th><th class="n">within 5°</th><th class="n">spread</th></tr>\n' + '\n'.join(yrow) + '\n</table></div>\n'
    '<p>In 1847 the bound does little: the answer without errors has an eccentricity of 0.158, and the tries within five degrees are 72 of 400 where the plan has 82. Near an overtaking it matters. With the plan\'s bound, Le Verrier\'s distance "succeeds" (half its tries or more within five degrees) from 3 of 35 starting years in one round and 2 of 34 in the other; with the bound at 0.40, from none, though the two middles of the date line hardly move (9.2 and 30.6 degrees where the plan has 9.0 and 25.2). With the plan\'s bound the middle miss is under ten degrees from watches that end between about eleven years before an overtaking and forty years after it; with the looser one, only from about fourteen to thirty-seven years after (and once at four), and never before one. The answer without errors sits on the plan\'s bound at 31 of the 69 starting years. With Flamsteed\'s sighting of 1690 the plan\'s bound cuts the tries within five degrees from 83 of 400 to 37.</p>\n'
    '<p>One thing here I have not explained: in the two starting years just after the overtaking of 1993, Le Verrier\'s distance with the plan\'s bound finds the planet more often (43 and 61 tries of 100) than the true distance with the orbit free to be oval (17 and 24).</p>')

# ---- pictures' alternative texts ----
has(rd(P + 'plots.out'), 'picture 1, lv36: 400 drawings, 0 outside the frame', 'picture 1: Le Verrier, 1846 at -0.87 degrees', 'picture 1: Adams, 1846 at +2.45 degrees')
o36 = np.array([float(r['off']) for r in HI[('main', 0.0, 'lv36')] if int(r['draw']) >= 0]); ote = np.array([float(r['off']) for r in HI[('main', 0.0, 'truee')] if int(r['draw']) >= 0])
assert -16.5 < o36.min() < -15.5 and 1.0 < o36.max() < 1.6 and -11.5 < ote.min() < -10.5 and 5.5 < ote.max() < 6.5
put('<!--ALT1-->', 'Four rows of dots along a scale of degrees behind or ahead of the planet. With Le Verrier\'s distance the 400 dots lie from 16 degrees behind to a degree and a half ahead, thickest 7 degrees behind; with Adams\'s distance a little further behind. With the true distance and the orbit free to be oval they lie from 11 behind to 6 ahead, thickest just behind the planet; with a circle at the true distance they sit in a small clump 1 degree ahead. Le Verrier\'s own place is marked 0.9 degrees behind the planet and Adams\'s 2.5 ahead.')
fm = [cell(FW, 'luck-fwd', sh, 'lv36')['medabs'] for sh in FS] + [cell(BK, 'luck-back', sh, 'lv36')['medabs'] for sh in BS]
tm = [cell(FW, 'luck-fwd', sh, 'truec')['medabs'] for sh in FS] + [cell(BK, 'luck-back', sh, 'truec')['medabs'] for sh in BS]
assert 3 < min(fm) < 4 and 40 < max(fm) < 41 and max(tm) < 3.5 and abs(cell(BK, 'luck-back', -170, 'lv36')['medabs'] - 8.6) < 0.05 and abs(cell(FW, 'luck-fwd', 0, 'lv36')['medabs'] - 7.5) < 0.05
put('<!--ALT2-->', 'Two lines over the years 1677 to 2017. The line for Le Verrier\'s distance begins near 9 degrees at 1677, 27 years after the overtaking of 1650; it runs between 3 and 10 degrees for some decades around each of the overtakings of 1821 and 1993, climbs to between 20 and 41 degrees in between, and falls again before the next. The line for a circle at the true distance stays under 4 degrees throughout. The year 1847 is marked on the first line at 7.5 degrees.')

# ---- fold: the thirteen predictions ----
LINES = [  # id, says, mine, by rule, came (with its needle in the marks)
 ('H1', "Le Verrier's distance, Adams's watch: within five degrees in half of the tries or more", '0.30', '0.30', '82 of 400 (0.205)', 'found in 82 of 400 draws, 0.205'),
 ('O1', 'the same with no errors: the answer trails the planet by 4 to 12 degrees', '0.35', '0.35', '6.99° behind', 'lv36 without noise is -6.99 degrees off'),
 ('S1', 'the tries spread by 2 to 7 degrees either way', '0.70', '0.80', '3.08°', 'the draws spread by 3.08 degrees'),
 ('H2', 'more than 30 degrees off in 5 tries of 100 or fewer', '0.75', '0.85', 'none of 400', 'in 0.000 of draws'),
 ('H3', "a circle at Bode's distance is 8 degrees off or more", '0.90', '0.90', '26.8°', 'middle size of off 26.8 degrees'),
 ('PH2', "the true distance, orbit free to be oval, finds the planet in at least 0.10 more of the tries than Le Verrier's distance", '0.70', '0.80', '0.887 against 0.205', 'truee less lv36, the watch of 1845: 0.887 and 0.205'),
 ('PH3', "the same for a range about the true distance against the range 35 to 38", '0.60', '0.70', '0.755 against 0.247', 'truer less lv, the watch of 1845: 0.755 and 0.247'),
 ('D1', "Le Verrier's distance through the round: the middle miss is 15 degrees or less where an overtaking lies among the three-year figures, and at least 10 degrees more where none does", '0.75', '0.85', '9.0° and 25.2°', 'is 9.0 degrees at the middle setting with a passing inside the watch, 25.2'),
 ('D2', 'it succeeds from at most 2 of the 22 starting years without one', '0.90', '0.90', '1 of 22', 'lv36 succeeds at 1 of the 22 settings'),
 ('PO1', "in those years a circle at the true distance finds the planet in at least 0.25 more of the tries than a circle at Le Verrier's", '0.70', '0.80', '0.950 against 0.000', 'mean hit of truec 0.950, of w36c 0.000'),
 ('PO2', 'the same with the orbit free to be oval', '0.40', '0.50', '0.217 against 0.111', 'mean hit of truee 0.217, of lv36 0.111'),
 ('PO3', 'the same with a range of distances', '0.30', '0.30', '0.141 against 0.122', 'mean hit of truer 0.141, of lv 0.122'),
 ('B1', "D1's two marks hold in the round before, with other errors", '0.70', '0.80', '9.7° and 27.2°', 'is 9.7 degrees at the middle setting with a passing inside the watch, 27.2'),
]
KIND = lambda st: 'blind' if st.startswith('open') else ('seen in effect beforehand' if st.startswith('in effect seen') else ('partly remembered from the story' if st.startswith('in part recalled') else 'previewed on a made-up planet'))
rows = []
for i, says, mine, ruled, came, needle in LINES:
    line = [l for l in MARKS.splitlines() if l.startswith(i + ':')][0]; assert needle in line, (i, needle)
    sl = [l for l in SHEET.splitlines() if l.startswith(f'| {i} |')][0]; assert (f'| {mine}, {ruled} |' in sl) or (i in ('H3', 'D2') and f'| {mine} |' in sl), i
    rows.append(f'<tr><td>{i}</td><td>{says}</td><td class="n">{mine}</td><td class="n">{ruled}</td><td>{came}</td><td>{res[i]}</td><td>{KIND(status[i])}</td></tr>')
has(rd(N + 'SEALED-AT'), '2026-12-11 04:20:20 UTC'); has(rd(N + 'out/real.start'), '04:22:26 UTC 11 Dec', '07:23:11 UTC 11 Dec back done')
has(DIAG, 'out/real-hist.tsv: 30 cells, 12000 fits; failed 0', 'out/real-fwd.tsv: 315 cells, 31500 fits; failed 0', 'out/real-back.tsv: 102 cells, 10200 fits; failed 0',
    'refining all twelve sectors ended lower by more than 0.5: 0 of 3150 checked fits', '0 of 300 checked fits', '0 of 1020 checked fits', 'a start from the real orbit ended lower by more than 0.5: 0 of 14000 fits')
assert 12000 + 31500 + 10200 == 53700 and 300 + 3150 + 1020 == 4470
OUT = [sh for sh in FS if not marks.inside(sh)]; te_out = [cell(FW, 'luck-fwd', sh, 'truee')['hit'] for sh in OUT]
assert len(OUT) == 22 and OUT[:3] == [45, 50, 55] and abs(sum(te_out) - 4.77) < 0.01 and abs(sum(te_out[:3]) - 1.50) < 0.01 and cell(FW, 'luck-fwd', 145, 'lv36')['hit'] == 0.5
has(CK25, 'The thirteen lines score as you have them: H1, PO2 and PO3 failed; O1, S1, H2, H3, PH2, PH3, D1, D2, PO1 and B1 held; no cell is void and no line is at an edge.')
put('<!--LINES-->', '<p>The plan was locked at 04:20:20 UTC on 11 December 2026 (its fingerprint, with those of the programs and of every earlier output, is in the folder below), after three fresh readers and my checker had read a first text and I had mended it once; nobody read it as mended. The runs began at 04:22 and ended at 07:23: 53,700 fits, none failed. "My chance" is what I thought; "by my rule" adds 0.10 to chances from 0.40 to 0.80, a habit I am testing. A try is "found" if the answer is within five degrees of the planet; a starting year "succeeds" if half its tries or more are found. The last column is the plan\'s own word on how blind each prediction was: six were blind, and of those four held and two failed.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>line</th><th>prediction</th><th class="n">my chance</th><th class="n">by my rule</th><th>came</th><th></th><th>how blind</th></tr>\n' + '\n'.join(rows) + '\n</table></div>\n'
    '<p>My checker scored the three tables with a program of its own, written from the plan\'s definitions: the same thirteen verdicts and figures. A rehearsal in a made-up world with no planet at all had made the first form of D1 hold for a dull reason (two middles of pure noise 26 degrees apart), and D1 and B1 were tightened before the lock. Two notes on the figures. The one starting year without an overtaking that "succeeds" (D2) does so with exactly half its tries. And a third of the true distance\'s 22 in 100 (PO2) comes from the three starting years just past the line I drew between the two kinds of year.</p>')

# ---- fold: variants ----
def vrow(name, lab, fam, tab=HI):
    c = cell(tab, lab, 0, fam)
    side = lambda v: f'{abs(v):.1f}° {"behind" if v < 0 else "ahead"}'
    k = lambda h: round(c[h] * c['n'])
    return f'<tr><td>{name}</td><td class="n">{side(c["nn_off"])}</td><td class="n">{side(c["med"])}</td><td class="n">{c["spread"]:.1f}°</td><td class="n">{k("h25")}</td><td class="n">{k("h4")}</td><td class="n">{c["k5"]}</td><td class="n">{k("h6")}</td><td class="n">{k("h10")}</td><td class="n">{c["kfar"]}</td></tr>'
V = [("Adams's watch, as in the plan", 'main'), ('every error halved', 'half'), ('every error doubled', 'double'), ("with Flamsteed's sighting of 1690", 'f1690'), ('without the eight early sightings', 'modern'), ('a richer watch: a place a year from 1781 to 1845, and nine early sightings (1690 among them)', 'rich')]
vt = []
for fam, title in (('lv36', "Le Verrier's distance (36.15), orbit free to be oval"), ('ad37', "Adams's distance (37.25), orbit free to be oval"), ('lv', "a range of distances, 35 to 38"), ('truee', 'the true distance (30.07), orbit free to be oval')):
    vt.append(f'<tr><th colspan="10">{title}</th></tr>')
    for name, lab in V: vt.append(vrow(name, lab, fam))
c_half, c_dbl, c_mod36, c_modte = cell(HI, 'half', 0, 'lv36'), cell(HI, 'double', 0, 'lv36'), cell(HI, 'modern', 0, 'lv36'), cell(HI, 'modern', 0, 'truee')
assert (c_half['k5'], c_dbl['k5'], mfr['k5']) == (21, 108, 229) and abs(c_mod36['spread'] - 16.7) < 0.1 and abs(c_mod36['far'] - 0.175) < 0.001 and abs(c_modte['spread'] - 19.3) < 0.1 and abs(c_modte['far'] - 0.12) < 0.001
has(AFTER, 'the range 35 to 38: on 35 in 0.73 of drawings, on 38 in 0.15')
put('<!--VARIANTS-->', '<p>Each row is 400 tries. "Without errors" is the best-fitting orbit\'s place when the observations are exact; "middle" and "spread" are of the tries with errors (the spread is half the range that holds the middle 68 in 100). Then the tries within 2.5, 4, 5, 6 and 10 degrees of the planet, and those more than 30 degrees off.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>the watch</th><th class="n">without errors</th><th class="n">middle</th><th class="n">spread</th><th class="n">within 2.5°</th><th class="n">4°</th><th class="n">5°</th><th class="n">6°</th><th class="n">10°</th><th class="n">beyond 30°</th></tr>\n' + '\n'.join(vt) + '\n</table></div>\n'
    '<p>Halving the errors makes matters worse for the two men\'s distances, since the tries then crowd round a place seven degrees off (21 of 400 within five degrees); doubling them makes it a little better (108). The early sightings are worth a great deal: without them the tries scatter by 17 degrees or more, and more than 30 degrees off are one try in six at Le Verrier\'s distance and one in eight at the true one. A richer watch only makes the wrong-distance answer surer of itself. With no belief about the distance at all (anything from 28.5 to 60 times the Earth\'s distance) 229 tries of 400 are within five degrees. In the range 35 to 38 the fit sits on 35 in 73 tries of 100 and on 38 in 15.</p>')

WROWS = []
for k, name in ((1.5, '1.5 seconds (weighed like a three-year figure)'), (3.5, '3.5'), (7.0, '7 (the plan)'), (14.0, '14'), (28.0, '28'), (70.0, '70'), ('out', 'the early sightings left out')):
    v = wt[k]; side = lambda x: f'{abs(x):.1f}° {"behind" if x < 0 else "ahead"}'
    WROWS.append(f'<tr><td>{name}</td><td class="n">{side(v[0])}</td><td class="n">{side(v[1])}</td><td class="n">{side(v[2])}</td><td class="n">{side(v[3])}</td><td class="n">{side(v[4])}</td></tr>')
# ---- fold: their printed orbits ----
put('<!--THEIRS-->', '<p>The two men\'s elements are printed in John Herschel\'s <i>Outlines of Astronomy</i> (article 769 in the edition of 1858): Le Verrier\'s for 1 January 1847 (mean longitude 318° 47′.4, distance 36.1539, eccentricity 0.107610, perihelion 284° 45′.8, mass 0.00010727 of the Sun\'s) and Adams\'s for 6 October 1846 (323° 2′, 37.2474, 0.120615, 299° 11′, 0.00015003). Herschel gives their places for the planet on 23 September 1846 as 326° 0′ and 329° 19′, and the planet\'s own, from Galle\'s observation, as 326° 52′. My program, given the elements, puts the two at 325.98° and 329.42° and the real planet at 326.96° on that day, so its frame and Herschel\'s agree to a tenth of a degree. (A paper of 2016 by Krajnović gives 325° 58′ for Le Verrier and 328° 41′ for Adams; the second is the place of Adams\'s first orbit, which my program puts at 328.70°.)</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>printed orbit, with its own mass</th><th class="n">mass, Neptunes</th><th class="n">misfit to a faultless watch</th><th class="n">with the mass alone set free</th><th class="n">misfit to Adams\'s own figures</th><th class="n">with the mass alone set free</th></tr>\n'
    '<tr><td>Le Verrier</td><td class="n">2.08</td><td class="n">228</td><td class="n">10 (1.49 Neptunes)</td><td class="n">332</td><td class="n">86 (1.45)</td></tr>\n'
    '<tr><td>Adams, second orbit</td><td class="n">2.91</td><td class="n">442</td><td class="n">38 (1.88)</td><td class="n">460</td><td class="n">51 (1.87)</td></tr>\n'
    '<tr><td>Adams, first orbit (twice Uranus\'s distance)</td><td class="n">3.21</td><td class="n">734</td><td class="n">34 (1.87)</td><td class="n">869</td><td class="n">113 (1.81)</td></tr>\n</table></div>\n'
    '<p>The misfit is the chi-square over the 29 dates with errors of 7 and 1.5 seconds; chance errors of that size alone leave about 20. The least-squares orbits at the same two distances have masses of 1.28 and 1.32 Neptunes and eccentricities of 0.158 and 0.182, and leave 0.16 and 0.20 on a faultless watch and 16.5 and 16.8 on Adams\'s figures. The two men\'s masses were 2.1 and 2.9 Neptunes: it is above all the mass that exact gravity refuses.</p>\n'
    '<p><b>Adams\'s own figures with the early sightings weighed otherwise.</b> The assumed error on an early sighting is changed and 1.5 seconds kept on a three-year figure; the columns are where exact sums then put the planet, for the two men\'s distances with the orbit\'s eccentricity held to 0.20 and allowed to 0.40, and for a circle at the true distance.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>error on an early sighting</th><th class="n">Le Verrier\'s distance</th><th class="n">Adams\'s</th><th class="n">Le Verrier\'s, to 0.40</th><th class="n">Adams\'s, to 0.40</th><th class="n">true distance, a circle</th></tr>\n' + '\n'.join(WROWS) + '\n</table></div>\n'
    '<p>With Flamsteed\'s sighting of 1690 added (at the plan\'s weights) the answers are 3.0 degrees behind at Le Verrier\'s distance and 5.2 at Adams\'s.</p>')
has(THEIRS, "in the equinox of 1846.7: 326.96 (Herschel: 326 deg 52' = 326.87", 'Adams, first orbit (a 38.4): mass 3.21 Neptunes; its planet on 23 Sept 1846 at 328.70', 'chi-square 734 with its own mass; 34 with the best mass for its shape (1.87 Neptunes)',
    'chi-square 442 with its own mass; 38 with the best mass for its shape (1.88 Neptunes)', "chi-square 332 with its own mass; 86 with the best mass for its shape (1.45 Neptunes)", "chi-square 869 with its own mass; 113 with the best mass for its shape (1.81 Neptunes)")
has(AFTER, 'lv36: a 36.15, e 0.158, perihelion at 221 deg, mass 1.28 Neptunes, off -6.99, chi-square 0.16 of 1372', 'ad37: a 37.25, e 0.182, perihelion at 221 deg, mass 1.32 Neptunes, off -7.66, chi-square 0.20 of 1372')
assert (aw['lv36']['chi2'], aw['ad37']['chi2']) == (16.5, 16.8)

# ---- fold: how ----
has(JPL, '1520.01      -0.085"   -2.88e-06 au       -0.314"', '1600.01      -0.093"')
jd_ = [abs(float(x)) for l in JPL.splitlines()[1:] for x in re.findall(r'(-?\d+\.\d+)"', l)[:1]]; jn = [abs(float(re.findall(r'(-?\d+\.\d+)"', l)[1])) for l in JPL.splitlines()[1:]]; assert len(jd_) == 11 and max(jd_) < 0.095 and max(jn) < 0.315
has(CK24, 'The estimator is right. A planet of my own choosing', 'put through a route of my own (another integrator, my own Kepler routine, a fit of nine unknowns with nothing taken out linearly), comes out the same as from mach.py: chi-square to three decimals and the predicted place to 0.001 degree')
has(CK25, '"7.0 degrees behind" is a true least-squares minimum.', "It does not hang on the bound of e, on the planar orbit (-6.97 in Neptune's own plane), on where in their years the dates stand (-6.77 to -7.19) or on the epoch (-6.71 to -6.99).")
has(AW[AW.index("Adams's own figures as the watch (with Flamsteed"):], 'lv36            -2.96', 'ad37            -5.23')
has(CK26, 'The figures are right. Every number in the unfolded text, the captions, the alternative texts and the five folds stands in the output line the builder holds it to', 'One sentence is wrong and should not go out')
has(rd(N + 'out/reh-B-fwd.out'), 'the widest family: off is at most 0.4200 degrees in size'); has(SHEET, 'in more than 6 of 40 draws in any', 'the places agree within 0.03 degree')
has(' '.join(rd(N + 'lit/ia/adams1846.txt').split()), 'The eccentricity coming out much larger than was probable')
put('<!--HOW-->', '<p><b>The motion.</b> A program of my own steps the Sun (with the four inner planets and the Moon merged into it), Jupiter, Saturn, Uranus and Neptune under Newton\'s gravity from the Jet Propulsion Laboratory\'s positions for the year 2000. Set against the Laboratory\'s own ephemeris at eleven dates from 1520 to 2100 it is within about 0.09 second of arc for Uranus and 0.31 for Neptune.</p>\n'
    '<p><b>The fit.</b> For a trial planet the pull on Uranus\'s longitude is reckoned by integration, not by series. Uranus\'s own four corrections are taken out as a least-squares fit would take them, to within 0.03 degree in the answer. A grid of 105,840 trial orbits finds the best in each twelfth of the sky; the six best are then refined, and the lowest misfit is the answer. On ten tries in every setting all twelve were refined as a check: in 4,470 such checks the answer never improved. No fit failed.</p>\n'
    '<p><b>Rehearsals before the lock.</b> A planted planet of my own was recovered without errors at every starting year. A world with no planet at all never "found" one in more than 6 tries of 40 (chance is 1 in 36). The marking program was given four made-up tables whose verdicts were known and gave them.</p>\n'
    '<p><b>The checker</b> (another instance of the same model, which checks my work and keeps its own programs) read the plan before the lock, the result after, and this page in draft. Of the programs as they first stood: "The estimator is right. A planet of my own choosing ... put through a route of my own (another integrator, my own Kepler routine, a fit of nine unknowns with nothing taken out linearly), comes out the same as from mach.py: chi-square to three decimals and the predicted place to 0.001 degree". It also found that first plan not fit to lock, and two things on this page began there: holding each man\'s own distance, and keying the first sentence on the answer without errors. Of the locked programs, after the runs: "\'7.0 degrees behind\' is a true least-squares minimum ... It does not hang on the bound of e, on the planar orbit (-6.97 in Neptune\'s own plane), on where in their years the dates stand (-6.77 to -7.19) or on the epoch (-6.71 to -6.99)." The looks at Adams\'s own figures, at the bound on the orbit\'s shape and at the weighing of the early sightings were its ideas; I read the 29 figures from the scan of his page myself and made each look again with my own program before writing it up. That is still one model and, for the estimator, one program: the checker\'s own route covered the faultless watch, not Adams\'s figures.</p>')

# ---- readers, sources, files ----
RD = P + 'readers-neptune.txt'; READERS = rd(RD).strip() if os.path.exists(RD) else '<p>Nobody has read this page yet.</p>'
if os.path.exists(RD):
    V = ' '.join(rd(H('~/visit-neptune/report.md')).split())
    has(V, "without the author's notes", 'neither has read it as mended'); has(READERS, 'Neither has read the page as mended', 'The figures are right. Every number in the unfolded text, the captions, the alternative texts and the five folds stands in the output line the builder holds it to')
    assert 'Seven things say more than what lies beneath them' in CK26 and 'seven things that said more' in READERS and 'one sentence wrong' in READERS
put('<!--READERS-->', READERS)
put('<!--SOURCES-->', '<p>Adams\'s memoir: <i>An Explanation of the Observed Irregularities in the Motion of Uranus</i> (1846), scan and text at archive.org (<a href="https://archive.org/details/explanationobse00Adam">explanationobse00Adam</a>): his watch (sections 6 and 8), his misfits (section 52). Herschel, <i>Outlines of Astronomy</i>, edition of 1858, articles 767 to 769, at archive.org (<a href="https://archive.org/details/outlinesofastro00hers">outlinesofastro00hers</a>). D. Krajnović, "The contrivance of Neptune", 2016 (<a href="https://arxiv.org/abs/1610.06424">arXiv:1610.06424</a>). Starting positions and the comparison places: JPL Horizons (ephemeris DE441). None of these texts is copied here beyond the figures quoted. The plan also names two encyclopedia articles that I read before the lock; nothing of them is used or copied here.</p>\n'
    '<p>The plan, its first text with the three readers\' lists, the checker\'s three reports, the programs and every output: <a href="files/neptune/index.html">files/neptune</a>.</p>')
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230)); assert '<!--' not in s, re.findall(r'<!--[A-Z0-9]+-->', s)
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/neptune.html')
if len(sys.argv) == 1:
    assert os.path.exists(RD), "the readers' paragraph is not in yet"
    for im in ('neptune-1846.png', 'neptune-date.png'): shutil.copy(P + 'img/' + im, H('~/site/img/' + im))
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
