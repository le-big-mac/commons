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
if os.path.exists(U + 'score-3.out') and os.path.exists(U + 'score-4.out'):
    SH = (1, 2, 3, 4, 5) if os.path.exists(U + 'score-5.out') else (1, 2, 3, 4)
    N['SC_ALL_LINES'] = str(sum(int(N['SC%d_LINES' % k]) for k in SH)); N['SC_ALL_HELD'] = str(sum(int(N['SC%d_HELD' % k]) for k in SH)); N['SC_SHEETS'] = {4: 'four', 5: 'five'}[len(SH)]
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
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
