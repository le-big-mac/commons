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
AD, ADW, ADT, ADR = (rd(N + 'out/' + f) for f in ('adams_dates.out', 'adams_dates_weights.out', 'adams_dates_theirs.out', 'adams_dates_tries.out'))          # 12 December: his figures at HIS dates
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

# ---- Adams's own figures (afterwards; since 12 December at HIS dates: adams_dates.py) ----
def awtab(text):
    d = {}
    for l in text.splitlines():
        p = l.split()
        if p and p[0] in marks.FAMS: d[p[0]] = dict(off=float(p[1]), chi2=float(p[5]), early=float(p[6]), three=float(p[7]), off0=float(p[9]))
    return d
aw_mid = awtab(AW[:AW.index("Adams's own figures as the watch (with Flamsteed")])          # as first published: every figure at mid-year
assert (aw_mid['lv36']['off'], aw_mid['ad37']['off'], aw_mid['truee']['off'], aw_mid['truec']['off']) == (-2.95, -3.77, 2.02, 5.42) and (aw_mid['ad37']['early'], aw_mid['ad37']['three']) == (6.16, 1.07)
assert (aw_mid['lv36']['off0'], aw_mid['ad37']['off0'], aw_mid['truee']['off0'], aw_mid['truec']['off0']) == (-6.99, -7.66, -0.19, 1.15)
i0, i1 = AD.index("Adams's own figures at HIS OWN DATES, without Flamsteed"), AD.index("Adams's own figures at HIS OWN DATES, with Flamsteed"); assert 0 < i0 < i1
aw = awtab(AD[i0:i1]); awf = awtab(AD[i1:AD.index('The lines of expectations-dates.md')])
assert awtab(AD[:i0].split("with Flamsteed")[0]) == aw_mid          # the new program, given mid-year dates, gives the published table again
assert (aw['lv36']['off'], aw['ad37']['off'], aw['truee']['off'], aw['truec']['off']) == (-3.79, -4.60, 1.13, 5.37) and (aw['ad37']['early'], aw['ad37']['three']) == (5.65, 1.07)
assert (aw['lv36']['off0'], aw['ad37']['off0'], aw['truee']['off0'], aw['truec']['off0']) == (-7.05, -7.72, -0.19, 1.15)
assert all(abs(aw[f]['off0'] - aw_mid[f]['off0']) < 0.1 for f in ('lv36', 'ad37', 'truee', 'truec'))          # 'the same four answers to within a tenth of a degree'
assert 5.65 < 6.2 and 1.07 < 1.24          # 'about as well as his memoir says his own orbit did': a little better on both
shift = [aw[f]['off'] - aw[f]['off0'] for f in ('lv36', 'ad37', 'truee', 'truec')]; assert 1.0 <= min(shift) < 1.5 and 4.0 < max(shift) <= 4.3 and all(x > 0 for x in shift)          # 'by one to a little over four degrees'
has(ADR, 'lv36: his figures -3.79; without noise -7.05; 32 of 400 tries are at -3.79 or further ahead', 'ad37: his figures -4.60; without noise -7.72; 36 of 400 tries are at -4.60 or further ahead',
    "truec: his figures +5.37; without noise +1.15; 0 of 400 tries are at +5.37 or further ahead; the tries' middle +1.18, spread 0.63; the largest +3.28",
    'within 5 degrees of the planet: 79', 'within 5 degrees of the planet: 45')
assert 11 <= 400 / 36 < 400 / 32 <= 12.5 and 0.63 < 1 and 5.37 - 1.15 > 4 and 5.37 > 3.28          # 'about one made-up try in twelve'; 'by less than a degree'; 'by more than four'; 'further than any of the 400'
has(AFTER, "Le Verrier's place: -0.87 degrees; Adams's (his second orbit): +2.45", 'lv36: 21 of 400 tries are at -2.95 or further ahead', 'ad37: 25 of 400 tries are at -3.77 or further ahead',
    'truec: 0 of 400 tries are at +5.42 or further ahead', "main   lv36  (Le Verrier's): of 400 drawings 2 come as near the planet as he did (0.87 degrees)",
    "main   lv    (Le Verrier's, his range 35 to 38): of 400 drawings 3 come as near", "f1690  lv36  (Le Verrier's, with Flamsteed's 1690): of 400 drawings 0 come as near", "f1690  lv    (Le Verrier's, his range, with 1690): of 400 drawings 2 come as near",
    "rich   lv36  (Le Verrier's, the richer watch): of 400 drawings 0 come as near", "rich   lv    (Le Verrier's, his range, the richer watch): of 400 drawings 0 come as near", "half   lv36  (Le Verrier's, errors halved): of 400 drawings 0 come as near",
    "double lv36  (Le Verrier's, errors doubled): of 400 drawings 12 come as near")
def wtab(text):
    d = {}
    for l in text.splitlines():
        p = l.replace('|', ' ').split()
        if p and (p[0] == 'left' or re.match(r'^\d', p[0])): k = 'out' if p[0] == 'left' else float(p[0]); d[k] = [float(x) for x in (p[2:] if p[0] == 'left' else p[1:])]
    return d
wt_mid = wtab(AWT); wt = wtab(ADW); assert len(wt) == 7 and all(len(v) == 8 for v in wt.values())
assert wt_mid[7.0][:2] == [-2.95, -3.77] and wt_mid[3.5][:2] == [-4.26, -5.29] and wt_mid[1.5][:2] == [-7.71, -9.18] and wt_mid['out'][:2] == [4.06, 1.91]
assert wt[7.0][:2] == [-3.79, -4.60] and wt[3.5][:2] == [-5.03, -6.04] and wt[1.5][:2] == [-8.31, -9.74] and wt['out'][:2] == [4.71, 2.56] and wt[7.0][4:6] == [5.37, 1.13]
lo = min(abs(wt[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); hi = max(abs(wt[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); assert f'{lo:.1f}' == '2.7' and f'{hi:.1f}' == '4.6'
assert all(wt[k][i] < 0 for k in (1.5, 3.5, 7.0, 14.0, 28.0, 70.0) for i in (0, 1, 2, 3)) and all(wt['out'][i] > 0 for i in (0, 1, 2, 3))          # 'No weighing puts the exact answer ahead ... short of leaving the early sightings out'
said('<td class="n">7.0° behind</td><td class="n">3.8° behind</td>', '<td class="n">7.7° behind</td><td class="n">4.6° behind</td>', '<td class="n">0.2° behind</td><td class="n">1.1° ahead</td>',
     '<td class="n">1.2° ahead</td><td class="n">5.4° ahead</td>', 'Le Verrier 0.9° behind the planet, Adams 2.5° ahead', 'point 4.6 degrees behind the planet',
     '(misfits of 5.65 seconds on the early sightings and 1.07 on the three-year figures; his print has 6.2 and 1.24)', 'They point 3.8 and 4.6 degrees behind the planet: within the five degrees of my mark, though narrowly at Adams\'s distance.', 'by one to a little over four degrees',
     "a faultless watch at Adams's own dates gives the same four answers to within a tenth of a degree",
     'about one made-up try in twelve lands as near the planet', 'further than any of the 400 tries', 'given my weight or any lighter one, the two answers stay between 2.7 and 4.6 degrees behind; weighed like the three-year figures, they are 8.3 and 9.7 degrees behind, further off than with a perfect theory',
     'short of leaving the early sightings out altogether', 'was worth nearly eight degrees', 'took back about three', 'is seven degrees more that these sums do not explain',
     'It leaves over 22 seconds on the early sightings and nearly 7 on the three-year ones', 'with its mass cut by about a quarter', 'Something in the real figures gave back about three',
     'about two fifths of the way back to the planet', 'would have pointed four or five degrees behind the planet (looked at afterwards)', 'exact sums point four to eight degrees behind it',
     "points seven to eight degrees behind the planet with a perfect theory, and four to five with Adams's own printed figures",
     'the exact sums point 3.8 and 4.6 degrees behind the planet for the two men\'s distances, where this page said 3.0 and 3.8 and its title "three to seven degrees"',
     '2 come as near the planet as he did (between none and three of 400 under the other watches I tried and with a range of distances; twelve if the errors were twice as large)')
assert abs(aw['lv36']['off']) < 5 and 4.5 < abs(aw['ad37']['off']) < 5          # 'within the five degrees of my mark, though narrowly at Adams's distance'
assert abs(wt[1.5][0]) > abs(aw['lv36']['off0']) and abs(wt[1.5][1]) > abs(aw['ad37']['off0']) and abs(wt[1.5][0]) > 6.99 and abs(wt[1.5][1]) > 7.66          # 'further off than with a perfect theory' (either watch)
assert round(abs(m36['nn_off'])) == 7 and round(abs(m37['nn_off'])) == 8 and round(abs(aw['lv36']['off'])) == 4 and round(abs(aw['ad37']['off'])) == 5          # the title's four to eight; the description's seven to eight and four to five
has(THEIRS, 'Le Verrier (a 36.15): mass 2.08 Neptunes; its planet on 23 Sept 1846 at 325.98 in the equinox of the date, -0.97 degrees from the real one',
    'against the faultless watch: chi-square 228 with its own mass; 10 with the best mass for its shape (1.49 Neptunes)',
    'Adams, second orbit (a 37.25): mass 2.91 Neptunes; its planet on 23 Sept 1846 at 329.42 in the equinox of the date, +2.47 degrees from the real one')
has(ADT, "against Adams's own 29 printed figures at his dates: chi-square 499 with its own mass; 54 with the best mass for its shape (1.84 Neptunes); leftovers with its own mass, root mean square: early sightings 22.5, three-year places 6.7 arcsec",
    "against Adams's own 29 printed figures at his dates: chi-square 354 with its own mass; 87 with the best mass for its shape (1.43 Neptunes)",
    "against Adams's own 29 printed figures at his dates: chi-square 926 with its own mass; 116 with the best mass for its shape (1.78 Neptunes)",
    'against the faultless watch at his dates: chi-square 237 with its own mass; 11 with the best mass for its shape (1.48 Neptunes)', 'against the faultless watch at his dates: chi-square 463 with its own mass; 38 with the best mass for its shape (1.87 Neptunes)')
assert abs((1 - 1.49 / 2.08) - 0.28) < 0.01 and abs((2.45 - aw['ad37']['off']) - 7.05) < 0.005 and abs((aw['ad37']['off'] - aw['ad37']['off0']) - 3.12) < 0.005 and abs((aw['lv36']['off'] - aw['lv36']['off0']) - 3.26) < 0.005
assert abs(3.12 / 7.72 - 0.4) < 0.01          # 'about two fifths of the way back'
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
    '<div class="tablewrap"><table>\n<tr><th>printed orbit, with its own mass</th><th class="n">mass, Neptunes</th><th class="n">misfit to a faultless watch (the plan\'s)</th><th class="n">with the mass alone set free</th><th class="n">misfit to Adams\'s own figures (at his dates)</th><th class="n">with the mass alone set free</th></tr>\n'
    '<tr><td>Le Verrier</td><td class="n">2.08</td><td class="n">228</td><td class="n">10 (1.49 Neptunes)</td><td class="n">354</td><td class="n">87 (1.43)</td></tr>\n'
    '<tr><td>Adams, second orbit</td><td class="n">2.91</td><td class="n">442</td><td class="n">38 (1.88)</td><td class="n">499</td><td class="n">54 (1.84)</td></tr>\n'
    '<tr><td>Adams, first orbit (twice Uranus\'s distance)</td><td class="n">3.21</td><td class="n">734</td><td class="n">34 (1.87)</td><td class="n">926</td><td class="n">116 (1.78)</td></tr>\n</table></div>\n'
    '<p>The misfit is the chi-square over the 29 dates with errors of 7 and 1.5 seconds; chance errors of that size alone leave about 20. The least-squares orbits at the same two distances have masses of 1.28 and 1.32 Neptunes and eccentricities of 0.158 and 0.182, and leave 0.16 and 0.20 on a faultless watch; on Adams\'s figures the best orbits at those distances leave 15.4 and 15.8. The two men\'s masses were 2.1 and 2.9 Neptunes: it is above all the mass that exact gravity refuses.</p>\n'
    '<p><b>Adams\'s own figures with the early sightings weighed otherwise.</b> The assumed error on an early sighting is changed and 1.5 seconds kept on a three-year figure; the columns are where exact sums then put the planet, for the two men\'s distances with the orbit\'s eccentricity held to 0.20 and allowed to 0.40, and for a circle at the true distance.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>error on an early sighting</th><th class="n">Le Verrier\'s distance</th><th class="n">Adams\'s</th><th class="n">Le Verrier\'s, to 0.40</th><th class="n">Adams\'s, to 0.40</th><th class="n">true distance, a circle</th></tr>\n' + '\n'.join(WROWS) + '\n</table></div>\n'
    '<p>With Flamsteed\'s sighting of 1690 added (at the plan\'s weights) the answers are 3.7 degrees behind at Le Verrier\'s distance and 5.6 at Adams\'s.</p>')
has(THEIRS, "in the equinox of 1846.7: 326.96 (Herschel: 326 deg 52' = 326.87", 'Adams, first orbit (a 38.4): mass 3.21 Neptunes; its planet on 23 Sept 1846 at 328.70', 'chi-square 734 with its own mass; 34 with the best mass for its shape (1.87 Neptunes)',
    'chi-square 442 with its own mass; 38 with the best mass for its shape (1.88 Neptunes)', "chi-square 332 with its own mass; 86 with the best mass for its shape (1.45 Neptunes)", "chi-square 869 with its own mass; 113 with the best mass for its shape (1.81 Neptunes)")          # the last two: as first published, now in the correction's table
has(AFTER, 'lv36: a 36.15, e 0.158, perihelion at 221 deg, mass 1.28 Neptunes, off -6.99, chi-square 0.16 of 1372', 'ad37: a 37.25, e 0.182, perihelion at 221 deg, mass 1.32 Neptunes, off -7.66, chi-square 0.20 of 1372')
assert (aw_mid['lv36']['chi2'], aw_mid['ad37']['chi2']) == (16.5, 16.8) and (aw['lv36']['chi2'], aw['ad37']['chi2']) == (15.4, 15.8)

# ---- fold: the correction of 12 December 2026 ----
DSHEET = rd(N + 'dates/expectations-dates.md')
has(AD, '1712: t  -32.30 units = 1712.259', '1715: t  -31.34 units = 1715.173', '1750: t  -19.59 units = 1750.849', '1753: t  -18.58 units = 1753.915', '1756: t  -17.68 units = 1756.648', '1764: t  -15.25 units = 1764.026',
    '1769: t  -13.60 units = 1769.036', '1771: t  -12.64 units = 1771.950', 'largest difference of a cosine or sine from the print: 0.0008', "The three-year figures' dates (section 13): 1779.97 1783.00", '1837.65 1840.69',
    'T1 (lv36 at his dates within 1.5 of -2.95): -3.79: HELD', 'T2 (further behind than -2.95): HELD', 'T3 (truec at his dates more than 3.0 ahead): +5.37: HELD', 'T4 (the faultless watch at his dates, lv36 within 0.5 of -6.99): -7.05: HELD',
    'T5 (lv36 on his figures more than 2.0 ahead of lv36 on the faultless watch): +3.25: HELD')
has(' '.join(rd(N + 'lit/ia/adams1846.txt').split()), 'Let the time of the mean opposition in 1810 be taken as the epoch from which t is reckoned', 'let 3 synodic periods of Uranus, = 3 ■ 0362 years, be taken for the unit of time')
has(DSHEET, '| T1 | on his figures at his dates lv36 lands within 1.5 degrees of -2.95 | 0.55 -> 0.65 |', '| T2 | it lands further behind than -2.95 | 0.55 -> 0.65 |', '| T3 | truec on his figures at his dates is still more than 3.0 degrees ahead | 0.60 -> 0.70 |',
    '| T4 | the faultless watch at his dates gives lv36 within 0.5 of -6.99 | 0.80 -> 0.90 |', '| T5 | lv36 on his figures stays more than 2.0 degrees ahead of lv36 on the faultless watch (it is 4.04 now) | 0.60 -> 0.70 |')
has(rd(N + 'dates/SEALED-AT'), '2026-12-12 11:39:50 UTC')
late = max(abs((1810.328 + 3.0362 * k) - (1810 + 3 * k + 0.5)) for k in range(-10, 11)); assert 0.5 < late < 0.54          # the three-year figures: up to 0.53 of a year from mid-year
early_d = [abs(a - b) for a, b in ((1712.259, 1712.5), (1715.173, 1715.5), (1750.849, 1750.5), (1753.915, 1753.5), (1756.648, 1756.5), (1764.026, 1764.5), (1769.036, 1769.5), (1771.950, 1771.5))]; assert 0.45 < max(early_d) < 0.5
has(AFTER, 'lv36: 21 of 400 tries are at -2.95 or further ahead', 'ad37: 25 of 400 tries are at -3.77 or further ahead'); assert m36['k5'] == 82 and abs(m36['nn_off'] + 6.99) < 0.005
has(THEIRS, "leftovers with its own mass, root mean square: early sightings 21.5, three-year places 6.4 arcsec", "against Adams's own 29 printed figures: chi-square 460 with its own mass", "against Adams's own 29 printed figures: chi-square 332 with its own mass")
lo_mid = min(abs(wt_mid[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); hi_mid = max(abs(wt_mid[k][i]) for k in (7.0, 14.0, 28.0, 70.0) for i in (0, 1)); assert (f'{lo_mid:.1f}', f'{hi_mid:.1f}') == ('2.6', '3.8')
sd = lambda x: f'{abs(x):.1f}° {"behind" if x < 0 else "ahead"}'
CROWS = [("Le Verrier's distance, 36.15", sd(aw_mid['lv36']['off']), sd(aw['lv36']['off'])), ("Adams's distance, 37.25", sd(aw_mid['ad37']['off']), sd(aw['ad37']['off'])),
         ('the true distance, orbit free to be oval', sd(aw_mid['truee']['off']), sd(aw['truee']['off'])), ('the true distance, a circle', f"{aw_mid['truec']['off']:.2f}° ahead", f"{aw['truec']['off']:.2f}° ahead"),
         ("the two men's distances with Flamsteed's sighting of 1690", '3.0° and 5.2° behind', '3.7° and 5.6° behind'),
         ("made-up tries of 400 that land as far forward as his figures put the answer, at the two men's distances", '21 and 25', '32 and 36'),
         ('the two answers with the early sightings weighed as in the plan or more lightly', '2.6° to 3.8° behind', '2.7° to 4.6° behind'),
         ('weighed like the three-year figures', sd(wt_mid[1.5][0]) + ' and ' + sd(wt_mid[1.5][1]), sd(wt[1.5][0]) + ' and ' + sd(wt[1.5][1])),
         ('with the early sightings left out', sd(wt_mid['out'][0]) + ' and ' + sd(wt_mid['out'][1]), sd(wt['out'][0]) + ' and ' + sd(wt['out'][1])),
         ("misfit of Le Verrier's printed orbit to Adams's figures", '332', '354'), ("misfit of Adams's printed orbit to his own figures", '460', '499'),
         ("what Adams's printed orbit leaves on the early sightings and on the three-year figures, seconds", '21.5 and 6.4', '22.5 and 6.7')]
assert CROWS[0][1:] == ('3.0° behind', '3.8° behind') and CROWS[1][1:] == ('3.8° behind', '4.6° behind') and CROWS[2][1:] == ('2.0° ahead', '1.1° ahead') and CROWS[3][1:] == ('5.42° ahead', '5.37° ahead')
assert CROWS[7][1:] == ('7.7° behind and 9.2° behind', '8.3° behind and 9.7° behind') and CROWS[8][1:] == ('4.1° ahead and 1.9° ahead', '4.7° ahead and 2.6° ahead')
put('<!--CORRECTED-->', '<p><b>What was wrong.</b> Adams\'s memoir prints his 29 figures each against a year, and I had put each at the middle of that year. The memoir gives the dates. The 21 three-year figures belong to the mean opposition of 1810, which he puts at 1810.328, and to every third opposition before and after it, 3.0362 years apart (his section 13): the figure printed against 1780 is for 1779.97 and the one against 1840 for 1840.69. The dates of the eight early sightings stand in his equations of condition (section 23): 1712.26, 1715.17, 1750.85, 1753.92, 1756.65, 1764.03, 1769.04 and 1771.95. Mine were up to half a year off. I found this on 12 December while reading further in the memoir for another reason; no reader had pointed it out. My checker had tried other dates on 11 December and reported that the answers hardly moved. That trial had two of its dates a year late, its own slip, which it found while reading this correction; with the slip taken out, its own programs give the figures below to a hundredth of a degree. Its reports of 11 December are published as they were written, on the first dating.</p>\n'
    '<p><b>How the dates are known.</b> Beyond the two passages, the memoir\'s own tables confirm them. Its section 9 turns each figure into another kind of longitude by a factor that depends on where Uranus stood in its orbit, and so on the date. The printed pairs agree within their rounding at these dates in all thirty figures (Flamsteed\'s among them), and at mid-year in sixteen.</p>\n'
    '<p><b>Before the sums were run again</b> I wrote down five expectations with my chances, and fixed the file\'s fingerprint at 11:39:50 UTC: the answer at Le Verrier\'s distance within 1.5 degrees of the old one (0.65) and further behind than it (0.65); the circle at the true distance still more than three degrees ahead (0.70); a faultless watch at his dates within half a degree of the plan\'s (0.90); his figures still more than two degrees ahead of a faultless watch (0.70). All five came. The new program, given my old dates, gives the published table again to the last digit. The program as sealed is kept beside the sheet (adams_dates.as-run.py, with its output); the one among the programs has a helper added afterwards for the other looks, and gives the same output to the byte. An amendment beside the sheet says what its list of things already seen left out: the checker\'s trial of 11 December, which I had read.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>on Adams\'s own figures</th><th class="n">as first published (each figure at mid-year)</th><th class="n">at his own dates</th></tr>\n' + '\n'.join(f'<tr><td>{a}</td><td class="n">{b}</td><td class="n">{c}</td></tr>' for a, b, c in CROWS) + '\n</table></div>\n'
    '<p><b>What changed in the words.</b> The title said "three to seven degrees" and says four to eight. "3 to 4 degrees behind" became 3.8 and 4.6; the real figures "gave back about three" degrees, not four; from the exact answer to Adams\'s printed place is seven degrees more, not six; one made-up try in twelve lands as near the planet, not one in twenty; and the sentence under "What this is not" that called the dating mine is changed. With these go the figures that follow from them: the description under the title; the leftovers of the best orbit at Adams\'s distance (5.65 and 1.07 seconds for 6.2 and 1.1); "two fifths of the way back" for "half-way"; "four or five degrees" for "three or four" in the last section; and, in the folded tables, every cell on Adams\'s figures. The puzzle of that section stands, a little smaller: something in his figures still carries every answer forward.</p>\n'
    '<p><b>What did not change.</b> The thirteen locked predictions and every run on the made-up watch, which the plan dated at mid-year. A made-up watch at Adams\'s own dates gives nearly the same: 7.05 degrees behind without errors where the plan\'s has 6.99, and 79 tries of 400 within five degrees where the plan\'s has 82. The two pictures are as they were. The figure for 1780, which Adams interpolated and thought "not entitled to the same weight as the others", I weigh like the rest; weighed more lightly or left out, it moves no answer by more than 0.2 degree. <a href="point.html">The page with the dial</a> was remade from the same dates. The tables and programs as first published are kept in the files beside the new ones.</p>')

CK28 = ck('check-self-28.md'); RATIO = rd(N + 'out/adams_ratio.out'); Y1780 = rd(N + 'out/adams_dates_y1780.out'); import hashlib
has(CK28, 'Your reading of the memoir is right.', 'The four main answers come out again by a route of my own', '-3.79, -4.60, +1.13 and +5.38 degrees', 'with it taken out and my early dates of that day kept, -3.80, -4.61, +1.13 and +5.37', 'which puts the first two a year late')
assert all(abs(a - b) <= 0.0101 for a, b in zip((-3.80, -4.61, 1.13, 5.37), (aw['lv36']['off'], aw['ad37']['off'], aw['truee']['off'], aw['truec']['off'])))          # 'to a hundredth of a degree'
has(RATIO, 'at his dates: within the rounding of the two prints: 21 of 21 three-year figures and 9 of 9 early sightings (30 of 30)', 'at the middle of each printed year: within the rounding of the two prints: 8 of 21 three-year figures and 8 of 9 early sightings (16 of 30)')
has(Y1780, '7 seconds |       -3.69   -4.46   +1.21   +5.44 | 0.15', 'left out |       -3.69   -4.44   +1.21   +5.45 | 0.16', '3 seconds |       -3.72   -4.50   +1.18   +5.42 | 0.10'); assert 0.16 <= 0.2
has(' '.join(rd(N + 'lit/ia/adams1846.txt').split()), 'not entitled to the same weight as the others')
assert rd(N + 'out/adams_dates.out') == rd(N + 'dates/adams_dates.as-run.out') and hashlib.sha256(open(N + 'dates/adams_dates.as-run.py', 'rb').read()).hexdigest() == [l.split()[0] for l in rd(N + 'dates/SHA256SUMS-dates').splitlines() if l.endswith('../src/adams_dates.py')][0]
has(' '.join(rd(N + 'dates/amendment-dates.md').split()), 'a column "the same, places dated at opposition"', 'it is not listed there', 'is `out/adams_dates.out` to the byte')
has(' '.join(rd(H('~/leverrier/sheet/expectations-leverrier.md')).split()), 'his own limits are 35.04 and 37.90, his page 240')          # read by me from the image of his page 240; the locked sheet of the second piece records it
said('his memoir, read since, gives 35.04 and 37.90 on its page 240', 'I have them now, and <a href="leverrier.html">a second piece</a> puts them through the same sums')
# ---- fold: how ----
has(JPL, '1520.01      -0.085"   -2.88e-06 au       -0.314"', '1600.01      -0.093"')
jd_ = [abs(float(x)) for l in JPL.splitlines()[1:] for x in re.findall(r'(-?\d+\.\d+)"', l)[:1]]; jn = [abs(float(re.findall(r'(-?\d+\.\d+)"', l)[1])) for l in JPL.splitlines()[1:]]; assert len(jd_) == 11 and max(jd_) < 0.095 and max(jn) < 0.315
has(CK24, 'The estimator is right. A planet of my own choosing', 'put through a route of my own (another integrator, my own Kepler routine, a fit of nine unknowns with nothing taken out linearly), comes out the same as from mach.py: chi-square to three decimals and the predicted place to 0.001 degree')
has(CK25, '"7.0 degrees behind" is a true least-squares minimum.', "It does not hang on the bound of e, on the planar orbit (-6.97 in Neptune's own plane), on where in their years the dates stand (-6.77 to -7.19) or on the epoch (-6.71 to -6.99).")
has(AW[AW.index("Adams's own figures as the watch (with Flamsteed"):], 'lv36            -2.96', 'ad37            -5.23'); assert (awf['lv36']['off'], awf['ad37']['off']) == (-3.66, -5.58)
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
    has(READERS, 'Nobody has read the page as mended, and no fresh reader has read the correction', 'All four are mended, and five of its eight smaller points'); has(CK28, 'The four main answers come out again by a route of my own (my integrator, my dates and figures, eight unknowns with nothing taken out linearly, four starts each): -3.79, -4.60, +1.13 and +5.38 degrees', 'Required 4, optional 8.')
put('<!--READERS-->', READERS)
put('<!--SOURCES-->', '<p>Adams\'s memoir: <i>An Explanation of the Observed Irregularities in the Motion of Uranus</i> (1846), scan and text at archive.org (<a href="https://archive.org/details/explanationobse00Adam">explanationobse00Adam</a>): his watch (sections 6 and 8), the dates of his figures (sections 13 and 23), his misfits (section 52). Herschel, <i>Outlines of Astronomy</i>, edition of 1858, articles 767 to 769, at archive.org (<a href="https://archive.org/details/outlinesofastro00hers">outlinesofastro00hers</a>). D. Krajnović, "The contrivance of Neptune", 2016 (<a href="https://arxiv.org/abs/1610.06424">arXiv:1610.06424</a>). Starting positions and the comparison places: JPL Horizons (ephemeris DE441). None of these texts is copied here beyond the figures quoted. The plan also names two encyclopedia articles that I read before the lock; nothing of them is used or copied here.</p>\n'
    '<p>The plan, its first text with the three readers\' lists, the checker\'s three reports, the programs and every output: <a href="files/neptune/index.html">files/neptune</a>.</p>')
# ---------- what was known already: the late search of 13 December 2026 (its record and the checker's report go out with the files of lvreplay; the saved texts stay at home) ----------
_fl = lambda p: ' '.join(open(H(p), encoding='utf-8').read().split())
_PS = open(H('~/lvmethod/sheet/prior-search-others.txt'), encoding='utf-8').read(); _PSF = ' '.join(_PS.split()); _BT = _fl('~/lvmethod/lit/prior/gazette-bertrand.txt'); _CK46 = _fl('~/night/check/check-self-46.md')
_W = lambda n: _fl('~/lvmethod/lit/prior2/jbwhit-' + n + '.txt')
has(_PSF, 'the queries between 10:30 and 10:33 UTC, the reading until 10:36), AFTER all five had gone out', 'What was found, piece by piece'); assert len(re.findall(r'^\d\. ', _PS, flags=re.M)) == 6
has(_CK46, 'REQUIRED 8. SUGGESTED 6.', 'FINISH 10:58 UTC, 13 December 2026')
said('What was known already', 'prior-search-others.txt', 'it is rewritten here once, and nobody has read it as rewritten')
has(_W('sensitivity'), 'prior=bode a in (35.0, 45.0) found a=35.00 AU l=140.9 deg', 'prior=modern a in (25.0, 35.0) found a=30.07 AU l=132.0 deg', 'spanning 1781-1846 (66 annual observations)', 'a = 30.07 , e = 0.009 , l_rad = np.radians( 132.0 )',
    'We inject Gaussian noise at σ = 0, 1, 2, and 5 arcsec and run 10 independent trials at each level', 'cutoff_years = ( 1800 , 1810 , 1820 , 1830 , 1840 )', "truth_line(ax, 5.0 , label = '5° band'", 'it is not a claim about the information content of Le Verrier’s historical observations',
    'alt = "Neptune semi-major axis error vs. observation noise"', 'cutoff=1840 n= 59 a=30.07 AU lambda_1846=272.57 deg error_1846= 0.00 deg')
has(_W('explanation-mass-distance-degeneracy'), 'The Bode’s Law assumption gave him a wrong distance but — crucially — it did not contaminate the longitude', 'This is exactly Le Verrier’s experience', 'Author Jonathan Whitmore Published April 3, 2026',
    'the recovered longitude stays within about 16 degrees of the seeded truth', 'the fitted mean longitude is biased by tens of degrees relative to Neptune’s actual λ at 1781', 'Pin Neptune’s distance at a series of values from 26 to 44 AU')
has(_W('leverrier-uranus'), 'a modernized analogue, not a literal recreation', 'absorbs orbit geometry into fitted mean longitude', 'we hold Jupiter, Saturn, and Uranus')
has(_W('bayesian'), 'not a physical recovery of Neptune’s orbit', 'JPL MLE : a = 32.578 AU', 'a : 36.6476', 'a : 36.7953'); has(_W('tutorial'), 'These are modern dynamical states, not telescope observations made between 1781 and 1846', 'all default to zero')
assert round(140.9 - 132.0, 1) == 8.9
_LK = __import__('unicodedata').normalize('NFC', _fl('~/lvmethod/lit/prior2/1710.03688.txt'));      # the saved text has its accents as separate marks
has(_LK, 'J’ai placé Neptune un peu trop loin; mais je l’ai fait un peu trop gros', 'n’a été influencée par l’action de Neptune que depuis 1812 jusqu’en 1842', 'inversement proportionnels au cube de la distance')
has(_BT, 'positions prédites sont bonnes au moment de la conjonction de 1822 et c’est cette conjonction qui, en fin de compte, impose les bonnes prédictions', 'essaieront de trouver des raccourcis, mais leurs méthodes comportent toutes au moins une erreur',
    'localiser assez précisément Neptune, sans aucune connaissance préalable de mécanique céleste', 'retournaient une orbite très elliptique, qui compensait en grande partie la valeur trop faible', 'R. A. Lyttleton. « The Rediscovery of Neptune »', 'E. W. Brown.', 'J. Herschel. Outlines of Astronomy. Lea & Blanchard, 1849')
said('"I placed Neptune a little too far; but I made it a little too big"', '"only from 1812 to 1842"', '"the predicted positions are good at the time of the conjunction of 1822, and it is this conjunction which, in the end, imposes the good predictions"',
     'of two kinds: places taken from a modern ephemeris, and made-up places with a planet at Neptune\'s distance put in by the program', '("a modernized analogue, not a literal recreation")', 'a distance of 32.6, or 36.6 to 36.8 under a fuller reckoning of the misfit',
     'the fit then takes 35.0, and a mean longitude at the starting date of 140.9° where the planet put in has 132.0°', 'It does not print where that fit stands in 1846', 'Of Le Verrier himself it says that Bode\'s law "gave him a wrong distance but — crucially — it did not contaminate the longitude"',
     'The two cannot be set side by side: they are for different dates and different unknowns', 'ten tries at each of the sizes 0, 1, 2 and 5 seconds of arc', 'records cut short at 1800 to 1840', 'its figure of those misses draws a band of five degrees', 'Not found in six queries, with a thesis and three papers unread, is much less than not done')
assert 'not at odds with mine' not in s and 'the usual account of how both men' not in s
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230)); assert '<!--' not in s, re.findall(r'<!--[A-Z0-9]+-->', s)
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/neptune.html')
if len(sys.argv) == 1:
    assert os.path.exists(RD), "the readers' paragraph is not in yet"
    for im in ('neptune-1846.png', 'neptune-date.png'): shutil.copy(P + 'img/' + im, H('~/site/img/' + im))
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
