# page_series.py: builds series.html from series.src.html. Every figure in the page's words is held against an output
# line of the study (assertions below) and every comparison is reckoned here; the folded tables are made from the outputs.
#   page_series.py [OUT.html]   (no argument: ~/site/series.html with its picture; then the readers' paragraph must exist)
import os, re, sys, math, html, shutil, csv
H = os.path.expanduser; R = H('~/series/'); N = H('~/neptune/'); P = H('~/seriespage/')
rd = lambda p: open(p, encoding='utf-8').read(); flat = lambda t: ' '.join(t.split())
REPLAY, REAL, EXPL, SHEET, VAL2 = (rd(R + f) for f in ('out/replay.out', 'out/real_adams.out', 'out/explore.out', 'sheet/expectations-series.md', 'out/valley2.out'))
MAIN = {h: rd(R + f'out/main2-{h}.out') for h in (1, 2)}; PARTS = {h: rd(R + f'out/parts2-{h}.out') for h in (1, 2)}; TRIES = {h: rd(R + f'out/tries2-{h}.out') for h in (1, 2)}
FIRST = {h: rd(R + f'out/first/firm{h}.out') for h in (1, 2)}; OWN1 = rd(R + 'out/first/own.out'); TFIRST = rd(R + 'out/first/tries2.out'); TSHEET = rd(R + 'sheet/expectations-tries.md')
THEIRS, AD, PLOTS, MEMO, LV = rd(N + 'out/theirs.out'), rd(N + 'out/adams_dates.out'), rd(P + 'plots.out'), flat(rd(N + 'lit/ia/adams1846.txt')), flat(rd(H('~/leverrierpage/leverrier.src.html')))
VT = [r for r in csv.DictReader(open(R + 'out/valley2.tsv'), delimiter='\t')]
s = rd(P + 'series.src.html'); S_FLAT = flat(s)
def put(tag, val):
    global s
    assert tag in s, tag; s = s.replace(tag, str(val))
def has(text, *needles):
    for n in needles: assert n in text, n
def said(*phrases):
    for p in phrases: assert flat(p) in S_FLAT, p
side = lambda v: f'{abs(v):.1f}° {"behind" if v < 0 else "ahead"}'
num = lambda pat, text: float(re.search(pat, text).group(1))
# ---------- the outputs, parsed ----------
def main(h):
    t = MAIN[h]; a, b, c = t[t.index('(a)'):t.index('(b)')], t[t.index('(b)'):t.index('(c)')], t[t.index('(c)'):t.index('(e)')]; d = t[t.index('(d)'):]
    row = lambda sec, name: [float(x) for x in re.search(re.escape(name) + r': chi-square ([\d.]+) at ([+-][\d.]+); e ([\d.]+), mass ([\d.]+); leftovers ([\d.]+) and ([\d.]+)', sec).groups()]
    m = dict(f_his=row(a, 'his figures, eccentricity up to 0.20'), f_his40=row(a, 'his figures, eccentricity up to 0.40'), f_made=row(a, 'figures with no errors, eccentricity up to 0.20'),
             x_his=row(c, 'his figures, eccentricity up to 0.20'), x_his40=row(c, 'his figures, eccentricity up to 0.40'), x_made=row(c, 'figures with no errors, eccentricity up to 0.20'))
    m['own'] = [float(x) for x in re.search(r"Uranus's corrections fitted: chi-square ([\d.]+) at ([+-][\d.]+) \(e ([\d.]+), mass ([\d.]+)\); leftovers ([\d.]+) and ([\d.]+); that is ([\d.]+) above", b).groups()]
    m['print'] = [float(x) for x in re.search(r'on my weights: chi-square ([\d.]+); rms in true longitude early ([\d.]+), three-year ([\d.]+) \(as he prints them, in mean longitude: ([\d.]+) and ([\d.]+)\); that is ([\d.]+) above', b).groups()]
    m['own_untied'] = [float(x) for x in re.search(r'WITHOUT the two tied terms his own printed planet has chi-square ([\d.]+) \(leftovers ([\d.]+) and ([\d.]+)\)', b).groups()]
    m['f_untied'] = [float(x) for x in re.search(r'his figures, WITHOUT the two tied terms \(as the page was first drafted\), eccentricity up to 0.20: chi-square ([\d.]+) at ([+-][\d.]+)', a).groups()]
    m['moves'] = [float(x) for x in re.search(r"the formulas' answer moves ([+-][\d.]+) degrees and exact gravity's ([+-][\d.]+); on his figures the formulas stand ([+-][\d.]+) from exact gravity, on figures with no errors ([+-][\d.]+)", c).groups()]
    m['w'] = {}
    for l in d.splitlines()[1:]:
        g = re.match(r'^\s+(.+?)\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+) \|\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$', l)
        if g: m['w'][g.group(1)] = [float(x) for x in g.groups()[1:]]
    m['hollows'] = re.findall(r'\(e\) every hollow.*?eccentricity up to ([\d.]+): (.*)', t)
    return m
M1, M2 = main(1), main(2)
def parts(h):
    t = PARTS[h]; t1 = t[t.index('(1) what is odd'):t.index('(2) the difference as it stands')]; rows = {}
    for l in t1.splitlines():
        g = re.match(r'^\s+(.+?)\s+\|\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.]+)\s*$', l)
        if g: rows[g.group(1)] = [float(x) for x in g.groups()[1:]]
    left = [float(x) for x in re.search(r"after Uranus's corrections \(as he has them\) are fitted out: ([\d.]+) and ([\d.]+)", t).groups()]
    old = [float(x) for x in re.search(r"the old sightings' part after that fit: (.*)", t).group(1).split()]
    return rows, left, old
(PR1, LEFT1, OLD1), (PR2, LEFT2, OLD2) = parts(1), parts(2)
def tries(h):
    out_ = {}
    for kind in ('independent', 'lasting'):
        for name in ('his formulas', 'exact gravity'):
            g = re.search(rf'{kind} errors, {name}, 400 tries: median ([+-][\d.]+), 16th and 84th of 100 ([+-][\d.]+) and ([+-][\d.]+), spread ([\d.]+); ahead of Neptune (\d+) \([\d.]+\); within [\d.]+ degrees of Neptune \(as near as his printed place\) (\d+) \([\d.]+\); as far forward as on his figures \(([+-][\d.]+)\) or further (\d+)', TRIES[h])
            out_[kind, name] = [float(x) for x in g.groups()]
    return out_
T1, T2 = tries(1), tries(2)
def within(hyp, col, d=1.0):
    r = [(int(x['place']), float(x[col])) for x in VT if x['hypothesis'] == str(hyp)]; lo = min(c for _, c in r); w = [p for p, c in r if c <= lo + d]
    assert all(b - a == 1 for a, b in zip(w, w[1:])), (hyp, col, d); return min(w), max(w), [p for p, c in r if c == lo][0], lo
# ---------- the main figures ----------
own1, own2 = num(r'Adams, first orbit \(a 38.4\).*?on 1 Jan 1847 ([+-][\d.]+)', THEIRS), num(r'Adams, second orbit \(a 37.25\).*?on 1 Jan 1847 ([+-][\d.]+)', THEIRS); assert (own1, own2) == (1.72, 2.41) == (M1['own'][1], M2['own'][1])
i0, i1 = AD.index("Adams's own figures at HIS OWN DATES, without Flamsteed"), AD.index("Adams's own figures at HIS OWN DATES, with Flamsteed"); ad37 = num(r'(?m)^\s+ad37\s+([+-][\d.]+)', AD[i0:i1]); assert ad37 == -4.60 == M2['x_his'][1]
assert (M1['f_his'][1], M2['f_his'][1], M1['x_his'][1], M1['f_made'][1], M2['f_made'][1], M1['x_made'][1], M2['x_made'][1]) == (2.58, 6.67, -5.52, -8.78, -6.56, -8.33, -7.72)
assert M1['f_his'] == M1['f_his40'] and M2['f_his'] == M2['f_his40']          # the bound on the eccentricity does not touch the formulas' best fit
said('<td class="n">1.7° ahead</td><td class="n">2.4° ahead</td>', '<td class="n">2.6° ahead</td><td class="n">6.7° ahead</td>', '<td class="n">5.5° behind</td><td class="n">4.6° behind</td>', '<td class="n">8.8° behind</td><td class="n">6.6° behind</td>', '<td class="n">8.3° behind</td><td class="n">7.7° behind</td>',
     'He printed two places for it, 1.7 and 2.4 degrees ahead of where Neptune then was', 'That planet came out 4.6 degrees behind Neptune', 'It is ahead of Neptune: 2.6 degrees at his first guess for the planet\'s distance and 6.7 at his second',
     'puts the planet 5.5 and 4.6 degrees behind', 'eleven terms for the planet\'s pull on Uranus', 'the full Moon is half a degree across')
src_text = rd(R + 'src/adams_series.py'); has(src_text, 'COEF = {1: (-36.99, 58.97, 5.80 + 0.57, 2.06, 31.25, 48.55, -4.30, -12.14, -93.01, -1.08)', '2: (-42.33, 76.55, 7.25 + 0.40, 2.34, 41.72, 33.93, -4.74, -16.47, -63.41, -0.74)}')          # 9 + 2 = 11 terms each
has(MEMO, 'Hence the principal inequalities of mean longitude'); said('Adams kept what he calls the principal ones')
# his own planets against the least; the two ways on faultless and on real figures
assert (M1['own'][6], M2['own'][6]) == (0.20, 0.54) and (M1['print'][5], M2['print'][5]) == (0.26, 0.60)
said('His own two printed planets fit his figures almost as well as these', 'his own printed planets are a fifth of a unit (first distance) and half a unit (second) above the least that his formulas can reach')
assert abs(M1['moves'][3]) < 1.3 and abs(M2['moves'][3]) < 1.3 and (round(M1['moves'][2]), round(M2['moves'][2])) == (8, 11) and all(m[k][1] < 0 for m in (M1, M2) for k in ('f_made', 'x_made'))
said('On made-up figures with no errors in them the two ways of reckoning agree to about a degree, and both put the planet behind Neptune', 'On those the two ways stand within about a degree of each other, both behind Neptune. On his real figures they stand 8 and 11 degrees apart')
has(THEIRS, 'Adams, first orbit (a 38.4): mass 3.21 Neptunes', 'Adams, second orbit (a 37.25): mass 2.91 Neptunes'); assert (M1['f_his'][3], M2['f_his'][3], M1['x_his'][3], M2['x_his'][3]) == (3.08, 2.75, 1.58, 1.45)
said('3.08 and 2.75 times Neptune\'s mass, where exact gravity wants 1.58 and 1.45. Adams printed 3.21 and 2.91')
assert round(own2 - ad37) == 7 and 6.5 < abs(M2['f_made'][1]) < 9.5 and 6.5 < abs(M1['f_made'][1]) < 9.5 and (round(abs(M2['f_made'][1])), round(abs(M1['f_made'][1]))) == (7, 9)
said("found that Adams's printed place stood seven degrees forward of what exact gravity makes of his own figures", 'With faultless figures his formulas would have sent him seven to nine degrees behind, as exact gravity would')
# ---------- the replay of his table ----------
def rep(h):
    t = REPLAY[REPLAY.index(f'hypothesis {h}:'):]; t = t[:t.index('hypothesis 2:')] if h == 1 else t
    b = [float(x) for x in re.search(r'\(b\).*?rms difference early ([\d.]+), three-year ([\d.]+), largest ([\d.]+); without his two tied terms \(cos 2nt, sin 2nt\): ([\d.]+), ([\d.]+), largest ([\d.]+);.*?run from ([+-][\d.]+) to ([+-][\d.]+)', t).groups()]
    c = [float(x) for x in re.search(r'\(c\).*?rms difference early ([\d.]+), three-year ([\d.]+), largest ([\d.]+)', t).groups()]
    d = [float(x) for x in re.search(r'\(d\).*?rms difference early ([\d.]+), three-year ([\d.]+), largest ([\d.]+) \(his column runs from ([+-][\d.]+) to ([+-][\d.]+)\)', t).groups()]
    e = [float(x) for x in re.search(r'\(e\).*?rms difference early ([\d.]+), three-year ([\d.]+), largest ([\d.]+); his printed leftovers: rms early ([\d.]+), three-year ([\d.]+); mine: ([\d.]+), ([\d.]+)', t).groups()]
    a = [float(x) for x in re.search(r"\(a\).*?largest difference ([\d.]+);.*?largest ([\d.]+)", t).groups()]
    return a, b, c, d, e
RP1, RP2 = rep(1), rep(2)
assert max(RP1[3][2], RP2[3][2]) <= 0.30 and max(RP1[1][2], RP2[1][2]) <= 0.20 and max(RP1[4][2], RP2[4][2]) <= 0.31 and (RP1[3][3], RP1[3][4]) == (-269.4, 365.8) and RP1[0] == [0.0, 0.0] and RP2[0] == [0.0, 0.0]
assert (RP1[4][3], RP1[4][4], RP2[4][3], RP2[4][4]) == (6.21, 1.24, 6.29, 1.22) and (round(RP1[1][7], 1), round(RP2[1][7], 1)) == (3.0, 1.4)
said('my copy gives his table back at every date to within 0.3 of a second of arc, on numbers that run up to 366', "my typing of his formulas gives the planet's part at every date to within 0.3 of a second, on numbers that run from 269 below nought to 366 above",
     "From his printed corrections of Uranus's orbit I get the other part to within 0.2. The two together leave on his figures what he prints as left over", 'They are waves of 3.0 and 1.4 seconds at his solutions, where a three-year figure is trusted to 1.5')
assert round(M2['own_untied'][1], 1) == 7.3 and round(RP2[4][3], 1) == 6.3 and M1['own_untied'][0] > 2.5 * M1['f_untied'][0] and (M1['f_untied'][1], M2['f_untied'][1]) == (3.50, 10.03)
has(FIRST[1], 'his figures chi-square 18.34 at +3.50'); has(FIRST[2], 'his figures chi-square 18.41 at +10.03'); has(OWN1, 'chi-square 54.0; its planet on 1 January 1847 +1.72', 'chi-square 26.7; its planet on 1 January 1847 +2.41')
said('his leftovers coming out at 7.3 seconds where he prints 6.3', 'Adams corrects Uranus\'s orbit with six terms; my program had four')
changed = sum(1 for a, b in ((3.50, 2.58), (10.03, 6.67), (-8.01, -8.78), (-2.97, -6.56), (2.65, 3.08), (2.36, 2.75)) if abs(a - b) > 0.05); assert changed == 6          # every formulas figure of the first draft's table and masses moved; exact gravity's did not
said('The first draft of this page was wrong in half its numbers')
# ---------- the old sightings taken apart ----------
PK = ('nothing', "the old sightings' part", "Flamsteed's two (1712, 1715) alone", 'the six of 1750 to 1771 alone', "the three-year figures' part", 'both (his figures)')
n1, o1, f1, s1, t1, b1 = (PR1[k] for k in PK); n2, o2, f2, s2, t2, b2 = (PR2[k] for k in PK)
assert (n1[0], n2[0], n1[3], n2[3]) == (-8.78, -6.56, -8.33, -7.72) and (b1[0], b1[3], b2[0], b2[3]) == (2.58, -5.52, 6.67, -4.60)
mv = lambda a, b, k: round(a[k] - b[k], 2)
assert (round(mv(o1, n1, 0)), round(mv(o2, n2, 0))) == (10, 9) and (round(mv(o1, n1, 3)), round(mv(o2, n2, 3))) == (-5, -4) and (round(mv(t1, n1, 0)), round(mv(t2, n2, 0))) == (4, 5) and (round(mv(t1, n1, 3)), round(mv(t2, n2, 3))) == (7, 7)
assert (round(mv(f1, n1, 0)), round(mv(f2, n2, 0))) == (7, 7) and mv(f1, n1, 0) > 0.6 * mv(o1, n1, 0) and mv(f2, n2, 0) > 0.6 * mv(o2, n2, 0)
assert OLD1 == OLD2 == [30.0, 20.9, -7.9, -1.8, -10.8, -11.1, -4.8, 6.6] and max(abs(x) for x in OLD1[2:]) <= 11.1 and LEFT1 == LEFT2 == [14.6, 1.63]
LD = rd(H('~/leverrier/after/looks-D.out')); has(LD, 'the eight early figures alone           +2.68   -4.38   -4.40   -6.54', 'the 21 three-year figures alone         +1.69   +7.13   +7.24   +6.34'); assert abs(mv(o2, n2, 3) - (-4.40)) < 0.02 and abs(mv(t2, n2, 3) - 7.24) < 0.02          # the second piece's look, the same cut, by exact gravity
said("What is odd in those eight moves the formulas' answer 9 or 10 degrees forward and exact gravity's 4 or 5 back",
     "With the eight old sightings' part alone, the formulas' answer moves 10 degrees forward at the first distance and 9 at the second. Exact gravity's answer moves the other way, 5 and 4 degrees back",
     "The 21 later figures' part alone moves both forward, the formulas by 4 and 5 degrees and exact gravity by 7", "Flamsteed's sightings of 1712 and 1715 stand 30 and 21 seconds from the faultless figures, where the other six stand within 11, and those two alone move the formulas' answer 7 degrees forward",
     'His old sightings stand further from the faultless figures than the 7 seconds I allowed: 15 seconds, taken together')
has(flat(rd(N + 'lit/ia/adams1846.txt')), 'Flamsteed')
assert mv(o1, n1, 0) > 2 * mv(t1, n1, 0) and mv(o2, n2, 0) > 1.5 * mv(t2, n2, 0)          # 'chiefly' the old sightings, for the formulas
said('It was chiefly his eight old sightings, read through formulas cut short')
has(LV, 'the orbit that put him near the planet is one that exact gravity cannot square with the old sightings; his own reckoning, by series, could')
said('the orbit that put him near the planet is one that exact gravity cannot square with the old sightings, and his own formulas could')
# ---------- the made-up sets, the valley, the weights ----------
fi1, xi1, fi2, xi2 = T1['independent', 'his formulas'], T1['independent', 'exact gravity'], T2['independent', 'his formulas'], T2['independent', 'exact gravity']
assert (round(xi1[3]), round(xi2[3])) == (3, 3) and 6 <= round(fi1[3]) <= 8 and 6 <= round(fi2[3]) <= 8 and (round(fi1[3]), round(fi2[3])) == (6, 8) and (fi1[7], fi2[7]) == (1, 11)
assert all(5.5 < T[k, 'his formulas'][3] < 8.0 and 2.6 < T[k, 'exact gravity'][3] < 3.1 for T in (T1, T2) for k in ('independent', 'lasting'))
said('By exact gravity the answers scatter 3 degrees to either side of their middle; by his formulas 6 to 8', 'Chance errors of that size seldom carry the formulas as far forward as his real figures did: 1 set of 400 at the first distance, 11 at the second')
W = {(h, c): within(h, c) for h in (1, 2) for c in ('formulas20_his', 'exact20_his', 'formulas20_made', 'exact20_made', 'formulas40_his', 'exact40_his')}
assert (W[1, 'formulas20_his'][:3], W[2, 'formulas20_his'][:3], W[1, 'exact20_his'][:3], W[2, 'exact20_his'][:3]) == ((-1, 5, 3), (1, 11, 7), (-8, -3, -6), (-7, -2, -5)) and W[1, 'formulas40_his'][:2] == (-1, 5) and W[2, 'formulas40_his'][:2] == (1, 11)
assert W[1, 'formulas20_his'][0] < own1 < W[1, 'formulas20_his'][1] and W[2, 'formulas20_his'][0] < own2 < W[2, 'formulas20_his'][1]
said('by exact gravity, places over a stretch of 5 degrees fit his figures within one unit of the best; by his formulas the stretch is 6 degrees at his first distance and 10 at his second, and his own printed places lie inside it')
w2 = M2['w']; assert (w2['3.5'][0], w2['7 (as above)'][0], w2['14'][0], w2['28'][0]) == (9.67, 6.67, 3.48, 0.27) and (w2['3.5'][5], w2['28'][5]) == (-6.04, -3.32) and w2['left out'][2] > 10 and M1['w']['left out'][2] > 10
said('it is 9.7 degrees ahead if they are trusted to 3.5 seconds, 6.7 at my 7 seconds, 3.5 at 14 and 0.3 at 28; exact gravity goes from 6.0 to 3.3 behind over the same range', 'With the old sightings left out his formulas find no sensible planet at all')
# ---------- the lines ----------
F = re.search(r'\(f\).*', MAIN[1]).group(0)
LINES = [('A1', 'his formulas, least squares, his figures: the planet is 2.0 degrees or more behind Neptune', '0.65', '0.75', '3.50° ahead', 'FAILED', r'A1 \(2.0 degrees or more behind\): ([+-][\d.]+), (\w+)', '{}° ahead'),
         ('A2', "it lies within 3.0 degrees of exact gravity's answer at the same distance on the same figures", '0.55', '0.65', '9.02° from it', 'FAILED', r'A2 \(within 3.0 of exact gravity\): [+-]([\d.]+) \(e to 0.20\), [+-][\d.]+ \(e to 0.40\), (\w+)', '{}° from it'),
         ('A3', "it lies within 3.0 degrees of the place of his own first orbit", '0.25', '0.25', '1.78° from it', 'HELD', r"A3 \(within 3.0 of his first orbit's \+1.72\): [+-]([\d.]+), (\w+)", '{}° from it'),
         ('A4', 'its mass is 2.5 Neptunes or more', '0.75', '0.85', '2.65', 'HELD', r'A4 \(mass 2.5 or more\): ([\d.]+), (\w+)', '{}'), ('A5', 'its eccentricity is within 0.04 of his 0.161', '0.40', '0.50', '0.188', 'HELD', r'A5 \(e within 0.04 of 0.161\): ([\d.]+), (\w+)', '{}')]
NEED = {'A1': 'the series on his figures: +3.50', 'A2': 'the series less exact gravity (e to 0.20): +9.02', 'A3': "the series less his first orbit's place: +1.78", 'A4': "the series' mass: 2.65 Neptunes", 'A5': "the series' eccentricity: 0.188"}
rows = []
for i, says, mine, ruled, came, verdict, pat, fmt in LINES:
    line = [l for l in REAL.splitlines() if l.startswith(f'  {i}: ')]; assert len(line) == 1 and line[0].startswith(f'  {i}: {verdict}. ') and NEED[i] in line[0], i
    sl = [l for l in SHEET.splitlines() if l.startswith(f'| {i} |')]; assert len(sl) == 1 and f'| {mine}, {ruled} |' in sl[0], i
    g = re.search(pat, F); assert g and {'fails': 'FAILED', 'holds': 'HELD'}[g.group(2)] == verdict, i          # the same verdict with the two terms in
    rows.append(f'<tr><td>{i}</td><td>{says}</td><td class="n">{mine}</td><td class="n">{ruled}</td><td>{came}</td><td>{verdict.lower()}</td><td>{fmt.format(g.group(1).lstrip("+"))}</td></tr>')
has(rd(R + 'SEALED-AT'), '2026-12-12 16:41:20 UTC'); has(rd(R + 'NOTE-on-the-seal.txt'), 'sealed/adams_series.py'); assert os.path.exists(R + 'sealed/adams_series.py')
said('that they would stay behind Neptune there too (my chance: 0.65) and within three degrees of exact gravity\'s answer (0.55), and I gave only 0.25 to their landing within three degrees of his own printed place', 'The first two failed and the third held',
     'Two failed: the two that said his formulas would land where exact gravity does', 'with the fault mended they come out the same way')
has(EXPL, "the planet on 1 January 1847 -8.01 degrees from Neptune", 'chi-square 0.24; the planet -8.33')
put('<!--LINES-->', '<p>A short sheet, written and fingerprinted at 16:41:20 UTC on 12 December 2026, after the formulas had been tried on made-up figures and before they were fitted to his real ones; no reader saw it beforehand. The lines are of his first distance (38.4), the only one I had typed then. "My chance" is what I thought; "by my rule" adds 0.10 to chances from 0.40 to 0.80, a habit I am testing. "Came" is the run the sheet was about, which lacked the two terms told of above; the last column is the same line from the mended fit.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>line</th><th>prediction</th><th class="n">my chance</th><th class="n">by my rule</th><th>came</th><th></th><th>mended</th></tr>\n' + '\n'.join(rows) + '\n</table></div>\n'
    '<p>The program that holds the formulas was changed four minutes after the fingerprinting, to take the second distance, so its fingerprint no longer agrees with the list; the file as fingerprinted is kept beside it, and the sheet\'s run comes out the same from the changed program (a note in the files says this in full).</p>')
# ---------- fold: the formulas and the table ----------
tb = lambda v: f'{v:.2f}'
put('<!--FORMULAS-->', '<p>From sections 12 and 33 of his memoir. M is how far Uranus has gone round its orbit from its nearest point to the Sun (its mean anomaly); L is the planet\'s mean longitude counted from that point of Uranus\'s orbit; D is how far the long axis of the planet\'s orbit lies from that of Uranus\'s; m is the planet\'s mass in 5000ths of the Sun\'s and e its eccentricity in 20ths. The pull on Uranus\'s mean longitude, in seconds of arc, for the first distance (the second in brackets):</p>\n'
    '<p>m × { −36.99 [−42.33] sin(M−L) + 58.97 [76.55] sin 2(M−L) + 6.37 [7.65] sin 3(M−L) + 2.06 [2.34] sin L + 31.25 [41.72] sin(M−2L) + 48.55 [33.93] sin(2M−3L) } + m × e × { −4.30 [−4.74] sin(L−D) − 12.14 [−16.47] sin(M−2L+D) − 93.01 [−63.41] sin(2M−3L+D) − 1.08 [−0.74] sin(3(M−L)+D) }</p>\n'
    '<p>(The third number joins two terms that he prints apart, 5.80 and 0.57 [7.25 and 0.40]: eleven terms in all.) Uranus\'s own orbit is corrected as he corrects it in his sections 10 and 22: a constant, a rate, and two waves of M, each carrying with it a small wave of 2M whose size is tied to it (a quarter of Uranus\'s eccentricity). These tied waves are the two terms my first draft left out. For M and for where Uranus\'s orbit points the fits use the fixed ellipse that Uranus follows most closely in my own model without the unseen planet (its mean anomaly at his epoch is 50.5 degrees where he has 50.3); the replay of his table below uses his own constants.</p>\n'
    f'<p><b>His table given back</b> (his section 51, page 27, read by eye from the scan; looked at after the five predictions were scored). His two parts add up to the sums he prints, and his figures less those sums are the leftovers he prints in section 52, at every date. From his six printed corrections of Uranus (section 50) I get his first part to within {tb(RP1[1][2])} of a second for the first solution and {tb(RP2[1][2])} for the second; without the two tied terms I would be out by up to {tb(RP1[1][5])} and {tb(RP2[1][5])}. From his twelve numbers of section 49 and his six rates I get his second part to within {tb(RP1[2][2])} and {tb(RP2[2][2])}. '
    f'From my typing of his formulas at his printed planet I get his second part to within {tb(RP1[3][2])} and {tb(RP2[3][2])} (root mean square on the 21 later dates {RP1[3][1]:.2f} and {RP2[3][1]:.2f}); his column runs from {RP1[3][3]:.1f} to +{RP1[3][4]:.1f} for the first solution and from {RP2[3][3]:.1f} to +{RP2[3][4]:.1f} for the second. '
    f'His corrections of Uranus and my typing together leave, as root mean squares on the old sightings and on the later figures, {tb(RP1[4][5])} and {tb(RP1[4][6])} seconds for the first solution (his print: {tb(RP1[4][3])} and {tb(RP1[4][4])}) and {tb(RP2[4][5])} and {tb(RP2[4][6])} for the second ({tb(RP2[4][3])} and {tb(RP2[4][4])}); no date differs from his printed leftover by more than {tb(RP1[4][2])} and {tb(RP2[4][2])}.</p>')
has(MEMO, '-36 \'99 m\' sin', '+ 58 \'97 to\' sin-2', '— 42 \'33 to\' sin', '+ 76 -55 to\' sin 2'); has(EXPL, 'mean anomaly then 50.53 (Adams: 50 deg 15.8 min = 50.26)')
# ---------- fold: the fits ----------
def fitrows(m, own_place):
    f, o, pr, x, x40, fm, xm = m['f_his'], m['own'], m['print'], m['x_his'], m['x_his40'], m['f_made'], m['x_made']
    r = lambda name, place, e, mass, chi, l1, l2: f'<tr><td>{name}</td><td class="n">{place}</td><td class="n">{e}</td><td class="n">{mass}</td><td class="n">{chi}</td><td class="n">{l1}</td><td class="n">{l2}</td></tr>'
    return '\n'.join([r('his formulas, best fit to his figures', side(f[1]), f'{f[2]:.3f}', f'{f[3]:.2f}', f'{f[0]:.2f}', f'{f[4]:.2f}', f'{f[5]:.2f}'),
                      r('his own printed planet, in his formulas', side(o[1]), f'{o[2]:.3f}', f'{o[3]:.2f}', f'{o[0]:.2f}', f'{o[4]:.2f}', f'{o[5]:.2f}'),
                      r('his own printed leftovers (section 52)', '', '', '', f'{pr[0]:.2f}', f'{pr[1]:.2f}', f'{pr[2]:.2f}'),
                      r('exact gravity, best fit to his figures', side(x[1]), f'{x[2]:.3f}', f'{x[3]:.2f}', f'{x[0]:.2f}', f'{x[4]:.2f}', f'{x[5]:.2f}'),
                      r('exact gravity, eccentricity up to 0.40', side(x40[1]), f'{x40[2]:.3f}', f'{x40[3]:.2f}', f'{x40[0]:.2f}', f'{x40[4]:.2f}', f'{x40[5]:.2f}'),
                      r('his formulas, figures with no errors', side(fm[1]), f'{fm[2]:.3f}', f'{fm[3]:.2f}', f'{fm[0]:.2f}', f'{fm[4]:.2f}', f'{fm[5]:.2f}'),
                      r('exact gravity, figures with no errors', side(xm[1]), f'{xm[2]:.3f}', f'{xm[3]:.2f}', f'{xm[0]:.2f}', f'{xm[4]:.2f}', f'{xm[5]:.2f}')])
WN = (('7 seconds (my weights)', '7 (as above)'), ('3.5 seconds', '3.5'), ('14 seconds', '14'), ('28 seconds', '28'), ('the old sightings left out', 'left out'), ("7 seconds, with Flamsteed's 1690", "7, with Flamsteed's 1690"))
wrow = lambda name, r: f'<tr><td>{name}</td><td class="n">{side(r[0]) if abs(r[0]) < 60 else "no sensible planet"}</td><td class="n">{r[1]:.3f}</td><td class="n">{r[2]:.2f}</td><td class="n">{r[4]:.2f}</td><td class="n">{side(r[5])}</td><td class="n">{r[7]:.2f}</td></tr>'
for m in (M1, M2): assert all(abs(m['w'][k][0]) < 60 for _, k in WN if k != 'left out') and abs(m['w']['left out'][0]) > 100 and len(m['w']) == 6
h20 = lambda m: [x for x in m['hollows'] if x[0] == '0.20'][0][1]; h40 = lambda m: [x for x in m['hollows'] if x[0] == '0.40'][0][1]
sec_hollow = lambda txt: [float(x) for x in re.findall(r'([\d.]+) at [+-][\d.]+ \(e', txt)]
assert all(sec_hollow(h20(m))[1] - sec_hollow(h20(m))[0] > 60 and 8 < sec_hollow(h40(m))[1] - sec_hollow(h40(m))[0] < 11 for m in (M1, M2))
put('<!--FITS-->', '<p>Least squares with errors of 7 seconds on each of the eight old sightings and 1.5 on each of the 21 later figures; the planet\'s distance held at Adams\'s; its eccentricity (how oval its orbit is) up to 0.20 unless said. "Misfit" is the chi-square; the last two columns are what is left on the old sightings and on the later figures, as root mean squares in seconds. Exact gravity and the figures with no errors are the first piece\'s; everything by his formulas was looked at after the five predictions, and is from the mended fit.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th></th><th class="n">the planet</th><th class="n">e</th><th class="n">mass, Neptunes</th><th class="n">misfit</th><th class="n">old</th><th class="n">later</th></tr>\n'
    '<tr><th colspan="7">his first distance, 38.4</th></tr>\n' + fitrows(M1, own1) + '\n<tr><th colspan="7">his second distance, 37.25</th></tr>\n' + fitrows(M2, own2) + '\n</table></div>\n'
    f'<p>His own printed planets stand {M1["own"][6]:.2f} and {M2["own"][6]:.2f} of a unit above the least misfit of his formulas when Uranus\'s corrections are fitted afresh, and {M1["print"][5]:.2f} and {M2["print"][5]:.2f} above it by the leftovers he prints himself. Allowing the formulas an eccentricity up to 0.40 does not move their best fit. '
    f'In the first draft, without the two tied terms, the formulas\' best fits stood {M1["f_untied"][1]:.1f} and {M2["f_untied"][1]:.1f} degrees ahead and his own planets had misfits of {M1["own_untied"][0]:.1f} and {M2["own_untied"][0]:.1f}.</p>\n'
    '<p>Other weights for the old sightings (the formulas\' planet, its eccentricity and mass; how far his own printed planet stands above that fit, in units of misfit; exact gravity\'s planet and mass):</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>the error given to an old sighting</th><th class="n">his formulas</th><th class="n">e</th><th class="n">mass</th><th class="n">his own, above</th><th class="n">exact gravity</th><th class="n">mass</th></tr>\n'
    + '\n'.join(['<tr><th colspan="7">his first distance, 38.4</th></tr>'] + [wrow(n, M1['w'][k]) for n, k in WN] + ['<tr><th colspan="7">his second distance, 37.25</th></tr>'] + [wrow(n, M2['w'][k]) for n, k in WN]) + '\n</table></div>\n'
    f'<p>With the old sightings left out the formulas\' best fit is a planet of {M1["w"]["left out"][2]:.0f} and {M2["w"]["left out"][2]:.0f} Neptunes far round the sky. From 36 starts in the planet\'s longitude and 5 in its eccentricity, the formulas\' misfit on his figures has one hollow near Neptune; the next lowest is far round the sky and more than 60 units worse with the eccentricity up to 0.20, and 9 to 10 units worse with it up to 0.40.</p>')
# ---------- fold: the parts and the made-up sets ----------
PN = (('nothing (the figures with no errors)', 'nothing'), ("the eight old sightings' part", "the old sightings' part"), ("of those, Flamsteed's two (1712, 1715)", "Flamsteed's two (1712, 1715) alone"), ('of those, the six of 1750 to 1771', 'the six of 1750 to 1771 alone'), ("the 21 later figures' part", "the three-year figures' part"), ('both (his figures)', 'both (his figures)'))
prow = lambda name, r, n: f'<tr><td>{name}</td><td class="n">{side(r[0])}</td><td class="n">{(r[0] - n[0]):+.1f}</td><td class="n">{side(r[3])}</td><td class="n">{(r[3] - n[3]):+.1f}</td></tr>'
def trow(T, kind):
    f, x = T[kind, 'his formulas'], T[kind, 'exact gravity']
    return ''.join(f'<tr><td>{kind} errors, {name}</td><td class="n">{side(v[0])}</td><td class="n">{side(v[1])} to {side(v[2])}</td><td class="n">{v[3]:.1f}</td><td class="n">{int(v[4])}</td><td class="n">{int(v[5])}</td><td class="n">{int(v[7])}</td></tr>\n' for name, v in (('his formulas', f), ('exact gravity', x)))
assert (T1['independent', 'his formulas'][5], T2['independent', 'his formulas'][5], T1['independent', 'exact gravity'][5], T2['independent', 'exact gravity'][5]) == (33, 82, 1, 14)
tt = {(r['kind'], int(r['try'])): float(r['formulas_place']) for r in csv.DictReader(open(R + 'out/tries2-2.tsv'), delimiter='\t')}; t4 = sum(1 for (k, _), v in tt.items() if k == 'independent' and v >= 10.0)
has(TFIRST, 'independent errors, his formulas, 400 tries: median -0.99, 16th and 84th of 100 -9.73 and +16.74, spread 13.23; ahead of Neptune 184 (0.460)', 'at +10.03 or further ahead 81 (0.203)', 'independent errors, exact gravity, 400 tries: median -8.53, 16th and 84th of 100 -11.21 and -5.18, spread 3.01', 'lasting errors, his formulas, 400 tries: median -1.20, 16th and 84th of 100 -8.54 and +149.37, spread 78.95')
has(TSHEET, '| T1 |', '| T5 |', '0.80, 0.90', '0.55, 0.65'); has(rd(R + 'sheet/WRITTEN-AT-tries'), '2026-12-12 17:05:27 UTC')
f2i, f2l = T2['independent', 'his formulas'], T2['lasting', 'his formulas']; assert f2i[3] >= 4.0 and T2['independent', 'exact gravity'][3] > 3.0 and 0.20 <= f2i[4] / 400 <= 0.50 and t4 == 0 and f2l[3] < 1.3 * f2i[3]
put('<!--PARTS-->', f'<p><b>The parts.</b> Adams\'s 29 figures less the figures with no errors, date by date, are mostly one smooth curve: the change between the orbit of Uranus in the tables he started from and the true one. With Uranus\'s corrections fitted out of that difference, what is left is what is odd in his figures: {LEFT1[0]} seconds (root mean square) on the eight old sightings and {LEFT1[1]} on the 21 later figures; the old sightings in order, 1712 to 1771: '
    + ', '.join(f'{x:+.1f}' for x in OLD1) + '. It holds the errors of the sightings and of the tables at those dates, and, with the sign turned, whatever in the later figures has bent the corrected orbit, since they carry far more weight. Each row lays a part of what is odd on the figures with no errors and fits the result both ways (eccentricity up to 0.20 for both); "moved" is from the first row, in degrees, forward being plus.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th>laid on the figures with no errors</th><th class="n">his formulas</th><th class="n">moved</th><th class="n">exact gravity</th><th class="n">moved</th></tr>\n'
    + '\n'.join(['<tr><th colspan="5">his first distance, 38.4</th></tr>'] + [prow(n, PR1[k], PR1['nothing']) for n, k in PN] + ['<tr><th colspan="5">his second distance, 37.25</th></tr>'] + [prow(n, PR2[k], PR2['nothing']) for n, k in PN]) + '\n</table></div>\n'
    f'<p>For exact gravity the two parts\' moves add up to what both do together ({mv(o1, n1, 3) + mv(t1, n1, 3):+.1f} against {mv(b1, n1, 3):+.1f}; {mv(o2, n2, 3) + mv(t2, n2, 3):+.1f} against {mv(b2, n2, 3):+.1f}); for the formulas they add to rather more ({mv(o1, n1, 0) + mv(t1, n1, 0):+.1f} against {mv(b1, n1, 0):+.1f}; {mv(o2, n2, 0) + mv(t2, n2, 0):+.1f} against {mv(b2, n2, 0):+.1f}). Exact gravity\'s moves at the second distance are those of the second piece\'s look at the same figures (4.4 back, 7.2 forward). '
    'In my first cut of this look I laid on parts of the whole difference, the smooth curve included; the checker showed that such parts are not particular to either set of figures, and the files keep both cuts.</p>\n'
    '<p><b>The made-up sets.</b> 400 sets for each distance and each kind of error: the figures with no errors plus errors of 7 seconds on an old sighting and 1.5 on a later figure, drawn independently, or drawn so that each later figure\'s error keeps 0.8 of the one before ("lasting"). Each set is fitted both ways. The columns: the middle answer; the range that holds the middle 68 in 100; half that range; how many of the 400 land ahead of Neptune; how many land as near Neptune as his printed place (1.7 degrees at the first distance, 2.4 at the second); how many land as far forward as the same way of reckoning does on his real figures.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th></th><th class="n">middle</th><th class="n">middle 68 in 100</th><th class="n">half-range</th><th class="n">ahead</th><th class="n">as near as his</th><th class="n">as far forward</th></tr>\n'
    '<tr><th colspan="7">his first distance, 38.4</th></tr>\n' + trow(T1, 'independent') + trow(T1, 'lasting') + '<tr><th colspan="7">his second distance, 37.25</th></tr>\n' + trow(T2, 'independent') + trow(T2, 'lasting') + '</table></div>\n'
    f'<p>By his formulas, then, chance errors of this size bring the answer as near Neptune as Adams came in {int(T1["independent", "his formulas"][5])} sets of 400 at his first distance and {int(T2["independent", "his formulas"][5])} at his second; by exact gravity in {int(T1["independent", "exact gravity"][5])} and {int(T2["independent", "exact gravity"][5])}.</p>\n'
    '<p>Before the first run of made-up sets I wrote down five more expectations, for the second distance (17:05 UTC; in the files). That run was of the first draft\'s fit, without the two tied terms and with the formulas\' eccentricity free, and its answers jumped to a far part of the sky in 55 sets of 400; scored on it, three lines held and two failed. '
    f'On the mended fit: the formulas\' half-range is 4 degrees or more (it is {f2i[3]:.1f}; held, and holds); exact gravity\'s is 3.0 or less (it is {T2["independent", "exact gravity"][3]:.2f}; failed by a hundredth, and fails); the formulas land ahead of Neptune in 0.20 to 0.50 of sets (it is {f2i[4] / 400:.2f}; held, and holds); they land 10.0 degrees ahead or further in 0.05 of sets or fewer (first run 0.20, failed; mended {t4} of 400, would hold); lasting errors widen their half-range by 1.3 times or more (first run yes, by the far answers; mended {f2l[3]:.1f} against {f2i[3]:.1f}, would fail).</p>')
has(rd(R + 'out/first/tries2b.out'), 'the formulas with e free (tries.py) were more than 60 degrees off in 55')
# ---------- fold: the valley ----------
vrow = lambda hyp, name, col: (lambda w, w4: f'<tr><td>{name}</td><td class="n">{side(w[2])}</td><td class="n">{w[3]:.1f}</td><td class="n">{side(w[0])} to {side(w[1])}</td><td class="n">{side(w4[0])} to {side(w4[1])}</td></tr>')(within(hyp, col), within(hyp, col, 4.0))
put('<!--VALLEYS-->', '<p>The planet is held at a place, one degree apart from 24 behind Neptune to 24 ahead, and the best planet there is found (eccentricity up to 0.20 for both ways of reckoning; errors of 7 and 1.5 seconds). "Within one unit" is the stretch of places whose misfit is no more than one above the lowest.</p>\n'
    '<div class="tablewrap"><table>\n<tr><th></th><th class="n">lowest at</th><th class="n">misfit there</th><th class="n">within one unit</th><th class="n">within four</th></tr>\n'
    + '\n'.join(['<tr><th colspan="5">his first distance, 38.4</th></tr>', vrow(1, 'his formulas, his figures', 'formulas20_his'), vrow(1, 'exact gravity, his figures', 'exact20_his'), vrow(1, 'his formulas, figures with no errors', 'formulas20_made'), vrow(1, 'exact gravity, figures with no errors', 'exact20_made'),
                 '<tr><th colspan="5">his second distance, 37.25</th></tr>', vrow(2, 'his formulas, his figures', 'formulas20_his'), vrow(2, 'exact gravity, his figures', 'exact20_his'), vrow(2, 'his formulas, figures with no errors', 'formulas20_made'), vrow(2, 'exact gravity, figures with no errors', 'exact20_made')]) + '\n</table></div>\n'
    f'<p>With the eccentricity allowed up to 0.40 the stretches within one unit are the same for his formulas and one degree further forward for exact gravity ({side(W[1, "exact40_his"][0])} to {side(W[1, "exact40_his"][1])}; {side(W[2, "exact40_his"][0])} to {side(W[2, "exact40_his"][1])}); the walls on the forward side of the picture\'s curves then become gentle slopes. On figures with no errors the formulas\' valley is wider than on his own.</p>')
assert W[1, 'formulas20_made'][1] - W[1, 'formulas20_made'][0] > W[1, 'formulas20_his'][1] - W[1, 'formulas20_his'][0] and W[2, 'formulas20_made'][1] - W[2, 'formulas20_made'][0] > W[2, 'formulas20_his'][1] - W[2, 'formulas20_his'][0]
assert (W[1, 'exact40_his'][0] - W[1, 'exact20_his'][0], W[1, 'exact40_his'][1] - W[1, 'exact20_his'][1], W[2, 'exact40_his'][0] - W[2, 'exact20_his'][0], W[2, 'exact40_his'][1] - W[2, 'exact20_his'][1]) == (1, 1, 1, 1)
# ---------- picture ----------
has(PLOTS, "picture, on Adams's own figures: his formulas lowest at +7 (misfit 19.63), within 1 of it from +1 to +11; exact gravity lowest at -5 (15.85), within 1 from -7 to -2", 'picture, on made-up figures with no errors: his formulas lowest at -7 (misfit 2.29), within 1 of it from -14 to +1; exact gravity lowest at -8 (0.21), within 1 from -10 to -5', 'at +2 (nearest his printed place, 2.41) the formulas stand 0.55 above their lowest')
put('<!--ALT1-->', "Two panels, each with two curves of misfit against the planet's place from 24 degrees behind Neptune to 24 ahead, and a dotted line at one unit. Top, on Adams's own figures: the curve for exact gravity is a hollow with its lowest point 5 degrees behind Neptune, within one unit from 7 to 2 behind; the curve for Adams's formulas is a wider hollow with its lowest point 7 degrees ahead, within one unit from 1 to 11 degrees ahead, rising like a wall beyond 12 ahead. A triangle marks his printed place, 2.4 degrees ahead, inside the formulas' hollow and half a unit above its floor. Bottom, on made-up figures with no errors: both hollows are behind Neptune, exact gravity's at 8 behind and the formulas' at 7 behind, the formulas' the wider.")
# ---------- what the checker made, readers, sources ----------
CK = P + 'checked-series.txt'; put('<!--CHECKED-->', rd(CK).strip() if os.path.exists(CK) else 'No reader has seen this page as rewritten.')
RD = P + 'readers-series.txt'; READERS = rd(RD).strip() if os.path.exists(RD) else '<p>Nobody has read this page as it stands.</p>'
put('<!--READERS-->', READERS)
put('<!--SOURCES-->', '<p>Adams\'s memoir: <i>An Explanation of the Observed Irregularities in the Motion of Uranus</i> (1846), scan and text at archive.org (<a href="https://archive.org/details/explanationobse00Adam">explanationobse00Adam</a>): his figures (sections 8 and 9) and their dates (sections 13 and 23), his corrections of Uranus (sections 10 and 22), his formulas (sections 12 and 33), his two solutions (sections 30 to 31 and 47 to 48), the twelve numbers for each (section 49), his corrections of Uranus as solved (section 50), his theory at each date (section 51) and what it left (section 52). His places as Herschel prints them, exact gravity and the made-up figures: <a href="neptune.html">the first piece</a> and its files. The memoir is not copied here beyond the numbers quoted.</p>\n'
    '<p>The sheets, the programs and every output, the first draft\'s among them: <a href="files/series/index.html">files/series</a>.</p>')
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230)); assert '<!--' not in s, re.findall(r'<!--[A-Z0-9]+-->', s)
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/series.html')
if len(sys.argv) == 1:
    assert os.path.exists(RD) and os.path.exists(CK), "the readers' paragraph or the checker's sentence is not in yet"
    shutil.copy(P + 'img/series-valley.png', H('~/site/img/series-valley.png'))
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
