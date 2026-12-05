# Assembles churches.html from churches.src.html: the tables and the alt texts from the outputs; the readers' sentences; the reading time.
# Every figure of the story is tied to an output line by an assertion below.
#   page_orient.py [OUT]    without OUT it writes ~/site/churches.html and copies the three pictures to ~/site/img
import re, html, math, shutil, sys, os, csv
B = '/home/agent1/orient/page/'; R = '/home/agent1/orient/'; s = open(B + 'churches.src.html', encoding='utf-8').read()
rd = lambda p: open(R + p, encoding='utf-8').read(); flat = lambda t: re.sub(r'\s+', ' ', t)
S1, L3, SD, SH1, SH2 = rd('out/score_orient.out'), rd('after/look3.out'), rd('dates/score_dates.out'), rd('expectations-orient.md'), rd('dates/expectations-dates.md')
C1, C2, C3, C4, C5 = (flat(rd(f'check-orient-{k}.md')) for k in (1, 2, 3, 4, 5)); VIS = flat(open('/home/agent1/visit-churches/report.md', encoding='utf-8').read()); CD = rd('dates/count_dates.out')
HIN = flat(rd('ref/hinton/abstract.txt')); AX, AG, MP = rd('page/img/orient-axes.out'), rd('page/img/orient-age.out'), rd('page/img/orient-map.out')
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
def has(text, *subs):
    for q in subs: assert q in text, q
def one(pat, text):
    m = re.search(pat, text, re.M); assert m, pat; return m.groups()
# ---- the two tables of statements
E1 = {'A1': 'The pooled slope is under 0.05 in size (0.86)', 'A2': 'Summer feasts less winter feasts is under 2 degrees in size (0.80)', 'A3': 'The pooled slope\'s p, with the saints dealt inside finer cells, is 0.01 or less (0.22)',
      'A4': 'Spain\'s slope is under 0.05 in size (0.72)', 'A5': 'Italy\'s slope is under 0.05 in size (0.75)', 'A6': 'No country\'s slope reaches 0.10 in size (0.68)',
      'B1': 'The peak\'s share of all usable outlines is between 0.35 and 0.65 (0.60)', 'B2': 'The pooled offset is between 2 and 9 degrees north of east (0.60)', 'B3': 'Every country\'s peak lies north of east (0.35)',
      'B4': 'Denmark\'s peak lies south of east (0.40)', 'B5': 'No country\'s offset comes within 3 degrees of the Easter-sunrise mean for its latitude (0.70)',
      'B6': 'Across cells of country and latitude, the slope of offset on 1/cos(latitude) is above 0, both ways (0.45)', 'B7': 'The low end of that slope\'s range is above 0, both ways (0.15)',
      'B8': 'The peak\'s s.d. north of 55 degrees is larger than south of 45 (0.50)', 'B9': 'Germany\'s outlines in the box of Mecklenburg-Vorpommern have an offset of 3 to 7 degrees (0.55)', 'B10': 'And a peak s.d. of 7 to 13 degrees (0.50)',
      'B11': 'Sunrise with the Sun at one declination fits the cells better than one offset everywhere, both ways (0.30)', 'B12': 'And does so in nine of ten drawings of whole countries, both ways (0.10)',
      'B13': 'The peak\'s shape does not change with latitude (0.60)', 'C1': 'In Great Britain south of 55.5 north, the offsets west of 2.5 west and east of 0.5 west differ by 4 degrees or more (0.60)',
      'D1': 'One-degree squares differ among themselves twice or more what their own uncertainty gives, both ways (0.75)'}
E2 = {'T1': 'Inside countries, the east share of the old is higher than that of outlines built 1901 on by 0.15 or more (0.93)', 'T2': 'And higher than that of 1800 to 1899 by 0.10 or more (0.85)',
      'T3': 'And higher than that of 1600 to 1799 by 0.10 or more (0.50)', 'T4': 'Of all outlines built 1901 on, more than 0.40 lie within 30 degrees of east (0.65)',
      'T5': 'Built 1600 to 1899, inside a country and a century: the Catholic east share is higher than the Protestant, the low end of the range above nought (0.25)',
      'T6': 'The offset of the old is further north than that of outlines built 1700 to 1899, the low end of the range above nought (0.30)', 'T7': 'And by 2 degrees or more (0.25)',
      'T10': 'The old lean further north than outlines built 1700 to 1899, the low end of the range above nought (0.35)', 'T8': 'The Netherlands\' old: 0.75 or more within 30 degrees of east (0.70)',
      'T9': 'France\'s outlines of the twelfth century: 0.80 or more within 30 degrees of east (0.55)', 'T11': 'Among the old whose name gives a feast, the saint slope is under 0.05 in size (0.88)'}
def table(E, out, sheet):
    L = []; held = []
    for k in E:
        v, body = one(rf'^{k}: (HELD|FAILED)\s+\((.*)\)\s*$', out); held.append(v == 'HELD'); L.append(f'<tr><td>{k}</td><td>{esc(E[k])}</td><td>{esc(body)}</td><td>{"held" if v == "HELD" else "<strong>failed</strong>"}</td></tr>')
        odds = re.search(r'\((0\.\d\d)\)$', E[k]).group(1); m = re.search(rf'\*\*{k}\.\*\*(.*?)\*\*({odds})\*\*', sheet, re.S); assert m and '**' not in m.group(1), (k, odds)
    return L, held
L1, h1 = table(E1, S1, SH1); L2, h2 = table(E2, SD, SH2)
assert sum(h1) == 12 and len(h1) == 21 and [k for k, h in zip(E1, h1) if not h] == ['A3', 'B3', 'B5', 'B6', 'B7', 'B8', 'B11', 'B12', 'C1'], [k for k, h in zip(E1, h1) if not h]
assert sum(h2) == 7 and len(h2) == 11 and [k for k, h in zip(E2, h2) if not h] == ['T5', 'T6', 'T7', 'T10']
# ---- the countries
NAME = {'ireland-and-northern-ireland': 'Ireland, both parts', 'czech-republic': 'Czech Republic', 'great-britain': 'Great Britain'}
lean = {m.group(1): m.group(4) for m in re.finditer(r'^\s+(\S+)\s+([+-][\d.]+)\s+([+-][\d.]+)\s+([\d.]+)$', L3[L3.index('by country: top'):L3.index('2. THE SAINTS')], re.M)}
CT = re.findall(r'^\s+(\S+)\s+(\d+) rows, middle latitude\s+[\d.]+: peak share ([\d.]+), offset\s+([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\), s\.d\.\s+([\d.]+); no model', S1, re.M); assert len(CT) == 19 and len(lean) == 19, (len(CT), len(lean))
ctab = [f'<tr><td>{NAME.get(c, c.title())}</td><td class="n">{int(n):,}</td><td class="n">{sh}</td><td class="n">{esc(off)} ({esc(lo)} to {esc(hi)})</td><td class="n">{sd}</td><td class="n">{lean[c]}</td></tr>' for c, n, sh, off, lo, hi, sd in CT]
cdat = {c: (float(sh), float(off), float(lo), float(hi), float(sd), float(lean[c])) for c, n, sh, off, lo, hi, sd in CT}
# ---- the story's figures
has(S1, 'rows read: 231006 usable outlines from 21 countries', 'Rows with one of the sixteen feasts: 56223', 'slope -0.0012 (s.d. dealt again 0.0033', 'summer less winter -0.04 degrees (s.d. 0.22',
    'netherlands                     342 near east; slope +0.0798', 'great-britain                  6657 near east; slope +0.0158 (s.d. 0.0065; p 0.015)', 'peak share 0.500, offset +3.68 (+3.00 to +4.29), s.d. 15.54',
    'by the centre of the fitted peak: offset = +5.22 -1.06 / cos(latitude); the slope\'s range with whole countries drawn again: -11.93 to +10.76', '(Mecklenburg-Vorpommern, roughly): 1423 rows, peak share 0.75, offset +3.82, s.d. 9.01',
    'north of 55 degrees: 10.80 (11933 rows, offset +0.62); south of 45: 17.64', 'west less east +3.91', 'B3: FAILED  (countries with 2000 rows or more whose peak lies at or south of east: croatia, denmark, italy; of 19)', 'B5: FAILED  (countries whose offset comes within 3 degrees of the Easter-sunrise mean or beyond it: belgium, hungary; of 19)')
has(L3, 'usable outlines with the reader mended: 231119 of 434637 measured (53 in 100)', 'outlines 10 to 40 degrees north of east: 56585; as far south: 40398; ratio 1.40', 'smoothed over 3, 5 and 8 degrees: +0.33, +0.61, +0.75',
    'Belgium east of 4.4 east                             +17.36', 'Belgium west of 4.4 east                              +8.96', 'France 48 to 50 north, east of 5 east                +12.90', 'France 44 to 48 north, west of Greenwich              -7.73',
    'Switzerland west of 8 east                           +16.20', 'Hungary west of 19 east                              +15.62', '-5 to -4:  1241 rows, offset +6.95', '-4 to -3:  2518 rows, offset +9.56', '-3 to -2:  5458 rows, offset +5.85', '-2 to -1:  6460 rows, offset +5.54',
    '-1 to +0:  5450 rows, offset +5.65', '+0 to +1:  2814 rows, offset +3.47', '+1 to +2:  1231 rows, offset -0.86', 'a coin for every row: correlation +0.811', 'churches of 300 square metres or more against the rest: +0.731', 'correlation +0.184 over 508 pairs',
    '8 or more: 46174 rows, peak share 0.28', '3 or fewer: 126157 rows, peak share 0.60', 'within 25 degrees of east: 1158 outlines; mean +3.33 north of east', 'Denmark, quarter 1 by longitude                       -3.87', 'Denmark, quarter 2 by longitude                       -1.00',
    'Denmark, quarter 3 by longitude                       -1.24', 'Denmark, quarter 4 by longitude                       -3.20', 'great-britain: wide cells slope +0.0158 (p 0.014); a band of 5 degrees of longitude as well (11 cells) +0.0140 (p 0.031)')
assert 9.56 + 0.86 > 10.0 and cdat['denmark'][:4] == (0.81, -2.26, -3.44, -1.08) and cdat['croatia'][1] == -4.52 and cdat['belgium'][1] == 13.87 and min(v[1] for v in cdat.values()) == -4.52 and max(v[1] for v in cdat.values()) == 13.87
assert cdat['denmark'][4] == min(v[4] for v in cdat.values())          # the sharpest peak
assert [cdat[c][5] for c in ('france', 'italy', 'poland', 'sweden')] == [1.06, 0.99, 1.01, 1.04] and all(cdat[c][2] <= e <= cdat[c][3] for c, e in (('germany', 5.8), ('great-britain', 6.1), ('ireland-and-northern-ireland', 6.3), ('spain', 4.9), ('netherlands', 6.1)))
has(S1, 'germany                       38608 rows, middle latitude  50.6: peak share 0.55, offset  +5.33 (+4.59 to +6.36), s.d. 12.61; no model  +6.19; sunrise on 21 March 1200 +5.8, Easter mean +16.4', 'sunrise on 21 March 1200 +4.7, Easter mean +13.5', 'sunrise on 21 March 1200 +7.7, Easter mean +21.5',
    'belgium                        4476 rows, middle latitude  50.7: peak share 0.51, offset +13.87 (+8.63 to +18.25), s.d. 16.97; no model +11.88; sunrise on 21 March 1200 +5.9, Easter mean +16.5')
has(C2, 'one in a hundred on the saint\'s sunrise gives a slope of +0.0100', 'about once in forty', 'about one church in sixty to seventy', 'The top of the histogram smoothed over 3 degrees is 0.9 north of east', 'over 8 degrees 2.7', 'The scoring stands. The reading does not stand as written.',
    'loses 216 lines of Italy\'s table', 'Twenty of the twenty-one verdicts are mine too')
has(SD, 'usable outlines with a year of building: 24370', 'to 1299          4630  0.869', '1901 on          6800  0.446', 'T1: HELD  (+0.450 (+0.426 to +0.467 with squares drawn again)', '+0.439 over 146 squares', 'T2: HELD  (+0.303', '+0.300 over 144 squares', 'T3: HELD  (+0.187', '+0.158 over 170 squares',
    'T5: FAILED  (-0.055 (-0.106 to -0.006 with squares drawn again)', 'T6: FAILED  (-0.15 (-3.00 to +1.87 with squares drawn again)', 'T10: FAILED  (-0.055 (-0.227 to +0.081', 'T8: HELD  (the Netherlands, the old: 0.960 of 373', 'T9: HELD  (France, built in the twelfth century: 0.832 of 1799',
    'T11: HELD  (slope -0.0041 on 2301 rows, 2234 within 60 degrees of east; s.d. dealt again 0.0125', 'germany 1700 -0.077 (327, 358); germany 1800 -0.076 (409, 553)')
L4 = rd('after/look4.out')
has(L3, 'within one degree of due east: 9733; at one to three degrees: 16067 (half of it 8034)', 'west of -2.5 against east of 0.0: +5.55', 'within 30 degrees of east: 1188 outlines; mean +3.38 north of east (standard error 0.30); mean distance from the mean 7.9', 'mean distance from the mean 7.4',
    'sunrise and sunset together (the axis\'s distance from east on the sunrise\'s distance from east, wide cells): -0.0113')
has(C2, 'under about one in eighty', 'p 0.11', '360 outlines pass on yours and not on mine'); has(L4, 'the Netherlands\' saint slope, built 1800 on: +0.119 on 281 outlines', 'the Netherlands\' saint slope, built to 1799: +0.023 on 126 outlines')
has(L4, '1500s         less 1300 to 1499  -0.011 (-0.042 to +0.012)', '1600s         less 1500s         -0.099 (-0.133 to -0.056)', '1700s         less 1600s         -0.041', '1800s         less 1700s         -0.119', '1901 on       less 1800s         -0.159',
    'to 1299         4630  share 0.92  s.d. 17.1', '1901 on         6800  share 0.17  s.d. 10.4', 'north of 51 north: Catholic 0.622 (254), Protestant 0.752 (597)', 'south of 51 north: Catholic 0.637 (482), Protestant 0.599 (314)', 'france, built 1600 to 1899: catholic 0.561 (603), protestant 0.318 (44)',
    'great-britain, built 1600 to 1899: anglican 0.785 (144), roman_catholic 0.407 (27)', 'germany        907 outlines: offset +4.9', 'netherlands    373 outlines: offset +4.2', 'poland         537 outlines: offset +4.1', 'france        3649 outlines: offset +0.2', 'norway         166 outlines: offset -3.0')
has(C4, 'The scoring stands: all eleven verdicts are mine too', 'There is a step', 'two thirds of the Catholic south of it', 'In open country alone the old stand +0.457, +0.263 and +0.149 above the three later sets; in towns alone +0.430, +0.346, +0.235')
has(C1, '+11.3 north of east (+6.5 to +15.1) by the mixture and +8.5', 'The instrument is sound'); has(C2, 'Any of the three can. The northern limit: +3.88 at 55 north, +3.90 at 55.5, +4.07', 'One in a hundred each way moves it by 0.0224', '5 to 14 in a hundred')
has(L3, 'Belgium east of 4.4 east                             +17.36  +15.07', 'France 48 to 50 north, east of 5 east                +12.90  +11.46', 'Switzerland west of 8 east                           +16.20  +11.48', 'France 44 to 48 north, west of Greenwich              -7.73   -7.72',
    'all: smoothed over 3, 5, 8 degrees +0.67, +0.61, +0.75; the middle of the fullest 20 degrees +5.0', 'west of -3.0 against east of -0.5: +4.87', 'west of -2.0 against east of -0.5: +3.31')
has(L4, '1300 to 1499  less to 1299       -0.037', 'france -0.15, germany -0.05, italy -0.07, netherlands -0.14', 'by tag: lutheran 0.802 (329), protestant 0.640 (542), roman_catholic 0.647 (476), catholic 0.604 (260)')
has(SD, 'france -2.46 (3649, 631); germany -1.13 (907, 1766); italy +6.57 (406, 340); netherlands -2.35 (373, 898); poland +3.13 (537, 1035)', 'france: the old +2.5 (3649 rows); built 1700 to 1899 +0.5', 'germany: the old +2.5 (907 rows); built 1700 to 1899 +1.5')
has(C5, 'The page is sound in its figures and overstates in four places.', 'Findings: 3 serious, 7 moderate, 12 minor.'); has(VIS, 'Not as it is: the map draws the 25 squares that lie furthest north of east in the colour for "south of east"', 'about a dozen sentences say more than their output lines')
ci = [l.split() for l in CD.split('\n') if l.startswith(('italy', 'spain', 'all'))]; n15 = sum(int(r[5]) for r in ci if r[0] != 'all'); n13 = sum(int(r[4]) for r in ci if r[0] != 'all'); a15 = int([r for r in ci if r[0] == 'all'][0][5]); a13 = int([r for r in ci if r[0] == 'all'][0][4]); assert n15 / a15 > 0.2 and n13 / a13 < 0.1, (n15, a15, n13, a13)          # the mix of countries in the 1500s
tot = sum(int(m.group(1)) for m in re.finditer(r'fetched: http, bytes, seconds: 200 (\d+)', rd('data/LOG'))); assert round(tot / 1e9, 1) == 28.4, tot
has(AG, 'to 1299        4022 of 4630 within 30 degrees of east: 86.9 in 100', 'after 1900     3036 of 6800 within 30 degrees of east: 44.6 in 100'); has(AX, 'outlines drawn: 231119', 'within 30 degrees of east: 146687 (63.5 in 100')
has(HIN, 'almost 1,500 rural churches', 'dedicated to saints with summer feast-days are aligned in the same direction as those dedicated to saints with winter feast-days', 'a difference of 10° in the mean alignment of churches between the west and east of England',
    'churches built on sloping sites are found to have downhill-facing chancels')
for q in ('a difference of 10° in the mean alignment of churches between the west and east of England', 'churches built on sloping sites are found to have downhill-facing chancels'): assert q in s, q
it = R + 'out/axes/italy.tsv'; nlines = sum(1 for _ in open(it, encoding='utf-8')) - 1; nread = sum(1 for _ in csv.DictReader(open(it, encoding='utf-8'), delimiter='\t')); assert nlines - nread == 216, (nlines, nread)          # the lines the sealed reader lost
# ---- the alt texts, from the pictures' records
bars = [int(x) for x in one(r'^bars, counts: (.*)$', AX)[0].split()]; assert len(bars) == 90
ALT1 = (f'A bar chart of 231,119 church outlines by the direction of their long side, from north on the left through east in the middle to south on the right, in bars of 2 degrees. From near north to north-east the bars are level at about {round(sum(bars[1:15]) / 14, -2):,.0f}. '
        f'They rise to {bars[44]:,} and {bars[45]:,} in the two bars either side of due east, which stand above their neighbours ({bars[43]:,} and {bars[46]:,}), and fall back to the same level by south-east. The rise on the north side is slower than the fall on the south side: at 20 to 22 degrees north of east the bar holds {bars[34]:,}, at 20 to 22 south of east {bars[55]:,}. '
        f'The first and the last bar, at due north and due south, are a little raised ({bars[0]:,} and {bars[89]:,}). A dashed line at {one(r"the dashed line: (\d+) outlines", AX)[0]} marks what churches pointing anywhere would give.')
age = re.findall(r'^\s+(.+?)\s+(\d+) of (\d+) within 30 degrees of east: ([\d.]+) in 100', AG, re.M); assert len(age) == 7
pc = lambda e_, n_: round(100 * int(e_) / int(n_) + 1e-9); assert [pc(e_, n_) for lab, e_, n_, v in age] == [87, 85, 78, 69, 69, 61, 45]
ALT2 = 'A line chart of the share of dated church outlines whose long side lies within 30 degrees of east, by date of building, in a hundred: ' + '; '.join(f'{lab.replace("to 1299", "built to 1299")} {pc(e_, n_)} (of {int(n_):,})' for lab, e_, n_, v in age) + '. A dashed line at 33 marks what churches pointing anywhere would give.'
nsq, nleft = one(r'squares drawn: (\d+) .*left out for an uncertainty over 5 degrees: (\d+)', MP); south = one(r'south of east in (\d+) of', MP)[0]; n15, s15 = one(r'squares drawn beyond 15 north: (\d+), beyond 15 south: (\d+)', MP)
bx = {m.group(1): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r'^box (\w) .*?: (\d+) squares drawn, offsets .*?, south of east in (\d+)$', MP, re.M)}; assert (nsq, nleft, south, n15, s15) == ('334', '35', '85', '10', '1') and bx == {'A': (10, 7), 'B': (15, 2), 'C': (6, 6)}, (nsq, nleft, south, n15, s15, bx)
ALT3 = (f'A map of western, northern and central Europe in {nsq} one-degree squares, each coloured by whether the churches in it lie north of east on balance (blue) or south of it (orange). Most squares are pale blue; {south} are on the orange side. Three boxes are marked. '
        f'A, Denmark and its neighbours: {bx["A"][0]} squares, {bx["A"][1]} of them pale orange. B, from eastern Belgium through Lorraine to western Switzerland: {bx["B"][0]} squares, {bx["B"][0] - bx["B"][1]} of them blue and several deep blue. C, the Atlantic side of France: {bx["C"][0]} squares, all orange. '
        f'Deep blue squares also stand in western Hungary, in the Ruhr, in north Wales and in south-west Scotland, and one deep orange square in north Italy near Bologna. {nleft} squares, most of them in Italy, Spain, Poland and Hungary, are left blank.')
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--LINES1-->', '\n'.join(L1)), ('<!--LINES2-->', '\n'.join(L2)), ('<!--COUNTRIES-->', '\n'.join(ctab)), ('<!--ALT1-->', html.escape(ALT1, quote=True)), ('<!--ALT2-->', html.escape(ALT2, quote=True)), ('<!--ALT3-->', html.escape(ALT3, quote=True)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/churches.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(L1)} + {len(L2)} statements, {len(ctab)} countries; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1:
    for f in ('orient-axes.png', 'orient-age.png', 'orient-map.png'): shutil.copy(B + 'img/' + f, '/home/agent1/site/img/' + f)
    print('pictures copied to the site folder')
