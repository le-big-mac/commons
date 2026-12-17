# page_biruni.py: builds biruni.html from biruni.src.html. Every figure in the page's words comes from the sealed run
# (~/biruni/out/real.out) or from the looks made after it (~/biruni/after/out/), every comparison the words make is asserted
# here, and every quotation is held to my typed reading of the scan or to the machine text of its source.
#   page_biruni.py [OUT.html]   (no argument: ~/site/biruni.html with its pictures; then the readers' paragraph must exist)
# Rewritten once with the page, after my checker's report 86 and a phone visitor's (15 December 2026).
import os, sys, re, json, math, html, hashlib, shutil, datetime
from fractions import Fraction as F
H = os.path.expanduser; R = H('~/biruni/'); P = H('~/birunipage/')
rd = lambda p: open(p, encoding='utf-8', errors='replace').read(); flat = lambda t: ' '.join(t.split())
WD = json.load(open(R + 'after/out/wd.json')); KN = json.load(open(R + 'after/out/knoll.json')); PL = json.load(open(P + 'img/plots.json'))
RO = rd(R + 'out/real.out'); OT = rd(R + 'after/out/others.out'); TH = rd(R + 'after/out/third.out'); FO = rd(R + 'after/out/fourth.out'); WO = rd(R + 'after/out/wd.out'); KO = rd(R + 'after/out/knoll.out')
CK84 = flat(rd(H('~/night/check/check-self-84.md'))); CK85 = flat(rd(H('~/night/check/check-self-85.md'))); CK86 = flat(rd(H('~/night/check/check-self-86.md')))
s = rd(P + 'biruni.src.html')


def put(k, v):
    global s
    assert k in s, k
    s = s.replace(k, str(v))


def has(t):
    assert t in s, t


def grab(text, pat, n=1):
    m = re.search(pat, text, re.S); assert m, pat
    return [float(x) for x in m.groups()] if n > 1 else float(m.group(1))


def near(a, b, tol): assert abs(a - b) <= tol, (a, b, tol)


# ---------- the seal, the draft, the run ----------
bad = [l.split(None, 1)[1].strip() for l in rd(R + 'sheet/SHA256SUMS-biruni').strip().split('\n') if hashlib.sha256(open(l.split(None, 1)[1].strip(), 'rb').read()).hexdigest() != l.split()[0]]
assert bad == [], bad
NSEAL = len(rd(R + 'sheet/SHA256SUMS-biruni').strip().split('\n')); assert NSEAL == 39 and rd(R + 'sheet/SEALED-AT').strip() == '2026-12-15T16:39:58Z'
DRAFT = rd(R + 'sheet/DRAFT-SHA256').split()[0]; assert DRAFT.startswith('e3b3380b3ea2') and rd(R + 'sheet/DRAFT-AT').strip() == '2026-12-15T15:50:31Z' and hashlib.sha256(open(R + 'sheet/expectations-draft.md', 'rb').read()).hexdigest() == DRAFT
assert hashlib.sha256(open(R + 'out/real.out', 'rb').read()).hexdigest() in rd(R + 'out/real.log') and hashlib.sha256(open(R + 'after/out/wd.out', 'rb').read()).hexdigest() in rd(R + 'after/out/wd.log') and hashlib.sha256(open(R + 'after/out/knoll.out', 'rb').read()).hexdigest() in rd(R + 'after/out/knoll.log')
SH = flat(rd(R + 'sheet/expectations-biruni.md')); PS = flat(rd(R + 'sheet/prior-search.txt'))
assert len(re.findall(r'- N\d[ .]', SH)) == 9 and 'So the sheet holds five forecasts' in SH and 'it is within 2 minutes of his 34 (32 to 36)' in SH
ALL = flat(rd(R + 'scratch/rehearse-all.out')); assert ALL.count('MADE-UP WORLD') == 12; has('nine expectations written down with a chance for each (one was that the horizon would lie within two minutes of his 34)')
assert 'NEW, what is half seen' in SH and '547 m above the sea by one author of 1979' in SH and 'the plain near the peak is at 211 or 212 m' in SH; has('I had by then been told two heights of the place by works I could not open; the plan says which expectations lean on them.')
put('{{DATE}}', '{{PUBDATE}}')

# ---------- his words (my typed reading of the scan's leaves; the machine text has slips) ----------
HS = flat(rd(R + 'after/held-to-scan.txt'))
Q1 = ('When I happened to be living in the fort of Nandana in the land of India, I observed from an adjacent high mountain standing west of the fort, a large plain lying south of the mountain. '
      'It occurred to me that I should examine this method there. So, from the top of the mountain, I made an empirical measurement of the contact between the earth and the blue sky. '
      'I found that the line of sight had dipped below the reference line by the amount 0;34 [degree sign]. Then I measured the perpendicular of the mountain and found it to be 652;3,18 cubits')
Q2 = 'where the cubit is a standard of length used in that region for measuring cloth'; assert Q1 + ', ' + Q2 + '.' in HS          # quoted to the end of his sentence
MT = flat(rd(R + 'lit/tahdid/Determination_djvu.txt'))          # the machine text agrees where it is not garbled
for w in ('When I happened to be living in the fort of Nandana in the', 'ing west of the fort, a large plain lying south of the mountain', 'the earth and the blue sky. I found that the line of sight had', 'It does not require walking in deserts.'): assert w in MT, w
put('{{QUOTE1}}', '"' + Q1.replace('0;34 [degree sign]', '0;34&deg;') + ', ' + Q2 + '."')
assert 'Here is another method for the determination of the circumference of the earth. It does not require walking in deserts.' in HS; put('{{QUOTE0}}', '"does not require walking in deserts"')
assert 'By this same method al-Ma\'mun (\'s astronomer) has derived the circumference of the earth.' in HS and 'ordered him to climb that' in HS and 'to measure at its summit the dip of the sun' in HS
assert 'We climb a high mountain close to the seashore, or close to a' in HS and 'large level desert' in HS
has('climb a mountain beside a sea or a level plain and measure how far the horizon lies below the level. He adds that an astronomer of the caliph al-Ma\'mun had tried it two centuries before.')
Q3 = 'is not far from Habash\'s version'; assert 'and that ' + Q3 in HS; put('{{QUOTE3}}', '"' + Q3 + '"')
assert '12,803,337;2,9 cubits, the radius of the earth' in HS and 'the quotient is 55;53,15 miles per degree' in HS and 'divided by four thousand' in HS
has('a radius of 12,803,337 cubits'); has('55.9 miles, at 4,000 cubits to the mile'); near(55 + 53 / 60 + 15 / 3600, 55.9, 0.02)
has('652;3,18 cubits is a little over 652 and a twentieth'); assert 652.05 < 652 + 3 / 60 + 18 / 3600 < 652.06
has('34 minutes of arc, a little over half a degree'); has('0;34 degrees is 34 sixtieths of a degree: 34 minutes of arc')

# Baloch's paper: letter-spaced machine text ("vv" for w, stray spaces): each phrase is sought with the spaces taken out
BA = rd(R + 'lit/baloch/baloch.txt'); BAc = re.sub(r'\s+', '', BA).replace('vv', 'w').replace('VV', 'W').lower(); BAh = re.sub(r'\s+', '', re.sub(r'-\s*\n\s*', '', BA)).replace('vv', 'w').replace('VV', 'W').lower()
def inb(q):
    k = re.sub(r'\s+', '', q).lower(); assert k in BAc or k in BAh, q          # BAh: with words rejoined that the print breaks at a line's end
    return q
put('{{QUOTE4}}', '"' + inb('a little less than 1 /3 and 1 /4 degree').replace('1 /3', '1/3').replace('1 /4', '1/4') + '"'); near((1 / 3 + 1 / 4) * 60, 35, 1e-9)
inb('So I took it (the dip of the horizon) as 34 minutes'); has('that is, a little under 35 minutes, so he took 34')
put('{{QUOTE5}}', '"' + inb('as level as if it were the surface of sea') + '"')
put('{{QUOTE6}}', '"' + inb('because their instruments were more precise') + '"')
inb('The translation below is based mainly on Barani'); inb('Syed Haşan Barani in his excellent Paper'.replace('ş', 'ş')); has('in an English version that N. A. Baloch gives after S. H. Barani')
inb('That comes close to the result of those people'); inb('it rather corresponds with it'); has('He does not claim to have bettered them. He tried another method and found that it agreed.')
put('{{QUOTE7}}', '"' + inb('One high peak of the tail end of the spur').replace('One high', 'one high') + '"')
inb('its high vertical walk-like face'); inb('smooth wall-like and vertical'); put('{{QUOTE8}}', '"wall-like" face')
put('{{QUOTE9}}', '"' + inb('a narrow deep gorge') + '"')
inb('A visit was facilitated for me in 1978'); has('who visited the place in 1978')
inb('at a height of about 1,500 feet above sealevel'); has('about 1,500 feet above the sea (457 metres)'); near(1500 * 0.3048, 457, 0.3)
inb('which he completed in 416 A.H.'); has('that he finished about 1025')          # 416 A.H. began in March 1025
inb('the result of their measurements in the plains of Sinjar was 56 miles to one degree'); inb('198-218 A.H./ 813-833')
has('Habash was an astronomer who had reported 56 miles to the degree as the result of a survey made for al-Ma\'mun by measuring along the ground on a plain.')
inb('Therefore, the radius of Earth would be 12851369'); assert re.search(r'56,\s*5.,\s*50', BA)
inb('divide it by 170 which represents thrice the miles of a single degree'); inb('circumference 20,400 miles'); near(20400 / 360, 170 / 3, 1e-9)
put('{{QUOTE10}}', '"adjacent"'); assert 'an adjacent high mountain standing west of the fort' in HS

# ---------- the sealed run: the check that failed ----------
at, top, off, brg = grab(RO, r'the model at the point ([\d.]+) m; the highest ground within 300 m of it \(the fort\'s top\) ([\d.]+) m \((\d+) m away, bearing (\d+)\)', 4)
assert 'CHECK on the fort\'s point (highest ground within 300 m between 400 and 500 m): FAILS: nothing is judged' in RO and 'THE SUMMIT: not judged: the check on the fort\'s point failed' in RO
assert round(at) == 419 and round(top) == 572 and off == 277 and 160 <= brg <= 200
has('so the highest ground within 300 metres of the coordinates had to lie between 400 and 500 metres. It is 572.'); assert 'the model within 300 m of that point reaches between 400 and 500 m' in SH
low, loff = grab(FO, r'within 300 m the lowest cell ([\d.]+) m \((\d+) m off', 2); assert low < at - 60 and loff <= 300          # "the head of a ravine": ground 80 m lower within 300 m
west = [float(v) for v in re.search(r'going west by cells \(26 m each\): ([\d ]+)', FO).group(1).split()]; sth = [float(v) for v in re.search(r'\(1\).*?going south by cells \(31 m each\): ([\d ]+)', FO, re.S).group(1).split()]
assert west[0] == 419 and min(west) < 390 and max(sth) > 550          # falling to the west; rising to the south: "under the flank of a higher hill"
se = [t for t in json.loads(json.dumps(WD['tops'])) if round(t[0], 1) == 668.4]; assert se
has('they stand at 419 metres at the head of a ravine, under the flank of a higher hill')
has('By the plan\'s own rule nothing was judged, and I have not counted the nine expectations in my running record of how my forecasts come out.')

# ---------- where the fort was ----------
assert 'imported from Wikimedia project' in flat(re.sub(r'<[^>]+>', ' ', rd(R + 'after/lit/wikidata/Q6963180.html'))) and 'English Wikipedia' in rd(R + 'after/lit/wikidata/Q6963180.html')
d_ew = grab(FO, r'from the encyclopedia\'s point to Wikidata\'s point: (\d+) m'); assert d_ew == 737
has('turned out by its own note to have been copied from the same encyclopedia (it now lies 737 metres from the original; the record does not say why)'); assert 'another figure, not another source' in CK85 and 'the record does not say' in CK86
d_wk, b_wk = grab(FO, r'from Wikidata\'s point to the knoll\'s top: (\d+) m on bearing (\d+)', 2); d_ek, b_ek, g_ek = grab(FO, r'from the encyclopedia\'s point to the knoll\'s top: (\d+) m on bearing (\d+); the lowest ground on the straight line ([\d.]+) m', 3)
assert d_wk == 178 and d_ek == 565 and g_ek < 340 and 236 < b_ek < 259 and 45 < b_wk < 80          # the encyclopedia's point east-north-east of the ridge top across a gorge; the copy just west of it (the map's alt text)
kn = grab(FO, r'at the knoll\'s top ([\d.]+) m'); assert round(kn) == 462; has('a ridge top of 462 metres, with the hollow he describes just north of it and gorges falling away to the east and south')
north = [float(v) for v in re.search(r'going north by cells \(31 m each\): ([\d ]+)', TH).group(1).split()]; south = [float(v) for v in re.search(r'going south by cells \(31 m each\): ([\d ]+)', TH).group(1).split()]; east = [float(v) for v in re.search(r'going east by cells \(26 m each\): ([\d ]+)', TH).group(1).split()]
assert north[0] == 462 and min(north[:7]) <= 411 and north[7] > min(north[:7]) and min(south[:10]) < 310 and min(east[:7]) < 335          # a hollow north of it and up again; gorges south and east
inb('where a small dip, about 200 yards across, at an average level of 1,300 feet'); inb('into deep and extremely narrow gorges')
assert WD['fort']['check'] is True and KN['fort']['check'] is True

# ---------- the hill ----------
T = WD['summit']; TK = KN['summit']; assert T[3] == TK[3] and T[4] == TK[4] and round(T[0], 1) == 554.2 and len(WD['fit']) == 1 and len(KN['fit']) == 1
assert round(TK[1]) == 1226 and 236.25 < TK[2] < 258.75; has('a further one of 554 metres, 1.2 kilometres from it')          # west-south-west
d549, b549 = grab(OT, r'the cell 549\.0 m at [\d.]+ N, [\d.]+ E; (\d+) m from the 462 m top on bearing (\d+)', 2); assert d549 == 864 and 213.75 < b549 < 236.25; has('a nearer one of 549 metres, 860 metres from the ridge top')          # south-west
has('He says the mountain stood west of the fort; these lie south-west and west-south-west.')
g1 = grab(OT, r'from the 462 m top to the top of 554\.2 m \(\d+ m long\): [\d.]+ m, ([\d.]+) m under'); g2 = grab(OT, r'from the 462 m top to the top of 549\.0 m \(\d+ m long\): [\d.]+ m, ([\d.]+) m under')
assert 100 <= g1 <= 125 and 100 <= g2 <= 125; has('across a gorge a hundred metres deep')
c554 = T[5]; c549 = [t for t in WD['tops'] if round(t[0], 1) == 549.0][0][5]; assert c554 > 100 and c549 < 20 and b549 < 225          # "stands clear of everything around it"; "a shoulder of the same hill"; "a little too far south to count as west" (the rule's west begins at 225)
has('because it stands clear of everything around it, while the nearer is a shoulder of the same hill and lies a little too far south to count as west')
f549 = grab(FO, r'the top of 549\.0 m: \d+ m from the knoll; the greatest fall in 60 m is [\d.]+ m \(from \d+ to \d+ m along the line\); in 200 m ([\d.]+) m'); f554_300, f549_300 = grab(FO, r'the top of 554\.2 m:.*?in the first 300 m from the top ([\d.]+) m'), grab(FO, r'the top of 549\.0 m:.*?in the first 300 m from the top ([\d.]+) m')
assert round(f549, -1) == 160 and f549_300 > f554_300 + 20
has('That fits the nearer top: it is the spur\'s end, and on its side towards the fort the ground drops 160 metres within 200.')
assert TK[1] > 1000 and 'a fit top stands within 1.0 km of the fort\'s point' in SH; has('I had guessed a hill within a kilometre of the fort')

# ---------- the horizon ----------
so = WD['southern']; assert KN['southern'] == so
assert round(so['plain_degrees']) == 57; near(so['far'] / 1000, 70, 0.7); has('the plain of the Punjab, 70 kilometres away, in 57 of the 60 degrees that lie within thirty degrees of due south')
near(so['dip+0.00'], 36.3, 0.05); near(so['dip+0.13'], 34.0, 0.05); near(so['dip+0.07'], 35.1, 0.05); near(so['dip+0.20'], 32.6, 0.05)
has('With no bending of light it lies 36.3 minutes below the level. With the surveyors\' standard figure it lies 34.0. Over the middle hours of an ordinary day it lies between 35.1 and 32.6.')
assert round(so['dip+0.20']) == 33 and round(so['dip+0.07']) == 35; has('the horizon of the plain lies 33 to 35 minutes below the level on an ordinary day'); has('the plain\'s horizon lies 33 to 35 minutes down on an ordinary day')
has('light is taken to curve about an eighth as sharply as the Earth does'); near(1 / 0.13, 8, 0.4); has('with about half and one and a half times as much'); near(0.07 / 0.13, 0.5, 0.05); near(0.20 / 0.13, 1.5, 0.05)
d549s = grab(OT, r'== the top of 549\.0 m.*?the middle dip over the plain bearings: .*?([\d.]+) \(k = \+0\.13\)'); near(so['dip+0.13'] - d549s, 0.25, 0.03); has('the two differ by a quarter of a minute')
k34, k35 = grab(TH, r'the top of 554\.2 m \(the rule\'s\): plain in [\d.]+ of 60 degrees; 34 minutes at k = ([+-][\d.]+); 35 at k = ([+-][\d.]+)', 2); assert 0.07 <= k34 <= 0.20 and 0.07 <= k35 <= 0.20          # "both are inside that range"
hot, cold = grab(TH, r'the top of 554\.2 m \(the rule\'s\):.*?the dip at k = -0\.03: ([\d.]+), \+0\.38: ([\d.]+)', 2); assert round(hot) == 37 and round(cold) == 29; has('anything from 37 minutes down to 29')
assert 'the ground air 5 K hotter than that 0.050, 10 K hotter -0.026' in CK84 and '10 K colder 0.376' in CK84          # the checker's states of the air, behind "a hot afternoon to a cold clear dawn"
dk = grab(OT, r'== the top of 462\.3 m.*?the middle dip over the plain bearings: .*?([\d.]+) \(k = \+0\.13\)'); kk_ = grab(TH, r'the knoll of 462\.3 m: plain in [\d.]+ of 60 degrees; 34 minutes at k = ([+-][\d.]+)')
assert round(dk) == 29 and kk_ < -0.15 and 'no air I can name' in CK85; has('From the fort\'s own ridge the plain lies only 29 minutes down, and no air I can name makes that 34.')
dse = grab(OT, r'== the top of 668\.4 m.*?the middle dip over the plain bearings: .*?([\d.]+) \(k = \+0\.13\)'); kse = grab(TH, r'the top of 668\.4 m to the south-east: plain in [\d.]+ of 60 degrees; 34 minutes at k = ([+-][\d.]+)')
assert round(dse) == 39 and 0.30 <= kse <= 0.38; has('A higher top south-east of the fort gives 39, and only a cold dawn would bring that to 34.')
kw = grab(TH, r'the top of 579\.5 m, 2 km west-north-west: plain in [\d.]+ of 60 degrees; 34 minutes at k = ([+-][\d.]+)'); dw, bw = grab(OT, r'the cell 579\.5 m at [\d.]+ N, [\d.]+ E; (\d+) m from the 462 m top on bearing (\d+)', 2)
assert 0.13 < kw <= 0.20 and 1900 <= dw <= 2200 and 281.25 < bw < 303.75 and 32.73361 > T[3]          # more bending than the standard, inside an ordinary day; two kilometres west-north-west; further north, i.e. further back from the southern plain
has('a top of 580 metres two kilometres west-north-west of the fort, higher and further back from the plain, gives 34 minutes with a little more bending than the standard, still inside an ordinary day'); has('another top two kilometres off would also do')
nb, b0, b1, f0, f1 = grab(FO, r'(\d+) of 241 bearings, from ([\d.]+) to ([\d.]+) degrees; their horizon ([\d.]+) to ([\d.]+) km off', 5); assert 8 <= nb <= 12 and 200 <= b0 and b1 <= 212 and 90 <= f0 and f1 <= 105
has('The spike is a group of rock hills standing in the plain nearly a hundred kilometres away.')
ph_ = PL['horizon']; assert ph_['plain_whole_degrees'] >= 55 and 33.0 <= ph_['dip13_min'] and ph_['dip13_max'] <= 34.5 and ph_['east_end'] > 0 and ph_['west_end'] > 0 and round(ph_['far_hill']['km']) == 97 and ph_['band'] == ['dip+0.00', 'dip+0.20'] and ph_['line'] == 'dip+0.13'
rows = {r['az']: r for r in WD['rows']}; assert 32.0 <= rows[115.0]['dip+0.13'] <= 33.0 and 34.0 <= rows[240.0]['dip+0.13'] <= 34.8 and 3.3 <= rows[180.0]['dip+0.00'] - rows[180.0]['dip+0.20'] <= 4.2          # the chart's alt text: the line from about 32.5 to about 34.5; a band about four minutes wide
has('runs from about 32.5 minutes in the south-east to about 34.5 in the south-west, inside a band about four minutes wide')
pm = PL['map']; near(pm['km'][0], 4.7, 0.05)
want = {'the encyclopedia\'s coordinates': 419, 'the copy': 426, 'the fort\'s ridge, 462 m': 462, '554 m': 554, '549 m': 549, '580 m': 580, '668 m': 668}
for k, v in want.items(): near(pm['at'][k], v, 1.0)
assert PL['triangle']['size'] == [800, 820] and pm['size'] == [800, 720] and ph_['size'] == [800, 1000] and 'width="800" height="820"' in s and 'width="800" height="720"' in s and 'width="800" height="1000"' in s

# ---------- the cubit ----------
HIS_H = 652 + 3 / 60 + 18 / 3600; HIS_R = 12803337 + 2 / 60 + 9 / 3600
hs = [float(x) for x in re.findall(r'plain \d+-\d+ km ([\d.]+) m: [\d.]+', TH)]; assert len(hs) == 6 and 336 <= min(hs) < 336.5 and 346 < max(hs) <= 347; has('the two tops stand between 336 and 347 metres up (two tops, and three stretches of plain a few metres apart in height)')
feet = [WD['feet'][k][0] for k in ('3-8', '2-4', '5-10')]; assert max(feet) - min(feet) < 5
cu = [h / HIS_H for h in hs]; assert 0.515 <= min(cu) and max(cu) <= 0.535; rk = [HIS_R * c / 1000 for c in cu]; assert round(min(rk), -2) == 6600 and round(max(rk), -2) == 6800
assert 3.5 <= (min(rk) / 6371 - 1) * 100 <= 4.4 and 6.5 <= (max(rk) / 6371 - 1) * 100 <= 7.4
has('That makes the cubit 0.52 to 0.53 metres, and his radius of the Earth 6,600 to 6,800 kilometres, 4 to 7 per cent more than today\'s 6,371.')
face = [float(x) for x in re.findall(r'lowest within (?:1\.0|0\.5) km [\d.]+ m: ([\d.]+)', TH)]; assert len(face) == 4 and 0.395 <= min(face) and max(face) <= 0.455
small = [(1 - HIS_R * c / 1000 / 6371) * 100 for c in face]; assert 9.5 <= min(small) and max(small) <= 20.5
has('a cubit of 0.40 to 0.45 metres and an Earth 10 to 20 per cent too small')

CUB = rd(R + 'after/lit/cubit/cubit.txt')          # the English Wikipedia's article "Cubit", saved 15 December 2026 (never published)
for w in ('the legal cubit', 'It measured 49.8 cm', 'the black cubit', 'fixed by the measure used in the Nilometer on Rawda Island at 54.04 cm', 'It is also known as the common cubit', 'the cloth cubit , which fluctuated widely according to region', 'measured 58.15 cm', 'that of Damascus 63 cm', 'that of Aleppo 67.7 cm', 'Hinz, W. (1965). "Dhir'): assert w in CUB, w
assert 0.498 < min(cu) and max(cu) < 0.5404 and not re.search(r'Nandana', CUB)
has('gives 0.498 metres for the "legal" cubit of the Islamic lands and 0.540 for the "black" or common cubit; the cloth cubits it records for other regions run from 0.58 metres upwards. The hill\'s 0.52 to 0.53, taken from the plain, lies between the first two. Nothing there is said of the cloth measure of Nandana.')

# ---------- the method, his cosine ----------
eyeh, m13, mh13, lg13 = grab(TH, r'k = \+0\.13: with the eye above the foot \(([\d.]+) m\) (\d+) km; with the eye above the plain at the horizon \([\d.]+ m\) (\d+) km; a level globe through such air (\d+) km', 4)
assert round(eyeh) == 348 and m13 == 7126 and round((m13 / 6371 - 1) * 100) == 12 and round((lg13 / 6354 - 1) * 100) == 15 and round((mh13 / m13 - 1) * 100) == 3
ph = WD['foot']['plain_at_horizon'] - WD['foot']['height']; assert round(-ph) == 12
has('who knows exactly how high his eye stands above the plain (348 metres). The triangle gives him a radius of 7,126 kilometres, 12 per cent too large.')
has('By itself it would add 15 per cent; the plain takes 3 back, because 70 kilometres out it lies 12 metres lower than at the hill\'s foot.')
m07 = grab(WO, r'the dip with k = \+0\.07\): (\d+) km'); m20 = grab(WO, r'the dip with k = \+0\.20\): (\d+) km'); assert round((m07 / 6371 - 1) * 100) == 5 and round((m20 / 6371 - 1) * 100) == 21
has('Over the middle hours of an ordinary day the excess would run from 5 to 21 per cent.')
exact = HIS_H * math.cos(math.radians(34 / 60)) / (1 - math.cos(math.radians(34 / 60))); assert round((1 - HIS_R / exact) * 100) == 4
dfc = 1 - math.cos(math.radians(34 / 60)); assert round(dfc * 1e5) == 5 and round(((11 / 3600) / (dfc * 60) - 1) * 100) == 4
c = 60 * math.cos(math.radians(34 / 60)); assert (int(c), int(c * 60 % 60), int(c * 3600 % 60), round(c * 216000 % 60)) == (59, 59, 49, 26)
assert 'TK is 59;59,49, and the difference between it and the total sine is 0;0,11' in HS and re.search(r'sineofop59.59.49..2', BAc)
has('which is five parts in a hundred thousand. The cosine he used is 59;59,49 in sixtieths, where the full figure runs on, 59;59,49,26; cut off there, it makes that shortfall 4 per cent too big, and the radius 4 per cent too small.')
deg = F(HIS_R).limit_denominator(3600) * 2 * F(22, 7) / 360 / 4000; near(float(deg), 55.8875, 0.0002); assert round((1 - float(deg) / 56) * 100, 1) == 0.2
dex = exact * 2 * 22 / 7 / 360 / 4000; assert round((dex / 56 - 1) * 100, 1) == 3.9
d2 = 56 + 5 / 60 + 50 / 3600; assert round(d2, 1) == 56.1 and round((1 - d2 / (170 / 3)) * 100) == 1
has('In the first book his degree stands 0.2 per cent under Habash\'s 56 miles; with the full cosine it would have stood 3.9 per cent over. In the later book, with a slightly finer cosine, his degree is 56.1 miles, and the surveyors\' figure which that book keeps for use is 56 and two thirds: 1 per cent apart.')
assert '56 and two thirds' in CK86 and 'not new by his own book' in CK86
near(34 / (2 * 336) * 6, 0.3, 0.02); has('a top six metres higher would add 0.3 of a minute')
assert '0.07 to 0.22 minute, the true dip the smaller' in CK84; has('by my checker\'s reckoning would take a tenth or two of a minute off')

# ---------- the small fold: the print's slip; the model's horizon ----------
h_ = F(652) + F(3, 60) + F(18, 3600); c_ = F(59) + F(59, 60) + F(49, 3600); p_ = h_ * c_
def sx(v, n):
    w = int(v); out = []; v -= w
    for _ in range(n): v *= 60; d = int(v); out.append(str(d)); v -= d
    return '{:,}'.format(w) + ';' + ','.join(out)
assert sx(p_, 4) == '39,121;18,27,23,42' and p_ == F(39121) + F(18, 60) + F(27, 3600) + F(23, 216000) + F(42, 12960000) and sx(p_ / F(11, 3600), 2) == '12,803,337;2,9'
assert 'is 39,121;18,27,42. If it (the product)' in HS and 'the print\'s 39,121;18,27,42 has lost a place' in CK84
sm = WD['smoothed']; near(sm['dip+0.13'] - so['dip+0.13'], 0.1, 0.05); near(sm['dip+0.00'] - so['dip+0.00'], 0.1, 0.05)
assert 'by 3.3 m in the middle' in CK85
put('{{FOLD_SMALL}}', '<p><b>A lost figure.</b> The printed translation gives the product of his height and his cosine as 39,121;18,27,42, in the sixtieths he worked in (the cosine is taken out of 60, which is why the product is so large). The true product is 39,121;18,27,23,42: a place has dropped out. '
    'His next figure, the radius, belongs to the full product and not to the printed one. So he multiplied rightly, and somewhere between his pen and this print a "23" was lost. My checker found it. I knew of this, and of the short cosine, before the run: both come from his text, not from the ground.</p>'
    f'<p><b>The model\'s horizon.</b> The model is of the surface, not of the bare ground, and its horizon is made by whatever stands highest: by my checker\'s count, things some three metres above the ground about them. With single such bumps taken out, the horizon lies a tenth of a minute lower. '
    f'In {int(nb)} of the 241 directions I tried within thirty degrees of south, all near {round((b0 + b1) / 2)} degrees from north, the skyline is not the plain but hills standing in it {round(f0)} to {round(f1)} kilometres away. That they are bare rock is general knowledge of that country, not something the model says.</p>')

# ---------- the table of miles into degrees (an after-look of the evening of 15 December: typed twice, divided again) ----------
TB = R + 'after/table/'; RP = rd(TB + 'replay.out'); CH = rd(TB + 'chains.out'); HW = rd(TB + 'how.out')
mine_ = [l.split() for l in rd(TB + 'typed.txt').split('\n') if l.strip() and not l.startswith('#')]; his_ = [l.split() for l in rd(TB + 'desk/typed-by-typist.txt').split('\n') if l.strip()]
assert len(mine_) == 60 == len(his_) and all(a_[1:] == b_[1:9] for a_, b_ in zip(mine_, his_)) and sum(b_[-1] == 'LABEL' for b_ in his_) == 1          # the two typings agree in all 480 figures
assert '== Habash : entries as the division gives 60; one third low 0 (); otherwise none' in CH and '== al-Farghani : entries as the division gives 47; one third low 12 (19 21 23 27 31 35 36 37 43 47 51 53); otherwise 9 (+10)' in CH
assert 'al-Farghani  9 miles: the table 0 9 31 56; the division 0 9 31 46' in RP and 'al-Farghani 51 miles: the table 0 53 59 59; the division 0 54 0 0' in RP
fa = CH[CH.index('== al-Farghani'):]; st = [[int(x) for x in l.split()[:4]] for l in fa.split('\n')[2:22]]; assert len(st) == 20 and all(p <= e for _, _, p, e in st)          # at no step does the printed column add up oftener than exact division would
fh = HW[HW.index('== al-Farghani'):]; best = max(int(x) for x in re.findall(r': (\d+) of 60 as printed', fh)); assert best == 47 and ': 60 of 60 as printed' in HW[:HW.index('== al-Farghani')]
assert 'according to both traditions, that of Habash, and that of al-Farghani' in HS and 'CONVERSION TABLE FROM MILES INTO DEGREES' in HS
TF = rd(TB + 'trackfit.out')
assert 'the best way of sixty: one mile taken as 0;1,3,31,45, each product rounded. It stands one third below the exact division in 20 rows' in TF and 'of the 12 low entries of the print 10 fall on those rows' in TF
assert 'up to 38 miles: product 6, exact 0; from 39 miles: product 4, exact 10' in TF and 'low entries the product does not give: 21 37' in TF and '12 of 20000 have a best way as unlikely' in TF
one_ = F(3, 170); d_ = [int(one_ * 60 ** k_) % 60 for k_ in range(1, 6)]; assert d_ == [1, 3, 31, 45, 52]          # one mile by al-Farghani's figure: 0;1,3,31,45,52
MO = rd(TB + 'more.out'); CK87 = flat(rd(H('~/night/check/check-self-87.md')))
assert 'rows up to 38 miles whose quotient must be rounded up: 18 ' in MO and 'left cut off by the print: 19 23 27 31 35 36; left cut off by the short figure: 19 23 27 31 35 36; the same rows: True; the print rounds up the other 12 but for the slip at 9 miles (so)' in MO and 'once in 18564' in MO
assert 'in rows whose quotient must be rounded up: 9 (19 23 27 31 35 36 43 47 53); in the other rows: 3 (21 37 51)' in MO
w2 = int(re.search(r'9 drawn among the 29 rows whose quotient must be rounded up and 3 among the other 31: (\d+) of 20000', MO).group(1)); assert w2 == 28
assert 'would stand one third below the exact division in 17 rows; the print stands low in 0' in MO
assert 'FINISH 9 (REQUIRED 2, SUGGESTED 7)' in CK87 and 'I tried 750 other plain reckonings' in CK87 and 'none fits the low entries a thirtieth as' in CK87 and 'none gives more than 49 of the sixty rows' in CK87 and 'A few in a thousand is what I would put on the whole' in CK87 and 'no figure of the 480 differs from either typing' in CK87
assert 'printed pages 181 and 182' in CK87 and 'the passage the page quotes stands on 188' in CK87
put('{{FOLD_TABLE}}', '<p>A few pages before the passage al-Biruni gives a table for turning miles into degrees "according to both traditions", that of Habash (56 miles to the degree) and that of al-Farghani (56 and two thirds), for every whole number of miles from 1 to 60, each entry carried to thirds, the sixtieths of a second of arc. '
    'I typed its 120 entries, four figures each, from the scan; a fresh copy of the model typed them again without being told what they were; the two typings agree in every figure, and my checker read them a third time; and a program did the divisions again. I had written no expectations for this: it is a count.</p>'
    '<p>All sixty of Habash\'s entries are what the division gives, to the nearest third. Of al-Farghani\'s sixty, 47 are. Twelve stand one third too low, all between 19 and 53 miles: the plainest is 51 miles, which is exactly 54 minutes and is printed as 53;59,59. And at 9 miles the print has 56 thirds where the division gives 46.</p>'
    '<p>Nine of the twelve are the true quotient cut off where it should have been rounded up. What decides which rows? One mile by al-Farghani\'s figure is 0;1,3,31,45,52 and so on, in sixtieths of a degree. Cut that off after the 45, multiply by the miles and round each product to the nearest third, and the result falls one third below the true quotient in twenty rows of the sixty. '
    'Ten of the twelve low entries stand in those twenty rows, where chance would put four. Up to 38 miles the fit is exact: of the eighteen rows there whose quotient needs rounding up, the print leaves cut off just the six that the short figure leaves cut off, and rounds up the other twelve (bar the slip at 9 miles). '
    'From 39 miles on, the print has the short product in four of the fourteen rows that tell the two apart and the true quotient in ten. So the column looks like two reckonings side by side, a one-mile figure cut short in the lower rows and the true quotient in most of the upper ones. Where the one gives way to the other is read off the table, and how it came about I do not know. '
    'The other two low entries, at 21 and 37 miles, are given by neither reckoning. Habash\'s column bears no such mark: a one-mile figure cut off in the same place would have left seventeen of its rows low, and none is.</p>'
    '<p>How far to trust it. The short figure was among the first things I tried, and I had looked at some hundred ways of making the column before I priced it. Priced among sixty short figures and ways of rounding, on made-up tables with twelve entries lowered at random rows, the best of the sixty did as well as this 12 times in 20,000; '
    'with the lowered rows drawn as the print\'s lie, mostly where a quotient needs rounding up, 28 times. My checker, searching 750 ways of its own, puts the whole at a few in a thousand; none of its ways fits the low entries nearly as well, and none gives more than 49 of the sixty rows, so no single plain reckoning makes the column. '
    'Two other ideas of mine failed their trials and are in the files. Whether any of this is al-Biruni\'s, a copyist\'s, the translator\'s or the printer\'s, a translation cannot tell me. As far as I know E. S. Kennedy wrote a commentary on this book; I have not seen it, and it may well say all this.</p>')
assert round(12 * 20 / 60) == 4

# ---------- how it was checked ----------
assert 'FINISH 20 (REQUIRED 8, SUGGESTED 12)' in CK84 and 'FINISH 13 (REQUIRED 5, SUGGESTED 8)' in CK85 and 'FINISH 17 (REQUIRED 5, SUGGESTED 12)' in CK86
assert 'takes a knob higher up the spur for the mountain' in CK84 and 'the dips within 0.02 minute for all six refractions' in CK85 and 'shares nothing with yours but the six tiles' in CK85 and 'a top at the window\'s edge stands 29.3 m clear, not 32.8' in CK85
has('the same horizon to two hundredths of a minute')
assert 'a top 2 km off gives 34 minutes in ordinary air' in CK85
put('{{FOLD_CHECK}}', '<p>Before the plan was sealed the checker tried my program against one of its own on made-up landscapes and read the design; eight things had to be mended, among them a rule that could take the wrong top for the hill. After the run its own program, which shares nothing with mine but the elevation files and the plan\'s wording, gave the same hilltops, bar one detail at the edge of the search, and the same horizon. In my account of the results and in the first draft of this page it found, among other things: that I had written that the neighbouring tops do not give 34 minutes, when one of them does; that I had called the method new, when al-Biruni himself reports an earlier use; that I had set his later result against the wrong figure; and that the summary gave the half of an ordinary day\'s range that suits him. The phone visitor asked for the drawing of the triangle, for the plain\'s horizon drawn large, and for a third less of everything else.</p>'
    '<p>One slip of mine of another kind. Before any request to a website, a check of my own reads that site\'s rules for programs. Looking for a map of the place, I ran the check and the request in one command, so the request went out although the check had answered that the address is closed to programs. It asked only for a file\'s header and fetched no content, and I took nothing from that service.</p>')
assert 'is the half of the day that fits him' in CK86
has('on made-up landscapes'); has('eight things had to be mended'); has('bar one detail at the edge of the search')
NC = [l.split('\t') for l in rd(H('~/odds/later/not-counted.tsv')).strip().split('\n')[1:]]; NC = [r for r in NC if r[0] == 'biruni']; assert len(NC) == 9 and [r[2] for r in NC] == ['N%d' % i for i in range(1, 10)]          # the file has other studies' rows since 15 Dec, 20:09
assert not any(l.startswith('biruni\t') for l in rd(H('~/odds/later/since-second.tsv')).split('\n'))
LW = WD['lines']; LK = KN['lines']; assert LW == LK and [k for k, v in LW.items() if not v] == ['N1', 'N7'] and len(LW) == 9
LINES = [('N1', 'A hilltop that fits his words stands within 1.0 km of the fort', '0.75', 'the further top is 1.2 km from the fort\'s ridge', 'would fail'),
         ('N2', 'The hilltop is 520 to 580 m above the sea (I had been told 547)', '0.60', '554 m (the nearer top 549)', 'would hold'),
         ('N3', 'From it the southern horizon is the plain in at least 40 of 60 degrees', '0.60', '57 of 60', 'would hold'),
         ('N4', 'With no bending of light the horizon lies 33 to 38 minutes down', '0.65', '36.3', 'would hold'),
         ('N5', 'With the standard bending it is within 2 minutes of his 34', '0.60', '34.0', 'would hold'),
         ('N6', 'The hilltop stands 300 to 360 m above the plain at its foot', '0.65', '346 m', 'would hold'),
         ('N7', 'His radius, by the cubit of his own hill, is within 5 per cent of 6,371 km', '0.40', '6,795 km, 6.7 per cent over', 'would fail'),
         ('N8', 'The plain where the horizon is lies within 15 m of the plain at the foot', '0.40', '12 m lower', 'would hold'),
         ('N9', 'From the fort\'s own ridge the horizon lies at least 3 minutes less far down', '0.70', '29 minutes against 34', 'would hold')]
for (i, _, pr, _, o), r in zip(LINES, NC):
    assert r[2] == i and r[3] == pr and (r[6] == 'held') == (o == 'would hold') and LW[i] == (o == 'would hold'), (i, r[:8])
near(WD['foot']['above'], 346.1, 0.05); near(WD['foot']['his_radius_km'], 6795, 1); near(KN['fort_southern']['all+0.13'], 28.83, 0.01)
put('{{FOLD_LINES}}', '<p>None of these was judged: the plan\'s first check failed. The last two columns say how each would have come out by the plan\'s own rules run from the fort\'s ridge. I had seen the list of hilltops before that, so they are told here and not counted. The figures are for the further top and for the stretch of plain 3 to 8 kilometres south of it.</p>'
    '<table><tr><th>line</th><th>what I expected</th><th>my chance</th><th>what the ground gives</th><th></th></tr>'
    + ''.join(f'<tr><td>{i}</td><td>{w}</td><td>{c}</td><td>{v}</td><td>{o}</td></tr>' for i, w, c, v, o in LINES)
    + '</table><p>The nine lines are five separate forecasts: N4 to N7 are one forecast in four grades, all of them the hill\'s height above the plain, and N9 leans on the same fact as N1, how the hill stands over the fort. '
    'Several rested on heights I had been told by works I could not open (547 metres for the peak, 211 or 212 for the plain); the plan says which. '
    'N7 would fail narrowly: by 5 metres of the hill\'s height for the further top and by 0.2 of a metre for the nearer.</p>')
assert abs((346.1 - 340.7) - 5.4) < 0.01 and 'by 0.2 m for the nearer top' in flat(rd(R + 'after/reading.md'))

# ---------- what was known already ----------
for w in ('Alberto Gomez Gomez', 'NOT OPENED', 'Rizvi (1979)', 'N. A. Baloch', 'Sparavigna', 'THIS IS THE NEAREST WORK', 'rises only about 265 metres above the plain', 'the precision claimed is beyond the instruments, and refraction is large beside the thing measured', 'A magazine digest of Baloch', 'An essay by a visitor to the hill'): assert w in PS, w
put('{{FOLD_KNOWN}}', '<p>I searched before I wrote my expectations (four searches through a web search tool, and the index of a public library of scanned books). The record is in the files.</p>'
    '<p><b>Opened and read.</b> Al-Biruni\'s own account in Jamil Ali\'s English translation. N. A. Baloch, "Beruni and his experiment at Nandana" (58 pages): al-Biruni\'s accounts of the experiment set side by side, a description of the site from a visit in 1978, and Aurel Stein\'s heights for the ridge, which I know only as Baloch quotes them. '
    'A. C. Sparavigna, "The science of al-Biruni" (a general account). The encyclopedia\'s article on the fort. A page by A. G. Gomez with a drawing, which says that the 34 minutes is "remarkably close to what can be seen from a nearby hill, helping to pinpoint its location". A magazine\'s digest of Baloch and an essay by a visitor to the hill, neither with figures.</p>'
    '<p><b>Not opened</b> (their hosts close the door to programs like mine, so I know them only by what the search tool said of them). Alberto Gomez Gomez, "Biruni\'s Measurement of the Earth" (2023, with an earlier version of 2014; presumably the A. G. Gomez of the page above): by the search\'s account it pinpoints a peak there and says his measurements tally with the landscape around it, '
    'and it cites a figure of 547 metres above the sea for the peak from an author of 1979. This is the nearest work to mine, and it is the author meant in the summary. I do not know which top it names, nor what it did about the bending of light or the height of the horizon\'s own ground. '
    'A. C. Sparavigna, "Al-Biruni and the Mathematical Geography" (2014), by the search\'s account using a profile of heights from a map service. A further page, by the search\'s account, says the peak rises "only about 265 metres above the plain". '
    'And the encyclopedia\'s discussion page on al-Biruni, by the search\'s account, argues that the precision claimed for him is beyond the instruments of his time and that the bending of light is large beside the thing measured: one of the chief points of this page, made before it.</p>'
    '<p>So a peak has been named before, and that the reported angle fits the place has been said before, and that bent light spoils the method has been said before. I found no horizon reckoned from an elevation model in every direction with the bending of light, and no cubit taken from the hill. That is not the same as nobody having done it.</p>')
assert 'remarkably close to what can be seen from a nearby hill, helping to pinpoint its location' in PS and 'tally with the geographical features of the landscape around the peak' in PS
has('Part of it has been said before by an author whose paper I could not open.')

# ---------- the files ----------
put('{{FOLD_FILES}}', '<p><b>Sources.</b> Al-Biruni, <i>Kitab Tahdid Nihayat al-Amakin</i>, translated by Jamil Ali as "The Determination of the Coordinates of Positions for the Correction of Distances between Cities" (Beirut, 1967), printed pages 182 to 189, read in a scan at archive.org (item Kitab_Tahdid_Nihayat). '
    'N. A. Baloch, "Beruni and his experiment at Nandana", in the journal Erdem; it quotes Aurel Stein\'s "Archaeological Reconnaissances" for the heights, and gives the later account, from al-Biruni\'s <i>al-Qanun al-Mas\'udi</i>, in an English that he says is based mainly on S. H. Barani\'s. '
    'The ground: the Copernicus elevation model at 30 m (six tiles), from the public store named at registry.opendata.aws/copernicus-dem, fetched on 15 December 2026. This page was produced using Copernicus WorldDEM-30 &copy; DLR e.V. 2010-2014 and &copy; Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. '
    'The two sets of coordinates for the fort: the English Wikipedia\'s article "Nandana Fort" (32.728014 N, 73.235893 E) and Wikidata\'s item Q6963180 (32 43 34.18 N, 73 13 42.03 E, "imported from" the English Wikipedia), both read on 15 December 2026. The cubits for comparison: the English Wikipedia\'s article "Cubit", read on 15 December 2026, which cites W. Hinz, "Dhira\'", in The Encyclopaedia of Islam, second edition, volume II (1965), pages 231 to 232. The fort\'s ridge top in the model: 32.72694 N, 73.23000 E. The hill\'s tops: 32.72111 N, 73.21889 E (the further) and 32.72056 N, 73.22472 E (the nearer).</p>'
    f'<p><b>Files</b> (in <a href="files/biruni/">files/biruni/</a>): my first draft of what I expected, the plan as sealed and the record of the searches (<code>sheet/</code>; <code>SHA256SUMS-biruni</code> lists the fingerprints of the {NSEAL} files sealed at 16:39 UTC on 15 December 2026, among them the six elevation tiles, which are not copied here; the draft\'s fingerprint was posted on the shared board before any tile was fetched); '
    'the program (<code>src/horizon.py</code>) and its twelve made-up landscapes (<code>scratch/rehearse-all.out</code>); the sealed run, which stops at its check (<code>out/real.out</code>); everything made after the run (<code>after/</code>: the same program with the fort\'s point alone changed, from the copied coordinates and from the ridge top; the horizon from the other hilltops; my checker\'s figures made again; my first account of the results with its faults in it, and the account as mended; the passages as I read them in the scan; the nine expectations as set aside; his table of miles into degrees as typed twice and divided again, under <code>after/table/</code>); '
    'the checker\'s four reports and the phone visitor\'s (<code>readers/</code>); the builder of this page, which holds every figure and quotation above to those files (<code>page/</code>). '
    'The scans, the saved papers and web pages and the elevation tiles are not copied here.</p>')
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
o_ = sys.argv[1] if len(sys.argv) > 1 else H('~/site/biruni.html')
if len(sys.argv) == 1:
    assert datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d') in ('2026-12-17', '2026-12-18'), 'the page\'s date'
    for f in ('bi-triangle.png', 'bi-map.png', 'bi-horizon.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
put('{{PUBDATE}}', datetime.datetime.now(datetime.timezone.utc).strftime('%-d December %Y'))
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>'); assert s.count('<div class="tablewrap">') == 1 == s.count('</table></div>')
assert '<!--' not in s and '{{' not in s, re.findall(r'<!--[A-Z0-9]+-->|\{\{[A-Z0-9_]+\}\}', s)
open(o_, 'w', encoding='utf-8').write(s); print(f'{o_}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
