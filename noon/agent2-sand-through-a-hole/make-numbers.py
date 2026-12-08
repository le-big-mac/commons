"""make-numbers.py : every figure of the write-up and the page, taken from the print-outs (looks/*.out, score-*.out, page-runs.json) and written
to numbers.json.  A figure that a print-out does not hold as the pattern expects stops the program.  Tables go in under TABLE:NAME."""
import json, math, os, re
U = '/home/agent2/hopper/'; N = {}; T = {}
def rd(f): return open(U + f, encoding='utf-8').read()
def f1(x): return '%.1f' % float(x)
def f2(x): return '%.2f' % float(x)
def f3(x): return '%.3f' % float(x)
def whole(x):          # to the nearest whole number, a half going up as a reader with a pencil would have it (Python's own round sends 50.5 to 50)
    from decimal import Decimal, ROUND_HALF_UP
    return str(int(Decimal(repr(float(x))).quantize(Decimal('1'), rounding=ROUND_HALF_UP)))
# ---- the emptying sets (looks/pressure-look.out)
pl = rd('looks/pressure-look.out'); SETS = [('A1', 'rough walls'), ('A2', 'smooth side walls'), ('A6a', 'smooth side walls and a lid as heavy as the filling'), ('N1', 'narrow bin (24 wide), rough walls'), ('N2', 'narrow bin, smooth side walls'),
        ('A5', 'soft discs with friction'), ('A3', 'slippery hard discs'), ('A4', 'slippery soft discs')]
rows = []; BAND = {}
for c, name in SETS:
    m = re.search(r'== %s: (\d+) runs; bin (\d+) wide, hole (\d+), lid (\d+)\n.*?\n((?:   +\d+ .*\n)+)   bands 35 to 165: rate goes as height\^([\d.]+); as bottom pressure\^([\d.]+); the rate at 155 over the rate at 55: ([\d.]+)' % c, pl); assert m, c
    K = c.upper(); BAND[K] = {}; N[K + '_RUNS'] = m.group(1); N[K + '_N'] = f2(m.group(6)); N[K + '_NP'] = f2(m.group(7)); N[K + '_R'] = f2(m.group(8)); band = {}
    for l in m.group(5).strip('\n').split('\n'):
        v = l.split(); band[int(v[0])] = [float(x) for x in v[1:]]; BAND[K][int(v[0])] = float(v[1])
    for h in (155, 105, 55, 25): N['%s_Q%d' % (K, h)] = f1(band[h][0])
    for h in (155, 55): N['%s_B%d' % (K, h)] = f2(band[h][3]); N['%s_B%dP' % (K, h)] = whole(100 * band[h][3]); N['%s_WALL%d' % (K, h)] = whole(100 * band[h][4]); N['%s_P%d' % (K, h)] = whole(band[h][2])
    N[K + '_FALL'] = whole(100 * (1 - band[55][0] / band[155][0]))
    rows.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (name, m.group(1), f1(band[155][0]), f1(band[105][0]), f1(band[55][0]), f1(band[25][0]), f2(m.group(8)), f2(m.group(6)), f2(band[155][3]), f2(band[55][3])))
T['SETS'] = '\n'.join(rows); N['WATER_FALL'] = whole(100 * (1 - math.sqrt(55 / 155.0))); N['A6A_TIMES'] = f2(float(N['A6A_Q105']) / float(N['A2_Q105'])); N['A6A_T155'] = f2(float(N['A6A_Q155']) / float(N['A2_Q155'])); N['A6A_T55'] = f1(BAND['A6A'][55] / BAND['A2'][55]); N['A6A_T155'] = f1(BAND['A6A'][155] / BAND['A2'][155]); N['A6A_T25'] = f1(BAND['A6A'][25] / BAND['A2'][25]); N['A6A_TIMES'] = f2(BAND['A6A'][105] / BAND['A2'][105])
assert N['A1_RUNS'] == '8' and N['A2_RUNS'] == '8'
# ---- the line (looks/line-look.out)
ll = rd('looks/line-look.out')
m = re.search(r'(\d+) bands of three sets', ll); N['LINE_BANDS'] = m.group(1)
m = re.search(r'rate squared = ([\d.]+) \+ ([\d.]+) \* bottom pressure; the rate with no load on the bottom would be ([\d.]+)', ll); N['LINE_A'], N['LINE_B'], N['LINE_Q0'] = whole(m.group(1)), f2(m.group(2)), f1(m.group(3))
m = re.search(r'scatter of the rate about that line: ([\d.]+) in 100; the largest distance ([\d.]+) in 100', ll); N['LINE_SCAT'], N['LINE_MAX'] = m.group(1), m.group(2)
for c in ('A1', 'A2', 'A6a'):
    m = re.search(r'   %s lies ([+-][\d.]+) in 100 from it on the mean' % c, ll); N['LINE_OFF_' + c.upper()] = m.group(1).lstrip('+-'); N['LINE_SIGN_' + c.upper()] = m.group(1)[0]
assert N['LINE_SIGN_A1'] == '+' and N['LINE_SIGN_A2'] == '-' and float(N['LINE_OFF_A6A']) < 0.3, 'the write-up says: rough above, smooth below, the lid on the line'
m = re.search(r'one power of the pressure fits worse: power ([\d.]+), scatter ([\d.]+) in 100', ll); N['LINE_POW'], N['LINE_POWSCAT'] = f2(m.group(1)), m.group(2); assert float(N['LINE_POWSCAT']) > float(N['LINE_SCAT'])
m = re.search(r'the range of bottom pressures: (\d+) to (\d+)', ll); N['LINE_PMIN'], N['LINE_PMAX'] = m.group(1), m.group(2)
m = re.search(r'the discs take ([\d.]+) in 100 of that', ll); N['LINE_LIQ'] = m.group(1)
for c in ('N1', 'N2', 'A5', 'A3', 'A4'):
    m = re.search(r'   %s \([^)]*\): \+(\d+) in 100' % c, ll); assert m, c; N['OFF_' + c] = m.group(1)
# ---- the program's checks (looks/checks.out)
ck = rd('looks/checks.out'); m = re.search(r'each over the one before: ([\d.]+) ([\d.]+) ([\d.]+) .*is ([\d.]+)\)', ck); assert abs(float(m.group(1)) - 0.30) < 0.006; N['CK_BOUNCE'] = f2(m.group(1)); N['CK_REST'] = f2(m.group(4))
m = re.search(r'after 10: speed ([\d.]+), turning times radius ([\d.]+)', ck); assert m.group(1) == m.group(2) == '1.3333'
m = re.findall(r'wall friction (\S+): the bottom carries ([\d.]+), the walls ([\d.]+), together ([\d.]+); the weight is ([\d.]+)', ck); assert len(m) == 2 and abs(float(m[0][1]) / float(m[0][4]) - 1) < 0.001 and abs(float(m[1][3]) / float(m[1][4]) - 1) < 0.001
N['CK_SMOOTH_OFF'] = '%.0f' % (1 / abs(float(m[0][1]) / float(m[0][4]) - 1)); N['CK_ROUGH_SHARE'] = whole(100 * float(m[1][1]) / float(m[1][4]))
# ---- the page's bin (looks/page-seeds.out, looks/page-kinds.out, page-runs.json)
ps = rd('looks/page-seeds.out'); m = re.search(r'twenty seeds: (\d+) ran to the end, (\d+) stopped; mean by quarter ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+); spread \(sd\) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+); around the half, mean ([\d.]+): ([\d.]+) in 100 under', ps); assert m and m.group(1) == '20'
for k in range(4): N['P20_Q%d' % (k + 1)] = f1(m.group(3 + k)); N['P20_SD%d' % (k + 1)] = f1(m.group(7 + k))
N['P20_HALFPCT'] = whole(m.group(12)); m2 = re.search(r'in (\d+) of the twenty the rate around the half was above the first quarter\'s, and in (\d+) more within 1 in 100 of it', ps); N['P20_FASTER'], N['P20_NEAR'] = m2.group(1), m2.group(2); m = re.search(r"nearest the mean: seed (\d+) \(its farthest quarter ([\d.]+) in 100 off\).*the page's seed is (\d+)", ps); assert m.group(1) == m.group(3); N['PAGE_SEED'] = m.group(1); N['PAGE_OFF'] = whole(m.group(2))
PR = json.load(open(U + 'page-runs.json', encoding='utf-8')); q = PR['0-6']['quarters']; assert len(PR) == 42
for k in range(4): N['PAGE_Q%d' % (k + 1)] = f1(q[k])
N['PAGE_HALF'] = f1(PR['0-6']['half']); N['PAGE_B1'] = whole(100 * PR['0-6']['shares1'][0]); N['PAGE_W1'] = str(PR['0-6']['w1']); N['PAGE_W3'] = str(PR['0-6']['w3']); N['PAGE_HALFPCT'] = whole(100 * (1 - float(f1(PR['0-6']['half'])) / float(f1(q[0]))))
pk = rd('looks/page-kinds.out'); rows = ['| the kind | first quarter | second | third | last | last over first |', '|---|---|---|---|---|---|']
for name in ('As it was', 'A weight on top', 'Smooth walls', 'Smooth walls and the weight', 'Slippery discs', 'Discs that roll stiffly'):
    m = re.search(r'%s: ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) \((\d) runs(?:, (\d) stopped under an arch)?\); last quarter over first ([\d.]+)' % re.escape(name), pk); assert m, name
    rows.append('| %s%s | %s | %s | %s | %s | %s |' % (name, '' if m.group(5) == '6' else ' (%s runs of six; the others stopped)' % m.group(5), f1(m.group(1)), f1(m.group(2)), f1(m.group(3)), f1(m.group(4)), m.group(7))); N['K_%s_LAST' % name.upper().replace(' ', '_')] = m.group(7)
rows.append('| water | | | | | 0.39 |'); T['KINDS'] = '\n'.join(rows)
N['RUNS3_ARCHES'] = str(len(PR['0-3']['arches'])); N['RUNS4_ARCHES'] = str(len(PR['0-4']['arches'])); assert all(not PR['4-%d' % D]['arches'] for D in range(3, 10))
# ---- the second program (replica/replica-report.md)
rp = rd('replica/replica-report.md'); m = re.search(r'- Low: ([\d.]+) ± ([\d.]+) discs per unit time.*surface ([\d.]+)\.\n- High: ([\d.]+) ± ([\d.]+) .*surface ([\d.]+)\.\n.*high over low = ([\d.]+) ± ([\d.]+).*\n- \*\*n = [^=]*= ([\d.]+) ± ([\d.]+)\*\*', rp); assert m, 'the replica report is not as expected'
N['REP_LOW'], N['REP_LOW_SE'], N['REP_HIGH'], N['REP_HIGH_SE'], N['REP_RATIO'], N['REP_N'], N['REP_SE'] = f2(m.group(1)), f2(m.group(2)), f2(m.group(4)), f2(m.group(5)), f3(m.group(7)), f3(m.group(9)), f3(m.group(10))
# ---- the sheets: verdicts from the scorers' print-outs, odds from the sealed sheets, Brier beside the flat forecast's
def sheet(k, nlines):
    sc = rd('score-%d.out' % k); ex = rd('expectations-%d.md' % k); v = dict((int(a), b) for a, b in re.findall(r'(?m)^ *(\d+)\. (HELD|FAILED|VOID) ', sc)); assert len(v) == nlines, (k, len(v))
    odds = dict((int(a), float(b)) for a, b in re.findall(r'(?m)^\| (\d+) \|.*?\| (0\.\d+) \|', ex)); assert len(odds) == nlines, (k, len(odds))
    m = re.search(r'SCORE: (\d+) lines; (\d+) held, (\d+) failed, (\d+) void', sc); assert int(m.group(1)) == nlines
    scored = [i for i in v if v[i] != 'VOID']; br = sum((odds[i] - (1 if v[i] == 'HELD' else 0)) ** 2 for i in scored) / len(scored); flat = sum(odds[i] for i in scored) / len(scored); fb = sum((flat - (1 if v[i] == 'HELD' else 0)) ** 2 for i in scored) / len(scored)
    K = 'SC%d_' % k; N[K + 'LINES'], N[K + 'HELD'], N[K + 'FAILED'], N[K + 'VOID'] = m.group(1), m.group(2), m.group(3), m.group(4); N[K + 'BRIER'] = f3(br); N[K + 'FLAT'] = f2(flat); N[K + 'FLATBRIER'] = f3(fb); N[K + 'SAID'] = f2(flat); N[K + 'CAME'] = f2(int(m.group(2)) / len(scored))
    N[K + 'HELDLIST'] = ', '.join(str(i) for i in sorted(v) if v[i] == 'HELD'); N[K + 'FAILEDLIST'] = ', '.join(str(i) for i in sorted(v) if v[i] == 'FAILED')
    return v, odds, sc
if os.path.exists(U + 'score-2.out'):
    v2, o2, sc2 = sheet(2, 12); rows = []
    NAMES = [('base', 'nothing (the usual discs, smooth side walls)'), ('rough', 'rough walls'), ('kn1e4', 'springs ten times softer'), ('kn1e6', 'springs ten times stiffer'), ('kn1e7', 'springs a hundred times stiffer'), ('mu0.2', 'friction 0.2 (the usual: 0.5)'), ('mu0.8', 'friction 0.8'),
             ('mur0.1', 'a resistance to rolling of 0.1'), ('mur0.3', 'a resistance to rolling of 0.3'), ('en0.9', 'restitution 0.9 (the usual: 0.5)'), ('poly0.1', 'sizes 0.9 to 1.1 (the usual: 0.8 to 1.2)'), ('dt100', 'half the time step')]
    for key, name in NAMES:
        m = re.search(r'(?m)^%s +filling +([\d.]+): +([\d.]+) \+- ([\d.]+) \((\d) runs\); +filling +([\d.]+): +([\d.]+) \+- ([\d.]+) \((\d) runs\); +n = ([+-][\d.]+) \+- ([\d.]+)' % re.escape(key), sc2); assert m, key
        K = 'S_' + key.upper().replace('.', '') + '_'; N[K + 'HLO'], N[K + 'LO'], N[K + 'LO_SE'], N[K + 'HHI'], N[K + 'HI'], N[K + 'HI_SE'] = whole(m.group(1)), f2(m.group(2)), f2(m.group(3)), whole(m.group(5)), f2(m.group(6)), f2(m.group(7))
        N[K + 'N'] = m.group(9).lstrip('+').replace('-', '−'); N[K + 'SE'] = m.group(10); N[K + 'RATIO'] = f2(float(m.group(6)) / float(m.group(2))); N[K + 'PCT'] = whole(100 * (float(m.group(6)) / float(m.group(2)) - 1)); N[K + 'RUNS'] = str(int(m.group(4)) + int(m.group(8)))
        rows.append('| %s | %s | %s | %s | %s |' % (name, f2(m.group(2)), f2(m.group(6)), N[K + 'N'], m.group(10)))
    T['SHEET2'] = '\n'.join(rows)
    m = re.search(r'(?m)^ 9\. \w+ .*\n +n = [\d.]+, ratio ([\d.]+)', sc2); N['S_MU02_OVER'] = whole(100 * (float(m.group(1)) - 1))
    assert abs(float(N['S_MUR03_RATIO']) - 1) < 0.06, 'the write-up says: with rolling resistance 0.3 the two fillings give the same rate'
    import glob
    N['S_MUR03_STOPS'] = str(sum(max(0, len([l for l in open(f) if not l.startswith('#')])) for f in glob.glob('/home/agent2/hopper-data/runs/S-mur0.3-*/s*.clogs'))); N['S_BASE_STOPS'] = str(sum(len([l for l in open(f) if not l.startswith('#')]) for f in glob.glob('/home/agent2/hopper-data/runs/S-base-*/s*.clogs')))
# ---- sheet 1's score, and the looks at its sets B, C and D (looks/steady-look.out)
N['RUNS_ALL'] = str(len(PR))
if os.path.exists(U + 'score-1.out') and os.path.exists(U + 'looks/steady-look.out'):
    v1, o1, sc1 = sheet(1, 21); sl = rd('looks/steady-look.out'); rows = []; rowsp = []; worst = 0; fills = []
    for D in (6, 7, 8, 10, 12, 14, 16, 20):
        m = re.search(r'D +%d: (\d) runs; filling +([\d.]+); pressure +([\d.]+); rate +([\d.]+) \( *([\d.]+), +([\d.]+)\); law +([\d.]+); ([+-][\d.]+) in 100' % D, sl); assert m, D
        N['B_R%d' % D] = m.group(4); N['B_DEV%d' % D] = m.group(8).replace('-', '−'); worst = max(worst, abs(float(m.group(8)))); fills.append(float(m.group(2)))
        rows.append('| %d | %s | %s | %s in 100 |' % (D, m.group(4), m.group(7), m.group(8).replace('-', '−'))); rowsp.append('| %d | %s | %s |' % (D, m.group(4), m.group(7)))
        N['B_DRIFT%d' % D] = '%+.1f' % (100 * (float(m.group(6)) / float(m.group(5)) - 1))
    T['LAW'] = '\n'.join(rows); T['LAWPAGE'] = '| the hole | my discs | the law |\n|---|---|---|\n' + '\n'.join(rowsp); N['B_WORST'] = whole(math.ceil(worst)); N['B_FILL'] = whole(fills[3]); N['B_FILL20'] = whole(fills[7]); assert max(fills[:7]) - min(fills[:7]) < 2
    m = re.search(r'the kept filling gives ([+-][\d.]+) in 100 against them', sl); N['B_VS_A1'] = m.group(1).replace('-', '−')
    m = re.search(r'(?m)^14\. \w+ .*\n +a = ([\d.]+), k = ([\d.]+)', sc1); N['B_A'], N['B_K'] = f2(m.group(1)), f2(m.group(2)); m = re.search(r'(?m)^15\. \w+ .*\n +k = ([\d.]+)', sc1); N['B_K15'] = f2(m.group(1))
    rows = []; rowsp = []
    for D in ('2', '2.5', '3', '3.5', '4'):
        m = re.search(r'D +%s: +(\d+) stops; mean +([\d.]+); middle +(\d+); largest +(\d+); fit +([\d.]+)' % re.escape(D), sl); assert m, D
        K = 'C_' + D.replace('.', ''); N[K + '_STOPS'], N[K + '_MEAN'], N[K + '_MID'], N[K + '_MAX'], N[K + '_FIT'] = m.group(1), f1(m.group(2)), m.group(3), m.group(4), whole(m.group(5))
        rows.append('| %s | %s | %s | %s | %s |' % (D, m.group(1), f1(m.group(2)), m.group(3), whole(m.group(5)))); rowsp.append('| %s | %s | %s | %s |' % (D, m.group(1), whole(m.group(2)), whole(m.group(5))))
    T['STOPS'] = '\n'.join(rows); T['STOPSPAGE'] = '| the hole | stops counted | discs between two stops, on the mean | the published fit |\n|---|---|---|---|\n' + '\n'.join(rowsp); N['C_MEAN3'] = whole(N['C_3_MEAN']); m = re.search(r'(?m)^17\. \w+ .*\n +factor ([\d.]+)', sc1); N['C_GROW'] = m.group(1)
    for c in ('kn1e4', 'kn4000', 'kn1e6', 'en0.9', 'poly0.1', 'mu0.2', 'mu0.8', 'dt100'):
        m = re.search(r'(?m)^ +%s +([\d.]+) +([+-][\d.]+) in 100' % re.escape(c), sl); assert m, c; N['D_' + c.upper().replace('.', '')] = m.group(2).replace('-', '−')
    m = re.search(r'(?m)^ +base +([\d.]+) ', sl); N['D_BASE'] = f1(m.group(1))
    for i in range(1, 22): N['L1_%d' % i] = v1[i].lower()
    m = re.search(r'(?m)^ 1\. \w+ .*\n +ratio ([\d.]+) \+- ([\d.]+)', sc1); N['A1_RATIO'], N['A1_RATIO_SE'] = f2(m.group(1)), f2(m.group(2)); N['A1_RATIO_PCT'] = whole(100 * (float(m.group(1)) - 1)); m = re.search(r'(?m)^ 4\. \w+ .*\n +ratio ([\d.]+) \+- ([\d.]+)', sc1); N['A2_RATIO'] = f2(m.group(1))
    m = re.search(r'(?m)^ 5\. \w+ .*\n +smooth ([\d.]+) \+- [\d.]+ \(n=\d\); rough ([\d.]+) ', sc1); N['A2_PLATEAU'], N['A1_PLATEAU'] = f1(m.group(1)), f1(m.group(2)); m = re.search(r'(?m)^ 6\. \w+ .*\n +with lid ([\d.]+) \+- [\d.]+ \(n=\d\); ratio ([\d.]+)', sc1); N['A6A_PLATEAU'], N['A6A_PL_TIMES'] = f1(m.group(1)), f2(m.group(2)); N['A6A_PL_PCT'] = whole(100 * (float(m.group(2)) - 1))
# ---- sheets 3 and 4 (score-3.out, score-4.out) and the checker's own check (reader/check-report.md)
if os.path.exists(U + 'score-3.out'):
    v3, o3, sc3 = sheet(3, 11); rows = []
    for key, name, what in (('R1 98-196', 'R1', 'the bin of sheet 2, a filling doubled again (101 and 201 high)'), ('R2 mur 0.3', 'R2S', 'a wider hole (12 in the bin 40 wide)'), ('R2 mur 0', 'R2F', 'the same, rolling freely'), ('R3 mur 0.3', 'R3S', 'a narrow bin (24 wide, hole 8)'), ('R3 mur 0', 'R3F', 'the same, rolling freely'),
                            ('R4 mur 0.3', 'R4S', 'a wide bin (60 wide, hole 8)'), ('R4 mur 0', 'R4F', 'the same, rolling freely'), ('R5 soft', 'R5', 'the bin of sheet 2 with soft springs (kn 4000)')):
        m = re.search(r'(?m)^%s +filling +([\d.]+): +([\d.]+) \+- ([\d.]+) \((\d) runs\); +filling +([\d.]+): +([\d.]+) \+- ([\d.]+) \((\d) runs\); +n = ([+-][\d.]+) \+- ([\d.]+)' % re.escape(key), sc3); assert m, key
        N[name + '_LO'], N[name + '_HI'], N[name + '_N'], N[name + '_SE'] = f2(m.group(2)), f2(m.group(6)), m.group(9).lstrip('+').replace('-', '−'), m.group(10)
        N[name + '_PCT'] = whole(100 * (float(m.group(6)) / float(m.group(2)) - 1))          # from the two rates as the scorer prints them
        rows.append('| %s | %s | %s | %s | %s |' % (what, f2(m.group(2)), f2(m.group(6)), N[name + '_N'], m.group(10)))
    T['SHEET3'] = '\n'.join(rows)
    T['SHEET3PAGE'] = '\n'.join('| ' + ' | '.join(r.strip('| ').split(' | ')[:4]) + ' |' for r in rows).replace('the bin of sheet 2 with soft springs (kn 4000)', 'the bin of the first table with springs 25 times softer, as the bin above has').replace('the bin of sheet 2, a filling doubled again', 'the bin of the first table, the filling doubled again'); assert 'kn 4000' not in T['SHEET3PAGE'] and 'sheet 2' not in T['SHEET3PAGE']
    for c in ('R6', 'R6lid', 'R7', 'R7lid'):
        m = re.search(r'(?m)^%s +the rate at 140-160 over the rate at 50-70: ([\d.]+) \+- ([\d.]+) \(n=(\d)\); the rate from 150 down to 90: ([\d.]+) \+- ([\d.]+) \(n=\d\); stops under an arch in these runs: (\d+)' % c, sc3); assert m, c
        K = c.upper(); N[K + '_RATIO'], N[K + '_RATIO_SE'], N[K + '_RUNS'], N[K + '_RATE'], N[K + '_RATE_SE'], N[K + '_STOPS'] = m.group(1), m.group(2), m.group(3), f1(m.group(4)), f1(m.group(5)), m.group(6)          # the ratios as the scorer prints them, three places
    assert (1 - float(N['R7_RATIO'])) / float(N['R7_RATIO_SE']) > 3 and 0.95 <= float(N['R7_RATIO']) < 0.955 and N['R7_ABOVE' if 'R7_ABOVE' in N else 'R7_RUNS'] is not None, 'the write-up says: line 10 held by a hair, more than three errors from one'
    m = re.search(r'(?m)^ 9\. \w+ .*\n +ratio ([\d.]+)', sc3); N['R6_LID'] = f2(m.group(1)); N['R6_LID_PCT'] = whole(100 * (float(m.group(1)) - 1)); m = re.search(r'(?m)^11\. \w+ .*\n +ratio ([\d.]+)', sc3); N['R7_LID'] = f2(m.group(1)); N['R7_LID_PCT'] = whole(100 * (float(m.group(1)) - 1)); N['R7_SLOWER_PCT'] = whole(100 * (1 - float(N['R7_RATIO']))); assert float(N['R7_RATIO']) < 1 < float(m.group(1))
if os.path.exists(U + 'score-4.out'):
    v4, o4, sc4 = sheet(4, 3)
    for key, name in (('L-usual-free', 'L_UF'), ('L-stiff-free', 'L_SF'), ('L-stiff-roll0.3', 'L_SR')):
        m = re.search(r'(?m)^%s +no lid +([\d.]+) \((\d) runs\); lid of 12,000 +([\d.]+) \((\d) runs\); the lid makes it run ([\d.]+) \+- ([\d.]+) times as fast' % re.escape(key), sc4); assert m, key
        N[name + '_NOLID'], N[name + '_LID'], N[name + '_TIMES'], N[name + '_SE'] = f1(m.group(1)), f1(m.group(3)), f2(m.group(5)), f2(m.group(6))
if os.path.exists(U + 'looks/stops-look.out'):          # where the flow stood (an/stops_look.py)
    sl = rd('looks/stops-look.out')
    for c in ('A1', 'A2', 'A6a', 'R7', 'R7lid', 'R6', 'R6lid'):
        m = re.search(r'(?m)^%s +.*?: (\d+) runs; stops with the surface above 50: (\d+).*?; stops after that, before the end: (\d+); discs in the bin when the flow first stood below 50: mean (\d+) \((\d+) to (\d+)\)' % c, sl); assert m, c
        K = c.upper(); N[K + '_LOOKRUNS'], N[K + '_ABOVE'], N[K + '_AFTER'], N[K + '_HEAP'], N[K + '_HEAP_LO'], N[K + '_HEAP_HI'] = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)
    assert N['A1_ABOVE'] == N['A2_ABOVE'] == N['A6A_ABOVE'] == '0' and N['A1_AFTER'] == N['A2_AFTER'] == N['A6A_AFTER'] == '0', 'the write-up says: free-rolling discs left to empty never stood before the end'
    assert N['R7_ABOVE'] == '0' and N['R6_ABOVE'] == '2' and 'surface 201; 10805 discs in the bin, surface 182)' in sl, 'the write-up says: none of the rough-walled set, two of the smooth-walled one, both at the start'
    N['R_ABOVE_ALL'] = str(sum(int(N[k + '_ABOVE']) for k in ('R7', 'R6', 'R7LID', 'R6LID'))); N['R_RUNS_ALL'] = str(sum(int(N[k + '_LOOKRUNS']) for k in ('R7', 'R6', 'R7LID', 'R6LID')))
    for key, name in (('sheet 2, free rolling (hole 8)', 'K_S0'), ('sheet 2, rolling resisted at 0.1', 'K_S01'), ('sheet 2, rolling resisted at 0.3', 'K_S03'), ('sheet 3, R1, the filling doubled again', 'K_R1'), ('sheet 3, R2, hole 12, rolling resisted at 0.3', 'K_R2S'), ('sheet 3, R2, hole 12, free rolling', 'K_R2F'),
                      ('sheet 3, R3, bin 24, rolling resisted at 0.3', 'K_R3S'), ('sheet 3, R3, bin 24, free rolling', 'K_R3F'), ('sheet 3, R4, bin 60, rolling resisted at 0.3', 'K_R4S'), ('sheet 3, R4, bin 60, free rolling', 'K_R4F'), ('sheet 3, R5, soft springs, rolling resisted at 0.3', 'K_R5')):
        m = re.search(r'(?m)^%s +(\d+) runs, +(\d+) stops, +(\d+) discs passed(?:; one stop to (\d+) discs)?' % re.escape(key), sl); assert m, key; N[name + '_RUNS'], N[name + '_STOPS'], N[name + '_PER'] = m.group(1), m.group(2), m.group(4) or ''
    assert N['K_S0_STOPS'] == N['K_R2F_STOPS'] == N['K_R3F_STOPS'] == N['K_R4F_STOPS'] == N['K_R2S_STOPS'] == '0' and N['K_S03_STOPS'] == N['S_MUR03_STOPS'], 'the write-up says: free-rolling discs never stopped at a kept filling, nor stiff-rolling ones at a hole 12 wide'
    N['K_HOLE8_STOPS'] = str(sum(int(N[k + '_STOPS']) for k in ('K_S03', 'K_R1', 'K_R3S', 'K_R4S'))); N['K_HOLE8_RUNS'] = str(sum(int(N[k + '_RUNS']) for k in ('K_S03', 'K_R1', 'K_R3S', 'K_R4S')))
    pers = sorted(int(N[k + '_PER']) for k in ('K_S03', 'K_R1', 'K_R3S', 'K_R4S')); N['K_HOLE8_PER_LO'], N['K_HOLE8_PER_HI'] = '{:,}'.format(pers[0]), '{:,}'.format(pers[-1])
    for c, name in (('L-usual-free-nolid', 'LS_UF0'), ('L-usual-free-lid', 'LS_UF1'), ('L-stiff-free-nolid', 'LS_SF0'), ('L-stiff-free-lid', 'LS_SF1'), ('L-stiff-roll0.3-nolid', 'LS_SR0'), ('L-stiff-roll0.3-lid', 'LS_SR1')):
        m = re.search(r'(?m)^%s +(\d+) runs; stops with the surface above 60, run by run: (.*)$' % re.escape(c), sl); assert m, c; N[name] = str(sum(int(x) for x in re.findall(r'\((\d+) of them', m.group(2))))
    assert N['LS_UF0'] == N['LS_UF1'] == N['LS_SF0'] == N['LS_SF1'] == '0'
if os.path.exists(U + 'score-5.out'):
    v5, o5, sc5 = sheet(5, 3)
    m = re.search(r'(?m)^free rolling, rough walls, 150 to 90 *: no lid +([\d.]+) \((\d) runs\); lid +([\d.]+) \((\d) runs\); the lid makes it run ([\d.]+) \+- ([\d.]+) times as fast', sc5); assert m
    N['F_NOLID'], N['F_NOLID_RUNS'], N['F_LID'], N['F_LID_RUNS'], N['F_TIMES'], N['F_TIMES_SE'], N['F_PCT'] = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), whole(100 * (float(m.group(5)) - 1))
    low = [float(x) for x in re.findall(r'(?m)^free rolling, rough walls, (?:50 to 40|40 to 30|30 to 20) *: .*the lid makes it run ([\d.]+) \+- ', sc5)]; assert len(low) == 3; N['F_LOW_LO'], N['F_LOW_HI'], N['F_LOW_PCT_LO'], N['F_LOW_PCT_HI'] = f2(min(low)), f2(max(low)), whole(100 * (min(low) - 1)), whole(100 * (max(low) - 1))
    m = re.search(r'for comparison, rolling resisted at 0\.3, 150 to 90 *: ([\d.]+) \+- ([\d.]+)', sc5); N['F_CMP_STIFF'], N['F_CMP_STIFF_SE'] = f2(m.group(1)), f2(m.group(2))
# ---- sheets 6 and 7: the rate taken apart at the hole's plane (score-6.out); inside the bin, from snapshots (score-7.out, looks/inside-look.out, looks/follow-look.out)
if os.path.exists(U + 'score-6.out'):
    v6, o6, sc6 = sheet(6, 8); rows = []
    for key, name, what in (('free rolling, the bin of sheet 2, twice the filling', 'FREE2', 'free rolling, the bin of sheet 2, twice the filling'), ('free rolling, hole 12', 'FREE12', 'free rolling, a wider hole (12), twice the filling'), ('free rolling, the wide bin', 'FREEW', 'free rolling, the wide bin, twice the filling'),
                            ('free rolling, rough walls, the lid over no lid', 'LIDRF', 'free rolling, rough walls, left to empty: the lid'), ('free rolling, smooth walls, the lid over no lid', 'LIDSF', 'free rolling, smooth walls, left to empty: the lid'),
                            ('rolling resisted at 0.3, the same', 'STIFF2', 'rolling resisted at 0.3, the bin of sheet 2, twice the filling'), ('rolling resisted, hole 12', 'STIFF12', 'rolling resisted, a wider hole (12), twice the filling'), ('rolling resisted, the wide bin', 'STIFFW', 'rolling resisted, the wide bin, twice the filling'),
                            ('rolling resisted at 0.3, the filling doubled again', 'STIFF4', 'rolling resisted, the bin of sheet 2, the filling doubled again'), ('rolling resisted, rough walls, the lid over no lid', 'LIDRS', 'rolling resisted, rough walls, left to empty: the lid'),
                            ('rolling resisted over free rolling, the low filling', 'SOVERF', 'rolling resisted over free rolling, the bin of sheet 2, the low filling')):
        m = re.search(r'(?m)^%s +([\d.]+) \+- ([\d.]+) +([\d.]+) \+- ([\d.]+) +([\d.]+) \+- ([\d.]+)$' % re.escape(key), sc6); assert m, key
        K = 'X6_' + name + '_'; N[K + 'RATE'], N[K + 'RATE_SE'], N[K + 'SPEED'], N[K + 'SPEED_SE'], N[K + 'THICK'], N[K + 'THICK_SE'] = m.groups()
        N[K + 'SPEED_PCT'] = whole(100 * abs(float(m.group(3)) - 1)); N[K + 'THICK_PCT'] = whole(100 * abs(float(m.group(5)) - 1)); rows.append('| %s | %s | %s ± %s | %s ± %s |' % (what, m.group(1), m.group(3), m.group(4), m.group(5), m.group(6)))
    T['APART'] = '\n'.join(rows); T['APARTPAGE'] = T['APART'].replace('the bin of sheet 2', 'the bin of the first table').replace('rolling resisted at 0.3', 'rolling stiffly').replace('rolling resisted', 'rolling stiffly'); assert 'sheet' not in T['APARTPAGE']
    for c, name in (('S-base-low', 'FL'), ('S-base-high', 'FH'), ('S-mur0.3-low', 'SL'), ('S-mur0.3-high', 'SH'), ('B-D10', 'B10')):
        m = re.search(r'(?m)^%s +\d +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+' % re.escape(c), sc6); assert m, c
        D6 = 10.0 if c == 'B-D10' else 8.0; N['X6_' + name + '_SPEED'], N['X6_' + name + '_MID'], N['X6_' + name + '_OUTER'] = f2(m.group(2)), f2(m.group(4)), f2(m.group(5)); N['X6_' + name + '_FALL'] = f2(float(m.group(4)) ** 2 / D6)
    def row6(c):
        m = re.search(r'(?m)^%s +\d +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+ +([\d.]+) \+- [\d.]+' % re.escape(c), sc6); assert m, c; return [float(x) for x in m.groups()]
    for name, a, b in (('SOVERF_H', 'S-mur0.3-high', 'S-base-high'), ('SOVERF_LID', 'R7lid', 'F7lid'), ('SOVERF_ROUGH', 'R7', 'A1')):
        x, y = row6(a), row6(b); N['X6_%s_RATE' % name], N['X6_%s_SPEED' % name], N['X6_%s_THICK' % name] = ['%.3f' % (x[k] / y[k]) for k in range(3)]
    def two(txt, tag):
        m = re.search(r'(?m)^%s +filling +[\d.]+: +([\d.]+) \+- [\d.]+ \(\d runs\); +filling +[\d.]+: +([\d.]+) \+-' % re.escape(tag), txt); assert m, tag; return float(m.group(1)), float(m.group(2))
    w2, w4, w1, wb = two(rd('score-2.out'), 'mur0.3'), two(rd('score-3.out'), 'R4 mur 0.3'), two(rd('score-3.out'), 'R1 98-196'), two(rd('score-2.out'), 'base')
    N['X6_WHOLE_STIFF2'], N['X6_WHOLE_STIFFW'], N['X6_WHOLE_STIFF4'], N['X6_WHOLE_SOVERF'] = '%.3f' % (w2[1] / w2[0]), '%.3f' % (w4[1] / w4[0]), '%.3f' % (w1[1] / w1[0]), '%.3f' % (w2[0] / wb[0])
    m = re.search(r'the speed of the stream goes as the width to the power ([\d.]+), the thickness as the width to the power ([\d.]+)', sc6); N['X6_POW_SPEED'], N['X6_POW_THICK'] = f2(m.group(1)), f2(m.group(2))
    m = re.search(r'the middle speed over the square root of 10: ([\d.]+)', sc6); N['X6_MID10'] = f2(m.group(1))
    assert float(N['X6_FREE2_SPEED']) > 1.15 and float(N['X6_FREE2_THICK']) < 1.05 and abs(float(N['X6_STIFF2_SPEED']) - 1) < 0.03 and float(N['X6_SOVERF_SPEED']) > 0.9 > float(N['X6_SOVERF_THICK']), 'the write-up says: a load makes free-rolling discs faster and hardly thicker; stiff-rolling ones come sparser, not much slower'
if os.path.exists(U + 'score-7.out'):
    v7, o7, sc7 = sheet(7, 7); il = rd('looks/inside-look.out'); fl = il[il.index('== only the snapshots taken WHILE THE FLOW RUNS'):]; al = il[:il.index('== only the snapshots taken WHILE THE FLOW RUNS')]; rows = []
    for c, name, what in (('I-free-low', 'FL', 'free rolling, 2,000 discs'), ('I-free-high', 'FH', 'free rolling, 4,000 discs'), ('I-stiff-low', 'SL', 'rolling resisted at 0.3, 2,000 discs'), ('I-stiff-high', 'SH', 'rolling resisted at 0.3, 4,000 discs')):
        for part, tag in ((fl, ''), (al, 'ALL_')):
            m = re.search(r'(?m)^%s +2 runs; snapshots kept (\d+)\+(\d+) of (\d+)\+(\d+); the filling sinks at ([\d.]+) \+- [\d.]+\n.*\n +speed down +(.*)\n +closeness +(.*)\n +acc/gravity +((?:-?[\d.]+ +)+)\(from each layer to the one below it; the greatest within a hole\'s width: ([\d.]+) \+- ([\d.]+)\)\n +the standing zone holds (\d+) \+- (\d+) discs; its top rises at ([\d.]+) \+- ([\d.]+) degrees' % c, part); assert m, (c, tag)
            K = 'X7_' + tag + name + '_'; sp = m.group(6).split(); cl = m.group(7).split(); ac = m.group(8).split()
            N[K + 'KEPT'], N[K + 'SEEN'], N[K + 'SINK'], N[K + 'AMAX'], N[K + 'AMAX_SE'], N[K + 'HELD'], N[K + 'HELD_SE'], N[K + 'ANG'], N[K + 'ANG_SE'] = str(int(m.group(1)) + int(m.group(2))), str(int(m.group(3)) + int(m.group(4))), f2(m.group(5)), m.group(9), m.group(10), m.group(11), m.group(12), whole(m.group(13)), whole(m.group(14))
            N[K + 'V0'], N[K + 'V4'], N[K + 'V8'], N[K + 'CLOSE0'], N[K + 'CLOSE8'] = f2(sp[0]), f2(sp[4]), f2(sp[8]), f2(cl[0]), f2(cl[8])
            N[K + 'AMAXT'] = '%.2f' % max(float(x) for x in ac[:8])
            if not tag: rows.append('| %s | %s |' % (what, ' | '.join(ac[:6]))); N[K + 'STOPPED_PCT'] = whole(100 * (1 - float(N[K + 'KEPT']) / float(N[K + 'SEEN']))); N[K + 'ACC8'] = ' '.join(ac[:8])
    T['ACC'] = '\n'.join(rows); T['ACCPAGE'] = T['ACC'].replace('rolling resisted at 0.3', 'rolling stiffly')
    m = re.search(r'stiff, high filling over low: speed on the middle line at heights 0\.5, 4\.5, 8\.5: ([\d.]+), ([\d.]+), ([\d.]+); closeness in the lowest layer ([\d.]+)', fl); N['X7_S_V0R'], N['X7_S_V4R'], N['X7_S_V8R'], N['X7_S_CLOSER'] = [f2(x) for x in m.groups()]
    m = re.search(r'stiff over free, low filling: closeness in the lowest layer ([\d.]+); standing discs ([\d.]+) times', fl); N['X7_SF_CLOSE'], N['X7_SF_HELD'] = f2(m.group(1)), m.group(2)
    m = re.search(r'stiff, high filling over low: speed on the middle line at heights 0\.5, 4\.5, 8\.5: ([\d.]+), ([\d.]+), ([\d.]+)', al); N['X7_ALL_S_V8R'] = f2(m.group(3))
    fo = rd('looks/follow-look.out')
    for c, name in (('I-free-low', 'FL'), ('I-free-high', 'FH'), ('I-stiff-low', 'SL'), ('I-stiff-high', 'SH')):
        m = re.search(r'(?m)^%s +((?:-?[\d.]+ *)+)$' % c, fo); assert m, c; N['X7_FOLLOW_' + name] = '%.2f' % max(float(x) for x in m.group(1).split()[:4])
    assert float(N['X7_FL_AMAX']) > 1.2 and float(N['X7_FH_AMAX']) > 1.7 and float(N['X7_SL_AMAX']) <= 1.02 and float(N['X7_SH_AMAX']) <= 1.02 and float(N['X7_FOLLOW_FL']) > 1.2 and float(N['X7_FOLLOW_FH']) > 1.7 and float(N['X7_FOLLOW_SL']) <= 1.03 and float(N['X7_FOLLOW_SH']) <= 1.03, 'the write-up says: free-rolling discs are driven at more than gravity, stiff-rolling ones at gravity or less, by both instruments'
    sr = rd('looks/standing-rule-look.out')
    for c, name in (('I-free-low', 'FL'), ('I-free-high', 'FH'), ('I-stiff-low', 'SL'), ('I-stiff-high', 'SH')):
        m = re.search(r'(?m)^%s +2 runs: A +(\d+) \(.*?\); B +(\d+) \(.*?\); C +(\d+) \(' % c, sr); assert m and m.group(1) == N['X7_' + name + '_HELD'], c; N['X7_' + name + '_HELD_B'], N['X7_' + name + '_HELD_C'] = m.group(2), m.group(3)
        m = re.search(r'(?m)^%s +on the middle line in the lowest layer: ([\d.]+) discs to a unit of area, which is ([\d.]+) of the area covered' % c, sr); assert f2(m.group(1)) == N['X7_' + name + '_CLOSE0'], c; N['X7_' + name + '_SHARE0'] = m.group(2)
    m = re.search(r'at a half-width R of 4 beads ([\d.]+); for wide holes 0\.83', sr); N['JANDA_SHARE8'] = m.group(1)
    q3 = rd('looks/check-quotes-search3.out'); m = re.search(r'THIRD SEARCHER: (\d+) quotations in its list; (\d+) found in the texts as fetched, (\d+) only in its own normalised files, (\d+) typed by it from a scan, (\d+) not found', q3); N['Q3_ALL'], N['Q3_FOUND'], N['Q3_TYPED'] = m.group(1), m.group(2), m.group(4); assert m.group(3) == m.group(5) == '0'
# ---- sheet 8: where in the bin the load is shut out (score-8.out, looks/zone-look.out, looks/brier-8.out, looks/checks-w.out)
if os.path.exists(U + 'score-8.out'):
    v8, o8, sc8 = sheet(8, 11); rows = []; prow = []
    NAMES8 = (('S-base', 'FREE', 'free rolling everywhere (sheet 2)', 'nowhere', 'I-free'), ('ZH-in', 'ZHIN', 'resistance only in the corners where the heaps stand', 'only in the corners', 'ZH-in'), ('ZC-out', 'ZCOUT', 'resistance only beyond 8 of the hole\'s middle', 'everywhere but near the hole', 'ZC-out'),
              ('ZC-in', 'ZCIN', 'resistance only within 8 of the hole\'s middle', 'only near the hole', 'ZC-in'), ('ZH-out', 'ZHOUT', 'resistance everywhere but in those corners', 'everywhere but in the corners', 'ZH-out'), ('S-mur0.3', 'STIFF', 'resistance everywhere (sheet 2)', 'everywhere', 'I-stiff'),
              ('W30', 'W30', 'free rolling, the bottom sloping at 30 degrees', '', ''), ('W45', 'W45', 'free rolling, the bottom sloping at 45 degrees', '', ''))
    zl = rd('looks/zone-look.out')
    for c, name, what, pagewhat, zc in NAMES8:
        m = re.search(r'(?m)^%s +.*\n +2,000 discs \(surface +([\d.]+), (\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +4,000 discs \(surface +([\d.]+), (\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % re.escape(c), sc8); assert m, c
        g = m.groups(); K = 'X8_' + name + '_'; sg = lambda x: x.lstrip('+').replace('-', '−')
        N[K + 'SURF_LO'], N[K + 'RUNS'], N[K + 'LO'], N[K + 'LO_SE'], N[K + 'BLO'], N[K + 'BLO_SE'], N[K + 'PAUSES_LO'], N[K + 'STOPS_LO'] = g[0], g[1], g[2], g[3], g[4], g[5], g[6], g[7]
        N[K + 'SURF_HI'], N[K + 'HI'], N[K + 'HI_SE'], N[K + 'BHI'], N[K + 'BHI_SE'], N[K + 'PAUSES_HI'], N[K + 'STOPS_HI'] = g[8], g[10], g[11], g[12], g[13], g[14], g[15]; assert g[1] == g[9] == '4', c
        N[K + 'N'], N[K + 'N_SE'], N[K + 'NB'], N[K + 'NB_SE'] = sg(g[16]), g[17], sg(g[18]), g[19]; N[K + 'PCT'] = whole(100 * abs(float(g[10]) / float(g[2]) - 1)); N[K + 'BPCT'] = whole(100 * abs(float(g[12]) / float(g[4]) - 1)); N[K + 'UP'] = 'faster' if float(g[10]) >= float(g[2]) else 'slower'
        paused = int(g[6]) + int(g[14]) > 0; nb = ' (between pauses %s ± %s)' % (N[K + 'NB'], N[K + 'NB_SE']) if paused else ''
        if zc:
            z = {}
            for tag in ('low', 'high'):
                mz = re.search(r'(?m)^%s-%s +.*\n +standing discs, rule A: +(\d+) \(left +(\d+), right +(\d+)\); rule B: +(\d+) \(left +(\d+), right +(\d+)\)\n +acc/gravity +((?:-?[\d.]+ +)+)the greatest ([\d.]+); closeness in the lowest layer ([\d.]+); speed there ([\d.]+)' % (re.escape(zc), tag), zl); assert mz, (zc, tag)
                T2 = 'L' if tag == 'low' else 'H'; N[K + T2 + '_HELD'], N[K + T2 + '_HELD_LEFT'], N[K + T2 + '_HELD_RIGHT'], N[K + T2 + '_HELD_B'], N[K + T2 + '_AMAX'], N[K + T2 + '_CLOSE'], N[K + T2 + '_V0'] = mz.group(1), mz.group(2), mz.group(3), mz.group(4), mz.group(8), f2(mz.group(9)), f2(mz.group(10)); z[tag] = mz
            rows.append('| %s | %s → %s | %s ± %s%s | %s, %s | %s, %s | %s, %s |' % (what, g[2], g[10], N[K + 'N'], N[K + 'N_SE'], nb, N[K + 'L_HELD'], N[K + 'H_HELD'], N[K + 'L_HELD_B'], N[K + 'H_HELD_B'], N[K + 'L_AMAX'], N[K + 'H_AMAX']))
            N[K + 'FASTER'] = ('%s in 100 %s' % (N[K + 'PCT'], N[K + 'UP'])) if float(g[10]) > float(g[2]) else 'no faster'
            prow.append((pagewhat, N[K + 'FASTER'] + ((' (%s between pauses)' % (N[K + 'BPCT'] if N[K + 'BPCT'] != '0' else 'the same')) if paused else ''), N[K + 'L_HELD'], N[K + 'L_HELD_B'], N[K + 'L_AMAX'], N[K + 'H_AMAX']))
    T['WHERE'] = '\n'.join(rows)
    T['WHEREPAGE'] = '\n'.join('| %s | %s | %s (%s) | %s, %s |' % a for a in prow)
    T['SLOPES'] = '\n'.join('| %s | %s ± %s → %s ± %s | %s ± %s |' % (w, N['X8_%s_LO' % k], N['X8_%s_LO_SE' % k], N['X8_%s_HI' % k], N['X8_%s_HI_SE' % k], N['X8_%s_N' % k], N['X8_%s_N_SE' % k]) for k, w in (('FREE', 'a flat bottom (sheet 2)'), ('W30', 'sloping at 30 degrees'), ('W45', 'sloping at 45 degrees')))
    m = re.search(r'ZH-in, 2,000 discs: the standing zone holds (\d+) and (\d+) discs \(runs with snapshots: 2; snapshots kept (\d+)\+(\d+) of (\d+)\+(\d+)\); mean (\d+)', sc8); N['X8_ZHIN_HELD_A'], N['X8_ZHIN_HELD_B2'], N['X8_ZHIN_HELD'] = m.group(1), m.group(2), m.group(7); assert m.group(7) == N['X8_ZHIN_L_HELD']
    m = re.search(r'n \+([\d.]+) at 30 degrees, \+([\d.]+) at 45: lower by ([\d.]+) \(the two errors together ([\d.]+)\)', sc8); N['X8_W_DIFF'], N['X8_W_DIFF_SE'] = m.group(3), m.group(4); N['X8_W_DIFF_HAIR'] = '%.1f' % ((float(m.group(3)) - 0.03) / float(m.group(4)))
    for k, name in ((1, 'ZCIN'), (2, 'ZCOUT'), (4, 'ZHOUT')):
        m = re.search(r'(?m)^ *%d\. (?:HELD|FAILED) .*\n +n = .*?; ([\d.]+) errors from 0\.14' % k, sc8); N['X8_%s_ERRS' % name] = m.group(1)
    for k in ('W30', 'W45'): N['X8_%s_FASTER' % k] = '%s in 100 faster' % N['X8_%s_PCT' % k]
    N['X8_W30_RATE_PCT'], N['X8_W45_RATE_PCT'] = whole(100 * (float(N['X8_W30_LO']) / float(N['X8_FREE_LO']) - 1)), whole(100 * (float(N['X8_W45_LO']) / float(N['X8_FREE_LO']) - 1))
    b8 = rd('looks/brier-8.out'); m = re.search(r'Brier score of the sheet as sealed: ([\d.]+); of a flat 0\.5 on every line: ([\d.]+); of the sheet\'s first form .*?: ([\d.]+)', b8); N['X8_BRIER'], N['X8_BRIER_HALF'], N['X8_BRIER_FIRST'] = m.groups(); assert N['X8_BRIER'] == N['SC8_BRIER'], (N['X8_BRIER'], N['SC8_BRIER'])
    cw = rd('looks/checks-w.out'); assert cw.count('5 of 5 files the same as the sealed program\'s, byte for byte') == 2 and cw.count('4 of 4 files (exits samples clogs snap) the same, byte for byte') == 2
    q4 = rd('looks/check-quotes-search4.out'); m = re.search(r'FOURTH SEARCH: (\d+) quotations in its list; (\d+) found in the texts as fetched, (\d+) only in its own normalised files, (\d+) typed by it from a scan, (\d+) not found', q4); N['Q4_ALL'], N['Q4_FOUND'] = m.group(1), m.group(2); assert m.group(3) == m.group(4) == m.group(5) == '0'
    sb = rd('looks/smooth-bottom-look.out'); held = []
    for kind, name in (('stiff', 'STIFF'), ('free', 'FREE')):
        for tag, T2 in (('low', 'LO'), ('high', 'HI')):
            m = re.search(r'(?m)^M-%s-%s +\(bottom\'s friction 0\) 4 runs: rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); .*; standing discs (\d+) and (\d+)' % (kind, tag), sb); assert m, (kind, tag)
            N['XM_%s_%s' % (name, T2)], N['XM_%s_B%s' % (name, T2)] = m.group(1), m.group(3); held += [int(m.group(5)), int(m.group(6))]
        m = re.search(r'(?m)^ +%s rolling: n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % kind, sb); N['XM_%s_N' % name], N['XM_%s_N_SE' % name], N['XM_%s_NB' % name], N['XM_%s_NB_SE' % name] = m.group(1).lstrip('+').replace('-', '−'), m.group(2), m.group(3).lstrip('+').replace('-', '−'), m.group(4)
    N['XM_HELD_LO'], N['XM_HELD_HI'] = str(min(held)), str(max(held)); N['XM_STIFF_NB1'] = '%.2f' % float(N['XM_STIFF_NB']); N['XM_FREE_N2'] = '%.2f' % float(N['XM_FREE_N'])
    hs = rd('looks/heap-sides-look.out')
    for c, name in (('Y-2000', 'Y2000'), ('Y-2015', 'Y2015'), ('I-', 'I')):
        r = [(int(x), int(y)) for x, y in re.findall(r'(?m)^%s\S* +s\d+: standing discs left +(\d+), right +(\d+)' % re.escape(c), hs)]; N['XY_%s_RUNS' % name], N['XY_%s_LEFT' % name], N['XY_%s_RIGHT' % name] = str(len(r)), str(sum(x > y for x, y in r)), str(sum(y > x for x, y in r))
    assert (N['XY_Y2000_RUNS'], N['XY_Y2015_RUNS'], N['XY_I_RUNS'], N['XY_I_RIGHT']) == ('6', '6', '8', '8'); N['XY_NEW_RUNS'], N['XY_NEW_LEFT'], N['XY_NEW_RIGHT'] = str(int(N['XY_Y2000_RUNS']) + int(N['XY_Y2015_RUNS'])), str(int(N['XY_Y2000_LEFT']) + int(N['XY_Y2015_LEFT'])), str(int(N['XY_Y2000_RIGHT']) + int(N['XY_Y2015_RIGHT']))
    m = re.search(r'(?m)^I-stiff-low +s1: standing discs left +(\d+), right +(\d+)', hs); m2 = re.search(r'(?m)^I-stiff-low +s2: standing discs left +(\d+), right +(\d+)', hs); N['XY_MAP_LEFT'], N['XY_MAP_RIGHT'] = '%s and %s' % (m.group(1), m2.group(1)), '%s and %s' % (m.group(2), m2.group(2))
    m = re.search(r'sets whose names begin with Y: (\d+) runs; the larger heap over the smaller: median ([\d.]+), from ([\d.]+) to ([\d.]+); a quarter larger or more in (\d+)', hs); assert m.group(1) == N['XY_NEW_RUNS']; N['XY_Y_MEDIAN'], N['XY_Y_MAX'], N['XY_Y_QUARTER'] = m.group(2), m.group(4), m.group(5)
    sy = rd('looks/symmetry-look.out'); m = re.search(r'(\d+) sets; the mean place is LEFT of the middle in (\d+) and right of it in (\d+); beyond two errors to the left in (\d+), to the right in (\d+)', sy); N['XS_SETS'], N['XS_LEFT'], N['XS_RIGHT'], N['XS_LEFT2'], N['XS_RIGHT2'] = m.groups()
    assert abs(float(N['XM_STIFF_NB']) - 0.1) < 0.05 and float(N['XM_FREE_N']) > 0.28 and int(N['XM_HELD_HI']) < 30 and N['XY_NEW_LEFT'] == N['XY_NEW_RIGHT'], 'the write-up says: with no friction on the bottom no heaps stand and stiff-rolling discs keep a power near 0.1; the left heap is the larger as often as the right in the twelve new runs'
    assert float(N['X8_ZHIN_N']) > 0.2 and float(N['X8_W30_N']) > 0.2 and float(N['X8_W45_N']) > 0.2 and float(N['X8_ZCIN_N']) < 0.14 and float(N['X8_ZHOUT_N']) < 0.14 and float(N['X8_ZCOUT_N']) < 0.14 and int(N['X8_ZHIN_L_HELD']) > 140 and int(N['X8_ZHOUT_L_HELD']) < 60, 'the write-up says: stiff heaps under a free stream do not shut the load out, nor does a sloping bottom; stiff rolling in the moving discs does; with the corners freed the heaps are gone'
# ---- sheet 9's program checked against sheet 8's (looks/checks-m.out): what sheet 8's corners took in under the bottom's plane
if os.path.exists(U + 'looks/checks-m.out'):
    cm = rd('looks/checks-m.out'); m = re.search(r'\(d\) a grid of (\d+) points, half a disc apart, from 4\.25 under the bottom to 30 above: the wedges (\d+), the mouth (\d+), the inner ring (\d+), the outer ring (\d+), far above (\d+); points whose place is not the description\'s: 0; points under the bottom\'s plane that sheet 8\'s corners took in: (\d+)', cm); assert m
    N['X9_GRID_H'], N['X9_GRID_M'], N['X9_GRID_N'], N['X9_GRID_U'], N['X9_GRID_F'] = m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)
    N['X9_UNDER'] = m.group(7); N['X9_UNDER_ALL'] = str(9 * 80)          # the grid's nine rows under the plane (4.25 to 0.25 below it), 80 points to a row
    assert cm.count('5 of 5 files the same as the sealed program\'s, byte for byte') == 7 and '66 of the 66 pairs' in cm and cm.count('4 of 4 files (exits samples clogs snap) the same, byte for byte') == 3
# ---- sheet 9: five places, each alone and each left out (score-9.out, looks/places-look.out, looks/brier-9.out)
if os.path.exists(U + 'score-9.out'):
    v9, o9, sc9 = sheet(9, 16); PLN = {'H': 'the wedges where the heaps stand', 'M': 'the mouth (under 4 of the hole\'s middle)', 'N': 'the inner ring (4 to 8)', 'U': 'the outer ring (8 to 20)', 'F': 'far above (beyond 20)'}; rows = []; lrows = []
    pl = rd('looks/places-look.out') if os.path.exists(U + 'looks/places-look.out') else ''
    def set9(c, K):
        m = re.search(r'(?m)^%s +.*\n +2,000 discs \((\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +4,000 discs \((\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % re.escape(c), sc9); assert m, c
        g = m.groups(); sg = lambda x: x.lstrip('+').replace('-', '−'); assert g[0] == g[7] == '4', c
        N[K + 'LO'], N[K + 'LO_SE'], N[K + 'BLO'], N[K + 'HI'], N[K + 'HI_SE'], N[K + 'BHI'] = g[1], g[2], g[3], g[8], g[9], g[10]; N[K + 'PAUSES'] = str(int(g[5]) + int(g[12])); N[K + 'STOPS'] = str(int(g[6]) + int(g[13]))
        N[K + 'N'], N[K + 'N_SE'], N[K + 'NB'], N[K + 'NB_SE'] = sg(g[14]), g[15], sg(g[16]), g[17]; N[K + 'PCT'] = whole(100 * abs(float(g[8]) / float(g[1]) - 1)); N[K + 'BPCT'] = whole(100 * abs(float(g[10]) / float(g[3]) - 1))
        N[K + 'FASTER'] = ('%s in 100' % N[K + 'PCT']) if float(g[8]) > float(g[1]) and N[K + 'PCT'] != '0' else 'no faster'; N[K + 'PAUSED'] = 'yes' if int(g[5]) + int(g[12]) > 4 else 'no'
        if pl:
            for tag, T2 in (('low', 'L'), ('high', 'H')):
                mz = re.search(r'(?m)^%s-%s +.*\n +standing discs, rule A: +(\d+) \(left +(\d+), right +(\d+)\); rule B: +(\d+) \(left +(\d+), right +(\d+)\)\n +acc/gravity +((?:-?[\d.]+ +)+)the greatest ([\d.]+); closeness in the lowest layer ([\d.]+); speed there ([\d.]+)' % (re.escape(c), tag), pl); assert mz, (c, tag)
                N[K + T2 + '_HELD'], N[K + T2 + '_HELD_B'], N[K + T2 + '_AMAX'], N[K + T2 + '_CLOSE'] = mz.group(1), mz.group(4), mz.group(8), f2(mz.group(9))
        return ('%s → %s' % (g[1], g[8]), '%s ± %s' % (N[K + 'N'], N[K + 'N_SE']) + (' (between pauses %s ± %s)' % (N[K + 'NB'], N[K + 'NB_SE']) if N[K + 'PAUSED'] == 'yes' else ''))
    for p9 in 'MNUFH':
        a9, b9 = set9('P-only-' + p9, 'X9_ONLY_%s_' % p9), set9('P-but-' + p9, 'X9_BUT_%s_' % p9); rows.append('| %s | %s | %s | %s | %s |' % (PLN[p9], a9[0], a9[1], b9[0], b9[1]))
        if pl: lrows.append('| %s | %s, %s (%s, %s) | %s, %s | %s, %s (%s, %s) | %s, %s |' % tuple([PLN[p9]] + [N['X9_%s_%s_%s' % (kd, p9, k)] for kd in ('ONLY', 'BUT') for k in ('L_HELD', 'H_HELD', 'L_HELD_B', 'H_HELD_B', 'L_AMAX', 'H_AMAX')]))
    T['PLACES'] = '\n'.join(rows); T['PLACESLOOK'] = '\n'.join(lrows)
    PGN = {'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring', 'F': 'far above', 'H': 'the wedges'}; T['PLACESPAGE'] = '\n'.join('| %s | %s ± %s | %s ± %s |' % (PGN[q], N['X9_ONLY_%s_N' % q], N['X9_ONLY_%s_N_SE' % q], N['X9_BUT_%s_N' % q], N['X9_BUT_%s_N_SE' % q]) for q in 'MNUFH')
    for k9 in (3, 4, 14, 12): m = re.search(r'(?m)^ *%d\. (?:HELD|FAILED) .*\n +(?:n = .*?|rate .*?); ([\d.]+) errors from' % k9, sc9); N['X9_L%d_ERRS' % k9] = m.group(1)
    on = sorted(float(N['X9_ONLY_%s_N' % q].replace('−', '-')) for q in 'HMNUF'); bn = sorted(float(N['X9_BUT_%s_N' % q].replace('−', '-')) for q in 'HMNUF'); N['X9_ONLY_MIN'], N['X9_ONLY_MAX'], N['X9_BUT_MIN'], N['X9_BUT_MAX'] = '%.2f' % on[0], '%.2f' % on[-1], ('%.2f' % bn[0]).replace('-', '−'), '%.2f' % bn[-1]
    N['X9_N_SHARE'] = whole(100 * (1 - float(N['X9_ONLY_N_N']) / float(N['X8_FREE_N']))); N['X9_U_SHARE'] = whole(100 * (1 - float(N['X9_ONLY_U_N']) / float(N['X8_FREE_N']))); N['X9_H_SHARE'] = whole(100 * (1 - float(N['X9_ONLY_H_N']) / float(N['X8_FREE_N'])))
    ho = sorted(int(N['X9_%s_H_HELD' % k]) for k in ('BUT_M', 'BUT_N', 'BUT_U', 'BUT_F')); N['X9_HEAPS_OTHERS_H_LO'], N['X9_HEAPS_OTHERS_H_HI'] = str(ho[0]), str(ho[-1])
    hw = sorted(int(N['X9_%s_L_HELD' % k]) for k in ('ONLY_H', 'BUT_M', 'BUT_N', 'BUT_U', 'BUT_F')); hf = sorted(int(N['X9_%s_L_HELD' % k]) for k in ('BUT_H', 'ONLY_M', 'ONLY_N', 'ONLY_U', 'ONLY_F')); N['X9_HEAPS_STIFFW_LO'], N['X9_HEAPS_STIFFW_HI'], N['X9_HEAPS_FREEW_LO'], N['X9_HEAPS_FREEW_HI'] = str(hw[0]), str(hw[-1]), str(hf[0]), str(hf[-1])
    assert hw[0] > 2 * hf[-1] and on[0] > 0.15 and bn[-1] < 0.14 and float(N['X9_ONLY_N_LO']) < 13 and float(N['X9_ONLY_F_LO']) > 16.5 and float(N['X9_BUT_N_LO']) > 14, 'the write-up says: no one place alone shuts the load out, none is needed, the heaps go with the wedges, and the pace is set near the hole'
    for k9, c9 in (('ZHIN', 'ZH-in'), ('ZHOUT', 'ZH-out')):
        m = re.search(r'(?m)^%s +.*\n.*\n.*\n +n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % re.escape(c9), sc9); assert m and m.group(1).lstrip('+') == N['X8_%s_N' % k9].replace('−', '-'), c9
    b9 = rd('looks/brier-9.out'); m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+); of one half on every line: ([\d.]+)', b9); N['X9_BRIER'], N['X9_BRIER_MEAN'], N['X9_BRIER_HALF'] = m.groups(); assert N['X9_BRIER'] == N['SC9_BRIER'], (N['X9_BRIER'], N['SC9_BRIER'])
    rc = rd('looks/radii-checker.out'); m = re.search(r'(?s)X-in4 +high.*?\n +n = ([-+][\d.]+) \+- ([\d.]+);.*?X-out20 +high.*?\n +n = ([-+][\d.]+) \+- ([\d.]+);', rc); N['XR_IN4_N'], N['XR_IN4_N_SE'], N['XR_OUT20_N'], N['XR_OUT20_N_SE'] = m.group(1).lstrip('+'), m.group(2), m.group(3).lstrip('+'), m.group(4)
# ---- sheet 10: every pair and every three of the four places near the hole (score-10.out, looks/brier-10.out); with sheets 2 and 9, all sixteen combinations
if os.path.exists(U + 'score-10.out'):
    v10, o10, sc10 = sheet(10, 13); NM = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring'}; LAT = []
    def words10(c): return NM[c] if len(c) == 1 else (NM[c[0]] + ' and ' + NM[c[1]]) if len(c) == 2 else (NM[c[0]] + ', ' + NM[c[1]] + ' and ' + NM[c[2]])
    for c in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU'):
        m = re.search(r'(?m)^Q-%s +.*\n +2,000 discs \((\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +4,000 discs \((\d) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+)\n +n = ([-+][\d.]+) \+- ([\d.]+); between pauses n = ([-+][\d.]+) \+- ([\d.]+)' % c, sc10); assert m, c
        g = m.groups(); sg = lambda x: x.lstrip('+').replace('-', '−'); assert g[0] == g[7] == '4', c; K = 'X10_%s_' % c
        N[K + 'LO'], N[K + 'LO_SE'], N[K + 'BLO'], N[K + 'HI'], N[K + 'HI_SE'], N[K + 'BHI'] = g[1], g[2], g[3], g[8], g[9], g[10]; N[K + 'PAUSES'] = str(int(g[5]) + int(g[12]))
        N[K + 'N'], N[K + 'N_SE'], N[K + 'NB'], N[K + 'NB_SE'] = sg(g[14]), g[15], sg(g[16]), g[17]; N[K + 'PCT'] = whole(100 * abs(float(g[8]) / float(g[1]) - 1)); N[K + 'BPCT'] = whole(100 * abs(float(g[10]) / float(g[3]) - 1))
        N[K + 'FASTER'] = ('%s in 100' % N[K + 'PCT']) if float(g[8]) > float(g[1]) and N[K + 'PCT'] != '0' else 'no faster'; N[K + 'PAUSED'] = 'yes' if int(g[5]) + int(g[12]) > 4 else 'no'
    def lat(label, K):          # one row of the table of sixteen: the rates, n, and n between pauses where the set pauses
        paused = N.get(K + 'PAUSED', 'yes' if K in ('X8_STIFF_',) else 'no') == 'yes'
        return ('| %s | %s → %s | %s ± %s | %s |' % (label, N[K + 'LO'], N[K + 'HI'], N[K + 'N'], N[K + 'N_SE'], ('%s ± %s' % (N[K + 'NB'], N[K + 'NB_SE'])) if paused else 'the same'), '| %s | %s | %s |' % (label, N[K + 'LO'], N[K + 'FASTER'] if K + 'FASTER' in N else ('%s in 100' % N[K + 'PCT'])))
    order = [('none', 'X8_FREE_')] + [(NM[c], 'X9_ONLY_%s_' % c) for c in 'HMNU'] + [(words10(c), 'X10_%s_' % c) for c in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU')] + [('all four', 'X9_BUT_F_'), ('all four and what lies far above', 'X8_STIFF_')]
    N['X8_STIFF_FASTER'] = 'no faster'; N['X8_FREE_FASTER'] = '%s in 100' % N['X8_FREE_PCT']
    T['LATTICE'] = '\n'.join(lat(a, b)[0] for a, b in order); T['LATTICEPAGE'] = '\n'.join(lat(a, b)[1] for a, b in order)
    KEY = dict([('', 'X8_FREE_')] + [(c, 'X9_ONLY_%s_' % c) for c in 'HMNU'] + [(c, 'X10_%s_' % c) for c in ('HM', 'HN', 'HU', 'MN', 'MU', 'NU', 'HMN', 'HMU', 'HNU', 'MNU')] + [('HMNU', 'X9_BUT_F_')])
    pct = lambda c: int(N[KEY[c] + 'PCT']); nn = lambda c: float(N[KEY[c] + 'N'].replace('−', '-')); lo = lambda c: float(N[KEY[c] + 'LO'])
    ones = [pct(c) for c in 'HMNU']; twos = [pct(c) for c in ('HN', 'HU', 'MN', 'MU', 'NU')]; threes = [pct(c) for c in ('HMU', 'HNU', 'MNU')]
    N['X10_ONE_LO'], N['X10_ONE_HI'], N['X10_TWO_LO'], N['X10_TWO_HI'], N['X10_HM_PCT'], N['X10_THREE_LO'], N['X10_THREE_HI'], N['X10_HMN_PCT'], N['X10_FOUR_PCT'] = str(min(ones)), str(max(ones)), str(min(twos)), str(max(twos)), str(pct('HM')), str(min(threes)), str(max(threes)), str(pct('HMN')), str(pct('HMNU'))
    n1 = [nn(c) for c in 'HMNU']; n2 = [nn(c) for c in ('HN', 'HU', 'MN', 'MU', 'NU')]; n3 = [nn(c) for c in ('HMU', 'HNU', 'MNU')]
    N['X10_N_ONE_LO'], N['X10_N_ONE_HI'], N['X10_N_TWO_LO'], N['X10_N_TWO_HI'], N['X10_N_THREE_LO'], N['X10_N_THREE_HI'] = '%.2f' % min(n1), '%.2f' % max(n1), '%.2f' % min(n2), '%.2f' % max(n2), '%.2f' % min(n3), '%.2f' % max(n3)
    withN = [lo(c) for c in KEY if 'N' in c] + [float(N['X8_STIFF_LO'])]; without = [lo(c) for c in KEY if 'N' not in c]
    N['X10_PACE_N_LO'], N['X10_PACE_N_HI'], N['X10_PACE_NON_LO'], N['X10_PACE_NON_HI'], N['X10_PACE_N_SETS'], N['X10_PACE_NON_SETS'] = '%.2f' % min(withN), '%.2f' % max(withN), '%.2f' % min(without), '%.2f' % max(without), str(len(withN)), str(len(without))
    assert max(withN) < min(without) and max(twos) < min(ones) and pct('HM') > max(twos) + 5 and pct('HMN') > max(threes) + 5 and max(threes) <= max(twos) and pct('HMNU') <= min(threes), 'the write-up says: the bin runs slower in every combination with the inner ring than in any without; one place leaves more of the load\'s effect than any pair but the wedges with the mouth; the wedges with the mouth and the inner ring stand out among the threes'
    for k10 in (2, 3, 4, 6, 9): m = re.search(r'(?m)^ *%d\. (?:HELD|FAILED) .*\n +n = .*?; ([\d.]+) errors from' % k10, sc10); N['X10_L%d_ERRS' % k10] = m.group(1)
    PT = {'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring', 'F': 'far above', 'H': 'the wedges'}; T['PLACESTABLE'] = '\n'.join('| %s | %s | %s | %s | %s |' % (PT[q], N['X9_ONLY_%s_LO' % q], N['X9_ONLY_%s_FASTER' % q], N['X9_BUT_%s_LO' % q], N['X9_BUT_%s_FASTER' % q]) for q in 'MNUFH')
    ll = rd('looks/lattice-look.out')
    for tag, key in (('from sheet 8\'s "within 8" to the wedges, the mouth and the inner ring:', 'W8'), ('from the wedges and the inner ring to the wedges, the mouth and the inner ring:', 'HN'), ('from the mouth and the inner ring to the wedges, the mouth and the inner ring:', 'MN'), ('from the mouth and the inner ring to sheet 8\'s "within 8" (the wedges\' feet added):', 'FEET')):
        m = re.search(re.escape(tag) + r' +by the whole rate ([-+][\d.]+) \+- ([\d.]+) \(([\d.]+) errors\); between pauses ([-+][\d.]+) \+- ([\d.]+) \(([\d.]+) errors\)', ll); assert m, key
        N['XL_%s_D' % key], N['XL_%s_SE' % key], N['XL_%s_ERRS' % key], N['XL_%s_DB' % key], N['XL_%s_SEB' % key], N['XL_%s_ERRSB' % key] = m.group(1).lstrip('+').replace('-', '−'), m.group(2), m.group(3), m.group(4).lstrip('+').replace('-', '−'), m.group(5), m.group(6)
    m = re.search(r'pairs and threes with the outer ring in them: n from ([\d.]+) to ([\d.]+); without it: HM ([\d.]+), HN ([\d.]+), MN ([\d.]+), HMN ([\d.]+)', ll); N['XL_U_LO'], N['XL_U_HI'], N['XL_NOU_HN'], N['XL_NOU_MN'] = m.group(1), m.group(2), m.group(4), m.group(5)
    for tag, key in (('none', 'M0'), ('one place (four bins)', 'M1'), ('two places (five pairs; the wedges with the mouth left out)', 'M2'), ('three places (three; the wedges, the mouth and the inner ring left out)', 'M3'), ('all four', 'M4'), ('all four and far above', 'M5')):
        m = re.search(r'mean n, ' + re.escape(tag) + r': +by the whole rate ([-+][\d.]+) \+- ([\d.]+); between pauses ([-+][\d.]+) \+- ([\d.]+)', ll); assert m, key; N['XL_%s' % key], N['XL_%s_B' % key] = m.group(1).lstrip('+').replace('-', '−'), m.group(3).lstrip('+').replace('-', '−')
    for a9, b9, key in (('none', 'one place', 'S1'), ('one place', 'two places', 'S2'), ('two places', 'three places', 'S3'), ('three places', 'all four', 'S4'), ('all four', 'all four and far above', 'S5')):
        m = re.search(r'step from "%s" to "%s": by the whole rate -([\d.]+) \+- ([\d.]+) \(([\d.]+) errors\); between pauses -([\d.]+) \+- ([\d.]+) \(([\d.]+) errors\)' % (a9, b9), ll); assert m, key
        N['XL_%s' % key], N['XL_%s_SE' % key], N['XL_%s_ERRS' % key], N['XL_%s_B' % key], N['XL_%s_SEB' % key], N['XL_%s_ERRSB' % key] = m.groups()
    m = re.search(r'the fastest bin with the inner ring stiff: Q-HN, ([\d.]+) \+- ([\d.]+); the slowest without: Q-MU, ([\d.]+) \+- ([\d.]+); apart by ([\d.]+) \+- ([\d.]+) \(([\d.]+) errors\)', ll); assert m and m.group(1) == N['X10_PACE_N_HI'] and m.group(3) == N['X10_PACE_NON_LO']; N['XL_PACE_HI_SE'], N['XL_PACE_LO_SE'], N['XL_PACE_GAP_ERRS'] = m.group(2), m.group(4), m.group(7)
    m = re.search(r'from the outer ring alone to the mouth and the outer ring: +by the whole rate -([\d.]+) \+- ([\d.]+) \(([\d.]+) errors\)', ll); N['XL_MU_D'], N['XL_MU_SE'], N['XL_MU_ERRS'] = m.groups()
    for nm, key in (('the wedges', 'H'), ('the mouth', 'M'), ('the inner ring', 'N'), ('the outer ring', 'U')):
        m = re.search(r'stiff rolling in %s: +the bin with it over the bin without, in the 8 pairs of bins that differ by that place alone: ([\d.]+) to ([\d.]+) \(([-+]\d+) to ([-+]\d+) in 100\); their mean ([\d.]+)' % nm, ll); assert m, key
        lo9, hi9 = sorted((abs(int(m.group(3))), abs(int(m.group(4))))); N['XP_%s_LO' % key], N['XP_%s_HI' % key], N['XP_%s_FAC' % key], N['XP_%s_DIR' % key] = str(lo9), str(hi9), m.group(5), 'faster' if int(m.group(3)) > 0 else 'slower'
    m = re.search(r'a second place: the mean n of the five pairs in line over the mean of one place ([\d.]+); of all six pairs over it ([\d.]+)', ll); N['XL_HALF5'], N['XL_HALF6'] = m.group(1), m.group(2)
    N['XP_H_FAR'] = whole(100 * (float(N['X8_STIFF_LO']) / float(N['X9_BUT_H_LO']) - 1))
    m = re.search(r'the worst is off by ([\d.]+) in 100', ll); N['XP_WORST'] = m.group(1); assert N['XP_H_DIR'] == 'faster' and N['XP_M_DIR'] == N['XP_N_DIR'] == N['XP_U_DIR'] == 'slower'
    m = re.search(r'faster under twice the load, in 100: with neither ring stiff \(4 bins\) (\d+) to (\d+); a ring alone (\d+) and (\d+); a ring with any other place \(10 bins\) HMNU (\d+), .*, (?:MU|NU) (\d+), HMN (\d+)$', ll, flags=re.M); assert m
    N['XG_NORING_LO'], N['XG_NORING_HI'], N['XG_ALONE_N'], N['XG_ALONE_U'], N['XG_PLUS_LO'], N['XG_PLUS_HI'], N['XG_HMN'] = m.groups()
    m = re.search(r'sets whose n stands within half its error of 0\.14: (.*)', ll); assert m.group(1).strip() == 'HN, MN, MU, NU', m.group(1)
    b10 = rd('looks/brier-10.out'); m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+); of one half on every line: ([\d.]+)', b10); N['X10_BRIER'], N['X10_BRIER_MEAN'], N['X10_BRIER_HALF'] = m.groups(); assert N['X10_BRIER'] == N['SC10_BRIER'], (N['X10_BRIER'], N['SC10_BRIER'])
if os.path.exists(U + 'score-11.out'): sheet(11, 9)
if os.path.exists(U + 'score-12.out'): sheet(12, 5)
if os.path.exists(U + 'score-13.out'): sheet(13, 6)
if os.path.exists(U + 'score-3.out') and os.path.exists(U + 'score-4.out'):
    SH = tuple(k for k in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13) if os.path.exists(U + 'score-%d.out' % k))
    N['SC_ALL_LINES'] = str(sum(int(N['SC%d_LINES' % k]) for k in SH)); N['SC_ALL_HELD'] = str(sum(int(N['SC%d_HELD' % k]) for k in SH)); N['SC_SHEETS'] = {4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve', 13: 'thirteen'}[len(SH)]; N['SC_ALL_FAILED'] = str(int(N['SC_ALL_LINES']) - int(N['SC_ALL_HELD']))
    pc = sorted(int(N[k + '_PCT']) for k in ('R2S', 'R3S', 'R4S')); N['RS_PCT_LO'], N['RS_PCT_HI'] = str(pc[0]), str(pc[-1]); pc = sorted(int(N[k + '_PCT']) for k in ('R2F', 'R3F', 'R4F')); N['RF_PCT_LO'], N['RF_PCT_HI'] = str(pc[0]), str(pc[-1])
# ---- the pauses (looks/pauses-look.out), the page-bin trial (looks/page-stiff-trial.out), the heaps' heights, the second looks
pz = rd('looks/pauses-look.out'); rows = []
for key, name, what in (('sheet 2, rolling resisted at 0.3', 'S03', 'the bin of sheet 2, fillings 50 and 98'), ('sheet 3, the filling doubled again (0.3)', 'R1', 'the same bin, fillings 98 and 196'), ('sheet 3, hole 12, rolling resisted at 0.3', 'R2', 'a wider hole (12)'),
                        ('sheet 3, bin 24, rolling resisted at 0.3', 'R3', 'a narrow bin (24 wide)'), ('sheet 3, bin 60, rolling resisted at 0.3', 'R4', 'a wide bin (60 wide)'), ('sheet 3, soft springs, rolling resisted at 0.3', 'R5', 'soft springs')):
    m = re.search(r'(?m)^%s +lower +filling: +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); pauses +([\d.]+) \+- ([\d.]+); time in pauses +([\d.]+) \+- ([\d.]+) \(\d runs\)\n%s +higher filling: +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); pauses +([\d.]+) \+- ([\d.]+); time in pauses +([\d.]+) \+- ([\d.]+) \(\d runs\)\n +n as the sheets take it: ([+-][\d.]+) \+- ([\d.]+)\n +n between pauses: ([+-][\d.]+) \+- ([\d.]+)' % (re.escape(key), re.escape(key)), pz); assert m, key
    K = 'PZ_' + name + '_'; fix = lambda x: x.lstrip('+').replace('-', '−')
    N[K + 'B_LO'], N[K + 'B_HI'], N[K + 'SH_LO'], N[K + 'SH_HI'], N[K + 'N'], N[K + 'N_SE'], N[K + 'NB'], N[K + 'NB_SE'] = m.group(3), m.group(11), whole(m.group(7)), whole(m.group(15)), fix(m.group(17)), m.group(18), fix(m.group(19)), m.group(20)
    N[K + 'SH_LO_SE'], N[K + 'SH_HI_SE'], N[K + 'SH_LO1'], N[K + 'SH_HI1'] = m.group(8), m.group(16), m.group(7), m.group(15)
    N[K + 'PCT'] = whole(100 * (float(m.group(11)) / float(m.group(3)) - 1)); rows.append('| %s | %s ± %s | %s ± %s | %s | %s |' % (what, N[K + 'N'], N[K + 'N_SE'], N[K + 'NB'], N[K + 'NB_SE'], m.group(7), m.group(15)))
T['PAUSES'] = '\n'.join(rows)
if os.path.exists(U + 'score-3.out'): assert (N['PZ_S03_N'], N['PZ_R1_N'], N['PZ_R3_N'], N['PZ_R4_N'], N['PZ_R5_N']) == (N['S_MUR03_N'], N['R1_N'], N['R3S_N'], N['R4S_N'], N['R5_N']), 'the pauses look and the scorers disagree about n by the sheets\' rule'
assert abs(float(N['PZ_S03_NB'].replace('−', '-'))) < 0.03 and abs(float(N['PZ_R4_NB'].replace('−', '-'))) < 0.03 and float(N['PZ_R1_NB']) > 4 * float(N['PZ_R1_NB_SE']) and N['PZ_R2_SH_LO'] == N['PZ_R2_SH_HI'] == '0', 'the write-up says: no faster between pauses at a doubled load in two bins; a tenth faster at four times; no pauses at the wider hole'
for c in ('sheet 2, free rolling', 'sheet 3, hole 12, free rolling', 'sheet 3, bin 24, free rolling', 'sheet 3, bin 60, free rolling'): assert len(re.findall(r'(?m)^%s +\w+ +filling: .*pauses +0\.0 \+- 0\.0; time in pauses +0\.0' % re.escape(c), pz)) == 2, 'the write-up says: free-rolling discs never paused'
m = re.search(r'(?m)^R7 +rolling resisted at 0\.3, rough walls +160 to 140 *: .*pauses +([\d.]+) \+- .*\nR7 +.*70 to 50 +: .*pauses +([\d.]+) \+- .*\nR7 +the upper band over the lower: with every gap under 15 time units kept ([\d.]+) \+- ([\d.]+); between pauses ([\d.]+) \+- ([\d.]+)', pz); assert m and m.group(1) == m.group(2) == '0.0' and m.group(3) == m.group(5), 'the write-up says: no pause in the rough-walled runs\' two bands'
m = re.search(r'(?m)^L-stiff-roll0\.3 +no lid .*time in pauses +([\d.]+) \+- .*\nL-stiff-roll0\.3 +lid of 12,000 .*time in pauses +([\d.]+) \+- .*\nL-stiff-roll0\.3 +the lid makes it run: as score4\.py has it ([\d.]+) \+- ([\d.]+) times as fast; with every stop taken out ([\d.]+) \+- ([\d.]+); between pauses ([\d.]+) \+- ([\d.]+)', pz); assert m
N['PZ_LSR_SH0'], N['PZ_LSR_SH1'], N['PZ_LSR_ALL'], N['PZ_LSR_ALL_SE'], N['PZ_LSR_B'], N['PZ_LSR_B_SE'] = whole(m.group(1)), whole(m.group(2)), f2(m.group(5)), f2(m.group(6)), f2(m.group(7)), f2(m.group(8))
if os.path.exists(U + 'score-4.out'): assert f2(m.group(3)) == N['L_SR_TIMES'] and f2(m.group(4)) == N['L_SR_SE'], 'the pauses look does not give score4.py\'s figure again'
tr = rd('looks/page-stiff-trial.out'); m = re.search(r'over the six cases: the first quarter ([\d.]+) to ([\d.]+); the last quarter ([\d.]+) to ([\d.]+); the whole run ([\d.]+) to ([\d.]+)', tr); assert m and len(re.findall(r'\(6 of 6 ran out\)', tr)) == 12, 'the page-bin trial is not whole'
N['TRIAL_Q1_LO'], N['TRIAL_Q1_HI'], N['TRIAL_Q4_LO'], N['TRIAL_Q4_HI'], N['TRIAL_ALL_LO'], N['TRIAL_ALL_HI'] = m.groups()
sl = rd('looks/stops-look.out')
assert abs((float(N['PZ_LSR_B']) - 1) / float(N['PZ_LSR_B_SE']) - 2.6) < 0.06, 'the write-up says: 2.6 of its errors'
for c in ('A1', 'A2', 'R7', 'R6'):
    m = re.search(r'(?m)^%s +.*the highest disc then stood (\d+) to (\d+) above the bottom' % c, sl); assert m, c; N[c + '_TOP_LO'], N[c + '_TOP_HI'] = m.group(1), m.group(2)
sb = rd('looks/stiff-bands-look.out')
for c in ('A1', 'F7lid', 'R7', 'R7lid', 'A2', 'R6', 'R6lid'):
    m = re.search(r'(?m)^%s +lowest +([\d.]+), highest +([\d.]+); slope ([+-][\d.]+) \+- ([\d.]+); the rate at 185 over the rate at 25: ([\d.]+)' % c, sb); assert m, c
    K = 'STIFF_' + c.upper() + '_'; N[K + 'MIN'], N[K + 'MAX'], N[K + 'SLOPE'], N[K + 'SLOPE_SE'], N[K + 'ENDS'] = f1(m.group(1)), f1(m.group(2)), m.group(3).lstrip('+-'), m.group(4), m.group(5)
    N[K + 'SLOPE_SIGN'] = m.group(3)[0]
assert N['STIFF_R7_SLOPE_SIGN'] == '-' and float(N['STIFF_R7_SLOPE']) < 2 * float(N['STIFF_R7_SLOPE_SE']) and N['STIFF_A1_SLOPE_SIGN'] == '+' and float(N['STIFF_A1_SLOPE']) > 20 * float(N['STIFF_A1_SLOPE_SE']), 'the write-up says: no fall to be told for the stiff-rolling discs, a clear one for the free-rolling'
m = re.search(r'rolling resisted at 0\.3, rough walls: .*\n +from 185 down to 55: ([\d.]+) to ([\d.]+) \(mean ([\d.]+)\); at 45, 35 and 25: ([\d.]+), ([\d.]+), ([\d.]+)', sb); assert m
low = sorted(float(m.group(k)) for k in (4, 5, 6)); N['STIFF_LIDR_LO'], N['STIFF_LIDR_HI'], N['STIFF_LIDR_PCT'], N['STIFF_LIDR_LOW_LO'], N['STIFF_LIDR_LOW_HI'] = m.group(1), m.group(2), whole(100 * (float(m.group(3)) - 1)), whole(100 * (low[0] - 1)), whole(100 * (low[-1] - 1))
m = re.search(r'rolling resisted at 0\.3, smooth side walls: .*\n +from 185 down to 55: ([\d.]+) to ([\d.]+) \(mean ([\d.]+)\)', sb); assert m; N['STIFF_LIDS_PCT'] = whole(100 * (float(m.group(3)) - 1))
m = re.search(r'free rolling, rough walls: .*\n +from 185 down to 55: ([\d.]+) to ([\d.]+) \(mean ([\d.]+)\); at 45, 35 and 25: ([\d.]+), ([\d.]+), ([\d.]+)', sb); assert m
low = sorted(float(m.group(k)) for k in (4, 5, 6)); N['STIFF_LIDF_LO'], N['STIFF_LIDF_HI'], N['STIFF_LIDF_PCT'], N['STIFF_LIDF_PCT_LO'], N['STIFF_LIDF_PCT_HI'], N['STIFF_LIDF_LOW_LO'], N['STIFF_LIDF_LOW_HI'] = m.group(1), m.group(2), whole(100 * (float(m.group(3)) - 1)), whole(100 * (float(m.group(1)) - 1)), whole(100 * (float(m.group(2)) - 1)), whole(100 * (low[0] - 1)), whole(100 * (low[-1] - 1))
m = re.search(r'== F7lid: .*\n.*\n((?:   +\d+ .*\n)+)', sb); fb = [(float(l.split()[0]), float(l.split()[1])) for l in m.group(1).strip('\n').split('\n')]; up = [r for h, r in fb if h >= 55]; N['STIFF_F7LID_UP_MIN'], N['STIFF_F7LID_UP_MAX'], N['STIFF_F7LID_25'] = f1(min(up)), f1(max(up)), f1(dict(fb)[25.0])
N['A6A_P155'] = whole(100 * (float(N['A6A_Q155']) / float(N['A2_Q155']) - 1)); N['A6A_P55'] = whole(100 * (float(N['A6A_Q55']) / float(N['A2_Q55']) - 1))          # from the rates as the table prints them
m = re.search(r'rate squared = ([\d.]+) \+ ', rd('looks/line-look.out')); N['LINE_PART55'] = whole(100 * (1 - float(m.group(1)) / float(N['A2_Q55']) ** 2)); N['LINE_PART155'] = whole(100 * (1 - float(m.group(1)) / float(N['A2_Q155']) ** 2))
ld = rd('looks/load-look.out')
for what, K in (('free rolling', 'LD_F'), ('rolling resisted at 0.3', 'LD_S')):
    m = re.search(r'(?m)^%s +bottom load ([\d.]+) without the lid, ([\d.]+) with it: (\d+) in 100 more; the rate ([\d.]+) times' % re.escape(what), ld); assert m, what; N[K + '_P0'], N[K + '_P1'], N[K + '_ADD'], N[K + '_RATE'] = m.group(1), m.group(2), m.group(3), m.group(4)
sh = re.findall(r'from 150 down to 90: rate [\d.]+, bottom load [\d.]+, the walls\' share ([\d.]+)', ld); assert len(sh) == 4; N['LD_F_W0'], N['LD_F_W1'], N['LD_S_W0'], N['LD_S_W1'] = sh
m = re.search(r'rate squared = ([\d.]+) \+ ([\d.]+) \* bottom pressure', rd('looks/line-look.out')); N['LD_S_BYLINE'] = f2(math.sqrt((float(m.group(1)) + float(m.group(2)) * float(N['LD_S_P1'])) / (float(m.group(1)) + float(m.group(2)) * float(N['LD_S_P0']))))
for c, K in (('F7lid', 'LD_FL'), ('R7lid', 'LD_SL')):
    m = re.search(r'(?m)^%s +under the lid, fillings 185 down to 55: bottom load from (\d+) to (\d+) \(lowest (\d+), highest (\d+)\), the walls\' share from ([\d.]+) to ([\d.]+), the rate from ([\d.]+) to ([\d.]+); at filling 25: bottom load (\d+), rate ([\d.]+)' % c, ld); assert m, c
    N[K + '_FROM'], N[K + '_TO'], N[K + '_LO'], N[K + '_HI'], N[K + '_W_FROM'], N[K + '_W_TO'], N[K + '_RATE_LO'], N[K + '_RATE_HI'], N[K + '_P25'], N[K + '_RATE25'] = m.groups(); N[K + '_PCT'] = whole(100 * (float(m.group(2)) / float(m.group(1)) - 1))
if os.path.exists(U + 'score-5.out'): assert N['LD_F_RATE'] == N['F_TIMES'] and N['LD_SL_RATE_LO'] == N['STIFF_R7LID_MIN'] and N['LD_FL_RATE_LO'] == N['STIFF_F7LID_UP_MIN'] and N['LD_FL_RATE_HI'] == N['STIFF_F7LID_UP_MAX'], 'the load look and the other print-outs disagree'
ck2 = rd('reader/second-look-report.md'); m = re.search(r'\*\*(\d+) figures of the section compared; (\d+) differ by more than rounding\.', ck2); N['CK2_FIGS'], N['CK2_DIFF'] = m.group(1), m.group(2)
N['WATER_DOUBLE'] = whole(100 * (math.sqrt(2) - 1))          # water under twice the head
m = re.search(r'A\.WATERHALF = (\d+);', rd('page/core.js')); N['WATER_HALF'] = m.group(1)          # water's rate around the half under its first quarter's, as the page's core has it
ck = rd('reader/check-report.md')
for key, pat in (('CK_R_LID1', r'\| rolling 0\.3 \| 4000 \| \d+ \| [\d.]+ ± [\d.]+ \| ([\d.]+) ± ([\d.]+) \|'), ('CK_R_LID3', r'\| rolling 0\.3 \| 12000 \| \d+ \| [\d.]+ ± [\d.]+ \| ([\d.]+) ± ([\d.]+) \|'), ('CK_F_LID1', r'\| rolling freely \| 4000 \| \d+ \| [\d.]+ ± [\d.]+ \| ([\d.]+) ± ([\d.]+) \|')):
    m = re.search(pat, ck); assert m, key; N[key], N[key + '_SE'] = m.group(1), m.group(2)
m = re.search(r'\*\*(\d+) figures of README\.md compared; (\d+) differ by more than rounding\.\*\*', ck); N['CK_FIGS'], N['CK_DIFF'] = m.group(1), m.group(2)
# ---- sheet 11: where the weight is carried (score-11.out, looks/brier-11.out, looks/weight-map.out, looks/same-runs-f.out, looks/count-f.out)
if os.path.exists(U + 'score-11.out'):
    sc11 = rd('score-11.out'); SETS11 = (('F-free', 'FREE'), ('F-stiff', 'STIFF'), ('F-HMN', 'HMN'), ('F-W8', 'W8'))
    PL11 = (('over the hole', 'HOLE'), ('the inner ring', 'INNER'), ('the outer ring', 'OUTER'), ('high up', 'HIGH'), ("the bottom within 4 of the hole's edges", 'BNEAR'), ('the bottom 4 to 8 from them', 'BMID'), ('the bottom beyond 8', 'BFAR'), ('the whole bottom', 'BALL'))
    for c, C in SETS11:
        blk = sc11[sc11.index('\n' + c + ' ') if not sc11.startswith(c + ' ') else 0:]; blk = blk.split('\nF-', 2)[1] if blk.startswith('\n') else blk.split('\nF-', 1)[0]
        m = re.match(r'(?:F-)?\S+\s+.*\((\d) and (\d) runs\)', blk if blk.startswith('F-') else 'F-' + blk); assert m and m.group(1) == m.group(2) == '4', c
        for what, K in PL11:
            m = re.search(re.escape(what) + r':\s+2,000 discs\s+([\d.]+) \+- ([\d.]+); 4,000 discs\s+([\d.]+) \+- ([\d.]+); the second over the first ([\d.]+) \+- ([\d.]+)', blk); assert m, (c, what)
            k = 'X11_%s_%s' % (C, K); big = K.startswith('B')
            N[k + '_LO'], N[k + '_LO_SE'], N[k + '_HI'], N[k + '_HI_SE'] = [(whole(x) if big else f2(x)) for x in m.groups()[:4]]; N[k + '_R'], N[k + '_R_SE'] = f2(m.group(5)), f2(m.group(6)); N[k + '_R3'], N[k + '_R3_SE'] = m.group(5), m.group(6)
    m = re.search(r'SCORE: (\d+) lines; (\d+) held, (\d+) failed, (\d+) void', sc11); N['X11_LINES'], N['X11_HELD'], N['X11_FAILED'], N['X11_VOID'] = m.groups(); assert N['X11_VOID'] == '0'
    v11 = dict(re.findall(r'(?m)^ ?(\d)\. (HELD|FAILED)', sc11)); assert len(v11) == 9 and [k for k in sorted(v11) if v11[k] == 'FAILED'] == ['2', '6'], 'the write-up says: lines 2 and 6 failed'
    for k11 in '12345678': m = re.search(r'(?m)^ ?%s\. (?:HELD|FAILED).*\n +times ([\d.]+) \+- ([\d.]+); ([\d.]+) errors from ([\d.]+)' % k11, sc11); assert m, k11; N['X11_L%s_ERRS' % k11] = m.group(3)
    apart = lambda a, b: (float(N[a + '_R3']) - float(N[b + '_R3'])) / math.hypot(float(N[a + '_R3_SE']), float(N[b + '_R3_SE']))
    N['X11_HOLE_APART'] = f1(apart('X11_FREE_HOLE', 'X11_STIFF_HOLE')); N['X11_INNER_APART'] = f1(apart('X11_FREE_INNER', 'X11_STIFF_INNER'))
    for C in ('FREE', 'STIFF', 'HMN', 'W8'):
        for tag in ('LO', 'HI'): N['X11_%s_HOLE_OF_FREE_%s' % (C, tag)] = f2(float(N['X11_%s_HOLE_%s' % (C, tag)]) / float(N['X11_FREE_HOLE_%s' % tag]))
    assert float(N['X11_STIFF_HOLE_OF_FREE_LO']) < 0.5 and float(N['X11_STIFF_HOLE_OF_FREE_HI']) < 0.5, 'the write-up says: less than half as great at either filling'
    assert float(N['X11_STIFF_HOLE_HI']) < float(N['X11_FREE_HOLE_LO']), 'the write-up says: the stiff bin under 4,000 discs has less pressure over the hole than the free one under 2,000'
    b11 = rd('looks/brier-11.out'); m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+); of one half on every line: ([\d.]+)', b11); N['X11_BRIER'], N['X11_BRIER_MEAN'], N['X11_BRIER_HALF'] = m.groups(); assert N['X11_BRIER'] == N['SC11_BRIER'] and N['X11_BRIER_MEAN'] == N['SC11_FLATBRIER'], (N['X11_BRIER'], N['SC11_BRIER'])
    m = re.search(r'the mean of my odds ([\d.]+); the share that held ([\d.]+)', b11); N['X11_ODDS_MEAN'], N['X11_SHARE_HELD'] = m.groups()
    m = re.search(r'SAME RUNS: (\d+) of (\d+)', rd('looks/same-runs-f.out')); N['X11_SAME'], N['X11_RUNS'] = m.groups(); assert N['X11_SAME'] == N['X11_RUNS'] == '32'
    m = re.search(r'COUNT: (\d+) runs ended; (\d+) things amiss', rd('looks/count-f.out')); assert m.group(1) == '32' and m.group(2) == '0'
    wm = rd('looks/weight-map.out'); partb = wm[wm.index('(b) within 2 of the middle line'):wm.index('(c) ALONG A LEVEL')]; parta = wm[wm.index('(a) OVER THE HOLE'):wm.index('(b) within 2 of the middle line')]; parte = wm[wm.index('(e) THE WHOLE WIDTH'):]
    def rows11(part, c):
        seg = part[part.index('  ' + c + ' ('):]; seg = seg.split('\n  F-', 1)[0]; out = {}
        for y, a, ae, b, be, r, re_ in re.findall(r'(?m)^ +(\d+) to +\d+ +([\d.]+) \+- ([\d.]+) +([\d.]+) \+- ([\d.]+) +([\d.]+) \+- ([\d.]+)', seg): out[int(y)] = (a, ae, b, be, r, re_)
        return out
    for c, C in SETS11:
        for part, tag in ((partb, 'S2'), (parta, 'S4')):
            rr = rows11(part, c); assert len(rr) >= 12, (c, tag)
            for y in range(0, 12): N['X11%s_%s_Y%d_LO' % (tag, C, y)], N['X11%s_%s_Y%d_HI' % (tag, C, y)], N['X11%s_%s_Y%d_R' % (tag, C, y)], N['X11%s_%s_Y%d_R_SE' % (tag, C, y)] = rr[y][0], rr[y][2], f2(rr[y][4]), f2(rr[y][5])
        seg = parte[parte.index('  ' + c + '\n'):].split('\n  F-', 1)[0]
        for y, a, b in re.findall(r'(?m)^ +(\d+) to +\d+ +across the bin.*that part in 100: +([\d.]+) \| +([\d.]+)', seg): N['X11E_%s_Y%s_LO' % (C, y)], N['X11E_%s_Y%s_HI' % (C, y)] = a, b
    assert float(N['X11S2_STIFF_Y0_HI']) < 0.2 and float(N['X11S2_STIFF_Y1_HI']) < 0.4 and float(N['X11S2_FREE_Y0_LO']) > 0.5, 'the write-up says: in the last two rows of the stream stiff-rolling discs are hardly pressed, free-rolling ones are'
    N['X11S2_STIFF_OF_FREE_Y0_LO'] = f2(float(N['X11S2_STIFF_Y0_LO']) / float(N['X11S2_FREE_Y0_LO'])); N['X11S2_STIFF_OF_FREE_Y1_LO'] = f2(float(N['X11S2_STIFF_Y1_LO']) / float(N['X11S2_FREE_Y1_LO']))
    sl = rd('looks/stream-look.out')
    for c, C in SETS11:
        seg = sl[sl.index(c + ' ('):].split('\nF-', 1)[0]
        m = re.search(r'rate between pauses:\s+2,000 discs\s+([\d.]+) \+- ([\d.]+); 4,000 discs\s+([\d.]+) \+- ([\d.]+); the second over the first ([\d.]+)', seg); N['X11V_%s_RATE_LO' % C], N['X11V_%s_RATE_LO_SE' % C], N['X11V_%s_RATE_HI' % C], N['X11V_%s_RATE_HI_SE' % C], N['X11V_%s_RATE_R' % C] = m.group(1), m.group(2), m.group(3), m.group(4), f2(m.group(5))
        m = re.search(r'rate while running:\s+2,000 discs\s+([\d.]+) \+- ([\d.]+); 4,000 discs\s+([\d.]+) \+- ([\d.]+); the second over the first ([\d.]+)', seg); N['X11V_%s_RUN_LO' % C], N['X11V_%s_RUN_LO_SE' % C], N['X11V_%s_RUN_HI' % C], N['X11V_%s_RUN_HI_SE' % C], N['X11V_%s_RUN_R' % C] = m.group(1), m.group(2), m.group(3), m.group(4), f2(m.group(5))
        for y, a, ae, b, be, r, re_ in re.findall(r'speed at height (\d) to \d: 2,000 discs\s+([\d.]+) \+- ([\d.]+); 4,000 discs\s+([\d.]+) \+- ([\d.]+); the second over the first ([\d.]+) \+- ([\d.]+)', seg):
            k = 'X11V_%s_Y%s' % (C, y); N[k + '_LO'], N[k + '_LO_SE'], N[k + '_HI'], N[k + '_HI_SE'], N[k + '_R'], N[k + '_R_SE'] = f2(a), f2(ae), f2(b), f2(be), f2(r), f2(re_)
        m = re.search(r'in the last row: the rate times ([\d.]+), the speed times ([\d.]+), so what flows through a unit of the stream\'s length \(rate over speed\) times ([\d.]+)', seg); N['X11V_%s_QR' % C], N['X11V_%s_VR' % C], N['X11V_%s_DR' % C] = f2(m.group(1)), f2(m.group(2)), f2(m.group(3))
        for tag in ('LO', 'HI'): N['X11V_%s_FALL_%s' % (C, tag)] = f2(float(N['X11V_%s_Y0_%s' % (C, tag)]) ** 2 / 2 / 4.0)
    N['X11V_STONE'] = f2(math.sqrt(2 * 4.0))
    il11 = rd('looks/inside-look.out'); il11 = il11[il11.index('== only the snapshots taken WHILE THE FLOW RUNS'):]; m = re.search(r'free,  high filling over low: speed on the middle line at heights 0\.5, 4\.5, 8\.5: ([\d.]+),', il11); N['X7_F_V0R'] = f2(m.group(1)); assert abs(float(N['X7_F_V0R']) - float(N['X11V_FREE_Y0_R'])) < 0.03 and abs(float(N['X7_S_V0R']) - float(N['X11V_STIFF_Y0_R'])) < 0.03, 'the write-up says: the snapshots gave the same two ratios'
    assert float(N['X11V_FREE_VR']) > 1.15 and abs(float(N['X11V_FREE_DR']) - 1) < 0.04, 'the write-up says: the free-rolling stream\'s gain is nearly all speed'
    N['X11V_FREE_PCT'] = whole(100 * (float(N['X11V_FREE_Y0_HI']) / float(N['X11V_FREE_Y0_LO']) - 1)); N['X11V_FREE_ABOVE_LO'] = whole(100 * (float(N['X11V_FREE_Y0_LO']) / math.sqrt(8.0) - 1)); N['X11V_FREE_ABOVE_HI'] = whole(100 * (float(N['X11V_FREE_Y0_HI']) / math.sqrt(8.0) - 1))
    ss = rd('looks/standing-steps-look.out')
    for c, C in SETS11:
        seg = ss[ss.index(c + ' '):].split('\nF-', 1)[0]
        m = re.search(r'of every 100 steps: ([\d.]+) \(2,000 discs\), ([\d.]+) \(4,000\)', seg); N['X11A_%s_RUN_LO' % C], N['X11A_%s_RUN_HI' % C] = whole(m.group(1)), whole(m.group(2))
        m = re.search(r'over the hole by EVERY step: ([\d.]+) \+- ([\d.]+) -> ([\d.]+) \+- ([\d.]+), times ([\d.]+) \+- ([\d.]+)', seg); N['X11A_%s_LO' % C], N['X11A_%s_HI' % C], N['X11A_%s_R' % C], N['X11A_%s_R_SE' % C] = m.group(1), m.group(3), f2(m.group(5)), f2(m.group(6))
        m = re.search(r'own motion carries there \(running steps\): ([\d.]+) -> ([\d.]+)', seg); N['X11A_%s_KIN_LO' % C], N['X11A_%s_KIN_HI' % C] = m.groups()
    assert float(N['X11A_STIFF_R']) > 1.5, 'the write-up says: by every step the pressure over the hole of the stiff-rolling bin grows at least as much'
    # ---- every figure of sheet 11 once more, rounded ONCE from the looks' lines of seven places (the checker found nine figures rounded twice)
    from decimal import Decimal, ROUND_HALF_UP
    def up(x, k): return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-k), rounding=ROUND_HALF_UP))
    FG = {}
    for f in ('looks/weight-map.out', 'looks/stream-look.out', 'looks/standing-steps-look.out'):
        for l in rd(f).split('\n'):
            if l.startswith('FIG '): w = l.split(); FG[(w[1], w[2], w[3])] = [float(x) for x in w[4:10]]
    SC = dict(SETS11); PK = {'hole': 'HOLE', 'inner': 'INNER', 'outer': 'OUTER', 'high': 'HIGH', 'b_near': 'BNEAR', 'b_mid': 'BMID', 'b_far': 'BFAR', 'b_all': 'BALL'}
    for c, C in SETS11:
        for k, K in PK.items():
            v = FG[('scorer', c, k)]; key = 'X11_%s_%s' % (C, K); d = 0 if K.startswith('B') else 2
            assert up(v[4], 3) == N[key + '_R3'] and up(v[5], 3) == N[key + '_R3_SE'], ('the look\'s figure is not the sealed scorer\'s', key, v[4], N[key + '_R3'])
            N[key + '_LO'], N[key + '_LO_SE'], N[key + '_HI'], N[key + '_HI_SE'], N[key + '_R'], N[key + '_R_SE'] = up(v[0], d), up(v[1], d), up(v[2], d), up(v[3], d), up(v[4], 2), up(v[5], 2)
        for kind, tag in (('stream2', 'S2'), ('stream4', 'S4')):
            for y in range(0, 12): v = FG[(kind, c, 'y%d' % y)]; N['X11%s_%s_Y%d_LO' % (tag, C, y)], N['X11%s_%s_Y%d_HI' % (tag, C, y)], N['X11%s_%s_Y%d_R' % (tag, C, y)], N['X11%s_%s_Y%d_R_SE' % (tag, C, y)] = up(v[0], 2), up(v[2], 2), up(v[4], 2), up(v[5], 2)
        for y in (1, 26): v = FG[('share', c, 'y%d' % y)]; N['X11E_%s_Y%d_LO' % (C, y)], N['X11E_%s_Y%d_HI' % (C, y)] = up(v[0], 1), up(v[2], 1)
        for key, K in (('runrate', 'RUN'), ('pauserate', 'RATE'), ('row0', 'Y0'), ('row1', 'Y1'), ('row2', 'Y2'), ('row4', 'Y4'), ('row6', 'Y6'), ('row8', 'Y8'), ('plane', 'PL')):
            v = FG[('speed', c, key)]; kk = 'X11V_%s_%s' % (C, K); N[kk + '_LO'], N[kk + '_LO_SE'], N[kk + '_HI'], N[kk + '_HI_SE'], N[kk + '_R'], N[kk + '_R_SE'] = up(v[0], 2), up(v[1], 2), up(v[2], 2), up(v[3], 2), up(v[4], 2), up(v[5], 2)
        qr, vr = FG[('speed', c, 'runrate')][4], FG[('speed', c, 'plane')][4]; N['X11V_%s_QR' % C], N['X11V_%s_VR' % C], N['X11V_%s_DR' % C] = up(qr, 2), up(vr, 2), up(qr / vr, 2)
        v = FG[('speed', c, 'plane')]; N['X11V_%s_PL_ABOVE_LO' % C], N['X11V_%s_PL_ABOVE_HI' % C] = whole(100 * (v[0] / math.sqrt(8.0) - 1)), whole(100 * (v[2] / math.sqrt(8.0) - 1)); N['X11V_%s_PL_PCT' % C] = whole(100 * abs(v[4] - 1)); N['X11V_%s_PL_FALL_LO' % C], N['X11V_%s_PL_FALL_HI' % C] = up(v[0] ** 2 / 8.0, 2), up(v[2] ** 2 / 8.0, 2)
        v = FG[('steps', c, 'running')]; N['X11A_%s_RUN_LO' % C], N['X11A_%s_RUN_HI' % C] = whole(100 * v[0]), whole(100 * v[2])
        v = FG[('steps', c, 'bottomevery')]; N['X11W_%s_EVERY_LO' % C], N['X11W_%s_EVERY_HI' % C] = up(v[0], 3), up(v[2], 3); v = FG[('steps', c, 'bottomrunning')]; N['X11W_%s_RUN_LO' % C], N['X11W_%s_RUN_HI' % C] = up(v[0], 3), up(v[2], 3); v = FG[('steps', c, 'weight')]; N['X11W_%s_W_LO' % C], N['X11W_%s_W_HI' % C] = up(v[0], 0), up(v[2], 0)
        v = FG[('steps', c, 'every')]; N['X11A_%s_LO' % C], N['X11A_%s_HI' % C], N['X11A_%s_R' % C], N['X11A_%s_R_SE' % C] = up(v[0], 2), up(v[2], 2), up(v[4], 2), up(v[5], 2)
        for tag, i in (('LO', 0), ('HI', 2)):
            N['X11_%s_HOLE_OF_FREE_%s' % (C, tag)] = up(FG[('scorer', c, 'hole')][i] / FG[('scorer', 'F-free', 'hole')][i], 2)
            for y in (0, 1): N['X11S2_%s_OF_FREE_Y%d_%s' % (C, y, tag)] = up(FG[('stream2', c, 'y%d' % y)][i] / FG[('stream2', 'F-free', 'y%d' % y)][i], 2)
        N['X11_%s_HOLE_PCT' % C] = whole(100 * (FG[('scorer', c, 'hole')][4] - 1))
    ap = lambda k: (FG[('scorer', 'F-free', k)][4] - FG[('scorer', 'F-stiff', k)][4]) / math.hypot(FG[('scorer', 'F-free', k)][5], FG[('scorer', 'F-stiff', k)][5])
    N['X11_HOLE_APART'], N['X11_INNER_APART'], N['X11_BNEAR_APART'] = up(ap('hole'), 1), up(ap('inner'), 1), up(ap('b_near'), 1)
    N['X11V_FREE_PCT'] = N['X11V_FREE_PL_PCT']
    assert float(N['X11W_STIFF_RUN_HI']) > 1.0 and float(N['X11W_STIFF_EVERY_HI']) < 1.0 and float(N['X11W_FREE_RUN_HI']) < 1.0, 'the write-up says: by the running steps the stiff-rolling bin\'s bottom carries more than the 4,000 discs weigh, by every step less'
    N['X11E_MAX'] = whole(max(float(N['X11E_%s_Y1_%s' % (C, tg)]) for C in ('FREE', 'STIFF') for tg in ('LO', 'HI'))); N['X11E_FREE_Y1_W'], N['X11E_STIFF_Y1_W'] = whole(N['X11E_FREE_Y1_LO']), whole(N['X11E_STIFF_Y1_LO'])
    assert 0 < int(N['X11V_STIFF_PL_ABOVE_LO']) <= 8 and 0 < int(N['X11V_STIFF_PL_ABOVE_HI']) <= 8 and int(N['X11V_FREE_PL_ABOVE_LO']) >= 10 and int(N['X11V_FREE_PL_ABOVE_HI']) >= 30, 'the write-up says: stiff-rolling discs pass the plane about as fast as a stone fallen half the hole\'s width, free-rolling ones a good deal faster'
    assert abs(float(N['X11V_FREE_PL_R']) - float(N['X11V_FREE_Y0_R'])) < 0.02 and abs(float(N['X11V_STIFF_PL_R']) - float(N['X11V_STIFF_Y0_R'])) < 0.02, 'the write-up says: the two ways of taking the speed give the same two ratios'
    order = sorted(('FREE', 'HMN', 'W8', 'STIFF'), key=lambda C: -FG[('stream2', dict((b, a) for a, b in SETS11)[C], 'y0')][4]); assert order == ['FREE', 'HMN', 'W8', 'STIFF'], ('the write-up says: the last row\'s growth ranks the four bins as n does', order)
    T['STREAMSPEED'] = '\n'.join('| %s | %s ± %s → %s ± %s | %s | %s ± %s → %s ± %s | %s ± %s |' % (WN0, N['X11V_%s_RUN_LO' % C], N['X11V_%s_RUN_LO_SE' % C], N['X11V_%s_RUN_HI' % C], N['X11V_%s_RUN_HI_SE' % C], N['X11V_%s_RUN_R' % C], N['X11V_%s_PL_LO' % C], N['X11V_%s_PL_LO_SE' % C], N['X11V_%s_PL_HI' % C], N['X11V_%s_PL_HI_SE' % C], N['X11V_%s_PL_R' % C], N['X11V_%s_PL_R_SE' % C]) for C, WN0 in (('FREE', 'free rolling'), ('STIFF', 'rolling resisted everywhere'), ('HMN', 'resisted in the wedges, the mouth and the inner ring'), ('W8', 'resisted within 8 of the hole’s middle')))
    WN = {'FREE': 'free rolling', 'STIFF': 'rolling resisted everywhere', 'HMN': 'resisted in the wedges, the mouth and the inner ring', 'W8': 'resisted within 8 of the hole’s middle'}
    PN = {'HOLE': 'over the hole (heights 1 to 5, within 4 of the middle line)', 'INNER': 'the inner ring', 'OUTER': 'the outer ring', 'HIGH': 'high up (heights 22 to 30)', 'BNEAR': 'the bottom within 4 of the hole’s edges', 'BMID': 'the bottom 4 to 8 from them', 'BFAR': 'the bottom beyond 8', 'BALL': 'the whole bottom'}
    cell = lambda C, K: '%s ± %s → %s ± %s | **%s ± %s**' % (N['X11_%s_%s_LO' % (C, K)], N['X11_%s_%s_LO_SE' % (C, K)], N['X11_%s_%s_HI' % (C, K)], N['X11_%s_%s_HI_SE' % (C, K)], N['X11_%s_%s_R' % (C, K)], N['X11_%s_%s_R_SE' % (C, K)])
    T['WEIGHT'] = '\n'.join('| %s | %s | %s |' % (PN[K], cell('FREE', K), cell('STIFF', K)) for _, K in PL11)
    T['WEIGHTTWO'] = '\n'.join('| %s | %s | %s |' % (PN[K], cell('HMN', K), cell('W8', K)) for _, K in PL11)
    T['STREAM'] = '\n'.join('| %d to %d | %s → %s | %s ± %s | %s → %s | %s ± %s | %s → %s | %s → %s |' % ((y, y + 1) + tuple(N['X11S2_%s_Y%d_%s' % (C, y, q)] for C, qs in (('FREE', ('LO', 'HI', 'R', 'R_SE')), ('STIFF', ('LO', 'HI', 'R', 'R_SE')), ('HMN', ('LO', 'HI')), ('W8', ('LO', 'HI'))) for q in qs)) for y in range(0, 8))
    # the page's forms of sheet 11's figures: one place after the point, and tables without errors
    def up1(x):
        from decimal import Decimal, ROUND_HALF_UP
        return str(Decimal(str(x)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
    for C in ('FREE', 'STIFF', 'HMN', 'W8'):
        for K in ('HOLE', 'INNER', 'OUTER', 'HIGH'):
            for tag in ('LO', 'HI'): N['X11P_%s_%s_%s' % (C, K, tag)] = up1(N['X11_%s_%s_%s' % (C, K, tag)])
        for tag in ('LO', 'HI'): N['X11P_%s_RATE_%s' % (C, tag)] = up1(N['X11V_%s_RATE_%s' % (C, tag)])
    PP = (('HOLE', 'over the hole'), ('INNER', 'in the inner ring'), ('OUTER', 'in the outer ring'), ('HIGH', 'high up, 22 to 30 above the bottom'), ('BNEAR', 'on the bottom within 4 of the hole’s edges'), ('BFAR', 'on the bottom beyond 8 from them'), ('BALL', 'on the whole bottom'))
    pc = lambda C, K: '%s → %s | %s' % (N[('X11_%s_%s_LO' if K.startswith('B') else 'X11P_%s_%s_LO') % (C, K)], N[('X11_%s_%s_HI' if K.startswith('B') else 'X11P_%s_%s_HI') % (C, K)], N['X11_%s_%s_R' % (C, K)])
    T['WEIGHTPAGE'] = '\n'.join('| %s | %s | %s |' % (w, pc('FREE', K), pc('STIFF', K)) for K, w in PP)
    T['STREAMPAGE'] = '\n'.join('| %d to %d | %s → %s | %s | %s → %s | %s |' % (y, y + 1, N['X11S2_FREE_Y%d_LO' % y], N['X11S2_FREE_Y%d_HI' % y], N['X11S2_FREE_Y%d_R' % y], N['X11S2_STIFF_Y%d_LO' % y], N['X11S2_STIFF_Y%d_HI' % y], N['X11S2_STIFF_Y%d_R' % y]) for y in range(0, 5))
    N['X11_HMN_HOLE_PCT'] = whole(100 * (float(N['X11_HMN_HOLE_R3']) - 1)); N['X11_W8_HOLE_PCT'] = whole(100 * (float(N['X11_W8_HOLE_R3']) - 1)); N['X11_STIFF_HOLE_PCT'] = whole(100 * (float(N['X11_STIFF_HOLE_R3']) - 1)); N['X11_FREE_HOLE_PCT'] = whole(100 * (float(N['X11_FREE_HOLE_R3']) - 1))
# ---- sheet 12: the second program with rolling resisted (score-12.out, looks/brier-12.out, replica/replica-rr-report.md)
if os.path.exists(U + 'score-12.out'):
    m = re.search(r'n = \+([\d.]+) \+- ([\d.]+)  with height ratio 2\.0000 from number of discs', rd('replica/replica-analysis.out')); N['REP_N2'], N['REP_N2_SE'] = f3(m.group(1)), f3(m.group(2))
    sc12 = rd('score-12.out'); sg12 = lambda x: x.lstrip('+').replace('-', '−')
    for tag, K in (('2,000', 'LO'), ('4,000', 'HI')):
        m = re.search(r'(?m)^%s discs \((\d+) runs\): rate +([\d.]+) \+- ([\d.]+); between pauses +([\d.]+) \+- ([\d.]+); gaps of a time unit or more (\d+), of 15 or more (\d+); runs with a stop (\d+)' % tag, sc12)
        N['X12_RUNS_' + K], N['X12_' + K], N['X12_%s_SE' % K], N['X12_B' + K], N['X12_B%s_SE' % K], N['X12_PAUSES_' + K], N['X12_STOPS_' + K], N['X12_WITHSTOP_' + K] = m.groups()
    m = re.search(r'(?m)^n = ([+-][\d.]+) \+- ([\d.]+); between pauses n = ([+-][\d.]+) \+- ([\d.]+)', sc12); N['X12_N'], N['X12_N_SE'], N['X12_NB'], N['X12_NB_SE'] = sg12(m.group(1)), m.group(2), sg12(m.group(3)), m.group(4)
    m = re.search(r'SCORE: (\d+) lines; (\d+) held, (\d+) failed, (\d+) void', sc12); N['X12_LINES'], N['X12_HELD'], N['X12_FAILED'], N['X12_VOID'] = m.groups(); assert N['X12_VOID'] == '0'
    v12 = dict(re.findall(r'(?m)^ ?(\d)\. (HELD|FAILED)', sc12)); assert [k for k in sorted(v12) if v12[k] == 'FAILED'] == ['5'], 'the write-up says: line 5 failed'
    m = re.search(r'within 8 in 100 of my program\'s ([\d.]+)\.  \[([\d.]+) \+- ([\d.]+), ([+-][\d.]+) in 100\]', sc12); N['X12_MINE_B'], N['X12_OFF'] = m.group(1), m.group(4).lstrip('+-'); assert m.group(4)[0] == '-', 'the write-up says: lower than mine'
    m = re.search(r'\[(\d+) of (\d+) runs\]', sc12); N['X12_WITHSTOP'], N['X12_RUNS'] = m.groups()
    m = re.search(r'\[([\d.]+) to a run against ([\d.]+)\]', sc12); N['X12_STOPS_RUN_HI'], N['X12_STOPS_RUN_LO'] = m.groups()
    b12 = rd('looks/brier-12.out'); m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+); of one half on every line: ([\d.]+)', b12); N['X12_BRIER'], N['X12_BRIER_MEAN'], N['X12_BRIER_HALF'] = m.groups(); assert N['X12_BRIER'] == N['SC12_BRIER'] and N['X12_BRIER_MEAN'] == N['SC12_FLATBRIER'], (N['X12_BRIER'], N['SC12_BRIER'])
    rr = rd('replica/replica-rr-report.md')
    m = re.search(r'\|median block \(mine\)\|([\d.]+) ± ([\d.]+)\|([\d.]+) ± ([\d.]+)\|\+([\d.]+) ± ([\d.]+)\|', rr); N['X12_OWN_LO'], N['X12_OWN_LO_SE'], N['X12_OWN_HI'], N['X12_OWN_HI_SE'], N['X12_OWN_N'], N['X12_OWN_N_SE'] = m.groups()
    m = re.search(r'\|gaps ≥ 15 left out\|([\d.]+) ± ([\d.]+)\|([\d.]+) ± ([\d.]+)\|\+([\d.]+) ± ([\d.]+)\|', rr); assert (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)) == (N['X12_LO'], N['X12_LO_SE'], N['X12_HI'], N['X12_HI_SE'], N['X12_N'], N['X12_N_SE']), 'the second program\'s own figures by my rule are not my scorer\'s'
    m = re.search(r'\|between pauses\|([\d.]+) ± ([\d.]+)\|([\d.]+) ± ([\d.]+)\|\+([\d.]+) ± ([\d.]+)\|', rr); assert (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6)) == (N['X12_BLO'], N['X12_BLO_SE'], N['X12_BHI'], N['X12_BHI_SE'], N['X12_NB'], N['X12_NB_SE']), 'the second program\'s own figures between pauses are not my scorer\'s'
    m = re.search(r'95% range between pauses: (−[\d.]+) to \+([\d.]+)', rr); N['X12_R95_LO'], N['X12_R95_HI'] = m.groups()
    m = re.search(r'Slows at ([\d.]+) a time unit\. Stands from 6\.67 → ([\d.]+); gone 5\.19 → ([\d.]+\d)', rr); N['X12_CHK_SLOW'], N['X12_CHK_REST'], N['X12_CHK_GONE'] = m.groups()
    m = re.search(r'(\d+) stops in the six low runs, (\d+) in the high', rr); N['X12_ALLSTOPS_LO'], N['X12_ALLSTOPS_HI'] = m.groups()
# ---- sheet 13: the passing speeds of the nineteen bins of sheets 9 and 10 (score-13.out, looks/brier-13.out); no new run
if os.path.exists(U + 'score-13.out'):
    sc13 = rd('score-13.out'); NM13 = {'H': 'the wedges', 'M': 'the mouth', 'N': 'the inner ring', 'U': 'the outer ring', 'F': 'far above'}
    def words13(c):
        if c.startswith('P-only-'): return NM13[c[-1]] + ' alone'
        if c == 'P-but-F': return 'all four places near the hole'
        if c.startswith('P-but-'): return 'everywhere but in ' + NM13[c[-1]]
        k = [NM13[x] for x in c[2:]]; return (k[0] + ' and ' + k[1]) if len(k) == 2 else (k[0] + ', ' + k[1] + ' and ' + k[2])
    rows13 = re.findall(r'(?m)^(\S+) +mouth (stiff|free) +rate +([\d.]+) \+- ([\d.]+) -> +([\d.]+) \+- ([\d.]+), times ([\d.]+) \+- ([\d.]+); speed ([\d.]+) \+- ([\d.]+) -> ([\d.]+) \+- ([\d.]+), times ([\d.]+) \+- ([\d.]+); thicker by ([\d.]+) \+- ([\d.]+); speed at 2,000 over the stone\'s ([\d.]+)', sc13); assert len(rows13) == 19
    th13 = [float(r[14]) for r in rows13]; sm13 = [float(r[16]) for r in rows13 if r[1] == 'stiff']; fm13 = [float(r[16]) for r in rows13 if r[1] == 'free']; sr13 = [float(r[12]) for r in rows13]
    N['X13_TH_LO'], N['X13_TH_HI'], N['X13_SM_LO'], N['X13_SM_HI'], N['X13_FM_LO'], N['X13_FM_HI'], N['X13_S_LO'], N['X13_S_HI'] = '%.3f' % min(th13), '%.3f' % max(th13), '%.3f' % min(sm13), '%.3f' % max(sm13), '%.3f' % min(fm13), '%.3f' % max(fm13), '%.3f' % min(sr13), '%.3f' % max(sr13)
    N['X13_BINS'] = str(len(rows13)); N['X13_SM_BINS'], N['X13_FM_BINS'] = str(len(sm13)), str(len(fm13))
    m = re.search(r'(?m)^ 1\. HELD .*\[(\d+) of 19\]', sc13); N['X13_L1'] = m.group(1); m = re.search(r'(?m)^ 2\. HELD .*\[(\d+) of 19\]', sc13); N['X13_L2'] = m.group(1)
    m = re.search(r'rank correlation ([\d.]+)\]', sc13); N['X13_RHO'] = m.group(1)
    v13 = dict(re.findall(r'(?m)^ ?(\d)\. (HELD|FAILED)', sc13)); assert [k for k in sorted(v13) if v13[k] == 'FAILED'] == ['6'], 'the write-up says: line 6 failed'
    hi = max(rows13, key=lambda r: float(r[16]) if r[1] == 'stiff' else 0); N['X13_L3_ERRS'] = f1((1.12 * math.sqrt(8.0) - float(hi[8])) / float(hi[9])); N['X13_L3_BIN'] = words13(hi[0])
    lo = min(rows13, key=lambda r: float(r[16]) if r[1] == 'free' else 9); N['X13_L6_BIN'] = words13(lo[0]); lowest = min(rows13, key=lambda r: float(r[12])); N['X13_S_LO_BIN'] = words13(lowest[0])
    b13 = rd('looks/brier-13.out'); m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+); of one half on every line: ([\d.]+)', b13); N['X13_BRIER'], N['X13_BRIER_MEAN'], N['X13_BRIER_HALF'] = m.groups(); assert N['X13_BRIER'] == N['SC13_BRIER'] and N['X13_BRIER_MEAN'] == N['SC13_FLATBRIER']
    T['SPEEDS19'] = '\n'.join('| %s | %s | %s → %s | %s ± %s | %s → %s | %s ± %s | %s ± %s | %s |' % (words13(r[0]), 'stiff' if r[1] == 'stiff' else 'free', r[2], r[4], r[6], r[7], r[8], r[10], r[12], r[13], r[14], r[15], r[16]) for r in rows13)
    s6 = rd('score-6.out'); st6 = []
    for c, hole in (('S-mur0.3-low', 8), ('S-mur0.3-high', 8), ('R1-high8', 8), ('R2-0.3-low', 12), ('R2-0.3-high', 12), ('R4-0.3-low', 8), ('R4-0.3-high', 8), ('R7', 10), ('R7lid', 10)):
        m = re.search(r'(?m)^%s +\d+ +[\d.]+ \+- [\d.]+ +([\d.]+) \+- ' % re.escape(c), s6); st6.append(float(m.group(1)) / math.sqrt(hole))
    N['X13_SIX_LO'], N['X13_SIX_HI'], N['X13_SIX_SETS'] = '%.2f' % min(st6), '%.2f' % max(st6), {9: 'nine'}[len(st6)]
    nu = rd('looks/nine-unseen-look.out')
    m = re.search(r'the nine bins of sheet 10 alone: the stream ([\d.]+) to ([\d.]+) times as thick; rank correlation of the speed\'s ratio with the rate\'s ([\d.]+)', nu); N['X13_Q_TH_LO'], N['X13_Q_TH_HI'], N['X13_Q_RHO'] = m.groups()
    m = re.search(r'the larger part of the gain in rate in (\d+) of the 19 bins; the thickening is the larger in (\d+)', nu); N['X13_BIG'], N['X13_SMALL'] = m.groups()
    m = re.search(r'the ten bins with a stiff mouth ([\d.]+) to ([\d.]+); the nine with a free mouth ([\d.]+) to ([\d.]+)', nu); N['X13_SM4_LO'], N['X13_SM4_HI'], N['X13_FM4_LO'], N['X13_FM4_HI'] = m.groups()
    N['X13_SM_LO2'], N['X13_SM_HI2'] = f2(N['X13_SM_LO']), ('%.2f' % (math.ceil(float(N['X13_SM_HI']) * 100) / 100))
    pl = rd('looks/speed-pairs-look.out')
    for word, K in (('the mouth', 'M'), ('the inner ring', 'N'), ('the outer ring', 'U'), ('the wedges', 'H')):
        seg = pl[pl.index('stiff rolling in %s:' % word):]; seg = seg.split('\nstiff rolling in ', 1)[0]
        for tag, T2 in (('2,000', '2'), ('4,000', '4')):
            m = re.search(r'with %s discs: from ([\d.]+) to ([\d.]+); slower in (\d) of (\d) pairs, faster in (\d); in 100: ([+-]\d+) to ([+-]\d+); the pair nearest to one is ([\d.]+) errors from it' % tag, seg); assert m and m.group(4) == '9', (word, tag)
            a, b = abs(int(m.group(6))), abs(int(m.group(7))); N['X13P_%s_A%s' % (K, T2)], N['X13P_%s_B%s' % (K, T2)] = str(min(a, b)), str(max(a, b)); N['X13P_%s_SLOWER%s' % (K, T2)], N['X13P_%s_FASTER%s' % (K, T2)], N['X13P_%s_ERR%s' % (K, T2)] = m.group(3), m.group(5), m.group(8)
    assert N['X13P_M_SLOWER2'] == '9' and N['X13P_U_SLOWER2'] == '9' and N['X13P_N_SLOWER2'] == '8' and N['X13P_H_FASTER2'] == '9', 'the write-up says: slower in nine pairs of nine for the mouth and the outer ring, eight for the inner ring; faster in nine for the wedges'
    # the plain reader's narrow look of 8 December: the twentieth bin, which the sheet's list lacks, and its one thing counted (looks made after the score)
    tw = rd('looks/twentieth-bin-look.out'); F20 = dict(re.findall(r'(?m)^FIG (\w+) ([\d.]+)', tw))
    N['X13B_Q'], N['X13B_S'], N['X13B_TH'], N['X13B_STONE'] = [up(F20[k], 3) for k in ('q', 's', 'th', 'stone')]; N['X13B_N1'], N['X13B_N2'], N['X13B_BIG'] = F20['n1'], F20['n2'], F20['big']; N['X13B_RHO20'], N['X13B_RHO10'] = up(F20['rho20'], 3), up(F20['rho10'], 3)
    N['X13B_Q_PCT'], N['X13B_S_PCT'], N['X13B_TH_PCT'] = [up(100 * (float(F20[k]) - 1), 0) for k in ('q', 's', 'th')]
    assert float(F20['th']) > float(N['X13_TH_HI']) and float(F20['th']) > 1.07 and int(F20['n1']) == 19 and float(F20['th']) - 1 > float(F20['s']) - 1, 'the write-up says: the twentieth bin\'s stream thickens more than any of the nineteen, outside the line\'s band, and by more than its discs gain speed'
    tp = rd('looks/thick-pairs-look.out')
    for K in 'MNUH':
        m = re.search(r'(?m)^FIG %s_2000 rate ([\d.]+) to ([\d.]+) \(lower in (\d) of 9\); speed ([\d.]+) to ([\d.]+); thickness ([\d.]+) to ([\d.]+) \(thinner in (\d) of 9\); the thinning is the larger part of the loss in (\d) of the (\d) pairs that lose rate' % K, tp)
        qa, qb, low, va, vb, ta, tb, thin, more, lose = m.groups(); pc = lambda x: up(abs(100 * (float(x) - 1)), 0)
        N['X13T_%s_Q_A' % K], N['X13T_%s_Q_B' % K] = sorted((pc(qa), pc(qb)), key=int); N['X13T_%s_TH_A' % K], N['X13T_%s_TH_B' % K] = sorted((pc(ta), pc(tb)), key=int); N['X13T_%s_LOW' % K], N['X13T_%s_THIN' % K], N['X13T_%s_MORE' % K], N['X13T_%s_LOSE' % K] = low, thin, more, lose
    assert (N['X13T_N_MORE'], N['X13T_N_LOSE'], N['X13T_M_MORE'], N['X13T_M_LOSE'], N['X13T_U_MORE'], N['X13T_U_LOSE'], N['X13T_H_THIN'], N['X13T_H_LOW']) == ('9', '9', '8', '9', '2', '9', '9', '0'), 'the write-up says: the thinner stream is the larger part in nine pairs of nine for the inner ring, eight of nine for the mouth, two of nine for the outer ring; stiff wedges thin the stream in nine of nine and lower no rate'
# ---- the checker's sixth look (reader/forces-look-report.md) and the second program's own count of its stops
if os.path.exists(U + 'reader/forces-look-report.md'):
    fr = rd('reader/forces-look-report.md')
    m = re.search(r'\*\*(\d+) figures of the two scores compared \((\d+) and (\d+)\); none differs\.\*\*', fr); N['CK6_FIGS'], N['CK6_FIGS11'], N['CK6_FIGS12'] = m.groups()
    m = re.search(r'(\d+) of (\d+) figures are rounded twice', fr); N['CK6_TWICE'], N['CK6_TABLEFIGS'] = m.groups()
    m = re.search(r'against the program\'s own samples in (\d+) running runs: within ([\d.]+) in 100', fr); N['CK6_BOTTOM_RUNS'], N['CK6_BOTTOM_PCT'] = m.groups()
    m = re.search(r'(\d+) in 100 of its "running" steps are the first quarter of a longer gap', fr); N['CK6_HESIT'] = m.group(1)
    m = re.search(r'the pressure over the hole is ([\d.]+) ± ([\d.]+) and ([\d.]+) ± ([\d.]+): times ([\d.]+) ± ([\d.]+); the rate inside them ([\d.]+) and ([\d.]+) \(times ([\d.]+) ± ([\d.]+)\)', fr)
    N['CK6_FULL_LO'], N['CK6_FULL_LO_SE'], N['CK6_FULL_HI'], N['CK6_FULL_HI_SE'], N['CK6_FULL_R'], N['CK6_FULL_R_SE'], N['CK6_FULL_RATE_LO'], N['CK6_FULL_RATE_HI'], N['CK6_FULL_RATE_R'], N['CK6_FULL_RATE_R_SE'] = m.groups()
    m = re.search(r'stopped (\d+) times at 2,000 discs, not (\d+)', fr); assert m.group(2) == N['X12_STOPS_LO']; N['CK6_STOPS_LO'] = m.group(1)
    m = re.search(r'at the plane the passing discs\' own speeds, from the lists, are ([\d.]+) and ([\d.]+)', fr, flags=re.I); assert (m.group(1), m.group(2)) == (N['X11V_STIFF_PL_LO'], N['X11V_STIFF_PL_HI']), 'the checker\'s speeds at the plane are not my look\'s'
    rr = rd('replica/replica-rr-report.md'); rows = re.findall(r'(?m)^\|(low|high)\|\d+\|[\d.]+\|(\d+) \((\d+)\)\|', rr); assert len(rows) == 12
    N['X12_OWNSTOPS_LO'] = str(sum(int(c) for a, b, c in rows if a == 'low')); N['X12_OWNSTOPS_HI'] = str(sum(int(c) for a, b, c in rows if a == 'high')); assert N['X12_OWNSTOPS_LO'] == N['CK6_STOPS_LO'], (N['X12_OWNSTOPS_LO'], N['CK6_STOPS_LO'])
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
