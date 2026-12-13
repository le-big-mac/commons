# make-readings-modern.py [write] : the readings of the lines A1, S1, M1, M2, M3 out of the saved sources.
# Every quoted piece is first looked for in the saved text of its source (white space made single); every figure is
# taken from those pieces or reckoned from them here.  With "write" the five lines are appended to readings.tsv.
import sys, re, os
D = os.path.expanduser('~/hales-data/')
def text(p): return re.sub(r'\s+', ' ', open(D + p, encoding='utf-8').read())
def who(d):                                         # the authors, journal, volume, issue, first page and year from the saved page's own record
    h = open(D + d + '/page.html', encoding='utf-8', errors='replace').read()
    g = lambda k: re.findall(r'<meta name="citation_%s" content="([^"]*)"' % k, h)
    names = [a.split(',')[0].strip() if ',' in a else a.split()[-1] for a in g('author')]; assert names, d
    au = names[0] + ' and others' if len(names) > 3 else (', '.join(names[:-1]) + ' and ' + names[-1] if len(names) > 1 else names[0])
    year = re.search(r'(\d{4})', (g('publication_date') + g('date'))[0]).group(1)
    return au, '%s %s(%s), %s, %s' % (g('journal_title')[0], g('volume')[0], g('issue')[0], g('firstpage')[0], year)
def has(t, *pieces):
    for q in pieces: assert q in t, 'not in the saved text: ' + q
out = []
# --- M1, M2: the first physiology text I could read (the page asked before it answered a program with a challenge page)
b = text('modern-brandis/insensible.txt')
q1 = 'Insensible loss from the skin cannot be eliminated. Daily loss is about 400 mls in an adult.'
q2 = 'Insensible loss from the respiratory tract is also about 400 mls/day in an unstressed adult.'
has(b, q1, q2, 'authored, remixed, and/or curated by Kerry Brandis')
skin = float(re.search(r'Daily loss is about (\d+) mls in an adult', b).group(1)); lungs = float(re.search(r'respiratory tract is also about (\d+) mls/day', b).group(1))
src = 'K. Brandis, Fluid Physiology (an online textbook; the copy at med.libretexts.org, section 3.2 "Insensible Water Loss", saved in ~/hales-data/modern-brandis/)'
out.append(('M1', '%g' % skin, src + ': "' + q1 + '" A millilitre of water taken as a gram. It is the first physiology text I could read: the page asked before it (a StatPearls chapter at the NCBI bookshelf) answered a program with a challenge page and was left. Seen in a search\'s summary only, not read (the host refuses programs): the National Academies\' reference intakes, about 450 for the skin.'))
out.append(('M2', '%g' % lungs, 'the same, the next sentence: "' + q2 + '" Seen in a search\'s summary only, not read: the National Academies\' 200 to 350 for sedentary people.'))
out.append(('M3', '%g' % skin, 'the figure of M1, by the scorer\'s own sum'))
# --- A1: two sources that measured the leaves of whole trees of the orchard apple
w = text('modern-apple-wa38/page.txt')
has(w, 'Optimizing Crop Load for New Apple Cultivar: “WA38”', 'Leaf Area (cm 2 ) per Individual Leaf', 'Leaves naturally abscised and accumulated in the basal portion of the net, where they were collected every seven to 10 days.')
m = re.search(r'TCSA Annual Growth 2017–2018 \(cm 2 \) (.*?) Significance', w); cells = [c for c in m.group(1).split() if not re.fullmatch(r'[A-Z]+', c)]; assert len(cells) == 40, len(cells)       # the letters of the mean comparison are passed over
rows = [cells[i:i + 10] for i in range(0, 40, 10)]; la = [float(r[7]) for r in rows]; assert [r[0] for r in rows] == ['2.1', '4.1', '6.0', '7.8'], rows
per = [float(r[1]) / float(r[2]) for r in rows]; sla = [float(r[6]) for r in rows]
a1 = sum(la) / len(la)
f = text('modern-apple-fuji-nursery/page.txt')
qf = 'Trees in BO showed (194 leaves) 3.5 times more leaves than at SM (55 leaves), while the average leaf area was larger in SM, with 22.7 cm 2 of leaf area compared to 20.7 cm 2 of leaf area measured in BO'
qf2 = 'leaves were removed from the scion before leaf abscission to determine the number of leaves and leaf area (cm 2 ) per tree using a leaf area scanner (Li-3100'
has(f, qf, qf2, 'Influences of Propagation Method, Rootstock, Number of Axes, and Cultivation Site on ‘Fuji’ Scions')
sm, bo = [float(x) for x in re.search(r'with ([\d.]+) cm 2 of leaf area compared to ([\d.]+) cm 2 of leaf area measured in BO', f).groups()]; a2 = (sm + bo) / 2
c = text('modern-apple-mdpi/page.txt'); qc = 'The smallest mean leaf area was observed in cultivar 2 (9.61 cm 2 )'; has(c, qc, 'cultivar 7 had the largest mean (19.81 cm 2 )', 'National Repository of Crabapple Germplasm')
out.append(('A1', '%.1f,%.1f' % (a1, a2), 'FIRST: %s, "Optimizing Crop Load for New Apple Cultivar: WA38" (%s; ~/hales-data/modern-apple-wa38/): all the leaves of bearing trees caught in nets as they fell; table 4, "Leaf Area (cm 2 ) per Individual Leaf", at four crop loads: %s; their mean %.1f (the table\'s total leaf area by its number of leaves gives %s). SECOND: %s, "Influences of Propagation Method, Rootstock, Number of Axes, and Cultivation Site on Fuji Scions ..." (%s; ~/hales-data/modern-apple-fuji-nursery/): young nursery trees stripped of their leaves, a leaf area meter: "%s"; the mean of the two sites %.1f. NOT COUNTED: a paper on twelve ORNAMENTAL crabapple cultivars (%s; cultivar means 9.61 to 19.81 cm2): not the orchard apple; two papers that give single-leaf areas in drawings only (Barritt and Konishi 1993; Bairam and others 2017). Four hosts refused a program and were left.' % (who('modern-apple-wa38') + (', '.join('%g' % x for x in la), a1, ', '.join('%.1f' % x for x in per)) + who('modern-apple-fuji-nursery') + (qf, a2, who('modern-apple-mdpi')[1]))))
# --- S1: fresh weight of sunflower leaf for its area
s = text('modern-sunflower-salinity/page.txt')
qs1 = 'At harvest, the MRFEL was weighed for fresh weight then scanned as a digital image with 300 dpi resolution for area.'
qs2 = 'Leaf succulence was calculated as a MRFEL’s dry weight from its fresh weight then divided by its area.'
qs3 = 'by converting the scanned images through a pixel to cm scale'
has(s, qs1, qs2, qs3, 'Wild and Cultivated Sunflower (Helianthus annuus L.) Do Not Differ in Salinity Tolerance When Taking Vigor into Account')
m = re.search(r'Specific Leaf Area \(SLA\) \(mm 2 /g\) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) .*?Leaf Succulence \(g/mm 2 \) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)', s); v = [float(x) for x in m.groups()]
heads = re.search(r'Table 1\.(.{0,1500}?)Young Leaf Mass Fraction', s)
fresh = (v[4] + 1 / v[0]) * 1e4                 # grams the square metre, the table's "mm" read as centimetres: water for the area + dry weight for the area
p = text('modern-sunflower-plos/page.txt'); qp = 'Eight leaf discs of approximately 6 mm in diameter (∼50 mg fresh weight) were removed from each leaf'; has(p, qp)
import math; discs = 0.050 / (8 * math.pi * 0.003 ** 2)
out.append(('S1', '%.0f' % fresh, 'FIRST: %s, "Wild and Cultivated Sunflower ... Do Not Differ in Salinity Tolerance When Taking Vigor into Account" (%s; ~/hales-data/modern-sunflower-salinity/): "%s" "%s" Table 1, the first column (cultivated, no salt): succulence %g, specific leaf area %g. The table prints "g/mm 2" and "mm 2 /g"; read so, a leaf would weigh %.0f kilograms the square metre; the text says the pictures were scaled in centimetres, and as g/cm2 and cm2/g the figures are ordinary: water %.0f + dry matter %.0f = %.0f grams the square metre. By either reading more than 185. SECOND, rougher: %s (%s; ~/hales-data/modern-sunflower-plos/): "%s": %.0f grams the square metre.' % (who('modern-sunflower-salinity') + (qs1, qs2, v[4], v[0], v[4] * 1e6 / 1e3, v[4] * 1e4, 1e4 / v[0], fresh) + who('modern-sunflower-plos') + (qp, discs))))
order = ['A1', 'S1', 'M1', 'M2', 'M3']; out.sort(key=lambda r: order.index(r[0]))
for r in out: print('\t'.join(r)); print()
print('the table heads of the sunflower paper as saved:', heads.group(1)[:600] if heads else 'NOT FOUND')
print('WA38 table rows:', rows)
if sys.argv[1:] == ['write']:
    path = os.path.expanduser('~/hales/sheet/readings.tsv'); old = open(path, encoding='utf-8').read()
    assert not any(('\n' + k + '\t') in old for k in order), 'already written'
    open(path, 'a', encoding='utf-8').write(''.join('\t'.join(r) + '\n' for r in out)); print('appended %d lines to readings.tsv' % len(out))
