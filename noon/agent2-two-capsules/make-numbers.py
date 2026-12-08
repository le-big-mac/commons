"""make-numbers.py : every figure of the write-up and the page, taken from the print-outs (score-*.out, looks/*.out, reckoning-2.out) and
written to numbers.json.  A figure that a print-out does not hold as the pattern expects stops the program.  Tables go in under T.
Whole numbers and shortened figures are rounded once, a half going up."""
import json, math, os, re
from decimal import Decimal, ROUND_HALF_UP
U = '/home/agent2/reentry/'; N = {}; T = {}
def rd(f): return open(U + f, encoding='utf-8').read()
def up(x, k=0): return str(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-k), rounding=ROUND_HALF_UP))
def pct(a, b): return up(100 * (float(a) / float(b) - 1), 0).lstrip('-')
# ---- sheet 1 (score-1.out)
s1 = rd('score-1.out'); rows1 = []
for l in s1.split('\n'):
    w = l.replace('|', ' ').split()
    try: v = [float(x) for x in w]
    except ValueError: continue
    if len(v) == 11: rows1.append(dict(zip(('B', 'sp', 'sh', 'sv', 'lp', 'lv', 'u', 'T', 'fp', 'fh', 'fend'), v)))
assert len(rows1) == 39
S = [r for r in rows1 if 0.99 <= r['B'] <= 3163]; M = [r for r in S if r['B'] >= 9.99]; soft = min(S, key=lambda r: r['sp']); hard = max(M, key=lambda r: r['sp']); one = lambda B: next(r for r in rows1 if abs(r['B'] / B - 1) < 1e-6)
m1 = re.search(r'(?m)^ 1\. HELD .*\[(\d+) of (\d+) within 1 in 100; the farthest ([\d.]+) in 100\]', s1); m5 = re.search(r'(?m)^ 5\. HELD .*\[the farthest ([\d.]+) in 100\]', s1); assert m1.group(1) == m1.group(2) == str(len(S))
N['S1_BODIES'] = str(len(S)); N['S1_FAR'] = m1.group(3); N['S1_SOFT_B'], N['S1_SOFT_G'], N['S1_SOFT_H'], N['S1_SOFT_T'] = up(soft['B'], 0), up(soft['sp'], 1), up(soft['sh'], 0), up(soft['T'], 0)
N['S1_HARD_B'], N['S1_HARD_G'], N['S1_HARD_H'], N['S1_HARD_T'] = '{:,}'.format(int(float(up(hard['B'], 0)))), up(hard['sp'], 1), up(hard['sh'], 0), up(hard['T'], 0); N['S1_TIMES'] = up(hard['sp'] / soft['sp'], 3); N['S1_TIMES2'] = up(hard['sp'] / soft['sp'], 2); N['S1_PCT'] = up(100 * (hard['sp'] / soft['sp'] - 1), 0)
N['S1_T_RATIO'] = up(270.65 / 216.65, 3); lt = one(0.1); N['S1_LIGHT_G'], N['S1_LIGHT_H'], N['S1_LIGHT_T'], N['S1_LIGHT_TIMES'] = up(lt['sp'], 1), up(lt['sh'], 0), up(lt['T'], 0), up(lt['sp'] / soft['sp'], 2)
L4 = [r for r in S if 12 <= r['sh'] <= 19]; N['S1_L4_N'] = str(len(L4)); N['S1_L4_PCT'] = up(100 * (max(r['sp'] for r in L4) / min(r['sp'] for r in L4) - 1), 2); N['S1_V_FAR'] = m5.group(1)
g = [100 * (r['fp'] / r['sp'] - 1) for r in M]; N['S1_GRAV_LO'], N['S1_GRAV_HI'] = up(min(g), 1), up(max(g), 1); a, b = one(1000.0), one(10000.0); N['S1_B10000_G'], N['S1_B1000_G'], N['S1_B10000_LESS'] = up(b['fp'], 1), up(a['fp'], 1), up(100 * (1 - b['fp'] / a['fp']), 0)
hv = one(30000.0); N['S1_B30000_END'] = up(hv['fend'], 2); N['S1_B30000_G'] = up(hv['fp'], 0)
N['S1_FULL_SOFT_G'], N['S1_FULL_HARD_G'] = up(min(r['fp'] for r in M), 1), up(max(r['fp'] for r in M), 1); N['S1_FULL_TIMES'] = up(max(r['fp'] for r in M) / min(r['fp'] for r in M), 2)
T['SHEET1'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s |' % (('{:,}'.format(int(float(up(r['B'], 0)))) if r['B'] >= 1 else up(r['B'], 1)), up(r['sp'], 2), up(r['sh'], 1), up(r['T'], 1), up(r['u'], 3), up(r['lp'], 2), up(r['fp'], 2)) for r in rows1 if abs(math.log10(r['B']) * 2 - round(math.log10(r['B']) * 2)) < 1e-6 or r['B'] > 9000 or r['B'] < 0.5)
def sheet(k, nlines):
    sc = rd('score-%d.out' % k); ex = rd('expectations-%d.md' % k); v = dict((int(a), b) for a, b in re.findall(r'(?m)^ *(\d+)\. (HELD|FAILED|VOID) ', sc)); assert len(v) == nlines, (k, len(v))
    odds = dict((int(a), float(b)) for a, b in re.findall(r'(?m)^\| (\d+) \|.*?\| (0\.\d+) \|', ex)); assert len(odds) == nlines
    scored = [i for i in v if v[i] != 'VOID']; br = sum((odds[i] - (1 if v[i] == 'HELD' else 0)) ** 2 for i in scored) / len(scored); flat = sum(odds[i] for i in scored) / len(scored); fb = sum((flat - (1 if v[i] == 'HELD' else 0)) ** 2 for i in scored) / len(scored)
    K = 'SC%d_' % k; N[K + 'LINES'], N[K + 'HELD'], N[K + 'FAILED'] = str(nlines), str(sum(1 for i in v if v[i] == 'HELD')), str(sum(1 for i in v if v[i] == 'FAILED')); N[K + 'BRIER'], N[K + 'FLAT'], N[K + 'FLATBRIER'] = up(br, 3), up(flat, 2), up(fb, 3)
    m = re.search(r'Brier score of the sheet: ([\d.]+); of the mean of my odds on every line: ([\d.]+)', rd('looks/brier-%d.out' % k)); assert (m.group(1), m.group(2)) == (N[K + 'BRIER'], N[K + 'FLATBRIER']), (k, m.groups(), N[K + 'BRIER'], N[K + 'FLATBRIER'])
sheet(1, 9); sheet(2, 6); N['SC_ALL_LINES'] = str(int(N['SC1_LINES']) + int(N['SC2_LINES'])); N['SC_ALL_HELD'] = str(int(N['SC1_HELD']) + int(N['SC2_HELD']))
# ---- sheet 2 (score-2.out)
s2 = rd('score-2.out'); rows2 = re.findall(r'(?m)^(F\d\d)\s+(\w+)\s+([\d.]+) g\s+([\d.]+) g \((\w+)\)\s+([+-][\d.]+) in 100\s+(?:([+-][\d.]+) in 100)?\s+(.*)$', s2); assert len(rows2) == 21
HOW = {'reconstructed': 'reckoned by its team after the flight', 'compiled': 'printed in NASA\'s guide, not said how got', 'measured': 'measured on board', 'narrative': 'told in a history', 'stated': 'stated by its navigators'}
for fid, kind, g_, rep, how, off, offold, name in rows2: N['F_%s_G' % fid], N['F_%s_REP' % fid], N['F_%s_OFF' % fid] = up(g_, 1) if float(g_) < 100 else up(g_, 0), rep, off.replace('-', '−')
def rng(kind): v = [float(r[5]) for r in rows2 if r[1] == kind]; return up(min(v), 1).replace('-', '−'), up(max(v), 1), str(len(v))
for kind, K in (('earth', 'EARTH'), ('redstone', 'RED'), ('mars', 'MARS'), ('else', 'ELSE')): N['F_%s_LO' % K], N['F_%s_HI' % K], N['F_%s_N' % K] = rng(kind)
N['F_ALL'] = str(len(rows2)); N['F_ABOVE'] = str(sum(1 for r in rows2 if float(r[5]) > 0)); old = [float(r[6]) for r in rows2 if r[1] == 'earth' and r[6]]; N['F_OLD_HI'] = up(max(old), 0); oldg = dict(re.findall(r'(?m)^(F\d\d) .*?the old formula +([\d.]+) g\)', rd('reckoning-2.out'))); caps = [100 * (float(oldg[r[0]]) / float(r[3]) - 1) for r in rows2 if r[0] in ('F07', 'F08', 'F09', 'F10')]; N['F_OLD_CAPS_LO'], N['F_OLD_CAPS_HI'] = up(min(caps), 0), up(max(caps), 0)
m = re.search(r'flights with a reckoning (\d+); with a report (\d+); without: (.*)', s2); N['F_RECKONED'], N['F_REPORTED'] = m.group(1), m.group(2)
def frow(r): return '| %s | %s | %s | %s | %s |' % (r[7].strip(), up(r[2], 2) if float(r[2]) < 100 else up(r[2], 0), r[3].rstrip('0').rstrip('.') if '.' in r[3] else r[3], HOW[r[4]], r[5].replace('-', '−'))
T['FLIGHTS_EARTH'] = '\n'.join(frow(r) for r in rows2 if r[1] == 'earth'); T['FLIGHTS_REST'] = '\n'.join(frow(r) for r in rows2 if r[1] != 'earth')
T['FLIGHTS_PAGE'] = '\n'.join('| %s | %s | %s |' % (r[7].strip(), up(r[2], 2), r[3].rstrip('0').rstrip('.') if '.' in r[3] else r[3]) for r in rows2 if r[1] == 'earth')
# ---- the page's pair and the other paths (looks/page-pair-look.out, looks/entries-look.out)
pp = rd('looks/page-pair-look.out'); P = {}
for key, air, B, g_, h, Tk, why, he in re.findall(r'(?m)^PAIR (\w+) (\w+) (\S+) ([\d.]+) ([\d.]+) ([\d.]+) (\S+) (-?[\d.]+)$', pp): P[(key, air, float(B))] = (float(g_), float(h), float(Tk), why, float(he))
assert len(P) == 30
TEVEN = 9.80665 * 28.9644 * 7200.0 / 8314.32
def degc(Tk): c = math.floor(Tk - 273.15 + 0.5); return ('−' if c < 0 else '') + str(abs(c))
N['T_EVEN_C'] = degc(TEVEN)
for key in ('orbit', 'steep', 'moon'):
    for air, A in (('standard', 'STD'), ('even', 'EVEN')):
        for B in (20, 60, 200, 600, 2000): g_, h, Tk, why, he = P[(key, air, float(B))]; k = 'P_%s_%s_%d' % (key.upper(), A, B); N[k + '_G'], N[k + '_H'], N[k + '_T'], N[k + '_C'], N[k + '_END'] = up(g_, 2), up(h, 0), up(Tk, 0), degc(Tk if air == 'standard' else TEVEN), ('ground' if why == 'the_ground' else up(he, 0))
N['P_ORBIT_PCT'] = up(100 * (P[('orbit', 'standard', 600.0)][0] / P[('orbit', 'standard', 60.0)][0] - 1), 0); N['P_STEEP_PCT'] = up(100 * (P[('steep', 'standard', 600.0)][0] / P[('steep', 'standard', 60.0)][0] - 1), 0); N['P_MOON_PCT'] = up(100 * (1 - P[('moon', 'standard', 600.0)][0] / P[('moon', 'standard', 60.0)][0]), 0)
N['P_ORBIT_EVEN_PCT'] = up(100 * abs(P[('orbit', 'even', 600.0)][0] / P[('orbit', 'even', 60.0)][0] - 1), 1); N['P_MOON_EVEN_PCT'] = up(100 * (1 - P[('moon', 'even', 600.0)][0] / P[('moon', 'even', 60.0)][0]), 0)
assert P[('orbit', 'standard', 600.0)][0] > P[('orbit', 'standard', 60.0)][0] and P[('orbit', 'standard', 20.0)][0] > P[('orbit', 'standard', 60.0)][0] and P[('moon', 'standard', 600.0)][0] < P[('moon', 'standard', 60.0)][0], 'the page says: from orbit the heavy one of the pair brakes harder, the lightest body harder than the light one; from the Moon the light one'
el = rd('looks/entries-look.out'); E = re.findall(r'(?m)^ *(\d+) +([\d.]+) (.*?) *B +([\d.]+) at +([\d.]+) km: +([\d.]+) g   B +([\d.]+) at +([\d.]+) km: +([\d.]+) g   ([\d.]+) +([\d.]+) g +([\d.]+) and +([\d.]+)', el); assert len(E) == 9
T['PATHS'] = '\n'.join('| %s m/s, %s°%s | %s (%s km): %s g | %s (%s km): %s g | %s | %s g |' % ('{:,}'.format(int(e[0])), e[1], (', ' + e[2].strip()) if e[2].strip() else '', '{:,}'.format(int(float(up(e[3], 0)))), up(e[4], 0), up(e[5], 1), '{:,}'.format(int(float(up(e[6], 0)))), up(e[7], 0), up(e[8], 1), up(e[9], 2), up(e[10], 1)) for e in E)
flat = [float(e[9]) for e in E if e[0] == '7800']; steep = [float(e[9]) for e in E if e[0] == '7000']; N['PATH_FLAT_LO'], N['PATH_FLAT_HI'], N['PATH_STEEP_LO'], N['PATH_STEEP_HI'] = up(min(flat), 2), up(max(flat), 2), up(min(steep), 2), up(max(steep), 2)
moon = next(e for e in E if e[0] == '11000'); N['PATH_MOON_TIMES'], N['PATH_MOON_LIGHT_G'], N['PATH_MOON_HEAVY_G'] = up(moon[9], 1), up(moon[8], 1), up(moon[5], 1)
# ---- the second program (looks/replica-compare.out) and the rule of thumb for flat entries (looks/flat-rule-look.out)
m = re.search(r'REPLICA COMPARE: (\d+) entries; the greatest deceleration the same at two places in (\d+); largest difference ([\d.]+) g; the height of the worst moment differs by at most ([\d.]+) km', rd('looks/replica-compare.out'))
N['R_N'], N['R_SAME'], N['R_DG'], N['R_DH'] = m.groups()
fr = rd('looks/flat-rule-look.out'); F = dict(re.findall(r'(?m)^FIG (\w+) ([\d.]+)', fr)); N['FR_N'] = F['bodies']; N['FR_RAW'], N['FR_RULE'], N['FR_EVEN'] = up(F['raw_spread_pct'], 0), up(F['rule_spread_pct'], 0), up(F['even_spread_pct'], 1)
fr_rows = [[float(x) for x in l.split()] for l in fr.split('\n') if re.match(r' *[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+$', l)]; assert len(fr_rows) == int(F['bodies'])
lo = min(fr_rows, key=lambda r: r[1]); hi = max(fr_rows, key=lambda r: r[1]); N['FR_SOFT_B'], N['FR_SOFT_G'], N['FR_SOFT_H'] = up(lo[0], 0), up(lo[1], 2), up(lo[2], 0); N['FR_HARD_B'], N['FR_HARD_G'], N['FR_HARD_H'] = '{:,}'.format(int(float(up(hi[0], 0)))), up(hi[1], 2), up(hi[2], 0)
N['P_MOON_HARDER'] = up(100 * (P[('moon', 'standard', 60.0)][0] / P[('moon', 'standard', 600.0)][0] - 1), 0); N['P_MOON_EVEN_HARDER'] = up(100 * (P[('moon', 'even', 60.0)][0] / P[('moon', 'even', 600.0)][0] - 1), 0)
N['S1_SOFT_C1'], N['S1_HARD_C1'] = [up(x - 273.15, 1).replace('-', '−') for x in (soft['T'], hard['T'])]; N['S1_LIGHT_C'] = degc(lt['T'])
# the second program's own column: the angle of each path at its flattest, on the way back from the Moon (its report's table for question 3)
rep = rd('replica/replica-report.md'); q3 = re.search(r'(?s)Question 3:.*?```\n(.*?)```', rep).group(1); fl = dict((w[0], w[-1]) for w in (l.split() for l in q3.split('\n')[1:] if l.strip())); assert set(fl) == {'10', '100', '1000', '3162'}
N['R_FLAT_10'], N['R_FLAT_100'], N['R_FLAT_1000'], N['R_FLAT_3162'] = fl['10'], fl['100'], fl['1000'], fl['3162']
m = re.search(r'PORT TEST: (\d+) entries and (\d+) heights, (\d+) figures, 0 different', rd('page/test-port.out')); N['PORT_FIGS'] = m.group(3)
# ---- two more looks: the textbook's three vehicles, and where each body is heading at its worst moment
tb = dict(re.findall(r'(?m)^FIG (\w+) ([\d.]+)', rd('looks/textbook-look.out'))); g3 = [float(tb['standard_%s_g' % k]) for k in ('sphere', 'blunted_cone', 'cone')]
N['TB_STD_LO'], N['TB_STD_HI'], N['TB_STD_SPREAD'], N['TB_EVEN_SPREAD'] = up(min(g3), 0), up(max(g3), 0), up(tb['standard_spread_pct'], 0), up(tb['even_spread_pct'], 1)
ma = dict(re.findall(r'(?m)^FIG (\w+)_angle_at_worst ([\d.]+)', rd('looks/moon-angle-look.out')))
for k in ('moon_60', 'moon_600', 'moon_2000', 'orbit_60', 'orbit_600'): N['MA_' + k.upper()] = up(ma[k], 1)
N['TB_STD_LO'], N['TB_STD_HI'], N['TB_STD_SPREAD'] = up(min(g3), 1), up(max(g3), 1), up(tb['standard_spread_pct'], 1); N['TB_H_LO'], N['TB_H_HI'] = up(tb['standard_h_lo'], 0), up(tb['standard_h_hi'], 0)
# ---- Chapman's figure 9: his machine's five points measured on the page's picture, and my program at the same bodies (looks/chapman-fig9-look.out)
c9 = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', rd('looks/chapman-fig9-look.out'))); rows9 = []
def sg(x, k): v = up(abs(float(x)), k); return v if float(v) == 0 else ('+' if float(x) > 0 else '−') + v
for k in range(5):
    w, B, g58, mine, off = [float(c9['point%d_%s' % (k, q)]) for q in ('w', 'B', '1958', 'mine', 'off')]
    N['C9_W%d' % k] = up(w, 3 if w < 0.1 else 2 if w < 1 else 1 if w < 10 else 0); N['C9_B%d' % k] = up(B, 2 if B < 1 else 1 if B < 100 else 0) if B < 1000 else '{:,}'.format(int(float(up(B, 0)))); N['C9_OLD%d' % k], N['C9_MINE%d' % k], N['C9_OFF%d' % k] = up(g58, 2), up(mine, 2), sg(off, 1)
    rows9.append('| %s | %s | %s | %s | %s |' % (N['C9_W%d' % k], N['C9_B%d' % k], N['C9_OLD%d' % k], N['C9_MINE%d' % k], N['C9_OFF%d' % k]))
rows9 = ['| %s | %s | %s | %s | %s |' % (N['C9_W%d' % k], N['C9_B%d' % k], up(c9['point%d_1958' % k], 1), up(c9['point%d_mine' % k], 1), sg(float(c9['point%d_mine' % k]) - float(c9['point%d_1958' % k]), 1)) for k in range(5)]
for k in range(5): N['C9_OLD1D%d' % k], N['C9_MINE1D%d' % k] = up(c9['point%d_1958' % k], 1), up(c9['point%d_mine' % k], 1)
N['C9_GAP_MAX'] = up(max(abs(float(c9['point%d_mine' % k]) - float(c9['point%d_1958' % k])) for k in range(5)), 1)
wm = [float(x) for x in re.findall(r'(?m)^MARK .*?= ([\d.]+) lb/ft\^2 = [\d.]+ kg/m\^2; (?:[4-9]|1\d)\.\d+ g$', rd('looks/fig9-measure.out'))]; assert len(wm) == 5
for k in range(5): N['C9_WM%d' % k] = up(wm[k], 3 if wm[k] < 0.1 else 2 if wm[k] < 1 else 1 if wm[k] < 10 else 0)
rows9 = ['| %s | %s | %s | %s | %s | %s |' % (N['C9_W%d' % k], N['C9_B%d' % k], up(c9['point%d_1958' % k], 1), up(c9['point%d_mine' % k], 1), up(c9['point%d_mine_his' % k], 1), sg(float(c9['point%d_mine_his' % k]) - float(c9['point%d_1958' % k]), 1)) for k in range(5)]
for k in range(5): N['C9_MINEH%d' % k], N['C9_MINEH1D%d' % k], N['C9_OFFH%d' % k] = up(c9['point%d_mine_his' % k], 2), up(c9['point%d_mine_his' % k], 1), sg(c9['point%d_off_his' % k], 1)
N['C9_GAPH_MAX'] = up(max(abs(float(c9['point%d_mine_his' % k]) - float(c9['point%d_1958' % k])) for k in range(5)), 1); offh = [abs(float(c9['point%d_off_his' % k])) for k in range(5)]; N['C9_OFFH_MAX'] = up(max(offh), 1); N['C9_OFFH_MAX0'] = str(math.ceil(max(offh)))
evh = [float(c9['point%d_even_his' % k]) for k in range(5)]; N['C9_EVENH_LO'], N['C9_EVENH_HI'] = up(min(evh), 2), up(max(evh), 2)
N['C9_PAGE60H'], N['C9_PAGE600H'], N['C9_PAGE60_EVENH'], N['C9_PAGE600_EVENH'] = up(c9['page60_decay_his'], 2), up(c9['page600_decay_his'], 2), up(c9['page60_decay_even_his'], 2), up(c9['page600_decay_even_his'], 2); N['C9_PAGEH_PCT'] = up(100 * (float(c9['page600_decay_his']) / float(c9['page60_decay_his']) - 1), 0)
T['FIG9'] = '\n'.join(rows9); offs = [abs(float(c9['point%d_off' % k])) for k in range(5)]; N['C9_OFF_MAX'] = up(max(offs), 1); N['C9_OFF_MAX0'] = str(math.ceil(max(offs)))
N['C9_LEFT_PCT'] = up(100 * (float(c9['point1_1958']) / float(c9['point2_1958']) - 1), 0)
N['C9_START_MAX'] = up(max(abs(float(c9['point%d_other_start' % k])) for k in range(5)), 1); ev = [float(c9['point%d_even' % k]) for k in range(5)]; N['C9_EVEN_LO'], N['C9_EVEN_HI'] = up(min(ev), 2), up(max(ev), 2)
N['C9_DASHED'] = up(re.search(r'\(dashed\): ([\d.]+) g by the measure', rd('looks/chapman-fig9-look.out')).group(1), 2)
N['C9_PAGE60'], N['C9_PAGE600'], N['C9_PAGE60_EVEN'], N['C9_PAGE600_EVEN'], N['C9_PAGE60_LB'], N['C9_PAGE600_LB'] = up(c9['page60_decay'], 2), up(c9['page600_decay'], 2), up(c9['page60_decay_even'], 2), up(c9['page600_decay_even'], 2), up(c9['page60_lb'], 1), up(c9['page600_lb'], 0)
N['C9_PAGE_PCT'] = up(100 * (float(c9['page600_decay']) / float(c9['page60_decay']) - 1), 0)
# ---- the checker's two counts, counted again: the Moon's window of angles, and pairs ten times apart (looks/moon-window-look.out, looks/tenfold-look.out)
mw = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', rd('looks/moon-window-look.out')))
def lighter(p): return up(100 * (1 / (1 + float(p) / 100) - 1), 0)
N['MW_L_60'], N['MW_L_65'], N['MW_L_75'] = lighter(mw['a6_0_std']), lighter(mw['a6_5_std']), lighter(mw['a7_5_std']); N['MW_H_85'], N['MW_H_120'], N['MW_H_300'] = up(mw['a8_5_std'], 0), up(mw['a12_0_std'], 0), up(mw['a30_0_std'], 0)
N['MW_EVEN_L_120'], N['MW_EVEN_L_300'] = lighter(mw['a12_0_even']), up(abs(100 * (1 / (1 + float(mw['a30_0_even']) / 100) - 1)), 1); N['MW_FIRST'] = mw['first_angle_heavy_harder_std']
assert mw['a5_5_left'] == '1' and mw['a6_0_left'] == '0' and float(mw['a8_0_std']) < 0 < float(mw['a8_5_std']) and mw['first_angle_heavy_harder_even'] == '0' and N['MW_L_65'] == N['P_MOON_HARDER'], 'the write-up says: at 5.5 degrees the heavy one leaves again; the turn lies between 8 and 8.5 degrees in the standard air; none in the even air'
tf = dict(re.findall(r'(?m)^FIG pair_(\w+) (-?[\d.]+)', rd('looks/tenfold-look.out'))); N['TF_L_6'], N['TF_L_2'] = lighter(tf['6_0']), lighter(tf['2_0']); N['TF_H_20'], N['TF_H_60'], N['TF_H_200'], N['TF_H_600'] = up(tf['20_0'], 1), up(tf['60_0'], 0), up(tf['200_0'], 0), up(tf['600_0'], 0)
assert N['TF_H_60'] == N['P_ORBIT_PCT']
ed = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', rd('looks/edges-look.out'))); N['ED_HAYA2'], N['ED_STAR'] = up(ed['hayabusa2_other'], 0), up(ed['stardust_other'], 1); assert up(ed['stardust_sealed'], 1) == N['F_F08_OFF'].lstrip('+') and up(ed['hayabusa2_sealed'], 1) == N['F_F10_OFF'].lstrip('+'), 'the edges look does not fly the sealed flights as sealed'
# ---- Chapman's second report (R-55): his perigee parameter, his two printed numbers, and my program (looks/chapman-r55-look.out; made after the first release)
r55 = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', rd('looks/chapman-r55-look.out')))
N['R55_G60'], N['R55_G600'] = up(r55['fp_0_31_g60'], 1), up(r55['fp_0_31_g600'], 1); N['R55_OVER_FP60'], N['R55_OVER_FP600'] = up(r55['over_60_fp'], 3), up(r55['over_600_fp'], 3); N['R55_OVER_G60'], N['R55_OVER_G600'] = up(r55['over_60_g'], 1), up(r55['over_600_g'], 1)
N['R55_OVER_A60'], N['R55_OVER_A600'] = up(r55['over_60_angle'], 1), up(r55['over_600_angle'], 1); N['R55_PAGE_FP60'], N['R55_PAGE_FP600'], N['R55_PERIGEE'] = up(r55['page_60_fp'], 1), up(r55['page_600_fp'], 1), up(r55['page_60_perigee'], 0)
fps = ('0_1', '0_31', '1_0', '3_16', '10_0'); N['R55_SAME'] = up(max(100 * abs(float(r55['fp_%s_g60' % k]) / float(r55['fp_%s_g600' % k]) - 1) for k in fps), 1)
T['R55'] = '\n'.join('| %s | %s | %s | %s | %s |' % (k.replace('_', '.').replace('1.0', '1').replace('10.0', '10'), up(r55['fp_%s_g60' % k], 1), up(r55['fp_%s_g600' % k], 1), up(r55['fp_%s_g60_there' % k], 1), up(r55['fp_%s_g600_there' % k], 1)) for k in fps)
N['R55_G60T'], N['R55_G600T'], N['R55_OVER_G60T'], N['R55_OVER_G600T'] = up(r55['fp_0_31_g60_there'], 1), up(r55['fp_0_31_g600_there'], 1), up(r55['over_60_g_there'], 1), up(r55['over_600_g_there'], 1); N['R55_G1'], N['R55_G10'] = up(r55['fp_1_0_g60'], 1), up(r55['fp_10_0_g60'], 1); N['R55_G1T'], N['R55_G10T'] = up(r55['fp_1_0_g60_there'], 1), up(r55['fp_10_0_g60_there'], 1)
assert abs(float(r55['fp_0_31_g60']) - 10) < 0.2 and abs(float(r55['fp_0_31_g600']) - 10) < 0.2 and 0.055 < float(r55['over_60_fp']) < 0.075 and 0.055 < float(r55['over_600_fp']) < 0.075, 'the write-up says: 10 g at 0.31 and the overshoot at 0.06, as in his text'
# ---- Chapman's figure 20(a): his curve for entry at an angle from the speed of a circular orbit, followed on the page's picture, and my program (made after the first release)
f20 = dict(re.findall(r'(?m)^FIG (\w+) (-?[\d.]+)', rd('looks/chapman-fig20-look.out'))); N['F20_FAR'], N['F20_NEAR'] = up(f20['farthest_pct'], 1), up(f20['nearest_pct'], 1); N['F20_HIS_15'], N['F20_HIS_15_1'] = up(f20['his_1_5'], 2), up(f20['his_1_5'], 1)
assert up(f20['page_60'], 2) == N['P_ORBIT_EVEN_60_G'] and up(f20['page_600'], 2) == N['P_ORBIT_EVEN_600_G']
N['F20_LOWH'], N['F20_HIGHH'] = up(abs(float(f20['his_lowest_pct'])), 1), up(float(f20['his_highest_pct']), 1); assert float(f20['his_lowest_pct']) < 0 < float(f20['his_highest_pct']); N['F20_MINE_15H'], N['F20_MINE_15H1'], N['F20_MINE_15'] = up(f20['a1_50_60_his'], 2), up(f20['a1_50_60_his'], 1), up(f20['a1_50_60'], 2); N['F20_MINE600_15H'] = up(f20['a1_50_600_his'], 2)
N['C9_EVEN_LO2'], N['C9_EVEN_HI2'] = N['C9_EVEN_LO'], N['C9_EVEN_HI']
T['F20'] = '\n'.join('| %s | %s | %s | %s |' % (a, up(f20['a%s_his' % k], 1), up(f20['a%s_60_his' % k], 1), up(f20['a%s_600_his' % k], 1)) for a, k in (('0.75', '0_75'), ('1.5', '1_50'), ('2.5', '2_50'), ('3.5', '3_50'), ('4.5', '4_50'), ('5.5', '5_50')))
N['F20_N'] = str(len([k for k in f20 if re.fullmatch(r'a\d+_\d+_his', k)]))
# ---- sheet 1: what is left of the ratio after the temperatures: gravity, weaker higher up (the standard counts heights by it)
R0 = 6356766.0; gr = ((R0 + 1000 * soft['sh']) / (R0 + 1000 * hard['sh'])) ** 2; N['S1_GRAV_RATIO'] = up(gr, 3); N['S1_GRAV_PCT'] = up(100 * (gr - 1), 1); N['S1_T_TIMES_GRAV'] = up(float(N['S1_T_RATIO']) * gr, 3)
assert abs(float(N['S1_T_TIMES_GRAV']) - float(N['S1_TIMES'])) < 0.002
N['S1_GRAV_WEAKER'] = up(100 * (1 - 1 / gr), 0)
# Allen and Eggers's formula with an even air as warm as the real air at each body's worst moment (and gravity as it is there), against the straight path's program
def ae_t(r): return 7000.0 ** 2 * 0.5 / (2 * math.e) * 28.9644 / 8314.32 * 9.80665 * (R0 / (R0 + 1000 * r['sh'])) ** 2 / r['T'] / 9.80665
N['S1_AE_T_FAR'] = up(100 * max(abs(ae_t(r) / r['sp'] - 1) for r in S), 1)
# ---- the program's checks (looks/checks.out, looks/port-table.out is held by the page's own test)
ck = rd('looks/checks.out'); assert 'CHECKS: 0 things amiss' in ck
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
