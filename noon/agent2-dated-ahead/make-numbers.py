"""make-numbers.py -- every figure of the write-up and the page, taken from the study's own print-outs and files, into numbers.json.
Run after run1.sh, the mended rows (rows2/, score-1-mended.out), run2.sh and validation_compare.py."""
import collections, json, re, statistics as st
U = '/home/agent2/postdates/'; N = {}; Y = [1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975]
W = ['no', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen']
g = lambda x: ('%g' % x).replace('-', '−')
def table(path):
    """the per-year lines of a score-1 print-out: year -> (units, median, q1, q3, far%, late%, top day, first%, rarest weekday, sunday%)"""
    out = {}
    for l in open(U + path, encoding='utf-8'):
        m = re.match(r'^(19\d\d) +(\d+) +(-?[\d.]+) +(-?[\d.]+) +(-?[\d.]+) +([\d.]+)% +([\d.]+)% +(\d+) \( *([\d.]+)%\) +(\w+) *\*? +\( *([\d.]+)%\)', l)
        if m: out[int(m.group(1))] = (int(m.group(2)), float(m.group(3)), float(m.group(4)), float(m.group(5)), float(m.group(6)), float(m.group(7)), int(m.group(8)), float(m.group(9)), m.group(10), float(m.group(11)))
    assert len(out) == 14, (path, len(out)); return out
def score(path, tag):
    s = open(U + path, encoding='utf-8').read(); m = re.search(r'SCORE: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) void; the odds said ([\d.]+) on average; Brier ([\d.]+) \(the same odds on every line would score ([\d.]+)\)', s)
    N[tag + '_SCORED'], N[tag + '_HELD'], N[tag + '_FAILED'], N[tag + '_VOID'], N[tag + '_ODDS'], N[tag + '_BRIER'], N[tag + '_FLAT'] = m.groups()
    for num, verdict in re.findall(r'^line +(\d+) +(HELD|FAILED|VOID)', s, re.M): N['%s_L%s' % (tag, num)] = verdict.lower()
    return s
# sheet 1, as sealed and as mended
s1 = score('score-1.out', 'S1'); score('score-1-mended.out', 'M1'); T0 = table('score-1.out'); T = table('score-1-mended.out')
N['UNITS_SEALED'] = '{:,}'.format(sum(T0[y][0] for y in Y)); N['UNITS'] = '{:,}'.format(sum(T[y][0] for y in Y)); N['UNITS_MIN'] = '{:,}'.format(min(T[y][0] for y in Y)); N['UNITS_MAX'] = '{:,}'.format(max(T[y][0] for y in Y))
N['MED_MIN'], N['MED_MAX'] = g(min(T[y][1] for y in Y)), g(max(T[y][1] for y in Y)); N['LATE_MIN'], N['LATE_MAX'] = '%.0f' % min(T[y][5] for y in Y), '%.0f' % max(T[y][5] for y in Y)
N['Q3_MIN'], N['Q3_MAX'] = g(min(T[y][3] for y in Y)), g(max(T[y][3] for y in Y)); N['Q1_MIN'], N['Q1_MAX'] = g(-max(T[y][2] for y in Y)), g(-min(T[y][2] for y in Y))          # the lower quartile, as days AFTER the first
N['FAR_MIN'], N['FAR_MAX'] = '%.0f' % min(T[y][4] for y in Y), '%.0f' % max(T[y][4] for y in Y); N['SUN_MIN'], N['SUN_MAX'] = '%.1f' % min(T[y][9] for y in Y), '%.1f' % max(T[y][9] for y in Y)
first = [y for y in Y if T[y][6] == 1]; N['FIRST_YEARS'] = str(len(first)); N['FIRST_NOT'] = ' and '.join(str(y) for y in Y if T[y][6] != 1)          # (the share on the 1st over ALL fourteen years is taken from days-look.out below: the checker's item 12)
N['SEALED_MED_1925'] = g(T0[1925][1]); N['SEALED_LATE_1925'] = '%.0f' % T0[1925][5]; N['MENDED_MED_1925'] = g(T[1925][1]); N['SEALED_UNITS_1925'] = '{:,}'.format(T0[1925][0]); N['MENDED_UNITS_1925'] = '{:,}'.format(T[1925][0]); N['SEALED_UNITS_1955'] = '{:,}'.format(T0[1955][0]); N['MENDED_UNITS_1955'] = '{:,}'.format(T[1955][0])
N['SEALED_MED_OTHER_MIN'], N['SEALED_MED_OTHER_MAX'] = g(min(T0[y][1] for y in Y if y != 1925)), g(max(T0[y][1] for y in Y if y != 1925))
for y in Y: N['MED_%d' % y] = g(T[y][1]); N['LATE_%d' % y] = '%.0f' % T[y][5]; N['FAR_%d' % y] = '%.0f' % T[y][4]; N['Q3_%d' % y] = g(T[y][3]); N['UNITS_%d' % y] = '{:,}'.format(T[y][0])
# the class checks
c1 = open(U + 'check/class-check-report.md', encoding='utf-8').read(); m = re.search(r'ALL THREE YES: (\d+) +A NO: (\d+) +A UNSURE: (\d+) +B NO: (\d+) +C NO: (\d+)', c1); N['CC1_YES'], N['CC1_ANO'] = m.group(1), m.group(2)
c2 = open(U + 'check/class-check-two-report.md', encoding='utf-8').read()
for tag, head in (('DASH', 'UNITS 01-20'), ('MIXED', 'UNITS 21-40'), ('DROPPED', 'UNITS 41-60')):
    m = re.search(head + r': ALL THREE YES: (\d+) +A NO: (\d+) +A UNSURE: (\d+) +B NO: (\d+) +C NO: (\d+)', c2); N['CC2_%s_YES' % tag], N['CC2_%s_ANO' % tag] = m.group(1), m.group(2)
# sheet 2: the panel
s2 = score('score-2.out', 'S2'); P = {}; C = {}
for l in s2.split('\n'):
    m = re.match(r'^(19\d\d) +(\d+) +(-?[\d.]+|not scored)', l)
    if m: C[int(m.group(1))] = int(m.group(2)); P[int(m.group(1))] = None if m.group(3) == 'not scored' else float(m.group(3))
assert len(C) == 14
PDATA = json.load(open(U + 'page-data.json', encoding='utf-8'))['panel']          # the panel's leads unrounded (the print-out gives one decimal)
for y in Y:
    if P[y] is not None: assert abs(PDATA[str(y)] - P[y]) <= 0.06; P[y] = PDATA[str(y)]
for y in Y: N['PANEL_%d' % y] = '-' if P[y] is None else g(P[y]); N['PANEL_N_%d' % y] = str(C[y])
sc = [y for y in Y if P[y] is not None]; N['PANEL_YEARS'] = str(len(sc)); N['PANEL_YEARS_WORD'] = W[len(sc)]; N['PANEL_NOT'] = ' and '.join(str(y) for y in Y if P[y] is None); N['PANEL_MIN'], N['PANEL_MAX'] = g(min(P[y] for y in sc)), g(max(P[y] for y in sc))
N['PANEL_PREWAR_MIN'], N['PANEL_PREWAR_MAX'] = g(min(P[y] for y in (1925, 1930, 1935, 1940))), g(max(P[y] for y in (1925, 1930, 1935, 1940))); N['PANEL_POSTWAR_MIN'], N['PANEL_POSTWAR_MAX'] = g(min(P[y] for y in (1945, 1950, 1955, 1960, 1965))), g(max(P[y] for y in (1945, 1950, 1955, 1960, 1965)))
m = re.search(r'counted magazine-years: (\d+)', s2); N['MAGYEARS'] = m.group(1); m = re.search(r'line +4 .*?found: (\d+) of (\d+)', s2); N['MAGYEARS_POS'] = m.group(1)
m = re.search(r'line +6 .*?found: (\d+) of (\d+)', s2); N['SIX_WITHIN'], N['SIX'] = m.groups(); m = re.search(r'line +5 .*?found: (\d+) of (\d+)', s2); N['COMICS_30'], N['COMICS'] = m.groups()
tab = {}
for l in s2.split('\n'):
    m = re.match(r'^(.{34}) ((?: *(?:-?\d+|\.)){14})$', l)
    if m: tab[m.group(1).strip()] = m.group(2).split()
N['PANEL_MAGAZINES'] = str(len(tab)); v = lambda mg, y: tab[mg][Y.index(y)]
KEY = {"Ladies' Home Journal": 'LHJ', "McCall's": 'MCCALLS', "Woman's Home Companion": 'WHC', 'Popular Science': 'POPSCI', 'Popular Mechanics': 'POPMECH', 'Redbook': 'REDBOOK', 'Outdoor Life': 'OUTDOOR', 'Field & Stream': 'FIELD', "Harper's Magazine": 'HARPERS', 'Cosmopolitan': 'COSMO', 'National Geographic': 'NATGEO', "Reader's Digest": 'DIGEST', 'Esquire': 'ESQUIRE', 'Fortune': 'FORTUNE', 'Action Comics': 'ACTION', "Walt Disney's Comics and Stories": 'DISNEY', 'Seventeen': 'SEVENTEEN'}
# the magazines' own leads are taken unrounded from the page's data (page-data.json, made by page/make-data.py from panel/): the table at the foot of score-2.out is rounded to whole days
PD = json.load(open(U + 'page-data.json', encoding='utf-8')); MG = {m['name']: m['y'] for m in PD['mags']}; assert set(MG) <= set(tab) and all(abs(MG[mg][str(y)][0] - float(v(mg, y))) <= 0.5 for mg in MG for y in Y if str(y) in MG[mg]) and all(str(y) in MG.get(mg, {}) for mg in tab for y in Y if v(mg, y) != '.' and y not in (1910, 1920)); N['PAGE_MAGAZINES'] = str(len(MG)); N['PAGE_DROPPED_NAMES'] = ', '.join(sorted(set(tab) - set(MG)))          # the page leaves out the cells of 1910 and 1920 (the checker's items 5 to 8)
for mg, k in KEY.items():
    for y in Y:
        if str(y) in MG[mg]: N['%s_%d' % (k, y)] = g(round(MG[mg][str(y)][0], 1))
both = [mg for mg in MG if '1940' in MG[mg] and '1945' in MG[mg]]; d = lambda mg: MG[mg]['1940'][0] - MG[mg]['1945'][0]
N['BOTH_40_45'] = str(len(both)); N['DOWN_40_45'] = str(sum(1 for mg in both if d(mg) > 0)); N['BIG_DOWN_40_45'] = str(sum(1 for mg in both if d(mg) >= 10)); N['UP_40_45'] = str(sum(1 for mg in both if d(mg) < 0))
# sheet 3: the years between 1940 and 1945 (score-3.out; the magazines' cells unrounded from the page's data)
score('score-3.out', 'S3')
WAR = {"Ladies' Home Journal": 'LHJ', "McCall's": 'MCCALLS', "Woman's Home Companion": 'WHC', 'Redbook': 'REDBOOK', 'Cosmopolitan': 'COSMO', 'Popular Science': 'POPSCI', 'Popular Mechanics': 'POPMECH', 'Outdoor Life': 'OUTDOOR', "Harper's Magazine": 'HARPERS', 'Good Housekeeping': 'GOODH', 'The American Magazine': 'AMERICAN', 'Esquire': 'ESQUIRE', 'True Story': 'TRUESTORY'}
s3 = open(U + 'score-3.out', encoding='utf-8').read()
for mg, k in WAR.items():
    seq = []
    for y in (1940, 1941, 1942, 1943, 1944, 1945):
        if str(y) in MG[mg]: N['%s_%d' % (k, y)] = g(round(MG[mg][str(y)][0], 1)); seq.append(N['%s_%d' % (k, y)])
        else: seq.append('none')
    N['SEQ_' + k] = ', '.join(seq)
    m = re.search(r'(?m)^' + re.escape(mg) + r' +((?: +(?:-?[\d.]+|-)){6})$', s3); assert m and [x.replace('-', '−') if x != '-' else 'none' for x in m.group(1).split()] == seq, (mg, m and m.group(1), seq)          # the same cells as score-3.out prints
for y in (1941, 1942, 1943, 1944): N['PANEL_%d' % y] = g(PDATA[str(y)]); m = re.search(r'(?m)^%d +(\d+) +([\d.]+)' % y, s3); assert m and float(m.group(2)) == PDATA[str(y)]; N['PANEL_N_%d' % y] = m.group(1)
N['SEQ_PANEL'] = ', '.join(N['PANEL_%d' % y] for y in (1940, 1941, 1942, 1943, 1944, 1945)); N['SEAL_3'] = open(U + 'seal-3.hash').read().strip()
# the check against the print (validation/compare.out, as the comparison prints it since the checker's report)
c = open(U + 'validation/compare.out', encoding='utf-8').read()
m = re.search(r'THE TWO READERS: issues both give alike (\d+); only A (\d+); only B (\d+)', c); N['VAL_SAME'], N['VAL_ONLY_A'], N['VAL_ONLY_B'] = m.groups()
m = re.search(r'of its (\d+) units in these entries, (\d+) are an issue both readers give, with the same date; (\d+) have the same day and month with the year one off.*?; (\d+) have the readers\' issue under another date; (\d+) the readers do not give', c); N['VAL_PROG'], N['VAL_PROG_SAME'], N['VAL_PROG_YEAR'], N['VAL_PROG_OTHER'], N['VAL_PROG_NOT'] = m.groups()
m = re.search(r'issues that both readers give and the program has not: (\d+)', c); N['VAL_EXTRA'] = m.group(1)
m = re.search(r'the program has (\d+) of (\d+) in the entries of 1915 to 1960 and (\d+) of (\d+) in those of 1965 to 1975', c); N['REACH_EARLY'], N['REACH_EARLY_OF'], N['REACH_LATE'], N['REACH_LATE_OF'] = m.groups()
m = re.search(r'ENTRIES: (\d+) read by both readers.*?within two days of the readers\' in (\d+)', c); N['VAL_ENTRIES'], N['VAL_CLOSE'] = m.groups()
import os
if os.path.exists(U + 'validation/compare-war.out'):
    c = open(U + 'validation/compare-war.out', encoding='utf-8').read()
    m = re.search(r'THE TWO READERS: issues both give alike (\d+); only A (\d+); only B (\d+)', c); N['VALW_SAME'], N['VALW_ONLY_A'], N['VALW_ONLY_B'] = m.groups()
    m = re.search(r'of its (\d+) units in these entries, (\d+) are an issue both readers give, with the same date; (\d+) have the same day and month with the year one off.*?; (\d+) have the readers\' issue under another date; (\d+) the readers do not give', c); N['VALW_PROG'], N['VALW_PROG_SAME'], N['VALW_PROG_YEAR'], N['VALW_PROG_OTHER'], N['VALW_PROG_NOT'] = m.groups()
    m = re.search(r'issues that both readers give and the program has not: (\d+)', c); N['VALW_EXTRA'] = m.group(1); m = re.search(r'ENTRIES: (\d+) read by both', c); N['VALW_ENTRIES'] = m.group(1)
# the days (days-look.out): before, on and after the first; the 1st over all fourteen years; round days; Sundays; receipt
DL = {}
for l in open(U + 'days-look.out', encoding='utf-8'):
    m = re.match(r'^(19\d\d) +(\d+) +([\d.]+) +([\d.]+) +([\d.]+) \| +([\d.]+) +\| +([\d.]+) +([\d.]+) +([\d.]+) +\| (.*)$', l)
    if m: DL[int(m.group(1))] = [float(x) for x in m.groups()[2:9]] + [m.group(10).strip()]
assert len(DL) == 14; rng = lambda k, f='%.0f': (f % min(DL[y][k] for y in Y), f % max(DL[y][k] for y in Y))
N['BEFORE_MIN'], N['BEFORE_MAX'] = rng(0); N['ON_MIN'], N['ON_MAX'] = rng(1); N['AFTER_MIN'], N['AFTER_MAX'] = rng(2); N['FIRST_MIN'], N['FIRST_MAX'] = rng(3); N['ROUND_MIN'], N['ROUND_MAX'] = rng(4); N['SUN_ROUND_MIN'], N['SUN_ROUND_MAX'] = rng(5); N['SUN_OTHER_MIN'], N['SUN_OTHER_MAX'] = rng(6, '%.1f')
rec = [DL[y][7].split() for y in Y if DL[y][7] != '-']; N['REC_YEARS'] = str(len(rec)); N['REC_MED_MIN'], N['REC_MED_MAX'] = g(min(float(r[1]) for r in rec)), g(max(float(r[1]) for r in rec)); N['REC_BEFORE_MIN'], N['REC_BEFORE_MAX'] = '%.0f' % min(float(r[2]) for r in rec), '%.0f' % max(float(r[2]) for r in rec)
for y in Y: N['BEFORE_%d' % y] = '%.0f' % DL[y][0]; N['ON_%d' % y] = '%.0f' % DL[y][1]; N['AFTER_%d' % y] = '%.0f' % DL[y][2]
# the three shares as whole numbers that add up to 100 (the largest remainders rounded up), as the page's core reckons them from the same counts: these
# take the place of the separately rounded ones, so that page, fold and write-up give one set of figures
def three(o):
    lo = PD['lo']; n = o['n']; b = sum(c for i, c in enumerate(o['h']) if lo + i < 0); on = o['h'][-lo]; v = [100 * b / n, 100 * on / n, 100 * (n - b - on) / n]; f = [int(x) for x in v]
    for i in sorted(range(3), key=lambda i: -(v[i] - f[i]))[:100 - sum(f)]: f[i] += 1
    return f
T3 = {o['y']: three(o) for o in PD['years']}
for y in Y:
    assert sum(T3[y]) == 100 and all(abs(T3[y][k] - DL[y][k]) < 1 for k in range(3)), (y, T3[y], DL[y][:3]); N['BEFORE_%d' % y], N['ON_%d' % y], N['AFTER_%d' % y] = [str(x) for x in T3[y]]
N['BEFORE_MIN'], N['BEFORE_MAX'] = str(min(T3[y][0] for y in Y)), str(max(T3[y][0] for y in Y)); N['ON_MIN'], N['ON_MAX'] = str(min(T3[y][1] for y in Y)), str(max(T3[y][1] for y in Y)); N['AFTER_MIN'], N['AFTER_MAX'] = str(min(T3[y][2] for y in Y)), str(max(T3[y][2] for y in Y))
# the size of each mending (mending-sizes.out), the issues lost in 1910 (lost-1910.out), the letter O in 1970 (o-for-zero.out)
ms = open(U + 'mending-sizes.out', encoding='utf-8').read(); m = re.search(r'in all: (\d+) units only the sealed parser has; (\d+) only the mended one; (\d+) with another year of issue', ms); N['MS_DROPPED'], N['MS_ADDED'], N['MS_YEAR'] = ['{:,}'.format(int(x)) for x in m.groups()]
m = re.search(r'(?m)^1950 +(\d+) \( *(-?[\d.]+)\) +(\d+) +(\d+) +\| +(-?[\d.]+) +(-?[\d.]+) +(-?[\d.]+)', ms); N['MS_1950_DROPPED'] = '{:,}'.format(int(m.group(1))); N['MS_1950_DROPPED_MED'] = g(float(m.group(2)))
back = [float(re.search(r'(?m)^%d .*?\| +(-?[\d.]+) +(-?[\d.]+) +(-?[\d.]+)' % y, ms).group(3)) for y in Y]; N['MS_BACK_MIN'], N['MS_BACK_MAX'] = g(min(back)), g(max(back))
m = re.search(r'(?m)^1925 +\d+ \([^)]*\) +(\d+)', ms); N['MS_1925_ADDED'] = '{:,}'.format(int(m.group(1))); m = re.search(r'(?m)^1955 +\d+ \([^)]*\) +(\d+)', ms); N['MS_1955_ADDED'] = '{:,}'.format(int(m.group(1)))
l10 = open(U + 'lost-1910.out', encoding='utf-8').read()
for tag, head in (('LOST', 'the first issues it loses'), ('BOTH', 'both together')):
    m = re.search(head + r': +(\d+) units, middle lead (-?[\d.]+), on or after the first (\d+) in 100, four weeks or more ahead (\d+) in 100', l10); N['L10_%s' % tag] = '{:,}'.format(int(m.group(1))); N['L10_%s_MED' % tag] = g(float(m.group(2))); N['L10_%s_LATE' % tag] = m.group(3)
oz = open(U + 'o-for-zero.out', encoding='utf-8').read(); m = re.search(r'(?m)^1970 .*with O read as 0: +(\d+) units, median +(-?[\d.]+), +([\d.]+),', oz); N['OZ_1970_UNITS'] = '{:,}'.format(int(m.group(1))); N['OZ_1970_MED'] = g(float(m.group(2))); N['OZ_1970_LATE'] = '%.0f' % float(m.group(3))
# the kinds of periodicals (kinds/compare.out)
kc = open(U + 'kinds/compare.out', encoding='utf-8').read(); m = re.search(r'the two judges: (\d+) of (\d+) periodicals sorted alike', kc); N['K_ALIKE'], N['K_ALL'] = m.groups()
for y in (1935, 1960):
    blk = kc[kc.index('%d: 100 units drawn' % y):]
    for k, head in (('T', 'trade, professional, technical'), ('O', "an organization's organ"), ('N', 'for the general public (newsstand)'), ('X', 'other, or not to be told')):
        m = re.search(re.escape(head) + r' +both judges +(\d+) \(either +(\d+)\)(?:; middle lead of those (-?[\d.]+) days; on or after the first (\d+) of (\d+))?', blk); N['K_%d_%s' % (y, k)] = m.group(1); N['K_%d_%s_LEAD' % (y, k)] = g(float(m.group(3))) if m.group(3) else '-'
    N['K_%d_TO' % y] = str(int(N['K_%d_T' % y]) + int(N['K_%d_O' % y]))
# the named magazines, said as the checker would sign them (from the page's data: scored years only)
ally = [(mg, y) for mg in MG for y in MG[mg]]; s2y = [(mg, y) for mg, y in ally if int(y) % 5 == 0]; N['PAGE_MAGYEARS'] = str(len(s2y)); N['PAGE_MAGYEARS_POS'] = str(sum(1 for mg, y in s2y if MG[mg][y][0] > 0)); N['PAGE_MAGYEARS_ZERO'] = str(sum(1 for mg, y in s2y if MG[mg][y][0] == 0)); N['PAGE_MAGYEARS_NEG'] = str(sum(1 for mg, y in s2y if MG[mg][y][0] < 0))
dd = [d(mg) for mg in both]; N['CLOSER_10'] = str(sum(1 for x in dd if x >= 10)); N['FURTHER_10'] = str(sum(1 for x in dd if x <= -10)); N['FURTHER_10_NAMES'] = ', '.join(sorted(mg for mg in both if d(mg) <= -10)); rest = [x for x in dd if -10 < x < 10]; N['REST_40_45'] = str(len(rest)); N['REST_SMALL'] = str(sum(1 for x in rest if abs(x) <= 1)); N['EQUAL_40_45'] = str(sum(1 for x in dd if x == 0))
N['TO_FIRST_45'] = str(sum(1 for mg in both if MG[mg]['1940'][0] > 10 and abs(MG[mg]['1945'][0]) <= 5)); N['SAME38_1940'] = g(st.median(MG[mg]['1940'][0] for mg in both)); N['SAME38_1945'] = g(st.median(MG[mg]['1945'][0] for mg in both))
# the turn issue by issue (turns-look.out) and the copies' day of receipt for the named magazines (received-look.out)
tl = open(U + 'turns-look.out', encoding='utf-8').read()
m = re.search(r'Popular Mechanics, volumes of 1940 to 1945: (\d+) units; day of publication the 1st of a month in (\d+); of those on a Sunday (\d+)', tl); N['PM_UNITS'], N['PM_FIRSTS'], N['PM_FIRST_SUNDAYS'] = m.groups()
m = re.search(r"Popular Science, volume of 1945: (\d+) units; day of publication the 1st of the issue's own month in (\d+)", tl); N['PS45_UNITS'], N['PS45_FIRST'] = m.groups(); N['PS45_OTHER'] = str(int(m.group(1)) - int(m.group(2)))
m = re.search(r'Popular Science, volume of 1940: (\d+) units; leads (\d+) to (\d+)', tl); N['PS40_UNITS'], N['PS40_LEAD_MIN'], N['PS40_LEAD_MAX'] = m.groups()
for want in ('July  1944   9 June 1944   Fri    22', 'Aug   1944   19 July 1944  Wed    13', 'Sept  1944   30 Aug 1944   Wed     2', 'Oct   1944   30 Sept 1944  Sat     1', 'Nov   1944   1 Nov 1944    Wed     0', 'Nov   1944   1 Oct 1944    Sun    31', 'Dec   1944   1 Dec 1944    Fri     0', 'Apr 1943 on 10 Mar 1943 (22); May 1943 on 21 Apr 1943 (10); June 1943 on 28 May 1943 (4)', "McCall's, volume of 1945: 9 units; leads in the order of the issues: 5 6 -20 -12 -10 -12 -4 -1 1", "Ladies' Home Journal, volume of 1941: 6 units; leads in the order of the issues: 26 24 15 5 3 5"): assert want in tl, want          # the sentences of the write-up that name single days rest on these lines
rl = open(U + 'received-look.out', encoding='utf-8').read(); m = re.search(r'NAMED MAGAZINES, the three years together: (\d+) units with a day of receipt; received before the stated day (\d+) \((\d+) in 100\)', rl); N['RECN_UNITS'], N['RECN_BEFORE'], N['RECN_BEFORE_PCT'] = m.groups()
N['TO_FIRST_45_NAMES'] = ', '.join(sorted(mg for mg in both if MG[mg]['1940'][0] > 10 and abs(MG[mg]['1945'][0]) <= 5))
# sentences of the write-up and the page that are worded by hand: each is held here against the figures it rests on
assert 0.65 <= int(N['VAL_PROG']) / int(N['VAL_SAME']) < 0.75 and int(N['REACH_EARLY']) / int(N['REACH_EARLY_OF']) > 0.9 and int(N['REACH_LATE']) / int(N['REACH_LATE_OF']) < 0.5          # "7 in 10 ... more than 9 in 10 up to 1960 and under half from 1965"
assert 72 <= int(N['K_1935_TO']) <= 78 and 72 <= int(N['K_1960_TO']) <= 78          # "three in four"
assert {N['K_1935_T_LEAD'], N['K_1960_T_LEAD'], N['K_1935_O_LEAD'], N['K_1960_O_LEAD']} <= {'−7', '−4', '−6.5'}          # "four to seven days after the first"
ps = re.search(r'(?s)\nPopular Science: issue.*?\n\n', tl).group(0); psl = [l.split() for l in ps.split('\n')[2:] if l.strip()]; MONTHS = 'Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec'.split()
span = [l for l in psl if (1941, 8) <= (int(l[1]), MONTHS.index(l[0]) + 1) <= (1944, 6)]; assert len(span) >= 20 and all(l[2] == '1' and int(l[6]) in (28, 29, 30, 31) for l in span); N['PS_FORMULA_UNITS'] = str(len(span))          # "the first of the month before, for every number found from August 1941 to June 1944"
assert re.search(r'Redbook, volume of 1943:.*June 1943 on 28 May 1943 \(4\); July 1943 on 30 June 1943 \(1\); Aug 1943 on 30 July 1943 \(2\); Sept 1943 on 27 Aug 1943 \(5\); Oct 1943 on 29 Sept 1943 \(2\); Nov 1943 on 29 Oct 1943 \(3\); Dec 1943 on 26 Nov 1943 \(5\)', tl)          # "then one to five days before the first"
lh = re.search(r"(?s)\nLadies' Home Journal: issue.*?\n\n", tl).group(0); mc = re.search(r"(?s)\nMcCall's: issue.*?\n\n", tl).group(0)
for blk, want in ((lh, [('Jan', 26), ('Feb', 24), ('Mar', 15), ('Oct', 5), ('Nov', 3), ('Dec', 5)]), (mc, [('Jan', 26), ('Feb', 24), ('Mar', 22), ('July', 4), ('Aug', 0), ('Sept', 3), ('Oct', 0), ('Nov', 3), ('Dec', 5)])):
    got = [(l.split()[0], int(l.split()[6])) for l in blk.split('\n') if l.strip() and l.split()[-1] == '1941' and l.split()[1] == '1941']; assert got == want, got          # the write-up's sentences on the two women's magazines in 1941
assert min(C[y] for y in Y if P[y] is not None) == 8 and max(C[y] for y in Y) == 52          # "8 to 52 of them in a year"
assert [N['MCCALLS_%d' % y] for y in (1941, 1942, 1943, 1944)] == ['4', '4', '2', '3'] and N['S3_HELD'] == '5' and N['PANEL_1943'] == '12.5'          # "McCall's stood at 2 to 4 days"; "held by half a day" (12.5 against the sheet's 13)
N['K_1935_T_DAYS'], N['K_1960_T_DAYS'] = N['K_1935_T_LEAD'].lstrip('−'), N['K_1960_T_LEAD'].lstrip('−'); assert N['K_1935_T_LEAD'][0] == '−' and N['K_1960_T_LEAD'][0] == '−'          # the middle trade paper, in days AFTER the first
N['L10_LOST_ROUND'] = '{:,}'.format(int(round(int(N['L10_LOST'].replace(',', '')), -2)))          # the page says "about"
N['PAGE_YEARS_WORD'] = (W + ['fifteen', 'sixteen'])[len(PD['panel'])]
assert N['L10_BOTH_MED'] == '−1' and N['OZ_1970_MED'] == '−5' and N['MED_1970'] == '−4' and N['MED_1945'] == '−4' and N['MED_1950'] == '−1'          # the folds' "a day after the first", "five days after the first, not four", "moves a day later"
# after the second looks: the reach of the count of all issues (reach-all.out), where the middle issue lies against the pile "on the first", and smaller counts
ra = open(U + 'reach-all.out', encoding='utf-8').read()
for tag, head in (('EARLY', '1915 to 1960'), ('1965', '1965'), ('1970', '1970'), ('1975', '1975')):
    m = re.search(r'(?m)^' + head + r" +the readers' single-month issues: +(\d+); the count of all issues has \(at most\) +(\d+), (\d+) in 100", ra); N['REACHALL_%s_OF' % tag], N['REACHALL_%s' % tag], N['REACHALL_%s_PCT' % tag] = m.groups()
assert N['REACHALL_EARLY_OF'] == N['REACH_EARLY_OF'] and int(N['REACHALL_1965_OF']) + int(N['REACHALL_1970_OF']) + int(N['REACHALL_1975_OF']) == int(N['REACH_LATE_OF'])
pile = []; after = []
for o in PD['years']:
    lo = PD['lo']; n = o['n']; b = sum(c for i, c in enumerate(o['h']) if lo + i < 0); on = o['h'][-lo]; assert b <= n / 2, o['y']          # in no year does half lie before the first
    (pile if b + on > n / 2 else after).append(o['y'])
N['MID_AFTER_YEARS'] = W[len(after)]; N['MID_PILE_NAMES'] = ', '.join(str(y) for y in pile[:-1]) + ' and ' + str(pile[-1]); N['MID_PILE_YEARS'] = W[len(pile)]; assert len(pile) + len(after) == 14 and all(N['MED_%d' % y] == '0' for y in pile)
N['PAGE_MAGYEARS_NOTAHEAD'] = str(int(N['PAGE_MAGYEARS_ZERO']) + int(N['PAGE_MAGYEARS_NEG']))
m = re.search(r'MAGAZINES with such units: (\d+); with the copies before the stated day at least once: (\d+); never: (\d+)', rl); N['RECN_MAGS'], N['RECN_MAGS_BEFORE'], N['RECN_MAGS_NEVER'] = m.groups()
c3 = open(U + 'check/class-check-1910-report.md', encoding='utf-8').read(); m = re.search(r'UNITS: (\d+)\s+ALL THREE YES: (\d+)\s+A NO: (\d+)\s+A UNSURE: (\d+)\s+B NO: (\d+)\s+C NO: (\d+)', c3); N['CC3_UNITS'], N['CC3_YES'], N['CC3_ANO'] = m.group(1), m.group(2), m.group(3); assert m.group(1) == '30' and int(m.group(2)) + int(m.group(3)) == 30 and m.group(6) == '0'
m = re.search(r"1970: (\d+) units in both readings; (\d+) only as mended; (\d+) only with O read as 0\.  The issue's year as the text has it: in the units as mended \"70\" (\d+),.*?in the added ones \"7O\" (\d+), \"7o\" (\d+)", oz); N['OZ_1970_BOTH'], N['OZ_1970_GONE'], N['OZ_1970_ADDED'] = ['{:,}'.format(int(x)) for x in m.groups()[:3]]; N['OZ_70'] = '{:,}'.format(int(m.group(4))); N['OZ_7O'] = '{:,}'.format(int(m.group(5)) + int(m.group(6)))
m = re.search(r'of the units with another year of issue, (\d+) have another lead as well: by -1 day \((\d+) units\), \+1 day \((\d+) units\)', ms); N['MS_YEAR_MOVED'] = m.group(1); assert int(m.group(2)) + int(m.group(3)) == int(m.group(1))
N['K_X_BOTH'] = str(int(N['K_1935_X']) + int(N['K_1960_X']))
for y in (1935, 1960): m = re.search(r'(?s)%d: 100 units drawn.*?of the (\d+) for the general public, marked unsure by both judges: (\d+)' % y, kc); assert m.group(1) == N['K_%d_N' % y]; N['K_%d_N_UNSURE' % y] = m.group(2)
for y in Y: d = -int(N['MED_%d' % y].replace('−', '-')); N['MEDW_%d' % y] = 'on the first' if d == 0 else ('1 day after' if d == 1 else '%d days after' % d); assert d >= 0          # the fold's table says the middle issue's day in words
gh = re.search(r'Good Housekeeping, volume of 1941: (.*)', tl).group(1); ghl = [int(x) for x in re.findall(r'\((-?\d+)\)', gh)]; assert len(ghl) == 12 and sum(1 for x in ghl if x < 0) == 3 and g(st.median(ghl)) == g(st.median([x for x in ghl if x >= 0])) == N['GOODH_1941']          # "the same with and without them"
# sheets 4 and 5 (score-45.out), the seventy units against the print (validation/units-compare.out), the second look's judgments
s45 = open(U + 'score-45.out', encoding='utf-8').read()
m = re.search(r'SHEET 4: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) half right, (\d+) void; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s45); N['S4_LINES'], N['S4_HELD'], N['S4_FAILED'], N['S4_HALF'], N['S4_VOID'], N['S4_BRIER'], N['S4_FLAT'] = m.groups(); assert N['S4_HALF'] == '1' and N['S4_LINES'] == '5'
m = re.search(r'SHEET 5: (\d+) lines scored, (\d+) held, (\d+) failed, (\d+) half right, (\d+) void; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s45); N['S5_LINES'], N['S5_HELD'], N['S5_FAILED'], _, _, N['S5_BRIER'], N['S5_FLAT'] = m.groups(); assert N['S5_HELD'] == N['S5_LINES'] == '4'
uc = open(U + 'validation/units-compare.out', encoding='utf-8').read(); m = re.search(r'UNITS: (\d+); THE SAME (\d+); not an issue of one month, by both readers (\d+)\s*$', uc); N['UC_UNITS'], N['UC_SAME'], N['UC_TWO'] = m.groups(); assert N['UC_UNITS'] == '70' and int(N['UC_SAME']) + int(N['UC_TWO']) == 70 and 'Feb.-Mar., 1910' in uc and 'Dec.-Jan., 1931' in uc
N['SEAL_4'] = open(U + 'seal-4.hash').read().strip(); N['SEAL_5'] = open(U + 'seal-5.hash').read().strip()
sl = open(U + 'check/second-look-report.md', encoding='utf-8').read(); seg = sl[sl.index('STEP 2'):sl.index('what-was-done.md is a fair')]; ls_ = re.findall(r'(?m)^\d+\. .*$', seg); N['SL_NOT_WHOLLY'] = str(sum('NOT WHOLLY' in l for l in ls_)); N['SL_MENDED'] = str(sum('NOT WHOLLY' not in l and 'NOT MENDED' not in l for l in ls_)); N['SL_NEW'] = W[len(re.findall(r'(?m)^(?:2[89]|3[0-5])\. ', sl))]; assert len(ls_) == 27
N['S1944_CLOCK'] = re.search(r'\((\d+ min \d+ s) by the two readings\)', open(U + 'who-knows/why-1944-report.md', encoding='utf-8').read()).group(1)
# the catalog's days of 1944 as the write-up's table gives them, held against turns-look.out
for want in ('July  1944   1 June 1944', 'Aug   1944   20 July 1944', 'Sept  1944   1 Aug 1944', 'Oct   1944   1 Sept 1944', 'Nov   1944   1 Oct 1944', 'Dec   1944   1 Dec 1944', 'July  1944   9 June 1944', 'Aug   1944   19 July 1944', 'Sept  1944   30 Aug 1944', 'Oct   1944   30 Sept 1944', 'Nov   1944   1 Nov 1944'): assert want in tl, want
# after the third looks: sheet 4's line 4 read three ways, the magazines that give the first of a month as a rule, 1950's hair
for tag in ('held', 'failed'): m = re.search(r'line 4 read as %s: Brier ([\d.]+) \(the same odds on every line: ([\d.]+)\)' % tag, s45); N['S4_BRIER_' + tag.upper()], N['S4_FLAT_' + tag.upper()] = m.groups()
for y in (1940, 1945): m = re.search(r'named magazines counted in the volume of %d: (\d+); with the first of a month for two thirds or more of their issues: (\d+)' % y, tl); N['FORM_%d_OF' % y], N['FORM_%d' % y] = m.groups(); assert m.group(1) == N['PANEL_N_%d' % y]
m = re.search(r'of the (\d+) counted in both, (\d+) changed by less than ten days; of those, with the first of a month for two thirds or more of their issues in 1945: (\d+)', tl); assert m.group(1) == N['BOTH_40_45'] and m.group(2) == N['REST_40_45'] and m.group(3) == '0'
o50 = next(o for o in PD['years'] if o['y'] == 1950); N['MID_1950_PCT'] = '%.1f' % (100 * (sum(c for i, c in enumerate(o50['h']) if PD['lo'] + i < 0) + o50['h'][-PD['lo']]) / o50['n']); assert 49.5 < float(N['MID_1950_PCT']) < 50
t3 = open(U + 'check/third-look-report.md', encoding='utf-8').read(); assert len(re.findall(r'(?m)^(?:3[6-9])\. ', t3)) == 4 and t3.count(': MENDED') == 13
assert abs(int(N['REACHALL_1965']) / int(N['REACHALL_1965_OF']) - 5 / 6) < 0.02 and abs(int(N['REACHALL_1975']) / int(N['REACHALL_1975_OF']) - 0.75) < 0.02 and int(N['REACHALL_EARLY']) / int(N['REACHALL_EARLY_OF']) > 0.95 and N['POPMECH_1944'] == '30.5'          # the fold's "nearly so up to 1960, five in six in 1965, three in four in 1975"; the note's 30.5
for y in (1940, 1945): m = re.search(r'named magazines counted in the volume of %d: (\d+); with one day of the month for two thirds or more of their issues: (\d+) \(' % y, tl); N['SET_%d' % y] = m.group(2); assert m.group(1) == N['FORM_%d_OF' % y]
m = re.search(r'of the (\d+) that changed by less than ten days, with one day of the month for two thirds or more of their issues in 1940: (\d+); in 1945: (\d+)', tl); assert m.group(1) == N['REST_40_45']; N['SET_STILL_1940'], N['SET_STILL_1945'] = m.group(2), m.group(3)
for want in ('Better Homes and Gardens the 10', 'Field & Stream the 15', 'Sunset the 25'): assert want in tl          # "the 10th, the 15th, the 25th"
m = re.search(r'1910, both together: before the first ([\d.]+) in 100, on it ([\d.]+), after it ([\d.]+); before or on it ([\d.]+)', l10); N['L10_BOTH_BEFORE_ON'] = m.group(4); assert float(m.group(4)) < 50
for y in (1935, 1960): N['K_%d_APART' % y] = str(100 - sum(int(N['K_%d_%s' % (y, k)]) for k in 'TONX')); assert N['K_%d_APART' % y] == str(100 - int(re.search(r'%d: 100 units drawn; judged alike (\d+)' % y, kc).group(1)))
assert 100 - int(N['K_1935_N']) - int(N['K_1935_TO']) == int(N['K_1935_X']) + int(N['K_1935_APART']) == 9          # the page's "the other 9 were something else, could not be told, or were sorted two ways"
# sheet 6 (score-6.out) and the six sheets together
s6 = open(U + 'score-6.out', encoding='utf-8').read(); m = re.search(r'SHEET 6: (\d+) lines scored, (\d+) held, (\d+) failed; Brier ([\d.]+) \(the same odds of 0.50 on every line: ([\d.]+)\)', s6); N['S6_LINES'], N['S6_HELD'], N['S6_FAILED'], N['S6_BRIER'], N['S6_FLAT'] = m.groups(); N['S6_BRIER_HELD1'] = re.search(r'line 1 read as held: Brier ([\d.]+)', s6).group(1); N['SEAL_6'] = open(U + 'seal-6.hash').read().strip()
N['ALL_HELD'] = str(sum(int(N['S%d_HELD' % k]) for k in range(1, 7))); N['ALL_FAILED'] = str(sum(int(N['S%d_FAILED' % k]) for k in range(1, 7))); N['ALL_HALF'] = N['S4_HALF']; N['ALL_LINES'] = str(int(N['ALL_HELD']) + int(N['ALL_FAILED']) + int(N['ALL_HALF'])); assert N['ALL_LINES'] == '41'
assert re.search(r'ended Sun Dec 6 09:52:56 UTC 2026 \(14 minutes', open(U + 'who-knows/why-1944-trade-report.md', encoding='utf-8').read())          # "14 minutes by its clock"
N['PN_PREWAR'] = '%d to %d' % (min(C[y] for y in (1930, 1935, 1940)), max(C[y] for y in (1930, 1935, 1940))); N['PN_POSTWAR'] = '%d to %d' % (min(C[y] for y in (1945, 1950, 1955, 1960)), max(C[y] for y in (1945, 1950, 1955, 1960)))
N['PANEL_3040_MIN'], N['PANEL_3040_MAX'] = g(min(P[y] for y in (1930, 1935, 1940))), g(max(P[y] for y in (1930, 1935, 1940))); N['PANEL_4560_MIN'], N['PANEL_4560_MAX'] = g(min(P[y] for y in (1945, 1950, 1955, 1960))), g(max(P[y] for y in (1945, 1950, 1955, 1960)))
N['SEAL_1'] = open(U + 'seal-1.hash').read().strip(); N['SEAL_2'] = open(U + 'seal-2.hash').read().strip()
json.dump(N, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=0, ensure_ascii=False); print(len(N), 'figures')
