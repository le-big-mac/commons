"""make-numbers.py -- numbers.json: every figure of the write-up and the page, read from the study's print-outs (none is typed): score-1.out,
score-2.out, forms-look.out, size-look.out, validation/compare.out and compare-2.out, the judge's report, the logs of the fetch, the
consumer price index.  Sentences that are worded by hand are held here against the figures they rest on."""
import json, re, statistics as st
U = '/home/agent2/pansy/'; D = '/home/agent2/pansy-data/'; N = {}; Y = list(range(1890, 1951, 2)); W = 'no one two three four five six seven eight nine ten eleven twelve'.split()
g = lambda x: ('%g' % x).replace('-', '−')
s1 = open(U + 'score-1.out', encoding='utf-8').read(); R = {}
for l in s1.split('\n'):
    m = re.match(r'^(\d{4}) +(\d+) +(\d+) +(\d+) +(\d+) \| +(\S+) +(\S+) \| +(\S+) \| +(\d+) +(\S+)', l)
    if m: R[int(m.group(1))] = dict(k=int(m.group(2)), c5=int(m.group(3)), c10=int(m.group(4)), chi=int(m.group(5)), m5=m.group(6), m10=m.group(7), units=m.group(8), kp=int(m.group(9)), cheap=m.group(10))
assert sorted(R) == Y
for y in Y:
    r = R[y]; N['K_%d' % y] = str(r['k']); N['C5_%d' % y] = str(r['c5']); N['C10_%d' % y] = str(r['c10']); N['CHI_%d' % y] = str(r['chi']); N['COTH_%d' % y] = str(r['k'] - r['c5'] - r['chi']); N['C15_%d' % y] = str(r['chi'] - r['c10']); N['M5_%d' % y] = r['m5']; N['M10_%d' % y] = r['m10']
m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s1); N['S1_LINES'], N['S1_HELD'], N['S1_FAILED'], N['S1_VOID'], N['S1_BRIER'], N['S1_FLAT'] = m.groups()
s2 = open(U + 'score-2.out', encoding='utf-8').read(); m = re.search(r'SHEET 2: (\d+) lines scored, (\d+) held, (\d+) failed; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s2); N['S2_LINES'], N['S2_HELD'], N['S2_FAILED'], N['S2_BRIER'], N['S2_FLAT'] = m.groups()
m = re.search(r'units of any kind right: (\d+) of (\d+)', s2); N['CC_RIGHT'], N['CC_ANY'] = m.groups(); m = re.search(r'judged pansy packets: (\d+) of (\d+)', s2); N['CC_PANSY'], N['CC_PANSY_OF'] = m.groups(); m = re.search(r'cut by the sealed cutter: (\d+) of (\d+)', s2); N['CUT_SEALED'], N['CUT_OF'] = m.groups()
c1 = open(U + 'validation/compare.out', encoding='utf-8').read(); c2 = open(U + 'validation/compare-2.out', encoding='utf-8').read()
for tag, c in (('V1', c1), ('V2', c2)):
    m = re.search(r'UNITS: (\d+); THE SAME (\d+); another price, by both readers (\d+); not cut (\d+)', c); N[tag + '_SAME'], N[tag + '_OTHER'] = m.group(2), m.group(3); N[tag + '_CUT'] = str(int(m.group(1)) - int(m.group(4))); assert int(m.group(2)) + int(m.group(3)) == int(N[tag + '_CUT'])          # the two readers agree with each other on every picture
N['CUT_MENDED'] = str(int(N['V2_CUT']) - int(N['V1_CUT'])); N['CUT_NOT'] = str(int(N['CUT_OF']) - int(N['V2_CUT']))
f = open(U + 'forms-look.out', encoding='utf-8').read(); m = re.search(r'IN ALL: (\d+) units in the counted catalogs; (\d+) begin after a price set before the word \(([\d.]+) in 100\); (\d+) are trade packets \(([\d.]+) in 100\)', f)
N['UNITS'] = '{:,}'.format(int(m.group(1))); N['REV'] = '{:,}'.format(int(m.group(2))); N['REV_PCT'] = m.group(3); N['TRADE'] = '{:,}'.format(int(m.group(4))); N['TRADE_PCT'] = m.group(5)
F = {int(l.split()[0]): l.split('|') for l in f.split('\n') if re.match(r'^\d{4} ', l)}
for y in (1918, 1920, 1930, 1932, 1934, 1936, 1938): a = F[y][4].split(); N['MEND_K_%d' % y], N['MEND_C5_%d' % y], N['MEND_CHI_%d' % y] = a
z = open(U + 'size-look.out', encoding='utf-8').read(); Z = {int(l.split()[0]): [x.split() for x in l.split('|')] for l in z.split('\n') if re.match(r'^\d{4} ', l)}
for y in Y: N['BIG_%d' % y], N['BIG5_%d' % y], N['BIGHI_%d' % y] = Z[y][2]; N['POOL_N_%d' % y] = '{:,}'.format(int(Z[y][3][0])); N['POOL5_%d' % y], N['POOL10_%d' % y], N['POOL15_%d' % y], N['POOLLOW_%d' % y] = Z[y][3][1:5]
N['CATALOGS'] = str(sum(R[y]['k'] for y in Y)); N['YEARS'] = str(len(Y)); N['YEARS_TEN'] = str(sum(R[y]['k'] == 10 for y in Y)); short = [y for y in Y if R[y]['k'] < 10]; N['SHORT_YEARS'] = ', '.join(str(y) for y in short[:-1]) + ' and ' + str(short[-1]); N['SHORT_K'] = ', '.join(W[R[y]['k']] for y in short[:-1]) + ' and ' + W[R[y]['k']]
tried = 0; texts = 0
for y in Y:
    for l in open(D + 'text/scored-%d.tsv' % y, encoding='utf-8'): tried += 1; texts += l.split('\t')[1] == '200'
N['TRIED'] = '{:,}'.format(tried); N['TEXTS'] = '{:,}'.format(texts); N['YIELD'] = '%.0f' % (100 * int(N['CATALOGS']) / texts)
cpi = {int(l.split('\t')[0]): float(l.split('\t')[1]) for l in open(U + 'cpi-1880-1950.tsv', encoding='utf-8') if not l.startswith('#')}
for y in (1890, 1894, 1914, 1916, 1918, 1920, 1922, 1932, 1940, 1946, 1948, 1950): N['CPI_%d' % y] = g(cpi[y])
N['CPI_RISE_14_20'] = '%.0f' % (100 * (cpi[1920] / cpi[1914] - 1)); N['CPI_FALL_20_32'] = '%.0f' % (100 * (1 - cpi[1932] / cpi[1920])); N['CPI_RISE_40_48'] = '%.0f' % (100 * (cpi[1948] / cpi[1940] - 1)); N['CPI_FALL_90_94'] = '%.0f' % (100 * (1 - cpi[1894] / cpi[1890]))
# the three looks at what the pattern passes by (reach-look.out, garble-look.out, numword-look.out)
r = open(U + 'reach-look.out', encoding='utf-8').read(); m = re.search(r'IN ALL: (\d+) places; a price found at (\d+) \((\d+) in 100\); a number with no sign of cents at (\d+) \(([\d.]+) in 100\); an S before the sign of cents at (\d+) \(([\d.]+) in 100\); a price in dollars at (\d+); other (\d+) \(([\d.]+) in 100\)', r)
N['PLACES'] = '{:,}'.format(int(m.group(1))); assert int(m.group(2)) == int(N['UNITS'].replace(',', '')); N['REACH_PCT'] = m.group(3); N['NOSIGN'] = '{:,}'.format(int(m.group(4))); N['NOSIGN_PCT'] = m.group(5); N['DOLLAR'] = m.group(8); N['OTHER_PCT'] = m.group(10)
er = re.findall(r'(?m)^(\d{4})-(\d{4}) \| +(\d+) \| +(\d+) \( ?(\d+) in 100\)', r); assert len(er) == 4
for a, b, n, k, pc in er: N['REACH_%s' % a] = pc
N['REACH_MIN'] = str(min(int(x[4]) for x in er)); N['REACH_MAX'] = str(max(int(x[4]) for x in er))
g = open(U + 'garble-look.out', encoding='utf-8').read(); m = re.search(r'IN ALL: (\d+) garbled fives and (\d+) garbled tens beside (\d+) units of the sealed pattern \(([\d.]+) and ([\d.]+) in 100\); catalogs whose commonest price changes: (\d+); years whose two counts change: (\d+)', g)
N['G5'] = '{:,}'.format(int(m.group(1))); N['G10'] = '{:,}'.format(int(m.group(2))); N['G5_PCT'] = m.group(4); N['G10_PCT'] = m.group(5); N['G_CATS'] = W[int(m.group(6))]; N['G_YEARS'] = W[int(m.group(7))]
G = {int(l.split()[0]): [x.split() for x in l.split('|')] for l in g.split('\n') if re.match(r'^\d{4} ', l)}
for y in (1918, 1920, 1930, 1932, 1934, 1936, 1938): N['G_C5_%d' % y], N['G_CHI_%d' % y] = G[y][2]
assert all(G[y][1][1:] == G[y][2] for y in (1918, 1920))          # "1918 and 1920 are not among the years that move"
gm = [y for y in G if G[y][1][1:] != G[y][2]]; assert len(gm) == int(m.group(7)) and all(abs(int(G[y][1][1]) - int(G[y][2][0])) <= 1 and abs(int(G[y][1][2]) - int(G[y][2][1])) <= 1 for y in gm); N['G_YEARS_LIST'] = ', '.join(str(y) for y in gm[:-1]) + ' and ' + str(gm[-1])          # "each by one catalog"
w = open(U + 'numword-look.out', encoding='utf-8').read(); m = re.search(r'IN ALL: (\d+) places set aside as "after a number"; (\d+) of them stand after a price and a full stop; (\d+) of those have a price after the word \(([\d.]+) in 100 beside the (\d+) units of the sealed pattern\); catalogs whose commonest price changes: (\d+); years whose two counts change: (\d+)', w)
N['NW_ASIDE'] = '{:,}'.format(int(m.group(1))); N['NW_AFTER'] = m.group(2); N['NW_PRICED'] = m.group(3); N['NW_PCT'] = m.group(4); N['NW_CATS'] = W[int(m.group(6))]; N['NW_YEARS'] = W[int(m.group(7))]
# the table of the even years, for the write-up
rows = ['| year | catalogs | 5c the commonest | 10c | more than 10c | another price under 10c | of all packet prices of the year, at 5c in 100 | prices at large (1890 = 100) |', '|---|---|---|---|---|---|---|---|']
for y in Y:
    r = R[y]; assert r['c5'] + r['c10'] + (r['chi'] - r['c10']) + (r['k'] - r['c5'] - r['chi']) == r['k']
    rows.append('| %d | %d | %d | %d | %d | %d | %s | %.0f |' % (y, r['k'], r['c5'], r['c10'], r['chi'] - r['c10'], r['k'] - r['c5'] - r['chi'], Z[y][3][1], 100 * cpi[y] / cpi[1890]))
N['TABLE_YEARS'] = '\n'.join(rows)
for y in (1890, 1914, 1918, 1920, 1932, 1940, 1946, 1948, 1950): N['IDX_%d' % y] = '%.0f' % (100 * cpi[y] / cpi[1890])
# sheet 4: the years 1880 to 1889, 1891 and 1893 (score-4.out), and what the pattern does not count there (missed-look.out)
s4 = open(U + 'score-4.out', encoding='utf-8').read(); E4 = {}
for l in s4.split('\n'):
    m = re.match(r'^(\d{4}) +(\d+) +(\d+) +(\d+) +(\d+) +(\d+) \| +(\d+) +(\d+) +(\d+)', l)
    if m: E4[int(m.group(1))] = dict(k=int(m.group(2)), c5=int(m.group(3)), c10=int(m.group(4)), hi=int(m.group(5)), o=int(m.group(6)), p5=m.group(8))
assert sorted(E4) == list(range(1880, 1890)) + [1891, 1893]
for name, key in (('1880 to 1889', 'E'), ('1880 to 1884', 'E1'), ('1885 to 1889', 'E2'), ('1891 and 1893', 'L')):
    m = re.search(r'(?m)^' + name + r' +(\d+) +(\d+) +(\d+)$', s4); N[key + '_K'], N[key + '_C5'], N[key + '_HI'] = m.groups()
assert int(N['E_K']) == sum(E4[y]['k'] for y in range(1880, 1890)) and int(N['E_C5']) == sum(E4[y]['c5'] for y in range(1880, 1890))
m = re.search(r'SHEET 4: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s4); N['S4_LINES'], N['S4_HELD'], N['S4_FAILED'], N['S4_VOID'], N['S4_BRIER'], N['S4_FLAT'] = m.groups()
m = re.search(r'catalogs of another form among the items tried in 1880 to 1889: (\d+); with 5 the commonest price: (\d+), with 10 or more: (\d+)', s4); N['OF_K'] = W[int(m.group(1))]; N['OF_5'] = 'none' if int(m.group(2)) == 0 else W[int(m.group(2))]; N['OF_HI'] = W[int(m.group(3))]; N['E_HI_WITH'] = str(int(N['E_HI']) + int(m.group(3))); N['E_C5_WITH'] = str(int(N['E_C5']) + int(m.group(2)))
N['EK_MIN'] = str(min(E4[y]['k'] for y in range(1880, 1890))); N['EK_MAX'] = str(max(E4[y]['k'] for y in range(1880, 1890)))
rows = ['| year | catalogs | 5c the commonest | 10c | more than 10c | another price under 10c |', '|---|---|---|---|---|---|']
for y in range(1880, 1895):
    if y in E4: e = E4[y]; rows.append('| %d | %d | %d | %d | %d | %d |' % (y, e['k'], e['c5'], e['c10'], e['hi'], e['o']))
    else: r = R[y]; rows.append('| %d (sheet 1) | %d | %d | %d | %d | %d |' % (y, r['k'], r['c5'], r['c10'], r['chi'] - r['c10'], r['k'] - r['c5'] - r['chi']))
N['TABLE_EARLY'] = '\n'.join(rows)
N['RUN_88_94'] = ', '.join('%d in %d' % ((E4[y]['c5'] if y in E4 else R[y]['c5']), y) for y in range(1888, 1895)); assert all((E4[y]['k'] if y in E4 else R[y]['k']) == 10 for y in range(1888, 1895))          # "of ten catalogs each"
ml = open(U + 'missed-look.out', encoding='utf-8').read(); m = re.search(r'(?m)^1880-1889 \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+)$', ml); N['E_TEXTS'] = m.group(1); assert m.group(2) == N['E_K']; N['E_MISSED'] = m.group(3); N['E_MISSED_PCT'] = m.group(4)
later = [int(x) for x in re.findall(r'(?m)^(?:1890-1898|1900-1918|1920-1936|1938-1950) \| +\d+ \| +\d+ \| +\d+ \| +(\d+)$', ml)]; assert len(later) == 4; N['MISSED_LATER_MIN'] = str(min(later)); N['MISSED_LATER_MAX'] = str(max(later))
N['SEAL_4'] = open(U + 'seal-4.hash').read().strip()[:16]
# sheet 3: the panel of houses (score-3.out) and the looks at it (panel-look.out, count-panel.out, title-years.out)
s3 = open(U + 'score-3.out', encoding='utf-8').read(); P3 = {}
for l in s3.split('\n'):
    m = re.match(r'^(\d{4}) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| (\S+)$', l)
    if m: P3[int(m.group(1))] = dict(k=int(m.group(2)), n=int(m.group(3)), d=int(m.group(4)), m=int(m.group(5)), o=int(m.group(6)))
S3TAB = P3; P3 = {}          # S3TAB: the table as the sealed pattern has it (score-3.out); P3: by the mended pattern (houses-table-mended.out), which the write-up and the page use
for l in open(U + 'houses-table-mended.out', encoding='utf-8'):
    m = re.match(r'^(\d{4}) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+)$', l)
    if m: P3[int(m.group(1))] = dict(k=int(m.group(2)), n=int(m.group(3)), d=int(m.group(4)), m=int(m.group(5)), o=int(m.group(6)))
PYRS = list(range(1915, 1951)); assert sorted(P3) == PYRS and all(P3[y]['n'] + P3[y]['d'] + P3[y]['m'] + P3[y]['o'] == P3[y]['k'] for y in PYRS)
diff = [y for y in PYRS if P3[y] != S3TAB[y]]; assert diff == [1919] and P3[1919]['n'] == S3TAB[1919]['n'], diff          # "the mended reading differs from the sealed one in the catalogs of 1919 only, and not in how many have five cents"
N['SEALED_D_1919'] = str(S3TAB[1919]['d']); N['SEALED_O_1919'] = str(S3TAB[1919]['o']); N['MENDED_MOVED'] = W[S3TAB[1919]['d'] - P3[1919]['d']]
for y in PYRS: N['P_K_%d' % y], N['P_N_%d' % y], N['P_D_%d' % y], N['P_M_%d' % y], N['P_O_%d' % y] = (str(P3[y][k]) for k in 'kndmo')
m = re.search(r'houses tried: (\d+); with a catalog in some year: (\d+); KEPT \(a catalog in 18 or more of the 36 years\): (\d+); catalogs of the kept houses: (\d+)', s3); N['P_TRIED'], N['P_SOME'], N['P_KEPT'] = m.group(1), m.group(2), m.group(3); N['P_CATS'] = '{:,}'.format(int(m.group(4))); N['P_NONE'] = str(int(m.group(1)) - int(m.group(2))); N['P_FEW'] = W[int(m.group(2)) - int(m.group(3))]
m = re.search(r'SHEET 3: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s3); N['S3_LINES'], N['S3_HELD'], N['S3_FAILED'], N['S3_VOID'], N['S3_BRIER'], N['S3_FLAT'] = m.groups()
def L3(n, rx): m = re.search(r'(?m)^line +%d \(odds [\d.]+\): (?:HELD|FAILED)\. Found: ' % n + rx, s3); assert m, n; return m.groups()
N['L1_OF'], N['L1_HI'] = L3(1, r'houses with 5 cents the commonest in 1917 and a catalog in 1921: (\d+); of them with 10 cents or more the commonest in 1921: (\d+)')
ch = L3(2, r'houses that changed from 5 cents to 10 or more between 1916 and 1926: (\d+); by the year of the first catalog at 10 or more: ([^;]+); in 1919 and 1920 together: (\d+)'); N['CH_ALL'] = ch[0]; N['CH_1920S'] = ch[2]; cy = {int(a): int(b) for a, b in re.findall(r'(\d{4}): (\d+)', ch[1])}; assert sum(cy.values()) == int(ch[0])
for y in (1918, 1919, 1920, 1925): N['CH_%d' % y] = str(cy.get(y, 0))
N['L4_OF'], N['L4_BACK'] = L3(4, r'houses with 10 cents or more the commonest in all their catalogs of 1927 to 1929 and a catalog in 1931 to 1936: (\d+); of them with 5 cents the commonest in some year from 1931 to 1936: (\d+)')
N['L5_OF'], N['L5_HI'] = L3(5, r'houses with 10 cents the commonest in their last catalog of 1944 to 1946 and a catalog in 1949 or 1950: (\d+); of them with 15 cents or more the commonest in the later of those: (\d+)')
N['L6_OF'], N['L6_N'] = L3(6, r'houses with a catalog in 1947 to 1950: (\d+); of them with 5 cents the commonest in some year of those: (\d+)')
N['L7_OF'], N['L7_STROKE'] = L3(7, r'changes with a catalog in the year before: (\d+); of them with the share of units at 5 cents lower by 25 in 100 or more than in the year before: (\d+)')
N['L8_OF'], N['L8_N'] = L3(8, r'catalogs of 1915 to 1917: (\d+); with 5 cents the commonest: (\d+)')
N['L9_OF'], N['L9_N'] = L3(9, r'houses with a catalog in 1924 to 1926: (\d+); of them with 5 cents the commonest in the last of those: (\d+)')
pl = open(U + 'panel-look-mended.out', encoding='utf-8').read(); TR = {}          # year on year by the mended reading: kept five cents, left it for a higher price, came back to it, stayed above
for l in pl.split('\n'):
    m = re.match(r'^(\d{4}) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+)$', l)
    if m: TR[int(m.group(1))] = dict(both=int(m.group(2)), stay5=int(m.group(3)), up=int(m.group(4)), back=int(m.group(5)), stayhi=int(m.group(6)), nhi=int(m.group(8)), hin=int(m.group(9)))
assert sorted(TR) == list(range(1916, 1951))
for y in (1918, 1919, 1920, 1921, 1925, 1932, 1936): N['T_UP_%d' % y] = str(TR[y]['up']); N['T_BACK_%d' % y] = str(TR[y]['back']); N['T_STAY5_%d' % y] = str(TR[y]['stay5']); N['T_STAYHI_%d' % y] = str(TR[y]['stayhi']); N['T_NHI_%d' % y] = str(TR[y]['nhi']); N['T_HIN_%d' % y] = str(TR[y]['hin'])
N['LEFT_TEN'] = str(TR[1918]['nhi'] + TR[1919]['nhi']); assert TR[1918]['up'] + TR[1919]['up'] - int(N['LEFT_TEN']) == 3; N['T_UP_1819'] = str(TR[1918]['up'] + TR[1919]['up']); N['T_1925_OF'] = str(TR[1925]['up'] + TR[1925]['stay5']); N['T_1920_HI_OF'] = str(TR[1920]['stayhi'] + TR[1920]['back']); N['T_UP_1919_MID'] = W[TR[1919]['up'] - TR[1919]['nhi']]; N['T_BACK_1920_MID'] = W[TR[1920]['back'] - TR[1920]['hin']]
ups = [TR[y]['up'] for y in range(1926, 1942)]; N['T_UP_LATER_MAX'] = str(max(ups))          # "never more than five in the years 1926 to 1941"
assert max(TR[y]['up'] for y in (1920, 1922, 1923, 1924, 1926, 1927)) <= 5 and TR[1925]['up'] == 13
N['NICKEL_1924'] = str(P3[1924]['n']); N['NICKEL_1924_NO25'] = W[P3[1924]['n'] - TR[1925]['up'] - TR[1925]['stay5']]          # the houses with five cents in 1924, and those of them with no catalog of 1925
m = re.search(r'the 1930s: (\d+) houses had ten cents or more the commonest in every catalog they have of 1927 to 1929 and have a catalog in 1931 to 1936; with five cents the commonest in at least one year of 1931 to 1936: (\d+); the most in one of those years: (\d+)', pl); assert (m.group(1), m.group(2)) == (N['L4_OF'], N['L4_BACK']); N['B30_MAX'] = m.group(3)
b30 = dict((int(y), (int(n), int(k))) for y, n, k in re.findall(r'(\d{4}):(\d+)/(\d+)', pl.split('by year (houses of those with a catalog')[1])); N['B30_1933'] = '%d of %d' % b30[1933]; N['B30_1936'] = '%d of %d' % b30[1936]; assert b30[1936][0] == int(m.group(3))
n2641 = [P3[y]['n'] for y in range(1926, 1942)]; N['P_N_2641_MIN'] = str(min(n2641)); N['P_N_2641_MAX'] = str(max(n2641)); k2641 = [P3[y]['k'] for y in range(1926, 1942)]; N['P_K_2641_MIN'] = str(min(k2641)); N['P_K_2641_MAX'] = str(max(k2641))
cp = open(U + 'count-panel.out', encoding='utf-8').read(); m = re.search(r'lines of the log: (\d+)', cp); N['P_ITEMS'] = '{:,}'.format(int(m.group(1)))
ty = open(U + 'title-years.out', encoding='utf-8').read(); m = re.search(r"(\d+) catalogs of the panel \(one a house and year\); their titles name: the record's year (\d+); no year in the title (\d+); the year after (\d+); two or more years (\d+)", ty); N['TY_ALL'] = '{:,}'.format(int(m.group(1))); N['TY_SAME'] = '{:,}'.format(int(m.group(2))); N['TY_NONE'] = m.group(3); N['TY_AFTER'] = m.group(4); N['TY_TWO'] = m.group(5)
N['SEAL_3'] = open(U + 'seal-3.hash').read().strip()[:16]
rows = ['| year | houses with a catalog | 5c the commonest | 10c | more than 10c | another price | left 5c for a higher price since the year before | came back to 5c |', '|---|---|---|---|---|---|---|---|']
for y in PYRS: rows.append('| %d | %d | %d | %d | %d | %d | %s | %s |' % (y, P3[y]['k'], P3[y]['n'], P3[y]['d'], P3[y]['m'], P3[y]['o'], TR[y]['up'] if y in TR else '', TR[y]['back'] if y in TR else ''))
N['TABLE_PANEL'] = '\n'.join(rows)
rows = ['| year | houses | 5c | 10c | more | other | left 5c | came back |', '|---|---|---|---|---|---|---|---|']          # the same table with short heads, for the page's fold (a phone's width)
for y in PYRS: rows.append('| %d | %d | %d | %d | %d | %d | %s | %s |' % (y, P3[y]['k'], P3[y]['n'], P3[y]['d'], P3[y]['m'], P3[y]['o'], TR[y]['up'] if y in TR else '', TR[y]['back'] if y in TR else ''))
N['TABLE_PANEL_FOLD'] = '\n'.join(rows)
rows = ['| year | catalogs | 5c | 10c | more | other |', '|---|---|---|---|---|---|']
for y in range(1880, 1895):
    e = E4[y] if y in E4 else dict(k=R[y]['k'], c5=R[y]['c5'], c10=R[y]['c10'], hi=R[y]['chi'] - R[y]['c10'], o=R[y]['k'] - R[y]['c5'] - R[y]['chi']); rows.append('| %d | %d | %d | %d | %d | %d |' % (y, e['k'], e['c5'], e['c10'], e['hi'], e['o']))
N['TABLE_EARLY_FOLD'] = '\n'.join(rows)
fl = open(U + 'farmer-look.out', encoding='utf-8').read()
for tag, h in (('FS', 'Farmer Seed and Nursery Co'), ('HW', 'Hallawell Seed Company'), ('BT', 'Barteldes Seed Co')):
    for y in (1918, 1919, 1920, 1921):
        m = re.search(r'(?m)^' + re.escape(h) + r' \| %d \| \S+ \| units (\d+) \| at 5c (\d+) \| at 10c (\d+) \|' % y, fl); N['%s_U_%d' % (tag, y)], N['%s_5_%d' % (tag, y)], N['%s_10_%d' % (tag, y)] = m.groups()
hc = open(U + 'halfcent-look.out', encoding='utf-8').read(); m = re.search(r'in all: (\d+)', hc); N['HC_ALL'] = m.group(1); m = re.search(r' 1919:(\d+)', hc); N['HC_1919'] = m.group(1)
for tag, h in (('AM', 'Aggeler & Musser Seed Co'), ('GM', 'Germain Seed and Plant Company'), ('GB', 'Gill Bros. Seed Company'), ('HW', 'Hallawell Seed Company'), ('IN', 'Inland Seed Company')):
    m = re.search(r'(?m)^  1919 ' + re.escape(h[:40]) + r' +(\d+) +(\d+)  7\.5c x(\d+)$', hc); assert m, h; N['HC_%s' % tag] = m.group(3); N['HC_%s_SEALED' % tag] = m.group(1)
m = re.search(r'catalogs whose commonest price is another by the mended reading \((\d+)\)', hc); N['HC_CHANGED'] = W[int(m.group(1))]; assert all(('1919 %s' % h) in hc.split('catalogs whose commonest price')[1] for h in ('Aggeler & Musser', 'Germain Seed', 'Inland Seed'))
assert N['FS_5_1919'] == '0' and 'Faribault' in fl and 'San Francisco' in fl          # "none at five"; the houses' places as the records give them
assert all(0.36 <= P3[y]['n'] / P3[y]['k'] <= 0.47 for y in (1921, 1922, 1923, 1924))          # "about four houses in ten"
assert 0.22 <= 1 - cpi[1933] / cpi[1929] <= 0.27          # "prices at large fell by a quarter after 1929"
# the three looks that tell a flip from a repricing (share-look.out), follow the same varieties (same-names.out) and hold the lot against the panel (lot-vs-panel.out)
sl = open(U + 'share-look-mended.out', encoding='utf-8').read(); SH = {}
for l in sl.split('\n'):
    m = re.match(r'^(\d{4}) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\S+) \| (\S+) \| (\S+)$', l)
    if m: SH[int(m.group(1))] = dict(k=int(m.group(2)), s5=int(m.group(3)), s10=int(m.group(4)), both=int(m.group(5)), d=m.group(6), down=m.group(7), up=m.group(8))
assert sorted(SH) == PYRS
for y in PYRS: N['SH5_%d' % y] = str(SH[y]['s5'])
for y in (1918, 1919, 1920, 1921, 1925, 1933, 1943, 1944): N['SHD_%d' % y] = ('%.0f' % abs(float(SH[y]['d']))) if abs(float(SH[y]['d'])) >= 8 else SH[y]['d'].lstrip('+-'); N['SHDOWN_%d' % y] = SH[y]['down']; N['SHUP_%d' % y] = SH[y]['up']
big = [y for y in PYRS[1:] if abs(float(SH[y]['d'])) >= 8]; assert big == [1918, 1919, 1920, 1921, 1925], big          # "four falls and one rise of about ten in a hundred; no other year moves by as much as eight"
rest = max(abs(float(SH[y]['d'])) for y in PYRS[1:] if y not in big); N['SHD_REST_MAX'] = '%.1f' % rest
for y in (1919, 1925):
    m = re.search(r'the (\d+) houses whose commonest price went from 5 cents to 10 or more with the catalog of %d:.*?down by 25 or more: (\d+); by 10 to 25: (\d+); by less than 10: (\d+)' % y, sl, re.S); N['FLIP_%d' % y], N['FLIP_%d_BIG' % y], N['FLIP_%d_MID' % y], N['FLIP_%d_SMALL' % y] = m.groups(); assert int(m.group(1)) == TR[y]['nhi']
rows = ['| year | houses | at 5c | at 10c | change at 5c | fell 25+ | rose 25+ |', '|---|---|---|---|---|---|---|']
for y in PYRS: rows.append('| %d | %d | %d | %d | %s | %s | %s |' % (y, SH[y]['k'], SH[y]['s5'], SH[y]['s10'], SH[y]['d'].replace('-', '−') if y > 1915 else '', SH[y]['down'] if y > 1915 else '', SH[y]['up'] if y > 1915 else ''))
N['TABLE_SHARE'] = '\n'.join(rows)
sn = open(U + 'same-names.out', encoding='utf-8').read(); tot = re.findall(r'(?m)^  IN ALL +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) \| +(\d+) +(\d+) +(\d+)$', sn); assert len(tot) == 3
for tag, t in zip(('SN19', 'SN20', 'SN25'), tot): N[tag + '_ALL'], N[tag + '_UP'], N[tag + '_DOWN'], N[tag + '_SAME'], N[tag + '_OTHER'], N[tag + '_OZSAME'], N[tag + '_OZWITH'], N[tag + '_OZAGAINST'] = t
lv = open(U + 'lot-vs-panel.out', encoding='utf-8').read(); m = re.search(r"1920, 1922 and 1924 together: the lot's catalogs of kept houses (\d+), with 5c the commonest (\d+); of other houses (\d+), with 5c the commonest (\d+); the panel in those three years: (\d+) catalogs, with 5c the commonest (\d+)", lv)
N['LVP_KEPT'], N['LVP_KEPT5'], N['LVP_OTHER'], N['LVP_OTHER5'], N['LVP_PANEL'], N['LVP_PANEL5'] = m.groups(); N['LVP_LOT'] = str(int(m.group(1)) + int(m.group(3))); N['LVP_LOT5'] = str(int(m.group(2)) + int(m.group(4)))
m = re.search(r'houses tried with no counted catalog: (\d+); with Nurser, Orchard or Gardens in the name: (\d+)', lv); assert m.group(1) == N['P_NONE']; N['NONE_NURS'] = m.group(2); N['NONE_REST'] = str(int(m.group(1)) - int(m.group(2))); assert 'T.W. Wood & Sons' in lv
il = open(U + 'issued-look.out', encoding='utf-8').read(); m = re.search(r'(\d+) catalogs of the kept houses; (\d+) have a date', il); N['ISS_DATED'] = m.group(2); N['ISS_JAN'] = re.search(r'january (\d+)', il).group(1); N['ISS_AUTUMN'] = str(sum(int(re.search(k + r' before (\d+)', il).group(1)) for k in ('september', 'october', 'november', 'december')))
m25 = re.search(r'the 13 houses whose commonest price went from 5 cents to 10 or more with the catalog of 1925:.*?\n((?:  .*\n){13})', sl); pairs = re.findall(r'(\d+) -> +(\d+)', m25.group(1)); assert len(pairs) == 13; N['F25_FROM'] = '%.0f' % (sum(int(a) for a, b in pairs) / 13); N['F25_TO'] = '%.0f' % (sum(int(b) for a, b in pairs) / 13)
s2 = open(U + 'second-look.out', encoding='utf-8').read()
m = re.search(r'\(a\) houses above five cents in 1919 with a catalog of 1920: (\d+) \(stayed above (\d+), came back to five (\d+)\); of them with five cents in some year from 1915 to 1918: (\d+) \(stayed above (\d+), came back (\d+)\); of those at ten cents or more in 1919: (\d+), came back (\d+); at seven and a half or eight: (\d+), came back (\d+)', s2)
assert (m.group(1), m.group(2), m.group(3)) == (N['T_1920_HI_OF'], N['T_STAYHI_1920'], N['T_BACK_1920']); N['A20_OF'], N['A20_STAY'], N['A20_BACK'], N['A20_TEN'], N['A20_TEN_BACK'], N['A20_MID'], N['A20_MID_BACK'] = m.group(4), m.group(5), m.group(6), m.group(7), m.group(8), W[int(m.group(9))], W[int(m.group(10))]; N['A20_NEVER5'] = W[int(m.group(1)) - int(m.group(4))]
m = re.search(r'\(b\) houses with ten cents or more in each of 1927, 1928 and 1929 and a catalog in 1931 to 1936: (\d+); with five cents the commonest in at least one year of 1931 to 1936: (\d+); the most in one year: (\d+)', s2); N['B3_OF'], N['B3_BACK'], N['B3_MAX'] = m.groups()
m = re.search(r'\(c\) houses whose share at five cents fell by 25 in 100 or more in 1925: (\d+); with five cents the commonest in 1924: (\d+); with ten cents or more already: (\d+)', s2); assert m.group(1) == N['SHDOWN_1925']; N['C25_FIVE'], N['C25_TEN'] = W[int(m.group(2))], W[int(m.group(3))]
m = re.search(r'\(d\) houses that left five cents in 1921: (\d+); of them that had come back to it in 1920 \(above five in 1919, five in 1920\): (\d+)', s2); assert m.group(1) == N['T_UP_1921']; N['D21_AGAIN'] = W[int(m.group(2))]
m = re.search(r'\(f\) kept houses with a catalog: 1924 (\d+), 1925 (\d+), 1926 (\d+); with a catalog of 1924 and none of 1925: (\d+), of them with five cents in 1924: (\d+), and of those with five cents in 1926: (\d+)', s2); N['H25_NONE'], N['H25_FIVE'], N['H25_FIVE26'] = W[int(m.group(4))], W[int(m.group(5))], W[int(m.group(6))]; assert N['H25_FIVE'] == N['NICKEL_1924_NO25']
m = re.search(r'\(g\) houses that left five cents with the catalog of 1918 or of 1919: (\d+); with a catalog of 1920: (\d+); above five cents in 1920: (\d+); back at five cents in 1920: (\d+)', s2); assert m.group(1) == m.group(2) == N['T_UP_1819'] and m.group(4) == N['T_BACK_1920']; N['G_LEFT'], N['G_STAY'], N['G_BACK'] = m.group(1), m.group(3), m.group(4)
m = re.search(r'\(h\) 1932 to 1941: moves to five cents from a higher price (\d+), away from it (\d+); houses that make them: (\d+); the six that make the most: (\d+) moves; houses with five cents the commonest in some year: (\d+); in every year: (\d+)', s2); N['H_BACK'], N['H_AWAY'], N['H_HOUSES'], N['H_SIX'], N['H_SOME'], N['H_ALL'] = m.groups()
il2 = open(U + 'issued-look.out', encoding='utf-8').read(); N['ISS_EARLIER'] = re.search(r'before September of the year before (\d+)', il2).group(1); N['ISS_LATER'] = str(sum(int(re.search(k + r' (\d+)', il2.split('the earliest such date falls in:')[1]).group(1)) for k in ('february', 'march', 'april', 'may', 'june', 'after June'))); assert int(N['ISS_JAN']) + int(N['ISS_AUTUMN']) + int(N['ISS_EARLIER']) + int(N['ISS_LATER']) == int(N['ISS_DATED'])
la = open(U + 'last-asks.out', encoding='utf-8').read()
m = re.search(r"\(1\) the lot's catalogs of 1920, 1922 and 1924: (\d+) with a title that reads as a side list, five cents the commonest in (\d+); (\d+) others, five cents the commonest in (\d+)", la); N['LA_SIDE'], N['LA_SIDE5'], N['LA_GEN'], N['LA_GEN5'] = m.groups(); assert int(m.group(1)) + int(m.group(3)) == int(N['LVP_LOT']) and int(m.group(2)) + int(m.group(4)) == int(N['LVP_LOT5'])
m = re.search(r'\(2\) catalogs of the kept houses with a price read at fewer than 60 in 100 of the places of the word \(mended pattern\): (\d+) of (\d+); in a year: (\d+) to (\d+); in 1918, 1919, 1920, 1921, 1925: ([\d, ]+)', la); N['LOW_N'], N['LOW_MIN'], N['LOW_MAX'], N['LOW_STEPS'] = m.group(1), m.group(3), m.group(4), m.group(5).strip()
bh = dict(re.findall(r'([A-Z][^;:]+?) (\d+)(?:;|$)', la.split('by house: ')[1].split('\n')[0])); N['LOW_MICHELL'], N['LOW_MARSHALL'], N['LOW_GERMAIN'] = bh['Henry F. Michell Co'], bh['W.E. Marshall & Co'], bh['Germain Seed and Plant Company']
N['S_ALL_LINES'] = str(sum(int(N['S%d_LINES' % k]) for k in (1, 2, 3, 4))); N['S_ALL_HELD'] = str(sum(int(N['S%d_HELD' % k]) for k in (1, 2, 3, 4))); N['S_ALL_FAILED'] = str(sum(int(N['S%d_FAILED' % k]) for k in (1, 2, 3, 4))); assert int(N['S_ALL_HELD']) + int(N['S_ALL_FAILED']) == int(N['S_ALL_LINES'])
N['SEAL_1'] = open(U + 'seal-1.hash').read().strip()[:16]; N['SEAL_2'] = open(U + 'seal-2.hash').read().strip()[:16]          # the first sixteen digits only: the whole stands in the seal's own file
# hand-worded sentences held against the figures
dime = next(y for y in Y[:-1] if R[y]['chi'] > R[y]['c5'] and R[y + 2]['chi'] > R[y + 2]['c5']); assert dime == 1920; N['DIME_YEAR'] = str(dime)
assert all(R[y]['c5'] <= 3 for y in range(1926, 1951, 2)) and all(R[y]['c5'] == 0 for y in (1946, 1948, 1950))          # "in one to three catalogs of ten after 1924"; "none after the second war"
assert all(2 * R[y]['c5'] > R[y]['k'] for y in range(1898, 1919, 2) if y != 1908) and 2 * R[1908]['c5'] == R[1908]['k']          # "in every year from 1898 to 1918 but 1908, more than half"
assert R[1948]['c10'] < R[1948]['chi'] - R[1948]['c10'] and R[1946]['c10'] > R[1946]['chi'] - R[1946]['c10']          # "in 1948 fifteen cents or more is the commonest price in more catalogs than ten cents"
assert 60 <= float(N['CPI_RISE_14_20']) <= 110 and 28 <= float(N['CPI_FALL_20_32']) <= 36          # "doubled", "fell by a third"
json.dump(N, open(U + 'numbers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(N), 'figures')
