# page_bradley.py: builds bradley.html from bradley.src.html. Every figure in the page's words is held here to the outputs of the sealed
# run (~/bradley/out/run.out, check.out), of the after-looks (~/bradley/after/out/looks*.out) and of the pictures (img/plots.json), and
# every quotation to my records of what I read in the scans (~/bradley/sheet/held-to-scan.md, after/held-to-scan-2.md).
#   page_bradley.py [OUT.html]   (no argument: ~/site/bradley.html with its pictures)
import os, sys, re, json, math, html, shutil, datetime, subprocess
H = os.path.expanduser; ST = H('~/bradley/'); P = H('~/bradleypage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
s = rd(P + 'bradley.src.html')
def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))
def has(t): assert t in s, t
def near(a, b, tol): assert abs(a - b) <= tol + 1e-9, (a, b, tol)
def num(text, pat):
    m = re.search(pat, text, re.S); assert m, pat
    return float(m.group(1).replace(',', ''))
assert subprocess.run(['sha256sum', '-c', '--quiet', ST + 'sheet/SHA256SUMS-bradley'], capture_output=True).returncode == 0, 'the seal does not hold'
assert rd(ST + 'sheet/SEALED-AT').strip() == '2026-12-16T07:47:45Z'
RUN = rd(ST + 'out/run.out'); CHK = rd(ST + 'out/check.out'); PL = json.load(open(P + 'img/plots.json'))
L1, L2, L3, L4, L5, L6 = (rd(ST + 'after/out/looks%s.out' % k) for k in ('', '2', '3', '4', '5', '6'))
SC = flat(rd(ST + 'sheet/held-to-scan.md')) + ' ' + flat(rd(ST + 'after/held-to-scan-2.md')) + ' ' + flat(rd(ST + 'after/held-to-scan-3.md')); RN = flat(rd(ST + 'after/reading.md')); SHEET = flat(rd(ST + 'sheet/expectations-bradley.md'))
PS = rd(ST + 'after/prior-search.txt')
CK5 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-95.md')))); CK6 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-96.md'))))
put('{{DATE}}', '{{PUBDATE}}')
G, E = RUN[RUN.index('TABLE G'):RUN.index('TABLE E')], RUN[RUN.index('TABLE E'):RUN.index('THE DATES READ AS NEW STYLE')]
def fit(blk, how):
    m = re.search(r'^  %s: K\s+([\d.]+) \+- ([\d.]+)\s+leftovers rms ([\d.]+)\s+largest\s+([\d.]+)' % how, blk, re.M); assert m, how
    return tuple(float(x) for x in m.groups())
KG, sKG, rG, mG = fit(G, 'A'); KE, sKE, rE, mE = fit(E, 'A')
assert (KG, sKG, rG, mG) == (19.896, 0.315, 0.737, 1.30) and (KE, sKE, rE, mE) == (20.119, 0.370, 0.703, 1.80)
TODAY = 20.4955; near(2 * TODAY, 40.99, 0.002)

# ---------- the tables ----------
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
D = {'G': [], 'E': []}
for line in open(ST + 'data/tables.tsv'):
    if not line.startswith('#'):
        T, k, y, m, d, o, h = line.rstrip('\n').split('\t'); D[T].append((int(y), m, int(d), float(o), float(h)))
assert len(D['G']) == 15 and len(D['E']) == 14
def frac(v):
    w = int(v); f = v - w; assert f in (0.0, 0.5); return (str(w) if (w or not f) else '') + ('½' if f else '')
def rows(T):
    out = []; year = None
    for y, m, d, o, h in D[T]:
        out.append('<tr><td>%s%d %s</td><td>%s</td><td>%s</td></tr>' % ('%d, ' % y if y != year else '', d, m, frac(o), frac(h))); year = y
    return '\n'.join(out)
put('{{TABLE_G}}', rows('G'))
assert D['G'][0] == (1727, 'October', 20, 4.5, 4.5) and D['G'][6] == (1728, 'March', 7, 39.0, 39.0) and D['G'][-1] == (1728, 'September', 6, 0.0, 0.0)
has('one star on fifteen dates'); has('eta Ursae Majoris, on fourteen dates'); has('for these two stars and six more, the whole swing he had found, from farthest north to farthest south')
has('By March the star is 39 seconds south; in the last line, a year after the start, it is back.')
cmp_ = rd(ST + 'type/compare.out'); assert 'places decided by the file of decisions: 3; places still open: 0' in cmp_ and cmp_.count('DECIDED') == 3
assert 't22a (15 lines), t22b (15 lines), r141a (15 lines)' in cmp_ and 't24a (14 lines), t24b (14 lines), r142a (14 lines)' in cmp_
has('twice from the print of 1728 and once from the Oxford reprint of 1832'); has('The typings differed in three places (a smudged fraction, two broken figures)')

# ---------- his words ----------
for q in ('my Instrument was fixed up August 19, 1727', 'of about 12 1/2 Feet, his being 24 1/4', 'its Situation may be securely depended upon to half a Second', 'to reach to about 6 1/4 degrees on each Side my Zenith',
          'in that it was the contrary way from what it would have been, had it proceeded from an annual Parallax of the Star', 'on the third Day of December following', 'about the End of November 1725',
          'in order to determine the Parallax of the fixt Stars', 'the honourable Samuel Molyneux Esquire',
          'This Star appeared farthest North about September 7th, 1727', 'The following Table shews how much more Southerly the Star was found to be by Observation in several Parts of the Year, and likewise how much more Southerly it ought to be according to the Hypothesis',
          'I have deduced the real annual Alteration of Declination of each Star from the Observations themselves', 'to avoid too perplexed a Calculus', 'only of such as are most proper for my present Purpose',
          'it may possibly be thought to be too great', 'in above 70 Observations which I made of this Star in a Year, there is but one', 'which differs from the foregoing Hypothesis more than 2\'\'',
          'cannot differ so much as a Second from the Truth', 'I will therefore suppose that it is 40\'\'1/2', 'as far as from the Sun to us in 8\' 13\'\'', 'farthest South about the 17th Day of January 1728',
          'The following Table shews how much more Northerly it was found by Observation'): assert q in SC, q
has('it "was fixed up August 19, 1727", a telescope "of about 12½ Feet" that could be tilted "about 6¼°" to either side of the zenith'); has('"when it is carefully rectified, its Situation may be securely depended upon to half a Second"')
assert 'that when it is carefully rectified, its Situation may be securely depended upon to half a Second' in SC and 'the Diameter of the little Circle which a Star (as was before remarked) would seem to describe about the Pole of the Ecliptick' in SC; has('Such a star would trace a little circle in the sky once a year')
has('"in that it was the contrary way from what it would have been, had it proceeded from an annual Parallax of the Star"'); has('from December 1725')
has('"appeared farthest North about September 7th, 1727"'); has('"how much more Southerly the Star was found to be by Observation in several Parts of the Year, and likewise how much more Southerly it ought to be according to the Hypothesis"')
has('"from the Observations themselves"'); has('"to avoid too perplexed a Calculus"'); has('"I will therefore make Choice only of such as are most proper for my present Purpose."'); has('"may possibly be thought to be too great"'); has('in "above 70 Observations"')
has('"cannot differ so much as a Second from the Truth"'); has('From eight stars he settled on 40½'); has('He put the greatest swing any star can show at 40½ seconds'); has('in 8 minutes 13 seconds. (It is 8 minutes 19.)')
near(149597870.7 / 299792.458, 8 * 60 + 19, 0.6)                           # the light's time over the mean distance of the Sun, in seconds
near(4000 * math.radians(1 / 3600.0) * 1000, 19.4, 0.05); has('a small coin seen from four kilometres')    # a second of arc at four kilometres: 19.4 millimetres
assert 'gamma Draconis 0 3' in SC and re.search(r'guard G: HR 6705, 0\.04 degrees south of the zenith of Wanstead', RUN); has('which passes almost exactly overhead at London')
has('The dates are in the old style, eleven days behind ours.')

# ---------- his column and the scatter ----------
near(PL['year']['K'], KG, 0.0006); near(PL['year']['rms'], rG, 0.0006); near(PL['year']['largest'], mG, 0.006)
assert (PL['year']['n'], PL['year']['deepest'], PL['year']['north_of_curve'], PL['year']['south_of_curve'], PL['year']['beyond_one']) == (15, 39.0, 7, 8, 4)
has('falls from nought in autumn to 39 seconds of arc south in early March'); has('seven north of it and eight south, four of them more than one second away and the farthest 1.30'); has('In the table the star swings by 39 seconds of arc')
has('The typical difference is 0.74 second (the root of the mean square, which counts large misses more than small ones), and the largest is 1.30. For the star of the Great Bear the typical difference is 0.70 and the largest 1.80.')
has('his observations miss the curve by seven tenths of a second, typically'); has('his printed observations miss by a little more'); assert rG > 0.5 and rE > 0.5
assert 'its size fitted' in s and 'K, res, co = tb.fit(y, \'A\'); c0 = co[0]' in rd(P + 'src/plots.py')
b5g = num(G, r'one constant taken out: rms ([\d.]+)'); b5e = num(E, r'one constant taken out: rms ([\d.]+)'); assert (b5g, b5e) == (0.188, 0.293)
has('by 0.19 second typically (0.29 in the second table)'); has('the column he computed follows today\'s curve to a fifth of a second, and')
assert 'reckoned 0 days late: the figure of B5 would be 0.116' in CHK and 'civil 0.121 (0.091 to 0.184)' in L3; has('which by itself leaves about 0.12')
# the choice: my own made-up observations (looks6) and the checker's
assert 'TABLE G: his printed observations stand 0.673 from his column' in L6 and 'the nearest of 5 printed: one observation would scatter by 2.33; of 72, 28.2 would stand more than 2 seconds off' in L6 \
    and 'the nearest of 2 printed: one observation would scatter by 1.11; of 72, 5.2 would stand more than 2 seconds off' in L6
assert 'with the nearest of five: 26.5 and 25.0' in CK6
assert 'the nearest of 5 printed: one observation would scatter by 2.52; of 50, 21.3 would stand more than 2 seconds off' in L6 and min(28.2 / 72, 21.3 / 50, 26.5 / 72, 25.0 / 50) > 1 / 3.0
has('Had he printed the best-fitting of five for each date, more than a third of each star\'s observations would have been that far out.'); has('a light pick (the better of two) cannot be ruled out')
assert 'the nearest of 2 printed: one observation would scatter by 1.11; of 72, 5.2 would stand more than 2 seconds off; the chance of just one 0.025, of none or one 0.029' in L6 and 'with the nearest of two printed: 3.9 and 7.9 would pass. The chance of just one: 0.077 and 0.003' in CK6
assert 'about 50 of eta Ursae Majoris' in SC; has('and one in about fifty of the other star')
assert '72 observations of gamma Draconis in the twelve months to 6 September 1728 and 48 of eta Ursae Majoris' in flat(rd(ST + 'sheet/prior.md')); near(72 + 48, 120, 0)
has('some hundred and twenty made of those two stars in the year')

# ---------- the size of the swing ----------
near(2 * KG, 39.8, 0.05); near(2 * sKG, 0.6, 0.05); near(2 * KE, 40.2, 0.05); near(2 * sKE, 0.7, 0.05)
has('The table of fifteen dates, fitted as a whole curve, asks for 39.8, give or take 0.6, and the second table for 40.2, give or take 0.7.')
has('its swing should be 39.59 seconds where the greatest is 40.99. He found 39, which asks for a greatest swing of 40.4, and 40.4 is what he printed for it.')
m = re.search(r'the seven whole swings \(six of the list and gamma Draconis\): maximum ([\d.]+) \+- ([\d.]+) \(constant ([\d.]+) \+- ([\d.]+)\), leftovers [\d.]+; today\'s 40\.991 is ([\d.]+) of that range above', L5); assert m
assert m.groups() == ('40.44', '0.14', '20.218', '0.069', '4.0'); has('Fitted together (afterwards), the seven ask for 40.44, give or take 0.14')
near(2 * TODAY - 40.44, 0.55, 0.005); has('his own figures point to about 40.4, which like his 40½ is half a second short of the truth; and the figure long quoted to show that all his observations fall short alike, August Busch\'s of 1838, was found in 1869 not to come from the observations at all, so that question is open again.')
st = PL['stars']; assert [r[:3] for r in st['rows']] == [['gamma', 'Dra', 39.0], ['beta', 'Dra', 39.0], ['eta', 'UMa', 36.0], ['alpha', 'Cas', 34.0], ['alpha', 'Per', 23.0], ['35', 'Cam', 19.0], ['alpha', 'Aur', 16.0]]
assert (st['below'], st['above']) == (6, 1) and min(r[3] for r in st['rows']) == 39.68 and sorted(r[3] for r in st['rows'])[-2] == 40.44 and max(r[3] for r in st['rows']) == 41.11 and st['below_his'] == 6
has('Six dots lie left of the blue line, between 39.7 and 40.4; only alpha Cassiopeiae lies right of it, at 41.1.'); has('Six of the seven fall short of today\'s value.'); has('six of the seven fall short of today\'s line')
near(sum(r[3] for r in st['rows']) / 7.0, 40.5, 0.2); has('The dots gather about his own 40½')
has('gamma Draconis 39 seconds, beta Draconis 39, eta Ursae Majoris 36, alpha Cassiopeiae 34, alpha Persei 23, 35 Camelopardalis 19, Capella 16')
for q in ('Constant of Aberration = 20\'\'.2116', 'on the Constant of Aberration = +-0\'\'.0383', 'ASSISTANT ASTRONOMER AT THE ROYAL OBSERVATORY OF KONIGSBERG', 'from the 30th of Aug. 1727 to the 14th of Sept. 1747',
          'as accurate as observations whose mean error = [root of] 0.6121 = 0\'\'.7824'): assert q in SC, q
near(2 * 20.2116, 40.42, 0.004); has('Busch\'s half is 20.2116, which doubled into Bradley\'s measure is 40.42: close to Bradley\'s own 40½ and to the seven swings above.'); near(40.5 - 40.42, 0.08, 0.001); near(40.44 - 40.42, 0.02, 0.001); has('by August Ludwig Busch, at Königsberg, from the observations Bradley had made with both instruments between 1725 and 1747')
near(2 * TODAY - 40.5, 0.49, 0.002); has('He was right: it is half a second under.')
# ---- what later astronomers found (mended 16 Dec, after Auwers's paper of 1869 was found): every quotation as I read it on the scans
for q in ('derart mit Fehlern in der Anlage und der Ausfuehrung der Arbeit ueberfuellt ist, dass auch nicht ein einziges der darin abgeleiteten Resultate als aus den Beobachtungen hervorgegangen bezeichnet werden kann',
          '(delta Persei, 18 Camelopardi, iota Herculis, xi Draconis und beta Cassiopejae, so wie ausserdem bei gamma Persei, beta Draconis und, wie oben bereits bemerkt, bei den Kew-Beobachtungen von gamma Draconis) die Groessen B.-R. mit verkehrtem Zeichen genommen hat',
          'Aus den Beobachtungen von 13 Sternen in den Jahren 1727-1729', "Aberrations-Constante = 20''.460 +- 0''.063 oder +-0''.175, wenn man den w. F. aus den Abweichungen der einzelnen Resultate von einander berechnet",
          'zum groessern Theil aber von der Vernachlaessigung der Waermewirkung auf den Sector durch Busch', "nach welchen die Aberrations-Constante 20''.45 oder noch einige Hundertel einer Secunde mehr betraegt",
          'the aberration-constant deduced from them is undeniably erroneous by a quarter of a second', 'BOSTON, 1891 DECEMBER 23', 'by supposing that there was a variability, due to temperature',
          'VARIATION OF LATITUDE, BY S. C. CHANDLER. IV.'): assert q in SC, q
near(2 * 20.460, 40.92, 0.0005); near(2 * 0.063, 0.13, 0.005); near(2 * 0.175, 0.35, 0.0005)
has('got 40.92, with a probable error of 0.13 by his weights, or 0.35 by how the thirteen differ among themselves: no shortfall to speak of, though the larger error does not rule out 40.4 either.'); assert abs(40.92 - 40.4) < 2 * 0.35; has('and for seven of the stars observed at Wanstead, and for the star at Kew, the observations had gone into his sums with their sign turned (in my words: north taken for south)'); has('to which Auwers lays the larger part of the difference between his figures and Busch\'s'); has('But gamma Draconis is not among his thirteen, and he calls them the stars least fit for the purpose.')
has('As late as 1891 Chandler called the constant drawn from Bradley\'s observations "undeniably erroneous by a quarter of a second"'); has('C. A. F. Peters, as Seth Chandler tells it, laid it to warmth: a shift, with the temperature, between the plumb-line that marked the vertical and the telescope\'s line of sight.'); has('Busch had allowed nothing for what warmth does to the instrument')
MOVED = {H('~/ceres/src/save_reply_last.py'): H('~/bin/save_reply_last.py')}          # a helper named in the first Wanstead seal's list was moved on 16 Dec (it does not belong to that study); its fingerprint is held at its new place
def seal_ok(listfile):
    import hashlib
    for line in open(listfile):
        h, p = line.split(None, 1); p = p.strip(); p = p if os.path.exists(p) else MOVED.get(p, p)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != h: return False
    return True
for _seal in ('~/wansted/sheet/SHA256SUMS-wansted', '~/busch/sheet/SHA256SUMS-busch'): assert seal_ok(H(_seal)), _seal
WR = rd(H('~/wansted/out/run.out')); assert 'K (constant of aberration) 19.981 +- 0.072 (years drawn again: spread 0.114' in WR and 'leftovers rms 0.746, largest 2.59' in WR
near(2 * 19.981, 39.96, 0.003); near(2 * 0.114, 0.2, 0.03); has('asks for a greatest swing of 39.96, give or take 0.2: a full second short. Busch\'s own lines for the star, fitted as plainly, ask for 40.13.'); BR = rd(H('~/busch/out/run.out')); assert 'K = 20.064 +- 0.066' in BR[BR.index('== GD'):BR.index('== BD')]; near(2 * 20.064, 40.13, 0.003); near(2 * TODAY - 39.96, 1.03, 0.005); near(0.746, 0.75, 0.005); has('his single observations of the star scatter about today\'s curve by three quarters of a second')
BCN = rd(H('~/busch/after/out/census.out')); assert '(his equation asks n = -r):            nearer to n = r in 30 cells, to n = -r in 0' in BCN and BCN.count('(rule -1,') == 4
assert 'K (constant of aberration) 19.754' in WR
assert any(l.split('\t')[0] + ' ' + l.split('\t')[1] == 'beta Dra' for l in open(ST + 'after/busch24.tsv') if not l.startswith('#'))
near(rG * math.sqrt(15 / 13.0), 0.79, 0.005); near(rE * math.sqrt(14 / 12.0), 0.76, 0.005); has('The figures in his printed table scatter by about as much (afterwards)')

# ---------- the wobble ----------
fg = re.search(r'free factor: f ([-+][\d.]+) \+- ([\d.]+) .*? the bend itself runs from ([-+][\d.]+) to ([-+][\d.]+) seconds', G); fe = re.search(r'free factor: f ([-+][\d.]+) \+- ([\d.]+)', E)
assert fg.groups() == ('+0.69', '0.56', '-0.50', '+0.59') and fe.groups() == ('+0.42', '0.60')
has('For gamma Draconis it comes to about half a second north and south'); has('The first table gives 0.69, give or take 0.56; the second 0.42, give or take 0.60. Afterwards: the second depends on one date in February (leave that date out and the answer changes sign), and the two together give 0.57, give or take 0.41.')
assert 'E, civil day: f +0.42 +- 0.60; with one date left out from -0.53 +- 0.77 (without 1728-02-17)' in L5 and 'both tables, civil day, if independent: K 19.990 +- 0.240 (2.11 under today\'s); f +0.57 +- 0.41 (1.4 from nought, 1.1 from one)' in L5
has('Twenty-nine figures printed to the half second are too few.'); near(15 + 14, 29, 0)
assert 'A letter to George, Earl of Macclesfield, concerning an apparent motion observed in some of the fixed stars' in SC and 'which was read before the Royal Society on the 7th and 14th of January 1748' in SC and 'the whole eighteen years of observation' in SC
has('In January 1748 Bradley announced a second discovery made with the same instrument')
NEWT = flat(re.sub(r'  +', ' ', rd(ST + 'lit/newton/principia1848_djvu.txt'))); assert 'but that motion of nutation must be very small, and, indeed, scarcely per- ceptible' in NEWT and 'PROPOSITION XXI. THEOREM XVII.' in NEWT and 'by a nutation in every annual revolution' in NEWT
assert 'that motion of nutation must be very small, and, indeed, scarcely perceptible' in SC; has('Newton had foretold it in the <i>Principia</i>, adding that it "must be very small, and, indeed, scarcely perceptible"'); has('which Newton had foretold and nobody had yet measured')

# ---------- afterwards: the day ----------
for q in ('the civil day (the sealed run):', 'the day reckoned from noon:', 'every date a day later:', 'a day earlier:'): assert q in L2, q
gL2 = L2[L2.index('TABLE G'):L2.index('TABLE E')]; eL2 = L2[L2.index('TABLE E'):L2.index('2. THE PHASE')]
def day(blk, name):
    m = re.search(re.escape(name) + r'\s+K ([\d.]+) lo ([\d.]+) \| N: K [\d.]+ lo [\d.]+ \| his column: ([\d.]+) lo ([\d.]+) \| B5 ([\d.]+) \| f ([-+][\d.]+)', blk); assert m, name
    return tuple(float(x) for x in m.groups())
assert day(gL2, 'the civil day (the sealed run):')[3] == 0.181 and day(gL2, 'the day reckoned from noon:')[3] == 0.124 and day(gL2, 'every date a day later:')[3] == 0.244 and day(gL2, 'a day earlier:')[3] == 0.355
assert day(gL2, 'the civil day (the sealed run):')[4] == 0.188 and day(gL2, 'the day reckoned from noon:')[4] == 0.135 and day(eL2, 'the civil day (the sealed run):')[4] == 0.293 and day(eL2, 'the day reckoned from noon:')[4] == 0.244
has('the column differs from today\'s reckoning by 0.19 second'); has('Read that way, the column differs by 0.13 to 0.14, about what the rounding alone leaves.'); has('The second table\'s column goes the same way, less clearly (0.29 to 0.24).')
assert 'passages before noon (which the day reckoned from noon puts a day later): 8 of 15' in gL2; has('this star crossed the meridian before noon on eight of the fifteen dates')
g3 = L3[L3.index('TABLE G: his own column leaves'):L3.index('TABLE E: his own column leaves')]
assert 'columns truly reckoned for the civil day:' in g3 and 'the least falls on: civil 2000, noon 0, a day later 0, a day earlier 0' in g3 and 'the least falls on: civil 0, noon 2000, a day later 0, a day earlier 0' in g3
has('I tried the test on two thousand made-up columns reckoned for the ordinary day and two thousand reckoned for the day from noon, and it told them apart every time.')
g4 = L4[L4.index('TABLE G'):L4.index('TABLE E')]; dif = [abs(float(x)) for x in re.findall(r'^\s+\d{4}-\d\d-\d\d\s+[\d.]+\s+[\d.]+\s+([-+][\d.]+)\s+[-+][\d.]+$', g4, re.M)]
assert len(dif) == 15 and max(dif) == 0.28
dg = day(gL2, 'the day reckoned from noon:'); de = day(eL2, 'the day reckoned from noon:')
assert (dg[1], de[1]) == (0.645, 0.670); near(2 * dg[0], 39.8, 0.05); near(2 * de[0], 40.2, 0.05)
assert '0.647 with a constant and a scale fitted' in L1; near(dg[1], 0.647, 0.003)
has('fitted his own computed column better than they fitted today\'s curve (0.65 against 0.74, with the same freedom allowed to both)')
# the days as his observing books keep them (16 Dec 2026): the same two looks run through ~/register/src/runfixb.py; there the lines called 'the civil day' are the sorted reading
L2F = rd(ST + 'after/fixed/looks2.out'); L5F = rd(ST + 'after/fixed/looks5.out'); assert L2F.startswith('[runfixb: looks2.py]') and L5F.startswith('[runfixb: looks5.py]')
gL2F = L2F[L2F.index('TABLE G'):L2F.index('TABLE E')]; eL2F = L2F[L2F.index('TABLE E'):L2F.index('2. THE PHASE')]; sg_ = day(gL2F, 'the civil day (the sealed run):'); se_ = day(eL2F, 'the civil day (the sealed run):')
assert (sg_[0], sg_[1], sg_[4]) == (19.927, 0.681, 0.126) and (se_[0], se_[1], se_[4]) == (20.205, 0.680, 0.247) and 'passages before noon (which the day reckoned from noon puts a day later): 5 of 15' in gL2F and '28.1 26.1 24.1' in gL2F
near(2 * sg_[0], 39.85, 0.005); near(2 * se_[0], 40.4, 0.05); near(sg_[4], 0.13, 0.005); near(se_[4], 0.25, 0.005); near(sg_[1], 0.68, 0.005); assert abs(sg_[4] - 0.135) < 0.02 and abs(se_[4] - 0.244) < 0.02 and sg_[4] < 0.188 and se_[4] < 0.293
has('Read by the order of his books they fit today\'s curve to 0.68, nearly as well as his own. The size of the swing hardly moves (39.85 and 40.4, where the ordinary day gave 39.8 and 40.2).')
C18 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-118.md')))); assert re.search(r'(?m)^FINISH \d', rd(H('~/night/check/check-self-118.md')))
assert 'K 19.923 and 20.203 (yours 19.927, 20.205); leftovers 0.680 and 0.675; his column 0.126 and 0.247; f for both tables 0.60, give or take 0.39 (yours 0.58)' in C18 and '(a degree back on 28 December, 24 January, 10 February, 7 and 24 March; none on 6 April, 6 May, 5 June)' in C18
has('because, in the first table, of the three nights'); RSC = flat(rd(H('~/register/after/held-to-scan.md'))); has('Arthur Auwers had written in 1869 that its days are partly reckoned as civil days'); has('The journal that Molyneux kept at Kew shows the same habit there, two years earlier, in its own words.'); has('His entry of 18 April 1726 is headed "Monday morning" and says "I was called too late". The star\'s fifth crossing after that one fell at three in the morning of Saturday the 23rd, and that entry is headed "Friday night, April 22" and begins "I sat up this night, for the first time, until the time of the transit of Caput Draconis; so that this is the fifth revolution of the star from the 18th instant". And when Bradley was there: "Wednesday morning, September 28. Mr. Bradley rose before day".')
assert '"1726, Monday morning, April 18. Calm morning, about 3h. mean time. I was called too late, and had but just time' in RSC and '"1726, Friday night, April 22. I sat up this night, for the first time, until the time of the transit of Caput Draconis; so that this is the fifth revolution of the star from the 18th instant."' in RSC and 'crossed at 3 h 23 m of the civil day on the first of these mornings, and its fifth crossing after that one fell at 3 h 04 m on the morning of Saturday the 23rd' in RSC and 'No row headed "night" is set back, and none headed "morning" alone is left.' in RSC and 'It is Samuel Molyneux\'s journal.' in RSC and '"1726, Wednesday morning, September 28. Mr. Bradley rose before day, to observe the Telescopica in Auriga" (p. 180)' in RSC and 'One heading could speak against the habit: "1727, Monday morning, February 19" (p. 186).' in RSC
assert 'p. 617, under his first table of the Kew observations: "Die Tage sind in der Tafel ebenso angegeben, wie bei Molyneux, und theilweise bürgerlich gerechnet."' in RSC and 'in welcher die Tage sämmtlich nach astronomischer Rechnung (jedoch nach altem Stil) angesetzt sind.' in RSC and 'these two places and no other' in RSC
has('Of this star\'s eight crossings before noon, five belong to the morning of their date and three to nights that ran on.'); has('differs from today\'s reckoning by 0.13 second in the first table and 0.25 in the second')
C17 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-117.md')))); assert re.search(r'(?m)^FINISH \d', rd(H('~/night/check/check-self-117.md')))
assert 'The register\'s day turns neither at midnight nor at noon but at the observer\'s rising.' in C17 and 'A night that has begun goes on under the evening\'s date until before daybreak' in C17 and 'gamma Draconis, the passage in the civil day for every date 0.188; in the day from noon 0.135; sorted 0.126' in C17.replace('out, root mean square: gamma', 'out, root mean square: gamma')
assert '0.126 and 0.135 are both below what rounding to the half second makes (0.144)' in C17          # 'from which the rounding does not let it be told'
has('When he began observing at dawn he wrote the new day\'s date; when a night\'s work ran on past midnight, its rows stayed under the evening\'s date.')
assert 'both tables, noon day, if independent: K 19.973 +- 0.217 (2.40 under today\'s); f +0.70 +- 0.37 (1.9 from nought, 0.8 from one)' in L5; assert 'both tables, civil day, if independent: K 20.038 +- 0.227 (2.02 under today\'s); f +0.58 +- 0.39 (1.5 from nought, 1.1 from one)' in L5F; has('becomes 0.58, give or take 0.39: nearer to "there" than to "not there", and still undecided')
assert 'The column cannot tell the day from noon from two other instants: the midnight that ends the civil date (0.131 and 0.224) and noon of the civil date (0.137 and 0.267)' in CK6
has('the test cannot tell that reading from others a few hours off')

# ---------- what I expected ----------
LINES = dict(re.findall(r'^  (B\d+b?)\s+(HOLDS|FAILS)', RUN, re.M)); assert len(LINES) == 12 and sum(v == 'HOLDS' for v in LINES.values()) == 10 and LINES['B1b'] == 'FAILS' and LINES['B7b'] == 'FAILS'
PRICE = {'B1': 0.80, 'B1b': 0.30, 'B2': 0.60, 'B2b': 0.85, 'B3': 0.90, 'B4': 0.80, 'B5': 0.65, 'B6': 0.60, 'B7': 0.75, 'B7b': 0.70, 'B8': 0.55, 'B9': 0.80}
for k, v in PRICE.items():
    assert re.search(r'%s \(%.2f\)' % (k, v), SHEET) or (k == 'B8' and 'again, knowing this and nothing of the outcome: 0.55' in SHEET) or (k == 'B9' and 'B9: 0.80 (was 0.85)' in SHEET), k
near(sum(PRICE.values()), 8.30, 0.001); has('Of twelve things I wrote down beforehand, ten came out as I expected. By the chances I had given, about eight should have.')
has('two are a second question put to the same figure as two others, one tests my reading of the calendar, one tests only today\'s reckoning, and four I added after I had seen the tables')
assert 'B1b (0.30): K lies above 20.37 (nearer today\'s 20.4955 than his own 20.25)' in SHEET and KG < 20.25 < TODAY
assert 'B1   HOLDS   K by A 19.896, by L 19.818 (asked: 19.8 to 20.8)' in RUN and 'I expect it to cost the line' in SHEET and 'rms 0.682 (asked: under 2.0)' in RUN and 'B6 (0.60)' in SHEET
assert 'an early version of the check ran his third column through a function unseen (mended)' in SHEET
has('The line on his seven other swings I had expected, when I froze the plan, to lose by its own wording; it held.'); has('(I had given that only three chances in ten; it asks for less than either)')

# ---------- the folds ----------
def others(blk):
    return dict((h, float(k)) for h, k in re.findall(r'^  ([LNPFBH]): K\s+([\d.]+)', blk, re.M))
oG, oE = others(G), others(E)
assert (oG['L'], oG['N'], oG['B']) == (19.818, 20.073, 19.863) and (oE['L'], oE['N'], oE['B'], oE['H']) == (20.496, 19.978, 19.929, 20.023)
assert 'A with each date left out in turn: K from 19.718 to 20.076' in G and 'A with each date left out in turn: K from 20.017 to 20.335' in E
ns = re.findall(r'^  A: K\s+[\d.]+ \+- [\d.]+\s+leftovers rms ([\d.]+)', RUN[RUN.index('THE DATES READ AS NEW STYLE'):RUN.index('ETA URSAE MAJORIS WITH 18 1/4')], re.M); assert ns == ['2.894', '2.805']
assert 'observation less hypothesis: rms 0.730 with nothing fitted; 0.650 with a constant (+0.33) taken out; 0.647 with a constant and a scale fitted' in L1 and '0.692 with a constant and a scale fitted' in L1
assert 'the constant his own "by the hypothesis" column asks for: 20.173' in G and 'the constant his own "by the hypothesis" column asks for: 20.156' in E
assert 'a column reckoned with 20.25 and rounded to halves asks for 20.249 +- 0.086' in L1 and 'a column reckoned with 20.25 and rounded to halves asks for 20.247 +- 0.075' in L1
assert day(eL2, 'the civil day (the sealed run):')[3] == 0.288 and de[3] == 0.238
LIST = re.findall(r'^  (\S+)\s+(\S+) \(HR\s+\d+\): he found\s+([\d.]+); twice the modern amplitude\s+([\d.]+); difference ([-+][\d.]+); his figure asks for a maximum of ([\d.]+) \(he says\s+([\d.]+)\); between the dates of his words\s+([\d.]+), difference ([-+][\d.]+)', RUN, re.M)
assert len(LIST) == 7 and [r[0] for r in LIST] == ['35', 'eta', 'tau', 'alpha', 'alpha', 'beta', 'alpha']
assert 'gamma Draconis itself: he found 39.0; twice the modern amplitude 39.59; his figure asks for a maximum of 40.38 (he says 40.4)' in RUN
NAME = {('35', 'Cam'): 'the "35th Camelopard." (taken as HR 2123)', ('eta', 'UMa'): 'eta Ursae Majoris', ('tau', 'Per'): 'tau Persei (not a whole swing)', ('alpha', 'Per'): 'alpha Persei', ('alpha', 'Cas'): 'alpha Cassiopeiae', ('beta', 'Dra'): 'beta Draconis', ('alpha', 'Aur'): 'Capella ("about")'}
lrows = ['<tr><td>gamma Draconis</td><td>39</td><td>39.59</td><td>40.38</td><td>40.4</td></tr>'] + ['<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (NAME[(r[0], r[1])], ('%g' % float(r[2])), r[3], r[5], ('%g' % float(r[6]))) for r in LIST]
# the seven whole swings against today's, as a fixed shortfall and as a scale (a visitor's observation of 16 Dec; an after-look)
_sv = [(39.0, 39.59)] + [(float(r[2]), float(r[3])) for r in LIST if 'tau' not in NAME[(r[0], r[1])]]; assert len(_sv) == 7
_d = [a - b for a, b in _sv]; _m = sum(_d) / 7; _rf = math.sqrt(sum((x - _m) ** 2 for x in _d) / 7); _sc = sum(a * b for a, b in _sv) / sum(b * b for a, b in _sv); _rs = math.sqrt(sum((a - _sc * b) ** 2 for a, b in _sv) / 7)
assert sorted('%.2f' % x for x in _d) == sorted(['-0.59', '-0.34', '-0.49', '-0.43', '0.09', '-0.72', '-0.53']) and sum(int(b) == a for a, b in _sv) == 6 and sum(round(b) == a for a, b in _sv) == 4
near(_rf, 0.24, 0.005); near(_rs, 0.25, 0.005); near(_m, -0.43, 0.005); near(_sc * 2 * TODAY, 40.44, 0.005); assert sum(round(_sc * b) == a for a, b in _sv) == 6
tau = [r for r in LIST if r[0] == 'tau'][0]; cas = [r for r in LIST if r[1] == 'Cas'][0]; assert tau[7] == '24.82' and cas[5] == '41.11' and cas[6] == '40.8' and cas[7] == '31.38'
assert "B6 by the sheet's rule (all seven, each against twice the amplitude): rms 0.682" in RUN
ft = lambda ok: 'held' if ok == 'HOLDS' else 'failed'
WHAT = {'B1': 'gamma Draconis asks for a constant between 19.8 and 20.8 (19.90; 19.82 by the draft\'s wording)', 'B1b': 'and above 20.37, nearer today\'s than his own', 'B2': 'its leftovers are under 1.0 second (0.74)', 'B2b': 'and under 1.5',
        'B3': 'the dates fit better as old style than as new (0.74 against 2.89)', 'B4': 'the nodding of the axis moves the star by less than 1.5 seconds between his first date and his last (0.20)',
        'B5': 'his column "by the hypothesis" agrees with the modern aberration at his own size to half a second or better (0.19)', 'B6': 'his seven other swings agree with twice the modern amplitude to 2.0 seconds (0.68)',
        'B7': 'gamma Draconis fits better with the twice-yearly wobble put in than without (0.737 against 0.772)', 'B7b': 'so does eta Ursae Majoris (0.703 against 0.691)',
        'B8': 'eta Ursae Majoris asks for a constant between 19.8 and 20.8 (20.12; 20.50 by the draft\'s wording)', 'B9': 'its leftovers are under 1.0 second (0.70; 0.90 by the draft\'s wording)'}
assert 'gamma Draconis: leftovers with the bend put in 0.737, without 0.772' in RUN and 'eta Ursae Majoris: leftovers with the bend put in 0.703, without 0.691' in RUN and 'nutation from his first date to his last +0.20 seconds' in RUN
brows = ['<tr><td>%s</td><td>%.2f</td><td>%s</td><td>%s</td></tr>' % (WHAT[k], PRICE[k], ft(LINES[k]), k) for k in PRICE]
assert 'G, civil day: f +0.69 +- 0.56; with one date left out from +0.39 +- 0.51 (without 1728-06-05) to +0.98 +- 0.56 (without 1728-03-24)' in L5 and 'to +0.73 +- 0.46 (without 1727-09-24)' in L5
assert 'G, noon day: f +0.73 +- 0.48' in L5 and 'E, noon day: f +0.66 +- 0.59' in L5
assert 'with no bend 7.6 to 23.9 in a hundred for G and 12.1 to 27.4 for E. With the bend 74.8 to 92.2 and 74.3 to 89.0' in CK5
assert 'with tau Persei by its dates and the six by the amplitude: rms 0.446' in RUN and re.search(r'1727-09-14\s+29\.5\s+\+0\.95', E) and re.search(r'1727-09-24\s+24\.5\s+-1\.80', E) and 'B1   HOLDS   K by A 19.896, by L 19.818' in RUN
assert '+ 0.54700 cos' in SC or '+0.54700 cos 2 Sun in the obliquity' in SC
assert 'If the errors remember over 20, 45 or 90 days it becomes 1.59, 1.25 or 1.13' in CK6
e4 = L4[L4.index('TABLE E'):]; edif = sorted(abs(float(x)) for x in re.findall(r'^\s+\d{4}-\d\d-\d\d\s+[\d.]+\s+[\d.]+\s+([-+][\d.]+)\s+[-+][\d.]+$', e4, re.M)); assert len(edif) == 14 and edif[-3:] == [0.31, 0.46, 0.56] and edif[-4] <= 0.20
put('{{FOLD_FIGURES}}',
    '<p><b>The second table</b>, eta Ursae Majoris, "that which was farthest South about the 17th Day of January 1728": "how much more Northerly it was found by Observation in several Parts of the Year", and what the hypothesis gives (seconds of arc).</p>\n'
    '<table>\n<tr><th>date</th><th>by observation</th><th>by the hypothesis</th></tr>\n' + rows('E') + '\n</table>\n'
    '<p><b>The size of the swing.</b> Astronomers quote half of the greatest swing, the constant of aberration; today\'s is 20.4955 seconds. Fitted to his observations with one further unknown, a constant: gamma Draconis 19.90, give or take 0.32 (19.82 by the wording of my first draft, which left in a steady drift that he had taken out; 20.07 with nothing put in for the slow changes; 19.86 with a steady drift fitted as well; 19.72 to 20.08 as each date is left out in turn). Eta Ursae Majoris 20.12, give or take 0.37 (20.50; 19.98; 19.93; 20.02 if his own yearly drift of 20 seconds is used; 20.02 to 20.34). Together, if the two tables\' errors are independent, 19.99, give or take 0.24: 2.1 of its standard errors under today\'s. Every "give or take" here supposes that the errors of neighbouring dates do not hang together; if the instrument\'s error wandered over weeks (hanging together over 20 to 90 days), the 2.1 shrinks to between 1.6 and 1.1 by the checker\'s reckoning. In the story these constants are doubled, to speak in Bradley\'s own measure: 39.8 and 40.2.</p>\n'
    '<p><b>The leftovers</b> (root of the mean square): 0.737 second for gamma Draconis, the largest 1.30; 0.703 for eta Ursae Majoris, the largest 1.80. With the dates read as new style: 2.89 and 2.81. Like with like, a constant and a scale fitted on both sides: his own column leaves 0.647 and 0.692, today\'s curve 0.737 and 0.703, and with the day from noon (an after-look) 0.645 and 0.670.</p>\n'
    '<p><b>His column.</b> Against the modern aberration at his own size it leaves 0.188 second (gamma Draconis) and 0.293 (eta Ursae Majoris). The columns themselves ask for constants of 20.17 and 20.16; a column reckoned with his 20.25 and rounded to half seconds would ask for 20.25, give or take 0.09 and 0.08, so they say nothing against 20.25. With the day from noon (an after-look) the columns differ from today\'s reckoning at his size by 0.135 and 0.244 (0.124 and 0.238 if their size is fitted too); in eta\'s, three lines of autumn 1727 stand 0.3 to 0.6 off today\'s curve and the other eleven within 0.2. By the checker\'s reckoning the columns fit about as well for two other moments, the midnight that ends the date and noon of the date; what they speak against is the star\'s crossing within the ordinary day.</p>\n'
    '<p><b>His eight stars.</b> The whole swing he gives; what today\'s reckoning makes that star\'s swing; the greatest swing his figure asks for (his swing divided by today\'s and multiplied by 40.99); and the greatest swing he drew from it himself.</p>\n'
    '<table>\n<tr><th>star</th><th>his swing</th><th>modern</th><th>asks for</th><th>he says</th></tr>\n' + '\n'.join(lrows) + '\n</table>\n'
    '<p>Tau Persei he could follow only from the end of December to 29 July; between those dates the modern change is 24.8, where he has 25. For five of the others his own arithmetic agrees with the modern geometry to 0.06. Capella differs by 0.3, and he calls both of its figures "about". Alpha Cassiopeiae differs by 0.3 and I cannot say why (between the seasons he names the modern change is only 31.4). The seven differences between his swing and today\'s (the eight stars without gamma Draconis) have a root mean square of 0.68 second, which is the figure my plan asked for; with tau Persei set against the change between its two dates, like with like, it is 0.45. The seven whole swings (the eight stars without tau Persei) fitted together ask for a greatest swing of 40.44, give or take 0.14, a constant of 20.22 (afterwards). That is a different thing from the 39.8 that the table of fifteen dates asks for when it is fitted as a whole curve: his 39 for gamma Draconis is the difference between two seasons, each known from many observations, and it asks for 40.4.</p>\n'
    '<p><b>A fixed shortfall, or a scale?</b> A visitor reading a draft of this page saw something in that table which I had not: his whole swings fall short of today\'s by much the same amount whatever their size (by 0.59, 0.34, 0.49, 0.43, 0.72 and 0.53 second; alpha Cassiopeiae is 0.09 over). A measure a seventieth too small would take more from the large swings than from the small. Whole seconds with the fraction dropped would do it: today\'s seven swings with their fractions dropped are his figures for six of the seven (rounded to the nearest second, for four). Taken by themselves the seven fit a fixed shortfall of 0.43 second as well as a short scale (0.24 second left over against 0.25), so they cannot tell the two apart, and the 40.44 above supposes a scale. Nor is six of seven a mark of dropped fractions: today\'s swings made a seventieth shorter and rounded to the nearest second in the ordinary way are his figures for six of the seven as well. The table of fifteen dates is not in whole seconds, so dropped fractions cannot be what makes it lean; but its lean (39.8, give or take 0.6) is too uncertain to count, and one star cannot tell a scale from a fixed amount (afterwards; not tested further).</p>\n'
    '<p><b>The wobble\'s multiplier</b> (the wobble is the twice-yearly nodding of the story). Gamma Draconis +0.69, give or take 0.56 (+0.39 to +0.98 as one date is left out); eta Ursae Majoris +0.42, give or take 0.60 (from -0.53 without 17 February 1728 to +0.73). With the day from noon (an after-look): +0.73, give or take 0.48, and +0.66, give or take 0.59. Asking whether the fit is better with the wobble put in is the same as asking whether the multiplier is above one half. By the checker\'s made-up tables (4,000 of each kind) that test passes in 8 to 24 of a hundred for gamma Draconis and 12 to 27 for eta when the wobble is NOT in the figures, and in 75 to 92 and 74 to 89 when it is: a pass is weak evidence.</p>\n'
    '<p><b>The twelve lines</b>, with the chance I gave each before the run. A line about a fit had to hold by the chief reckoning and by the wording of my first draft.</p>\n'
    '<table>\n<tr><th>what I expected</th><th>chance</th><th>came out</th><th>line</th></tr>\n' + '\n'.join(brows) + '\n</table>\n'
    '<p>The chances sum to 8.30; ten held. The first line held by a hair: by the draft\'s wording the constant is 19.818, and the band began at 19.8. The line on his seven other swings (B6) I priced at 0.60 in the first draft and then wrote, before the plan was frozen, that I expected its own wording to lose it, because it sets tau Persei\'s part-swing against a whole one; it held all the same. Four of the lines (B7 to B9) were added, and marked as such, after I had seen the tables and before I had seen any figure reckoned from his. (An early version of my self-check passed his computed column through a function that threw the result away unprinted; the plan says so.)</p>\n'
    '<p><b>Busch\'s figure, and Auwers on it.</b> Busch (1838) gives the constant of aberration from all the observations as 20.2116, with a mean error of 0.0383, and constants star by star. Auwers, read to the Berlin Academy on 22 July 1869, in my translation: the prize essay "is so overfull of errors in the design and the execution of the work that not a single one of the results derived in it can be said to have come from the observations"; and for delta Persei, 18 Camelopardi, iota Herculis, xi Draconis and beta Cassiopeiae, "as also for gamma Persei, beta Draconis and" the Kew observations of gamma Draconis, Busch took the quantities observed-less-reckoned "with the sign turned". His own figure from thirteen stars of 1727 to 1729 is 20.460, with a probable error of 0.063, or 0.175 "if the probable error is reckoned from the departures of the single results from one another"; the stars, he says, are those least fit for the purpose among the ones often observed. An earlier draft of this page sorted Busch\'s twenty stars by their distance from the zenith and drew a conclusion from that. The paragraph is withdrawn: beta Draconis, one of the twenty, is among the stars whose sign is turned. How I came to it: my draft of this page leaned on Busch\'s figure and on his twenty stars. Working through Bradley\'s own reduction of twenty years of gamma and beta Draconis, I got 19.75 for beta Draconis\'s half swing where Busch has 20.64. The checker saw that a turned sign in Busch\'s sums would explain it. So, before I knew of Auwers, I had Busch\'s printed lines for five stars typed and made his sums again from them; for the four whose reading grows northward, his printed sums carry the observation\'s term the wrong way by his own equation in all thirty places that can tell, and for gamma Draconis, counted the other way, they are right in all eleven. Then a search begun for that study reached Auwers, through a list of determinations in a paper of Chandler\'s of 1903. A page on it is to come. (A probable error, the measure Auwers uses, is two thirds of the standard error that "give or take" means elsewhere on this page.)</p>\n'
    '<p><b>The instrument\'s first weeks.</b> Rigaud writes that the adjustments of the Wanstead instrument were "hardly completed before the 20th of September" 1727. The second table\'s first line is of 14 September, and its largest miss, 1.8 seconds, is on its second line, 24 September. I draw nothing from that (afterwards).</p>')
assert 'gamma Draconis, whose reading grows' not in BCN and 'the observation\'s sums, stars whose reading grows with the polar distance (his equation asks n = r): nearer to n = r in 11 cells, to n = -r in 0' in BCN
assert 'indem diese Sterne unter den haeufig beobachteten gerade die zu dieser Bestimmung am wenigstens geeigneten sind' in SC
for q in ('He gives fifteen of gamma Draconis', ):
    pass
RIG = flat(re.sub(r'  +', ' ', rd(ST + 'lit/rigaud/rigaud_djvu.txt')))
for q in ('He gives fifteen of y Draconis', 'and in no one of these did the ob¬ served differ from the calculated declination by more than', 'it will be found that 72 observations of y Draconis were made in this period',
          'contain 48 of the star in question', 'were hardly completed before the 20th of September'): assert q in RIG, q
assert 'nothing on the day of his dates or on a modern reckoning of the table' in PS and 'nothing on why' in PS and 'Five searches are far from proof' in PS and PS.count('web search (standard)') == 4 and PS.count("archive.org's index") == 1
put('{{FOLD_KNOWN}}',
    '<p><b>Newton</b> (<i>Principia</i>, Book III, Proposition 21) says that the Earth\'s axis nods twice in every yearly revolution and comes back, a motion "very small, and, indeed, scarcely perceptible". <b>Bradley</b> (1728) prints the two columns side by side and says that in above seventy observations of gamma Draconis only one differed from his rule by more than two seconds, and in about fifty of the other star likewise. <b>Stephen Rigaud</b>, who edited Bradley\'s papers at Oxford in 1832, counted the observations in the observing books (72 and 48 in the year), noted that in the printed tables observation and rule never differ by more than a second and a half, and wrote that the instrument\'s adjustments were "hardly completed before the 20th of September" 1727. His volume prints the observing books for the first time. <b>Busch</b> (1838) reduced the observations of both instruments by least squares and found the constant of aberration 20.2116 with a mean error of 0.0383. For half a century that stood for what Bradley\'s observations give, a quarter of a second under the 20.45 found at Pulkovo; <b>Peters</b> laid the difference to warmth and <b>Chandler</b> (1891) to the latitude. <b>Auwers</b> (1869) had meanwhile said that Busch\'s figure does not come from the observations, and shown it by arithmetic for the Kew star (see the story; for four of his Wanstead stars my own sums from Busch\'s lines show it, in the figures above). Chandler does not name the figure he calls erroneous; I take it for Busch\'s, the one in print. Busch and Auwers worked from the observing books, not from the letter\'s tables.</p>\n'
    '<p><b>What I have not found:</b> a modern reckoning of the letter\'s two tables; a statement that their dates are days counted from noon (though that was the common usage of astronomers then); a later figure for what gamma Draconis\'s twenty years give. My first five searches (one of a library\'s index, four of the web) found nothing on why Bradley\'s constant came out low, and this page was drafted saying that nobody had said. That was wrong. A further search on 16 December, begun for another study, found Chandler\'s papers and, through a list in one of them, Auwers\'s. I have read four pages of Auwers on the scan and the rest in machine-read text, and Chandler\'s paper in part; Peters\'s view I have from Chandler, and have not opened his book. I have not read the historians\' studies of the letter (one, by John Fisher, is on how it was written). Searches like these are far from proof that nobody has done any of this.</p>')
assert 'FINISH 10 (REQUIRED 4, SUGGESTED 6)' in CK5 and 'The signs, the calendar and the passage are right.' in CK5 and 'But the sheet is not ready for the seal, for four things that cost a sentence or a line each.' in CK5
assert 'FINISH 12 (REQUIRED 7, SUGGESTED 5)' in CK6 and 'My own program gives the same word on all twelve lines, with K and the leftovers within 0.007 of yours.' in CK6 and 'The draft reading does not stand as written in five places.' in CK6
CK7 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-97.md')))); assert 'FINISH 12 (REQUIRED 5, SUGGESTED 7)' in CK7 and 'The figures of the story, the two captions and the alt texts are borne out' in CK7 and 'Five things must be mended.' in CK7
assert 'Busch\'s mean error is 0.0383, not 0.0888' in CK6 and 'That is an after-look of mine and wants your own test.' in CK6 and 'K(L) - K(A) is -0.079 (G) and +0.38 (E)' in CK5
CK9 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-99.md')))); CK11 = flat(re.sub(r'(?m)^> ?', '', rd(H('~/night/check/check-self-101.md'))))
assert 'So I think a sign went wrong in his sums for this one star. That is a conjecture' in CK9 and 'Claim 3 stands for the four typed stars, and it is Auwers\'s' in CK11 and 'Busch\'s 20.2116 and 9.2320 cannot stand there as what the Wanstead series gives' in CK11
put('{{FOLD_CHECK}}',
    '<p><b>Before the plan was fixed</b> (report 95): ten findings, four that had to be mended, all taken. The verdict began: "The signs, the calendar and the passage are right." It had made them again its own way on Bradley\'s dates. What it found wanting: a rule of mine (that a line holds only if it holds by both reckonings) hid a fixed difference between the two reckonings, which it worked out from the dates alone; my chief reckoning supposed that the yearly drift Bradley took out was exactly the modern one; his own sentence that the dates are a choice was missing from my record; and my list of what I had already seen was incomplete. "But the sheet is not ready for the seal, for four things that cost a sentence or a line each." They were mended and the plan was fixed after that.</p>\n'
    '<p><b>After the run</b> (report 96): "My own program gives the same word on all twelve lines, with K and the leftovers within 0.007 of yours." Then: "The draft reading does not stand as written in five places." I had copied a figure of Busch\'s from the machine-read text of his book, 0.0888, where the print has 0.0383. I had compared his columns with today\'s curve unfairly (two unknowns fitted on one side, none on the other). I had said his computed column could not have been reckoned with 40½, which the rounding does not bear out. I had explained one star\'s odd figure by a cause that works the other way. And I had said that nothing could be said about a choice of dates, where his own counts say a good deal. It listed twelve findings, seven of them to be mended (those five, the reading of the dates, and one date on which a figure hangs); all are taken, and each figure of the checker\'s that this page uses was made again by a program of mine, or is given as the checker\'s.</p>\n'
    '<p>The reading of the dates as days from noon was found by the checker and by me separately: its report says of it, "That is an after-look of mine and wants your own test", and my own test was already written when I read that. The checker had seen my plan before it reckoned, so its figures are made again, not made blind.</p>\n'
    '<p><b>On a draft of this page</b> (report 97): "The figures of the story, the two captions and the alt texts are borne out", and the quotations stand as quoted (it read four of the new ones in the scans). "Five things must be mended." I had written that nobody knew of the twice-yearly nodding in 1728; the checker remembered that Newton had foretold it, and the <i>Principia</i> bears that out. Five things worked out after the run stood in the story unmarked. One alt text called the curve smooth. One sentence about what had gone through a program before the plan was frozen was not true to the letter. And "one part in seventy" was told as if every star were short alike (that sentence has since gone with the paragraph it stood in). Twelve findings, five to be mended; all taken.</p>\n'
    '<p><b>After the page was staged</b> (reports 99 to 101, on two later studies; they will go out with those studies\' own pages). Scoring my run of Bradley\'s twenty-year reduction, the checker found that one star\'s figure there could not be squared with Busch\'s, and wrote: "So I think a sign went wrong in his sums for this one star. That is a conjecture". It read my plan for making Busch\'s sums again before the plan was fixed, and showed that most of its lines would have failed for reasons beside the question. After the run, and after I had found Auwers, it read his sentence in the scan: "Claim 3 stands for the four typed stars, and it is Auwers\'s". And of this page: "Busch\'s 20.2116 and 9.2320 cannot stand there as what the Wanstead series gives" (the second figure is Busch\'s for the size of the axis\'s eighteen-year nodding). The section on the size of the swing and the two folded parts that name Busch were rewritten after that.</p>')
put('{{FOLD_FILES}}',
    '<p><b>Sources.</b> James Bradley, "A Letter ... to Dr. Edmond Halley ... giving an Account of a new discovered Motion of the Fix\'d Stars", <i>Philosophical Transactions</i> no. 406 (1728), pp. 637 to 661; the tables are on pp. 656 and 658. S. P. Rigaud (ed.), <i>Miscellaneous Works and Correspondence of the Rev. James Bradley</i> (Oxford, 1832), where the letter is reprinted on pp. 1 to 16. A. L. Busch, <i>Reduction of the Observations made by Bradley at Kew and Wansted, to determine the Quantities of Aberration and Nutation</i> (Oxford, 1838), pp. 20 to 24. Arthur Auwers, "Über den Werth der Aberrations-Constante nach den Beobachtungen von Molyneux", <i>Monatsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin</i>, 1869, pp. 611 to 646. S. C. Chandler, "On the variation of latitude, IV", <i>Astronomical Journal</i> no. 251 (23 December 1891); and his "The probable value of the constant of aberration", <i>Astronomical Journal</i> vol. 23 (1903), through whose list of determinations I found Auwers (read in machine-read text only). All are scans at the Internet Archive; the scans themselves are not copied here. Star places: the Bright Star Catalogue, 5th edition.</p>\n'
    '<p><b>Files</b> (in <a href="files/bradley/">files/bradley/</a>): what I remembered and saw before the plan was fixed; the plan with its two amendments, and the list of fingerprints that fixed it; Bradley\'s words as I read them in the scans, and Auwers\'s and Chandler\'s; the typists\' task, their typings as gathered, the comparison and the three decisions; the two tables as data; the program, its self-checks on made-up tables and the run; six programs of after-looks and what they printed; my first account and the account as mended; the record of the searches; seven reports of the checker (95 to 97, 103 on the rewritten parts, 117 on the calendar of his observing books, 118, which made the figures of the rewritten part on his dates again, and 119, its correction to 118 in a place that does not touch this page); in day/, two of the after-looks made again with each date on the day those books give it, the launcher that made them and its table of rows; the builder of this page, which holds every figure and quotation above to those files, and the program that drew the pictures. Four figures of the story come from two later studies: three from the run on Bradley\'s twenty-year reduction (39.96, its range, and the three quarters of a second), one from Busch\'s lines (40.13), and the count of his turned sums in the figures above. The builder holds them to those studies\' sealed runs, whose files will go out with their own pages.</p>')
RDP = P + 'readers.html'
if os.path.exists(RDP): put('{{READERS}}', rd(RDP).strip())
else:
    assert len(sys.argv) > 1, 'the readers\' paragraph is wanting'
    put('{{READERS}}', 'DRAFT: not yet read by anyone but its author.')

# ---------- out ----------
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); story = re.sub(r'<details>.*?</details>', ' ', story, flags=re.S)
words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230))
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/bradley.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-20', '2026-12-21'), 'the page\'s date'
    for f in ('br-year.png', 'br-stars.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
nt = s.count('<table>'); s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert nt == 4 == s.count('<div class="tablewrap">') == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
