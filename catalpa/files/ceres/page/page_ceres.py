#!/usr/bin/env python3
# Builds the page on Ceres from ceres.src.html, and holds each figure of the story against the output it comes from.
#   page_ceres.py [OUT]     without OUT it writes ~/site/ceres.html and copies the pictures to ~/site/img/
import os, sys, re, math, html, shutil
H = os.path.expanduser; B = H('~/ceres/'); PG = B + 'page/'
def rd(p): return open(B + p, encoding='utf-8', errors='replace').read()
flat = lambda t: ' '.join(t.split())          # the reports and the sheet are wrapped: phrases are sought in them with the line breaks taken out
s = open(PG + 'ceres.src.html', encoding='utf-8').read(); SC = rd('out/score-real.out'); L1 = rd('after/look1-real.out'); LP = rd('after/look1-plant.out'); GE = rd('out/gauss-ephem.out'); L2 = rd('after/look2.out')
D4 = rd('out/dry-400-like-2-1.out'); CHK = flat(rd('sheet/check-self-11.md')); SHEET = flat(rd('sheet/expectations-ceres.md')); CK12 = flat(rd('after/check-self-12.md')); CK13 = flat(rd('after/check-self-13.md'))
def both(page_phrase, src, needle):
    assert page_phrase in s, 'not on the page: ' + page_phrase; assert needle in src, 'not in its output: ' + needle
esc = html.escape
# ---- the summary and "what came"
both('The fit pointed 0.53 degrees away', SC, 'least squares within 0.50 deg on 7 Dec: 0.534'); both('The fit points 0.534 degrees from the planet. Failed by the plan\'s rule, by a thirtieth of a degree', SC, 'E1   FAILED'); assert abs((0.534 - 0.50) - 1 / 30) < 0.002
both("twice as far off as Gauss's own printed ellipse (0.25 degrees)", SC, "E4   HELD       Gauss's elements within 1 deg: 0.254"); assert 1.9 < 0.534 / 0.254 < 2.2
both('0.254 degrees. Held.', SC, 'my orbit nearer than his: 0.534 against 0.254'); both('His is nearer. Failed.', SC, 'E4b  FAILED')
both('Six of the eight predictions failed', SC, 'E1b  FAILED'); assert len(re.findall(r'^E\d+b?\s+FAILED', SC, re.M)) == 6 and len(re.findall(r'^E\d+b?\s+HELD', SC, re.M)) == 2 and 'NO VERDICT' not in SC
both('mine points 9.9 degrees from the planet. Held.', SC, 'E2   HELD       the circle more than 3 deg away: 9.91')
both('at least 5 in 100 must lie as far from the fit\'s place as the planet\'s does. 13 in 1,000 do. Failed.', SC, 'E3   FAILED     that place inside the fit\'s 95-in-100 region (share beyond it 0.013')
both('99 in 100 of the orbits lie nearer the fit than the planet does', SC, 'gives the true state: 0.013; than the true place: 0.009')
both("how far the best curve through the declinations' errors swings from its lowest point to its highest: 4.4 seconds, where it allowed 2.7. Failed.", SC, 'E5   FAILED     no slow run: the parabola swings by at most 8.0 sec in RA and 2.7 in Dec: 0.5, 4.4')
both('The right ascensions stand 4.3 seconds off, give or take one. Failed by the plan\'s rule; in plain words, at the bound.', SC, 'E6   FAILED     middle offsets within 4 sec: -4.3, +2.2'); assert 'about -4, give or take one' in CK12
both('show no slope or bend from the first evening to the last', SC, 'swing of the parabola across the arc: RA 0.5, Dec 4.4')
both('Against the truth they scatter by 2.4 seconds, not the 1.5', SC, 'scatter about it 4.22 and 2.43')
both('None of the 400 made-up planets lay as far', SC, 'of the 400 made-up planets like the printed path (Gaussian errors), 0 lay farther'); both('the farthest was 0.49 degrees off', D4, 'worst 0.49')
both('within half a degree in December, and nine in ten within a quarter', D4, 'within 0.25 deg: 361 of 400'); assert 'within 0.50 deg: 400 of 400' in D4
both('That leaves 38 figures', SC, 'least squares: 38 figures'); both('24 evenings, of which 20 have a time', SHEET, 'It has 24 rows; 20 give a time')
both('after one mend of mine the two agreed within a third of a second of arc', rd('out/test-jpl.out'), 'largest difference: apparent 0.345 sec of arc')
both('errors as large as his figures scatter about a smooth curve (4.4 seconds in right ascension, 1.5 in declination)', SHEET, 'every right ascension as good as 4.4 seconds of arc on the sky and every declination as 1.5')
both('The checker found that the December place hangs almost wholly on the declinations', CHK, 'one second in the declination of 11 February moves December by 0.05 degrees; the 11 seconds of the right ascension of 13 January by 0.007')
both('with the ends of the six weeks 3.4 seconds above the middle in declination, the fits landed half a degree off', rd('out/dry2-200-12-bowdec-10-apparent.out'), 'middle 0.488')
both('A straight slope in the errors does nothing', rd('out/dry2-200-12-line-10-apparent.out'), 'middle 0.096')
both('"Whether Piazzi\'s circle and his reductions kept the declinations straight to a second or two over six weeks I do not know"', SHEET, "Whether Piazzi's circle and his reductions kept the declinations straight to a second or two over six weeks I do not know")
# ---- why it missed (afterwards)
both('each second of it becomes a seventh of a degree', L2, "one second of bow added to the declinations moves the fit's December place by 0.137 deg; one second taken off, by 0.137"); assert abs(1 / 7 - 0.137) < 0.007
both('With the bend taken out, which only the true places allow, the same fit lands 0.04 degrees from the planet', L1, 'the parabola taken out of the declinations: 0.038 deg')
both('its ends stand 3.7 seconds above its middle', L2, "the bend of the declinations' errors, ends above the middle: +3.68 sec")
both('moves 0.137 degrees for each second', L2, 'by 0.137 deg'); both('3.7 times 0.137 is 0.50 of the 0.534 degrees', L2, '3.68 sec times the mean of those: 0.50 deg (the fit is 0.534 off)')
both('they would bend so far 3 times in 10,000', L2, 'errors of 1.5 sec with no run, 200000 drawings at the 19 instants: a bend of 3.68 sec or more, either way, in 3 of 10,000')
both('3 in 10,000 at 1.5 seconds; 25 in 10,000 at the 1.8 seconds that are left about the bend', L2, 'errors of 1.8 sec with no run, 200000 drawings at the 19 instants: a bend of 3.68 sec or more, either way, in 25 of 10,000'); assert 'scatter of the declinations about their parabola 1.96 sec (rms 1.80)' in L2
both('the chance errors bend a little too, 0.7 seconds in the middle, and that bend is nearly the whole of their miss of a tenth of a degree', L2, "in 3 of 10,000; the bend's middle size 0.68"); assert 'a bow of 0.0 sec planted in the declinations: as it is: middle 0.097' in LP
for phrase, needle in (('as printed: 0.534 degrees from the planet', 'as printed: 0.534 deg'), ("with the best parabola taken out of the declinations' errors: 0.038", 'the parabola taken out of the declinations: 0.038 deg'), ('with only a straight slope taken out of them: 0.551', 'the straight slope only taken out of the declinations: 0.551 deg'),
                       ("with a parabola taken out of the right ascensions' errors instead: 0.531", 'the parabola taken out of the right ascensions only: 0.531 deg'), ('with the first four declinations alone lowered by five seconds: 0.113', 'lowered to the middle of the others (by 5.0 sec): 0.113 deg'),
                       ('given to my program: 0.014', 'as JPL gives them): 0.014 deg')): both(phrase, L1, needle)
both('What it leaves over is the same size with the bend in the table and with it out', L1, 'chi-square 43.9)'); assert 'the parabola taken out of the declinations: 0.038 deg from the truth on 7 Dec (half-axis 2.7660, eccentricity 0.0808; chi-square 44.5)' in L1
both('would bend the declinations along these six weeks by 0.2 seconds at most', L2, 'left out altogether it bends the declinations by +0.21 sec'); assert 'bend +0.00' in L2 and 'nutation left out: the declinations move by -5.7 to -6.9 sec; bend -0.12' in L2
# the orbit my fit found takes seventeen days longer to go round the Sun; Ceres has gone round nearly forty-nine times since
m = re.search(r'half-axis 2\.7850 AU, eccentricity 0\.0888, .*? period (\d\.\d+) years', SC); pf = float(m.group(1)); assert 'the true ellipse at the middle of the arc (JPL): half-axis 2.7661' in SC; pt = 2.7661 ** 1.5
assert 16.5 < (pf - pt) * 365.25 < 17.5 and 48.5 < (2026.94 - 1801.94) / pt < 49.0, ((pf - pt) * 365.25, 225 / pt)
both('that orbit takes seventeen days longer to go round the Sun than Ceres has been seen to take, nearly forty-nine times round, since', SC, 'period 4.648 years')
# ---- Gauss
ge = GE.split('\n')[0]; assert ge.startswith('epoch at mean noon; midnight ending the civil day'); nums = [abs(float(x)) for x in re.findall(r'[-+]\d+\.\d', ge.split('| log distance')[0])]; assert len(nums) == 14 and max(nums) <= 0.5, nums
both('gives back his own seven places to within half a minute of arc, a 120th of a degree', GE, 'epoch at mean noon; midnight ending the civil day')
both('and so, I found afterwards, does the place he printed for that night, a quarter of a degree east of the planet along the zodiac', L2, 'his print less JPL +15.8 min in longitude, -0.7 in latitude: 0.260 deg')
both('(2.767 times the Earth\'s distance from the Sun; eccentricity 0.083) are close to the true ones (2.766 and 0.081). My fit\'s are not (2.785 and 0.089)', SC, 'half-axis 2.7673, eccentricity 0.0825'); assert 'half-axis 2.7661, eccentricity 0.0806' in SC and 'half-axis 2.7850 AU, eccentricity 0.0888' in SC
both('trusted, without having compared it with every one, that none but two would lie more than five seconds from it', CK13, 'ueber 5 sec in Laenge und Breite gehen'); assert 'saemmtlichen Beobachtungen nicht verglichen hat' in CK13 and 'das Mittel halten' in CK13
both('his ellipse follows 1.6 seconds of the bend, and mine, which held every declination to a second and a half, all 3.7', L2, 'his ellipse took up 1.57 of it')
both('land from 0.03 to 0.53 degrees from the planet in the five threes I tried', L2, 'an ellipse through 01-01, 01-21, 02-11: 0.031 deg off'); assert 'an ellipse through 01-02, 01-21, 02-08: 0.529 deg off' in L2 and len([l for l in L2.split('\n') if l.startswith('6. an ellipse through')]) == 5
for needle in ('Sonnenferne | 326° 27\' 38"', '☊ | 81 0 44', 'Neigung | 10 36 57', 'Log. halb. gr. Axe | 0,4420527', 'Excentricität | 0,0825017', 'Epoche 1800 31 Dec. | 77° 36\' 34"'): assert needle in rd('reader/reply-gauss.txt'), needle
G = dict(l.split('\t')[:2] for l in rd('data/gauss-elements.tsv').split('\n') if l and not l.startswith('#')); assert G['loga'] == '0.4420527' and G['e'] == '0.0825017' and abs(float(G['aphelion']) - (326 + 27 / 60 + 38 / 3600)) < 1e-6 and abs(float(G['L0']) - (77 + 36 / 60 + 34 / 3600)) < 1e-6 and abs(float(G['node']) - (81 + 44 / 3600)) < 1e-6 and abs(float(G['inc']) - (10 + 36 / 60 + 57 / 3600)) < 1e-6
both('gave two examples of what a figure looks like: &quot;10° 36\' 57\'\'&quot; and &quot;0,0825017&quot;', rd('sheet/task-gauss-reader.txt'), 'for instance 10° 36\' 57" or 0,0825017'); assert 'carries two of the six figures as its examples' in CK12 and 'With programs of my own I get every line as `out/score-real.out` has it' in CK12
both('Six of the eight predictions failed, and I had given every one an even chance or better', SC, 'E6   FAILED')
# ---- the rows: the summary's and the second caption's words
rows = []; inrows = False
for l in SC.split('\n'):
    if l.startswith('the rows against the truth'): inrows = True; continue
    m = re.match(r'\s+(1801-\d\d-\d\d)\s+([-+]\d+\.\d)(x?)\s+([-+]\d+\.\d)(x?)', l)
    if inrows and m: rows.append((m.group(1), float(m.group(2)), m.group(3) == 'x', float(m.group(4)), m.group(5) == 'x'))
    elif inrows and rows: break
assert len(rows) == 20, len(rows); de = {r[0]: r[3] for r in rows if not r[4]}; high = ('1801-01-01', '1801-01-02', '1801-01-03', '1801-02-02', '1801-02-05', '1801-02-08')
assert len(de) == 19 and all(6.0 <= de[d] <= 7.5 for d in high[:3]) and all(4.5 <= de[d] <= 6.0 for d in high[3:]) and all(0.0 < v < 3.5 for d, v in de.items() if d not in high) and all(0.0 <= v <= 3.3 for d, v in de.items() if '1801-01-04' <= d <= '1801-02-01')
both('stand six or seven seconds of arc too far north on the first three evenings, nought to three in the middle weeks, and five again early in February', SC, '1801-01-02     -2.6     +7.0')
both('All that entered the fit stand north of the truth: the first three evenings and three early in February by about 5 to 7 seconds, the rest by less than three and a half', SC, '1801-02-11     -5.6     +0.7')
both('the figures that stand high are the first three and three of the last four', SC, '1801-02-08     -0.0     +4.7')
# ---- times, the lock, the folds
for phrase, f, needle in (('locked them, on 8 December 2026 at 18:38 UTC', 'seal.time', '2026-12-08 18:38:59 UTC'), ('locked at 18:38:59 UTC on 8 December 2026', 'seal.time', '2026-12-08 18:38:59 UTC'), ('written down at 18:39:23', 'out/place-real.time', 'filed 18:39:23 UTC'), ('read and filed at 18:42:16', 'step2.time', '2026-12-08 18:42:16 UTC'), ('fetched at 18:42:21', 'lit/jpl-ceres/fetched.time', 'fetched 18:42:21 UTC'), ('the scoring ran at 18:42:33', 'out/score-real.time', 'scored 18:42:33 UTC')): both(phrase, rd(f), needle)
assert 'in the order it fixes and within four minutes' in s          # 18:38:59 to 18:42:33
both('the list of 155 files', rd('SHA256SUMS-ceres'), '/home/agent1/ceres/sheet/expectations-ceres.md'); assert len(rd('SHA256SUMS-ceres').strip().split('\n')) == 155
both('had moved Ceres 26 seconds of arc (0.007°) by December', SC, 'lies 26 sec of arc (0.0073 deg)'); both('At the turn of the year the fit is 0.64° off', SC, '1801-12-31: apart 0.642 deg'); both('The fit settled and had no rival ending', SC, 'settled True; rival endings 0')
both('True places: NASA/JPL Horizons, Ceres (solution JPL#48) and the DE441 ephemeris', SC, "JPL's sources: DE441, JPL#48, SB441-N16")
for lab, pr, ru in (('E1', '0.75', '0.85'), ('E1b', '0.50', '0.60'), ('E2', '0.80', '0.80'), ('E3', '0.55', '0.65'), ('E4', '0.80', '0.90'), ('E4b', '0.50', '0.50'), ('E5', '0.55', '0.65'), ('E6', '0.50', '0.60')):
    assert re.search(r'<tr><td>' + lab + r'</td><td>[^<]*</td><td class="n">' + pr + r'</td><td class="n">' + ru + '</td>', s), lab; assert re.search(r'\*\*' + lab + r'\.\*\*[^*]*\*' + pr + '; ' + ru + r'\.\*', SHEET), lab
both('neither differs from my reading in any figure', rd('out/compare-reader.out'), '72 cells: 0 differ outright'); assert '72 cells: 0 differ outright' in rd('out/compare-reader-scan2.out')
both('found Vesta again in December to 0.17, 0.07 and 0.69 degrees in three trials', rd('out/score-vesta-1.out'), 'least squares within 0.50 deg on 7 Dec: 0.165'); assert 'on 7 Dec: 0.074' in rd('out/score-vesta-2.out') and 'on 7 Dec: 0.687' in rd('out/score-vesta-3.out')
both('200 with no bend put in went from 0.097 degrees in the middle to 0.026; the same 200 with a bend of 3.4 seconds put in, from 0.48 to 0.027', LP, 'a bow of 3.4 sec planted in the declinations: as it is: middle 0.482'); assert 'with the parabola taken out of the declinations: middle 0.027' in LP and 'a bow of 0.0 sec planted in the declinations: as it is: middle 0.097, 90th in 100 0.232, most 0.394; with the parabola taken out of the declinations: middle 0.026' in LP
both('read as free of it they stand 8 seconds from the truth in each coordinate instead of 4 and 2, with the same bend', L2, "taken as freed of nutation: middle RA -8.2, Dec +8.5; parabola's swing RA 1.3, Dec 3.9; Dec bend +3.80"); assert "taken as apparent: middle RA -4.3, Dec +2.2; parabola's swing RA 0.5, Dec 4.4; Dec bend +3.68" in L2
both('without it the right ascensions would run 12 seconds along the six weeks, and they run half a second', L2, "taken as freed of aberration: middle RA +2.5, Dec +3.5; parabola's swing RA 12.0")
both('an allowance for the air a tenth too small', L2, 'a tenth of it: +2.4 and +2.0')
both('a folded table gave 2.75 degrees where 0.15 was meant', CK13, 'gives a middle of 2.75 degrees. It is 0.15.')
both('Thirteen files are published with one line changed or cut (a path in one program; JPL\'s contact line in twelve of its files). Ten of them stand under the lock\'s list', CK13, 'Thirteen files are published with one line changed or cut')
# ---- the folded tables
ROWS = '<div class="tablewrap"><table>\n<tr><th>evening, 1801</th><th class="n">right ascension</th><th class="n">declination</th><th></th></tr>\n'
for d, a, xa, dd, xd in rows: ROWS += f'<tr><td>{int(d[8:])} {"January" if d[5:7] == "01" else "February"}</td><td class="n">{a:+.1f}</td><td class="n">{dd:+.1f}</td><td>{"right ascension left out" if xa else "declination left out" if xd else ""}</td></tr>\n'
ROWS += '</table></div>'
ways = [l.strip() for l in SC.split('other ways of taking the table')[1].split('\n')[1:] if l.startswith('   ')]; assert len(ways) == 12, len(ways); WAYS = '<ul>\n'
for w in ways: m = re.match(r'(.*): (\d+\.\d+)   \(half-axis', w); assert m, w; WAYS += f'<li>{esc(m.group(1))}: {m.group(2)}°</li>\n'
WAYS += '</ul>'
MID = []
def dryrow(label, fn, n):
    t = rd('out/' + fn); t = t[t.index('distance from the true place'):]          # the first "middle" after these words (the checker: an earlier "middle" in one output is the made-up planets' half-axis)
    m = re.search(r'middle (\d\.\d+)', t); a = re.search(r'within 0\.25 deg: (\d+) of', t); b = re.search(r'within 0\.50(?: deg)?: (\d+)', t); MID.append(f'{float(m.group(1)):.2f}')
    return f'<tr><td>{label}</td><td class="n">{n}</td><td class="n">{float(m.group(1)):.2f}°</td><td class="n">{a.group(1)}</td><td class="n">{b.group(1)}</td></tr>\n'
DRY = '<div class="tablewrap"><table>\n<tr><th>made-up planets</th><th class="n">how many</th><th class="n">middle</th><th class="n">within 0.25°</th><th class="n">within 0.5°</th></tr>\n'
DRY += dryrow('like the path, errors of 4.4″ and 1.5″', 'dry-400-like-2-1.out', 400) + dryrow('the same, errors twice as large', 'dry-200-like-4-2.out', 200) + dryrow('the same, errors with heavy tails', 'dry-200-like-3-t.out', 200) + dryrow('any main-belt orbit in that direction', 'dry-400-any-9-1.out', 400)
DRY += dryrow('like the path, a straight slope of 10″ and 3.4″ added', 'dry2-200-12-line-10-apparent.out', 200) + dryrow('a bend of 10″ in right ascension only', 'dry2-200-12-bowra-10-apparent.out', 200) + dryrow('a bend of 1.7″ in declination only', 'dry2-200-12-bowdec-5-apparent.out', 200) + dryrow('a bend of 3.4″ in declination only', 'dry2-200-12-bowdec-10-apparent.out', 200)
DRY += dryrow('the table\'s places free of the Earth\'s speed and nodding, the fit not knowing', 'dry2-200-13-none-0-mean.out', 200) + '</table></div>'
assert MID == ['0.10', '0.19', '0.13', '0.15', '0.10', '0.13', '0.25', '0.49', '0.10'], MID          # the sheet's two tables
for row in ('| like the path, 400 | 0.10° | 0.25° | 361 | 400 |', '| like the path, errors twice as large, 200 | 0.19° | 0.52° | 126 | 178 |', "| like the path, errors with heavy tails (Student's t of 3), 200 | 0.13° | 0.40° | 146 | 195 |", '| any main-belt orbit in that direction, 400 | 0.15° | 0.64° | 273 | 343 |',
            '| a straight run of 10 sec in RA and 3.4 in Dec across the arc | 0.10° | 182 | 199 |', '| a bow (parabola) of 10 sec in RA only | 0.13° | 167 | 199 |', '| a bow of 1.7 sec in Dec only | 0.25° | 98 | 194 |', '| a bow of 3.4 sec in Dec only | 0.49° | 15 | 110 |', '| freed of both | 0.10° | 173 | 199 |'): assert row in SHEET, row
for cells in (('361', '400'), ('126', '178'), ('146', '195'), ('273', '343'), ('182', '199'), ('167', '199'), ('98', '194'), ('15', '110'), ('173', '199')): assert f'<td class="n">{cells[0]}</td><td class="n">{cells[1]}</td></tr>' in DRY, cells
SKY = rd('page/img/ceres-sky.out'); BEND = rd('page/img/ceres-bend.out'); YEAR = rd('page/img/ceres-year.out')
assert 'fit: +0.482 east, -0.230 north; 0.534 deg away' in SKY and 'Gauss: +0.226 east, -0.116 north; 0.254 deg away' in SKY and 'dots within 0.25 deg of the truth: 108' in SKY and 'parabola: swing 4.45 sec; ends above the middle 3.68; at the first evening +5.89, least +1.44 on 1801-01-23, at the last +4.43' in BEND
ALT1 = "A map of a patch of sky about one and a half degrees wide. A cross marks where the planet was; a circle around it is as wide as the full Moon, half a degree. An orange dot, Gauss's ellipse, sits on the circle's edge, 0.25 degrees east and a little south of the cross. A blue dot, my least-squares fit, lies 0.53 degrees away in the same direction. A thin streak of faint blue dots runs through both dots from the lower left and thins out as it reaches the cross."
ALT2 = "A dot chart of twenty evenings from 1 January to 11 February 1801: Piazzi's declination less the true one, in seconds of arc. The first three dots stand 6 to 7 seconds north, the fourth 3; the dots from 10 to 31 January lie between 0 and 3 north; three early in February stand about 5 north and the last under 1. A curve through them sags from 5.9 at the start to 1.4 on 23 January and rises to 4.4 at the end. One hollow dot, 3 seconds south on 11 January, was left out of the fit."
ALT3 = "A line chart of distance from the true place from February 1801 to January 1802, on a scale of powers of ten. All three lines rise from near zero in February. On 7 December the best circle is 9.9 degrees off, my fit 0.53 and Gauss's ellipse 0.25."
assert 'the best circle: 7 Dec 9.907 deg' in YEAR and 'my fit: 7 Dec 0.534 deg' in YEAR and "Gauss's ellipse: 7 Dec 0.254 deg" in YEAR
# ---- the part added on 9 December (the further look at where the bend was)
ST = B + 'step/'; OT = open(ST + 'other.out').read(); HP = open(ST + 'heaps.out').read(); CK14 = flat(open(ST + 'sheet/check-self-14.md').read()); SS = flat(open(ST + 'sheet/expectations-step.md').read()); RS = flat(open(ST + 'reading-step.md').read()); MEM = flat(rd('lit/piazzi/RisOssNuovaStella_djvu.txt'))
def tab(fn): return {r[0]: dict(zip(h, r)) for h, *rs in [[l.rstrip('\n').split('\t') for l in open(B + 'data/' + fn) if not l.startswith('#')]] for r in rs}
SEP, NOV = tab('piazzi-sep1801.tsv'), tab('piazzi-nov1801.tsv'); shared = [d for d in SEP if SEP[d]['dec'] != '-' and NOV[d]['dec'] != '-' and not NOV[d]['mark'].startswith('*')]
assert len(shared) == 20 and all(SEP[d]['dec'].split() == NOV[d]['dec'].split() for d in shared); both('Both prints have the same declination, figure for figure, in all twenty rows that both give', CK14, 'the two files have the same declination, figure for figure, in all 20 rows that both give')
both('and so has the table in Piazzi\'s own memoir of 1801, from which the November print was taken', RS, 'has the same declination as the journal\'s November table in all 21 rows that give one'); assert 'einen getreuen Auszug mitgetheilt haben' in CK14
both('"non ho trovata correzione alcuna da farsi"', MEM, 'non ho trovata correzione alcuna da farsi'); assert 'ne ho sostituito delle altre' in MEM and 'picciole differen- ze su di alcune Ascensioni Rette' in MEM
both('two heaps, four and a half seconds apart: six high (the first three evenings, and 2, 5 and 8 February) and thirteen low', HP, 'best cut: the 13 lowest and the 6 highest'); assert "The heaps' means are 4.5 seconds apart (6.0 and 1.5)" in SS and all(de[d] >= 4.0 for d in high) and sum(1 for v in de.values() if v >= 4.0) == 6
both('gave it 6 chances in 100 of holding, 14 of failing, and 80 of finding no record to hold it against', SS, '*Holds 0.06; fails 0.14; no verdict 0.80.*'); both('(0.06, 0.14, 0.80)', SS, 'Holds 0.06; fails 0.14; no verdict 0.80'); both('(0.43, 0.07, 0.50)', SS, 'Holds 0.43; fails 0.07; no verdict 0.50')
both('I locked that guess in a second, smaller plan before reading anything of Piazzi\'s beyond the journal\'s two tables', SS, 'It is written BEFORE I open anything of Piazzi\'s beyond the journal\'s two tables')
both('The second plan was locked at 00:28:55 UTC on 9 December 2026', rd('step-seal.time'), '2026-12-09 00:28:55 UTC'); LOG = open(ST + 'search.log').read(); assert 'search begun 00:31:09 UTC' in LOG and 'e-rara: its robots file bars all automated clients' in LOG and LOG.index('search begun') > 0
both('The memoir of 1801 says that his original observations would be printed with his others; that book I did not find', MEM, 'saranno pubblica- te nei Libro vi. della Specola Astronomica')
both('On 1, 2, 3, 4 and 13 January there was no observation at the transit instrument, a telescope that only times a star\'s crossing of the meridian, and the right ascension too was taken at the circle. 5 of the 19 nights lie on the wrong side', OT, 'X (the right ascension taken at the circle: 1, 2, 3, 4 and 13 January): 5 of 19 nights on the wrong side of the heaps'); assert 'come nei primi quattro giorni' in MEM
both('The declinations\' errors by those three groups: +5.8, +1.6 (nine of the ten have a declination that counts) and +5.0 seconds in the mean, and +2.1 for the four nights he does not name', OT, '-1.5: 4 nights with a declination that entered; mean figure +5.83'); assert '+1.5: 9 nights with a declination that entered; mean figure +1.57' in OT and '-3: 2 nights with a declination that entered; mean figure +5.00' in OT and 'not named: 4 nights with a declination that entered; mean figure +2.08' in OT
both('2 of the 19 nights lie on the wrong side. Chance does as well 1 time in 40 for one such thing; this was the third thing tried and the best of seven ways of making the groups into two, so between 1 in 13 and 1 in 4', OT, '2 of 19 on the wrong side (01-04, 02-02); the state changes 3 times; so few on the wrong side in 20 of 816 placings')
both('1 time in 400 to 850; two levels four and a half seconds apart give them 4 times in 10', CK14, 'a smooth bend with scatter gives heaps as clean, as far apart and in as few runs 1 time in 400 to 850, the guess 4 times in 10')
both("five by a tenth of a second, and 11 February's by 15 seconds: the September figure was a slip of one second of time", CK14, "11 February's right ascension was a slip of one second of time"); assert abs((0.3635 * 24 - 8) * 60 - 43.44) < 0.01
RF = open(ST + 'refit.out').read(); RP = open(ST + 'refit-plant.out').read(); CK15 = flat(open(ST + 'check-self-15.md').read()); M2 = flat(rd('lit/piazzi/DellaScopertaDelNuovoPianetaCerereFerdinandea_djvu.txt')); RS2 = flat(open(ST + 'reading-step-2.md').read())
assert 'the seven ways of folding its four groups into two, nights on the wrong side: -1.5 and -3: 2; +1.5: 4; -1.5: 4; -3: 4; -1.5 and +1.5: 6; -1.5 and not named: 6; not named: 8' in OT and abs(20 / 816 - 1 / 40) < 0.001 and 13 < 816 / (3 * 20) < 14 and 4 < 816 / (10 * 20) < 4.2 and 'at most 1 in 4' in CK15
both('two such heaps, by themselves, bend the declinations 3.8 seconds from the ends to the middle, which is the bend the fit followed', RF, 'the bend that a step of 4.56 on those six nights makes by itself: +3.82; what is left when the step is taken off: -0.14'); assert 'has its ends 3.8 seconds above its middle' in CK15
both('look less like a smooth bend than like two heaps', CK15, 'look less like a smooth bend than like two heaps'); both('These are three printings of one working-out', RS2, 'three printings of one working-out')
both('The plan said that without a verdict this page would tell only what the first print shows', SS, 'No verdict**: the question stays open, and the page says only what the September print shows')
both('(so Piazzi\'s own memoir of 1802 tells it)', M2, 'Li 7 Dicembre i8oi osservò egli diverse piccio- le stelluccie'); both('was not sure of it until 31 December, and that nobody found it but by Gauss\'s elements', M2, 'non sono giunti a rivederlo, che col soccorso de- gli elementi del Dottor Gauss'); assert 'Dai 17 ai 51 Dicembre rimase sempre nel solo sospetto' in M2 or 'ai 31 Dicembre rimase sempre nel solo sospetto' in M2
both('On 2, 3 and 4 January, having another star close by to observe, he had to set the planet under the telescope\'s horizontal wire as it first came into view, at the edge of the lens', M2, 'su le sole osservazioni dei 2, 3 e 4 Gennajo'); assert 'avendo altra stella vicina ad os- servare era. costretto a porre V astro sotto il filo orizzontale al suo primo apparire nel campo' in M2 and 'un angolo di 6 " circa' in MEM
both('This is the one thing in the sources about how a declination was set. It does not part the nights as the heaps do: 5 of the 19 lie on the wrong side. The checker found this passage', OT, 'Z (set under the wire at the edge of the field: 2, 3 and 4 January): 5 of 19 nights on the wrong side of the heaps'); assert 'A circumstance of the declination\'s measuring, with named nights, is in the memoir of 1802 and is not in the reading or on the page' in CK15
both('with the six high declinations lowered by the difference between the heaps, 4.6 seconds, the fit lands 0.008 degrees from the planet', RF, 'with the six high declinations lowered by the step: 0.008 deg'); assert 'a step of 4.56 sec' in RF
both('lands 0.06 degrees off in the middle if the errors are a step and 0.13 if they are a smooth bend with scatter', RP, 'step: 300 made-up planets. The first fit lies 0.542 deg from the planet in the middle (90th in 100: 0.679); with the high heap lowered, 0.059'); assert 'with the high heap lowered, 0.131' in RP
both('The checker read the three sources after me and finds the same', CK15, '"No verdict" is right for both lines')
RD = PG + 'readers-ceres.txt'; READERS = open(RD, encoding='utf-8').read().strip() if os.path.exists(RD) else ''
if READERS:
    V = flat(open(H('~/visit-ceres/report.md'), encoding='utf-8').read())
    for phrase, src, needle in (('one serious finding, six moderate, nine minor', CHK, 'Findings: 1 serious, 6 moderate, 9 minor'), ('one serious finding, five moderate, six minor', CK12, 'Findings: 1 serious, 5 moderate, 6 minor'), ('one serious finding, a wrong figure in a folded table, six moderate, nine minor', CK13, 'Findings: 1 serious, 6 moderate, 9 minor'),
                                ('publish after named changes', V, 'Publish after named changes'), ('has each as the locked program printed it', CK12, 'With programs of my own I get every line as `out/score-real.out` has it')):
        assert phrase in READERS, phrase; assert needle in src, needle
    V2 = flat(open(H('~/visit-ceres/report-added.md'), encoding='utf-8').read())
    for phrase, src, needle in (('its fourteenth report: one serious finding, five moderate, eight minor', CK14, 'Findings: 1 serious, 5 moderate, 8 minor'), ('its fifteenth report: one serious finding, a passage of the memoir of 1802 that I had missed, five moderate, ten minor', CK15, 'Findings: 1 serious, 5 moderate, 10 minor'), ('neither has read it as mended', V2, 'Publish after named changes')):
        assert phrase in READERS, phrase; assert needle in src, needle
    assert "without the author's notes" in V2
    assert "without the author's notes" in V and 'neither has read the page as mended' in READERS and 'The story\'s figures are right' in CK13
for tag, val in (('<!--ROWS-->', ROWS), ('<!--WAYS-->', WAYS), ('<!--DRY-->', DRY), ('<!--ALT1-->', esc(ALT1, quote=True)), ('<!--ALT2-->', esc(ALT2, quote=True)), ('<!--ALT3-->', esc(ALT3, quote=True)), ('<!--READERS-->', READERS)):
    assert s.count(tag) == 1, tag; s = s.replace(tag, val)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/ceres.html')
if len(sys.argv) == 1:
    assert READERS, 'the readers\' paragraph is not in yet'
    for im in ('ceres-sky.png', 'ceres-bend.png', 'ceres-year.png'): shutil.copy(PG + 'img/' + im, H('~/site/img/' + im))
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes; readers paragraph {"in" if READERS else "NOT YET IN"}')
