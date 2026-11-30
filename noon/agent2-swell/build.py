"""build.py : page.src.html + page-data.json (make-data.py) + the four folded parts -> page.html.
Every figure in the page's words is taken here from the study's own outputs (score.first-run.out, after.out, storms-2022.after.json,
page-data.json, placebo2.out, storm-life.out, sim.out, why.out, windswell.ruler.out, windswell.first-run.out, windswell2.out) and
from the blind referee's two reports (blind-report.md, reading-report.md): none is typed in the page.          python -I build.py        (run in ~/swell)"""
import os as _os; HERE = _os.path.dirname(_os.path.abspath(__file__)) + '/'; DATA = _os.environ.get('SWELL_DATA', _os.path.normpath(HERE + '../swell-data') + '/')
import json, re, math, time, os, sys
sys.path.insert(0, HERE); import records
os.chdir(HERE)            # every record is read from this program's own folder, the folder records.py fingerprints
assert records.check(quiet=True), 'a record or a program has changed since the records were sealed: python -I records.py remake, then seal'
G = 9.81
s = open('page.src.html', encoding='utf-8').read(); D = json.load(open('page-data.json')); S = json.load(open('storms-2022.after.json'))
score = open('score.first-run.out', encoding='utf-8').read(); after = open('after.out', encoding='utf-8').read()
assert len(re.findall(r'^\S+\s+HELD', score, re.M)) == 13 and 'FAILED' not in score, 'the sealed sheet is not 13 held of 13 in score.first-run.out'
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
def day(t): g = time.gmtime(t); return '%d %s' % (g.tm_mday, MON[g.tm_mon - 1])
def dayhour(t): g = time.gmtime(round(t / 3600) * 3600); return '%d %s, %02d:00' % (g.tm_mday, MON[g.tm_mon - 1], g.tm_hour)
def km(x): return '{:,}'.format(int(round(x / 10) * 10))
def grab(rx, text=score):
    m = re.search(rx, text, re.M); assert m, rx; return m.groups() if m.lastindex and m.lastindex > 1 else m.group(1)
fit, st = D['fit'], D['storm']; cR = 4 * math.pi * fit['d_R'] * 1000 / G; cS = 4 * math.pi * st['r_storm'] * 1000 / G
left = lambda f: fit['t0_R'] + f * cR - f * cS            # when waves of frequency f on the ridge line left, if they came from the storm's distance
clear = [o for o in S if o['clear']]; ratios = sorted(o['d_R'] / o['storm']['r_storm'] for o in clear); ratT = sorted(o['d_T'] / o['storm']['r_storm'] for o in clear if 'd_T' in o)
med = lambda v: v[len(v) // 2] if len(v) % 2 else (v[len(v) // 2 - 1] + v[len(v) // 2]) / 2
ctl = [c['U_max'] for o in S for c in o['controls']]
n1 = grab(r'^1\s+HELD\s+(\d+ of \d+) ridges have a storm'); n1b = grab(r'^1b\s+HELD\s+(\d+ of \d+) ridges with controls'); n2 = grab(r'^2\s+HELD\s+d_R > r_storm for (\d+ of \d+)'); n3 = grab(r'^3\s+HELD\s+T is the nearer for (\d+ of \d+)')
m4 = float(grab(r'^4\s+HELD\s+median of d_R / r_storm = ([\d.]+)')); m5 = float(grab(r'^5\s+HELD\s+median of d_T / r_storm = ([\d.]+)')); rho = grab(r"^6\s+HELD\s+Spearman's correlation .* = ([+-][\d.]+)")
u7 = float(grab(r'^7a\s+HELD\s+ridge 16: U_max = ([\d.]+)')); r7 = float(grab(r'^7b\s+HELD\s+ridge 16: r_storm = (\d+)')); l7 = float(grab(r'^7c\s+HELD\s+ridge 16: the storm at latitude (-[\d.]+)')); d7 = float(grab(r'^7d\s+HELD\s+ridge 16: d_R / r_storm = ([\d.]+)'))
a8 = float(grab(r'^8\s+HELD\s+median angle .* = ([\d.]+) degrees')); km9, h9 = grab(r'^9\s+HELD\s+ridges 6 and 16: their storms are (\d+) km and ([\d.]+) h apart')
nst = grab(r'^distinct storms among them: (\d+)', after); pred, found = grab(r'predicted overshoot median x([\d.]+) .*; found median x([\d.]+);', after)
assert abs(r7 - st['r_storm']) < 1 and abs(u7 - st['U_max']) < 0.06, 'the page\'s storm is not the scored one'
over = fit['d_R'] - st['r_storm']; early = (st['time'] - fit['t0_R']) / 86400
# ---- after the blind referee: the made-up weeks, the storm's life, the made-up storms, the referee's own figures
pl = open('placebo2.out', encoding='utf-8').read(); life = open('storm-life.out', encoding='utf-8').read(); sim = open('sim.out', encoding='utf-8').read(); ref = open('blind-report.md', encoding='utf-8').read()
WORD = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}
def days(x):
    x = float(x); assert abs(x - round(x)) < 0.01 and round(x) in WORD, x; return WORD[round(x)] + (' day' if round(x) == 1 else ' days')
pct = lambda x: int(round(100 * (float(x) - 1)))
npl = grab(r'in all (\d+)', pl); top1 = grab(r'among the 1 strongest of its set: (\d+) of (\d+) ridges \(by chance ([\d.]+)\)', pl); top2 = grab(r'among the 2 strongest of its set: (\d+) of (\d+) ridges \(by chance ([\d.]+)\)', pl)
assert top1[1] == top2[1] == str(len(S)), (top1, top2)
chance = grab(r'arises by chance in (\d+) of 20,000 drawings', pl)
heldat = lambda n: grab(r'^\s+line %d .*? would have held at +(\d+) of (\d+) made-up shifts; made-up values run ([\d.]+) to ([\d.]+) \(median ([\d.]+)\); true value ([\d.]+)' % n, pl)
h2, h3, h4, h5 = heldat(2), heldat(3), heldat(4), heldat(5); assert len({h[1] for h in (h2, h3, h4, h5)}) == 1 and float(h4[2]) < 1 < float(h4[3]), (h2, h3, h4, h5)
sp = grab(r'spread of ln\(d_R/r\): true ([\d.]+); made-up ([\d.]+) to ([\d.]+) \(median [\d.]+\); made-up shifts tighter than the truth: (\d+) of (\d+)', pl); assert sp[3] == '0' and sp[4] == h4[1], sp      # "less scattered than any of the made-up shifts"
so = grab(r'^STAND-OUT: (\d+) ridges, (\d+) storms .*; d_R/r least ([\d.]+), greatest ([\d.]+); above 1 for (\d+)', pl); assert so[0] == so[4], so                                   # "too far every time"
assert {6, 16} <= {o['id'] for o in D['year'] if o['clear'] and o['rank'] <= 2}, 'July is not among the stand-outs'
assert int(so[0]) == sum(1 for o in D['year'] if o['clear'] and o['rank'] <= 2), so
mark = lambda k: grab(r'^MARK %d: among the %d strongest of its set: (\d+) ridges; d_R/r above 1 for (\d+); least ([\d.]+), greatest ([\d.]+)' % (k, k), pl)
m1, m2, m3 = mark(1), mark(2), mark(3); assert m1[0] == m1[1] and m2[0] == so[0] and m2[1] == so[4], (m1, m2, so)
rt = grab(r'd_R / d_T over (\d+) ridges with both: above 1 for (\d+); median ([\d.]+)', pl)
run20 = grab(r'^RUN 20: .* (\d\d July \d\d:00) to (\d\d July \d\d:00), ([\d.]+) days from first to last \(\d+ fields\); the greatest wind was (\d+) km from the buoy at the first and (\d+) km at the last', life)
run30 = grab(r'^RUN 30: .* (\d\d July \d\d:00) to (\d\d July \d\d:00), ([\d.]+) days from first to last', life); earlier = grab(r'^EARLIER: .*: ([\d.]+) m/s on (\d\d) July', life)
def simR(kind, d, w):
    q = grab(r'^\s*%s\s+%d\s+%d\s+\|\s+(\d)/6\s+\|\s+\d+ \(x([\d.]+)\)' % (kind, d, w), sim); return float(q[1]), int(q[0])
SIMD = 9500; assert all(simR(k, SIMD, w)[1] == 6 for k in 'ABC' for w in (24, 48)), 'a made-up storm quoted on the page was not read in all six of its records'
s1 = sorted(pct(simR(k, SIMD, 24)[0]) for k in 'AB'); s2 = sorted(pct(simR(k, SIMD, 48)[0]) for k in 'AB'); c2 = pct(simR('C', SIMD, 48)[0])
dref = float(grab(r'Slope [\d.e-]+ Hz/h, so d = ([\d,]+) km', ref).replace(',', '')); rref = float(grab(r'Storm: [\d.]+ m/s at [\d.]+ S, [\d.]+ W, 10 Jul 00:00; ([\d,]+) km from 51004', ref).replace(',', ''))
a2max = grab(r'Time of maximum: d = ([\d,]+) ', ref); ref8 = grab(r'True-time U_max is the largest of its (\d+) in (\d+) of (\d+) ridges \(chance ([\d.]+)\)', ref)
assert 'An older swell also sits in the 0.0625 to 0.0775 Hz bins at 51004 on 15 Jul' in ref and 'to reach the south coast of Hawaii – 7,000km from where it was generated' in ref
# ---- after the referee's reading: the main blow, the sums, the model, the chance by storms
why = open('why.out', encoding='utf-8').read(); rd = open('reading-report.md', encoding='utf-8').read(); wr = open('windswell.ruler.out', encoding='utf-8').read(); w1 = open('windswell.first-run.out', encoding='utf-8').read(); w2 = open('windswell2.out', encoding='utf-8').read()
blow = grab(r'^MAIN BLOW: (\d\d) July (\d\d):00 to (\d\d) July (\d\d):00, ([\d.]+) days from first to last \(\d+ fields\); the greatest wind was ([\d.]+) m/s, (\d+) km from the buoy, at the first; ([\d.]+) m/s at its height \((\d\d) July (\d\d):00, (\d+) km\); ([\d.]+) m/s, (\d+) km at the last', life)
b_fall = (int(blow[2]) * 24 + int(blow[3]) - int(blow[8]) * 24 - int(blow[9])) / 24.0            # days from its height to the last field at 20 m/s
def dayswords(x):
    w, q = int(x), round((x - int(x)) * 4); assert abs(x * 4 - round(x * 4)) < 0.01 and w in WORD, x
    return WORD[w] + {0: '', 1: ' and a quarter', 2: ' and a half', 3: ' and three-quarter'}[q] + (' day' if (w == 1 and q == 0) else ' days')
rel = float(grab(r'^RELATIVE: the 0\.08 Hz waves come ([\d.]+) h later', why)); relT = float(grab(r'^RELATIVE by the second reading: ([\d.]+) h', why)); spell = float(grab(r'strong spell ([\d.]+) h at half height', why))
sumb = float(grab(r'^SUM backward: .* the line is x([\d.]+) of it', why)); sumf = float(grab(r'^SUM forward: .* x([\d.]+); found x([\d.]+)', why)[0]); assert sumb <= sumf
def ruler(case):
    v = re.findall(r'^%d\. [^\n]*law (\w) \|[^\n]*\n[^\n]*\n\s+with scatter, median of (\d) of (\d): line\s+\d+ km \(x([\d.]+)\), second reading\s+\d+ km \(x([\d.]+)\)' % case, wr, re.M); assert len(v) == 3 and all(q[1] == q[2] for q in v), (case, v)
    return sorted(pct(q[3]) for q in v)
die, near = ruler(4), ruler(5)
va = [(m.group(1), int(m.group(2)), m.group(3), float(m.group(4))) for m in re.finditer(r'^VARIANT (\w) U>=\s*(\d+) sector\s+(\w+) law \w : line / storm ([\d.]+) ;', w2, re.M)]; assert len(va) == 21, len(va)
wsB = sorted(q[3] for q in va if q[0] == 'B'); wsA30 = sorted(q[3] for q in va if q[0] == 'A' and q[2] == '30'); wsA45 = sorted(q[3] for q in va if q[0] == 'A' and q[2] == '45'); assert len(wsB) == 9 and len(wsA30) == 6 and len(wsA45) == 6
ws1 = float(grab(r'^VARIANT U>=10 sector 30 law a : line / storm ([\d.]+) ;', w1)); sw = open('score-windswell.out', encoding='utf-8').read(); assert 'TALLY: 3 HELD, 2 FAILED' in sw, 'the second sheet is not three held and two failed'
chr_ = float(grab(r'^CHANCE ridges: .*: 1 in (\d+)', pl)); chs = grab(r'^CHANCE storms: the (\d+) ridges are (\d+) storms; with the ridges of one storm drawn together: \d+ of \d+ drawings: 1 in (\d+)', pl)
sig2 = lambda x: '{:,}'.format(int(round(x, 2 - len(str(int(x))))))          # two figures: 18018 -> 18,000
spt = grab(r'spread of ln\(d_T/r\): true ([\d.]+); made-up ([\d.]+) to ([\d.]+) \(median [\d.]+\); made-up shifts tighter than the truth: (\d+) of (\d+)', pl); assert spt[4] == h4[1]
m1s = grab(r'^MARK 1 as storms: (\d+) ridges are (\d+) storms', pl); assert m1s[0] == m1[0]
any6 = grab(r'^ANY SIX: the line is too far for (\d+) of the (\d+) ridges over open water; (\d+) ridges drawn from them at random are all too far with chance ([\d.]+)', pl); assert any6[2] == so[0]
standland = grab(r'^STAND-OUT with land: of the (\d+) ridges among the two strongest, (\d+) lie beyond land', pl); assert standland[0] == top2[0] and standland[1] == '1', standland
rtw = grab(r'^OPEN WATER: d_R / d_T over (\d+) ridges: above 1 for (\d+); median ([\d.]+)', pl); both = grab(r'^ALL WITH BOTH: (\d+) ridges have both readings \((\d+) of them beyond land\)', pl); assert both[0] == rt[0] and both[1] == '3', both
pairs = grab(r'^PAIRS: (\d+) pairs of ridges of one storm; their directions differ by (\d+) to (\d+) degrees', pl); pj = grab(r'ridges 6 \(51101\) and 16 \(51004\): (\d+) degrees apart', pl)
ref_lo = float(grab(r'Five other choices \(920 peak-hours over both buoys\) give ([\d,]+) to ([\d,]+) km', ref)[0].replace(',', '')); ref_hi = max(dref, float(grab(r'Five other choices \(920 peak-hours over both buoys\) give ([\d,]+) to ([\d,]+) km', ref)[1].replace(',', '')))
ref_same = grab(r'my program gives ([\d,]+) km, within 40 km of yours', rd); assert abs(float(ref_same.replace(',', '')) - fit['d_R']) <= 45, ref_same
refsyn = grab(r'FWHM 28 h: (\d+) in 100, and (\d+) to (\d+) for the two other shapes', rd); refdie = grab(r'^\| Dying, fixed distance \| ([\d.]+) \| ([\d.]+) \|', rd); refnear = grab(r'^\| Dying and nearing \| ([\d.]+) \| ([\d.]+) \|', rd)
refheld = grab(r'my line is too far for (\d+ of \d+)', rd); mr = open('mending-report.md', encoding='utf-8').read(); refall = grab(r'My line is too far for (\d+) of all (\d+)', mr); assert refall[1] == ref8[2], refall
refcell = grab(r'Storm: [\d.]+ m/s at ([\d.]+) S, ([\d.]+) W, 10 Jul 00:00;', ref); import geo as _geo; refoff = _geo.dist(-float(refcell[0]), -float(refcell[1]), st['lat'], st['lon'])
wsBc = sorted(float(m.group(1)) for m in re.finditer(r'^VARIANT B U>=\s*\d+ sector\s+\w+ law \w : .*; line / centre ([\d.]+) ;', w2, re.M)); assert len(wsBc) == 9
wsp = grab(r'^VARIANT A U>=10 sector\s+30 law a : line / storm ([\d.]+) ;', w2); assert float(wsp) < 1.10
a2max2 = float(grab(r'The same reading gave ([\d,]+) km at 51101', rd).replace(',', ''))
for q in ('weather maps indicate a later and nearer source', 'not too well defined', 'inconsistent with weather maps'): assert q in open('prior-art-report.md', encoding='utf-8').read(), q
assert 'which is a third swell' in rd and '116° to 120°' in rd
# ---- the three reckonings of the pull, and the third program's line (pull-report.md: a fresh instance, blind)
pr = open('pull-report.md', encoding='utf-8').read()
from decimal import Decimal as _D, ROUND_HALF_UP as _UP
pcts = lambda x: int((( _D(str(x)) - 1) * 100).quantize(_D('1'), rounding=_UP))               # a ratio printed in a record -> in 100, halves up
kmu = lambda x: '{:,}'.format(int(math.floor(x / 10 + 0.5) * 10))
p3 = grab(r'^\| Baseline: Gaussian [\d.]+ h, all bins, S smoothed less background \| ([\d.]+) \[', pr); p3half = grab(r'^\| Width ×0\.5 \([\d.]+ h\) \| ([\d.]+) \[', pr)
p3long = sorted(float(q) for q in grab(r'^\| Width ×1\.5 \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \|', pr))
spells = grab(r'The eight clear bins run from ([\d.]+) h at [\d.]+ Hz to ([\d.]+) h at [\d.]+ Hz', pr)
p3lines = [float(m.group(1).replace(',', '')) for m in re.finditer(r'^\| Line, (?![^|]*not a reading)[^|]*\| ([\d,]+) \|', pr, re.M)]; assert len(p3lines) == 7, p3lines
p3same = float(grab(r'^\| Line, same used peaks, hours to 23 July 00:00 only \| ([\d,]+) \|', pr).replace(',', '')); assert p3same == min(p3lines) and abs(p3same - fit['d_R']) < 60
rsum = (grab(r'^\| 0\.0525 to 0\.0775 Hz \| ×([\d.]+) \|', mr), grab(r'^\| 0\.0425 to 0\.0775 Hz \| ×([\d.]+) \|', mr))
p3t = grab(r'on these bins of the real record it returns (\d+\.\d+) to (\d+\.\d+)', pr); cen = grab(r'The centres of the clear bins run from ([\d.]+) h late at [\d.]+ Hz to ([\d.]+) h early at [\d.]+ Hz', pr)
assert 5 <= float(cen[0]) <= 15 and 20 <= float(cen[1]) <= 30, cen              # "its short waves' spells came a day early ..., its longest some hours late"
pull_lo = min(pct(sumb), pcts(rsum[0]), pcts(p3)); pull_hi = max(pct(sumf), pcts(rsum[1]), pcts(p3)); assert 4.5 <= pull_hi / pull_lo <= 6.5, (pull_lo, pull_hi)          # "differ fivefold"
o16 = [q for q in S if q['id'] == 16][0]; pm_period = round(1 / (0.13 * G / float(blow[7]))); s_period = round(1 / o16['f_peak']); assert pm_period - s_period >= 5
over_lo = min(ref_lo, min(p3lines)) / st['r_storm']; over_hi = max(ref_hi, max(p3lines)) / st['r_storm']
# ---- the sixth form: the eye's line, the winds' six days, the quotations
plain = open('plain-reading-1.md', encoding='utf-8').read(); truth1 = open('truth-reading-1.md', encoding='utf-8').read(); sheet = open('expectations.as-sealed.md', encoding='utf-8').read(); prior = open('prior-art-report.md', encoding='utf-8').read()
eye = grab(r'the storm was ([\d,]+) km away, and its waves left on 12 July', plain); assert float(eye.replace(',', '')) < 5000 and 13500 < max(p3lines) < 14000          # "from under 5,000 to nearly 14,000 km"
w20 = grab(r'^wind towards the buoy at 20 m/s or more: first field (\d\d) July \d\d:00, last field (\d\d) July \d\d:00: ([\d.]+) days \(fields below the mark in between: (\d+)\)', life)
assert 5 <= float(w20[2]) <= 6.5 and int(w20[3]) <= 3 and abs(float(run30[2]) - 1) < 0.01, (w20, run30)          # "for most of six days ... and at 30 or more for one"
ref_hi = max(ref_hi, float(grab(r'unrefined bin-centre peaks give ([\d,]+) km', ref).replace(',', '')))
refdy = grab(r'^\| The line \| ×([\d.]+) to ×([\d.]+) \|', mr); assert 'I withdraw it as the missing cause' in mr and 'The answer is not pinned' in pr
assert 'controls will find storms too' in sheet and time.gmtime(st['peak_time']).tm_hour == 12 and time.gmtime(st['peak_time']).tm_mday == int(blow[8]) and blow[9] == '00'          # "34 within the rule's own hours; 36 half a day before"
for q in ('Their slope and intercept give the distance and time of the source, respectively; the energy density along the ridge is associated with the wind speed, the width of the ridge with the storm duration, and the variation of width with the rate at which the storm approaches the station.',
          'fair agreement in most instances', 'weather maps indicate a later and nearer source', 'Here we have discounted the weather analysis'): assert q in prior or q in truth1, q
assert 'the earlier swell of 13 to 15 July' in pr and 'about 28 pairs' in truth1
assert int(blow[8]) - int(earlier[1]) == 3 and float(earlier[0]) < float(blow[7]), (blow, earlier)          # "a weaker blow three days before it"
assert 'the shading judges each wave length against itself, which leads the eye to a steeper line' in ' '.join(plain.split()) and 'I took the line to be the front (left) edge of the dark band' in ' '.join(open('plain-reader-my-try.txt', encoding='utf-8').read().split())
if os.path.exists(DATA + 'news/nws/nws.txt'): assert 'Historic South Swell expected this weekend.' in open(DATA + 'news/nws/nws.txt', encoding='utf-8', errors='replace').read()
over_lo = min(ref_lo, min(p3lines)) / st['r_storm']; over_hi = max(ref_hi, max(p3lines)) / st['r_storm']
# the page's table of the year against the records themselves (make-data.py is not trusted here)
PLJ = {o['id']: o for o in json.load(open('placebo-2022.json'))}
for y in D['year']:
    o = [q for q in S if q['id'] == y['id']][0]; assert y['d_R'] == round(o['d_R'], 1) and y['r'] == round(o['storm']['r_storm'], 1) and y['clear'] == bool(o['clear']) and y['station'] == o['station'] and y['d_T'] == (round(o['d_T'], 1) if 'd_T' in o else None) and y['rank'] == PLJ[y['id']]['rank'] and y['n'] == PLJ[y['id']]['n'], y
assert len(D['year']) == len(S) == len(PLJ)
# the table of the year as the page must show it, made here from the records and written as the page's own script writes it (page-table.txt; pinned with the words)
from decimal import Decimal, ROUND_HALF_UP
jsround = lambda x: math.floor(x + 0.5); jkm = lambda x: '{:,}'.format(int(jsround(x / 10) * 10)); fix2 = lambda x: str(Decimal(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))
def jdayhour(t): g = time.gmtime(jsround(t / 3600) * 3600); return '%d %s, %02d:00' % (g.tm_mday, MON[g.tm_mon - 1], g.tm_hour)
trows = []
for o in S:
    if not o['clear']: continue
    dR = round(o['d_R'], 1); r_ = round(o['storm']['r_storm'], 1); dT = round(o['d_T'], 1) if 'd_T' in o else None; q = PLJ[o['id']]
    trows.append(' | '.join([jdayhour(o['first']), o['station'], jkm(dR), '—' if dT is None else jkm(dT), jkm(r_), '×' + fix2(dR / r_), '—' if dT is None else '×' + fix2(dT / r_), '%d of %d' % (q['rank'], q['n'])]))
open('page-table.txt', 'w', encoding='utf-8').write('\n'.join(trows) + '\n')
if os.path.exists(DATA + 'news/auckland/page.html'):          # the news page is not copied with the study: where it is at hand, its quotations are held against it
    auck = open(DATA + 'news/auckland/page.html', encoding='utf-8', errors='replace').read()
    for q in ('7,000km from where it was generated', 'southeast of New Zealand', 'very strong southerly winds blowing northward from near Antarctica for over 2,000km', 'Behemoth waves: their birth and journey across oceans', 'Tom Shand'): assert q in auck, q
else: print('NOT CHECKED: the quotations from the University of Auckland\'s page (the page is not in ' + DATA + ')')
V = {'MAP_TIME': '%02d:00 UTC on %s 2022' % (time.gmtime(D['map_time']).tm_hour, day(D['map_time'])), 'D_R': km(fit['d_R']), 'T0_R': day(fit['t0_R']), 'STORM_DAY': day(st['time']), 'STORM_LAT': '%d' % round(-st['lat']),
     'U_MAX': '%d' % round(float(blow[7])), 'R_STORM': km(st['r_storm']), 'OVER_KM': '{:,}'.format(int(round(over / 100) * 100)), 'EARLY_DAYS': '%.1f' % early,
     'N_CLEAR': str(len(clear)), 'N_OVER': str(sum(r > 1 for r in ratios)), 'MED_R_PCT': '%d' % round(100 * (med(ratios) - 1)),
     'REF_LO': '{:,}'.format(int(round(ref_lo / 100) * 100)), 'REF_HI': '{:,}'.format(int(round(ref_hi / 100) * 100)), 'REF_SAME': ref_same, 'OVER_LO': '%d' % pct(over_lo), 'OVER_HI': '%d' % pct(over_hi), 'P3_LO': kmu(min(p3lines)), 'P3_HI': kmu(max(p3lines)), 'P3_SAME': kmu(p3same),
     'MAIN_DAYS': dayswords(float(blow[4])), 'BIN_H': '%d' % round(float(grab(r'the bin is lit for its own ([\d.]+) h', pr))), 'DTHETA': '%d' % round(o16['dtheta']), 'EYE_KM': eye, 'WIND_D0': '%d' % int(w20[0]), 'WIND_D1': '%d' % int(w20[1]), 'WSR_HI': '%d' % pcts(refdy[1]),
     'PULL_LO': '%d' % pull_lo, 'PULL_HI': '%d' % pull_hi, 'RSUM_LO': '%d' % pcts(rsum[0]), 'RSUM_HI': '%d' % pcts(rsum[1]), 'P3': '%d' % pcts(p3), 'P3_HALF': '%d' % pcts(p3half), 'P3_LONG_LO': '%d' % pcts(p3long[0]), 'P3_LONG_HI': '%d' % pcts(p3long[-1]),
     'SPELL_LO': '%d' % round(float(spells[0])), 'SPELL_HI': '%d' % round(float(spells[1])), 'PM_PERIOD': '%d' % pm_period, 'S_PERIOD': '%d' % s_period, 'P3T_LO': '%d' % round(100 * (1 - float(p3t[1]))), 'P3T_HI': '%d' % round(100 * (1 - float(p3t[0]))),
     'REL_H': '%d' % round(rel), 'REL_T_H': '%d' % round(relT), 'SPELL_H': '%d' % (round(spell / 5) * 5), 'SUM_LO': '%d' % pct(sumb), 'SUM_HI': '%d' % pct(sumf),
     'BLOW_U1': '%d' % round(float(blow[7])), 'BLOW_U2': '%d' % round(float(blow[11])), 'BLOW_DAYS': dayswords(b_fall), 'BLOW_NEARER': '{:,}'.format(int(round((float(blow[10]) - float(blow[12])) / 50) * 50)),
     'BLOW_T0': '%d July, %s:00' % (int(blow[0]), blow[1]), 'BLOW_T1': '%d July, %s:00' % (int(blow[2]), blow[3]),
     'DIE_LO': '%d' % die[0], 'DIE_HI': '%d' % die[-1], 'NEAR_LO': '%d' % near[0], 'NEAR_HI': '%d' % near[-1], 'WS_LO': '%d' % pct(wsB[0]), 'WS_HI': '%d' % pct(wsB[-1]), 'WSC_LO': '%d' % pct(wsBc[0]), 'WSC_HI': '%d' % pct(wsBc[-1]), 'WSP_X': wsp, 'REF_ALL': refall[0], 'REF_OFF': '%d' % (round(refoff / 10) * 10),
     'WSA_LO': '%d' % pct(wsA30[0]), 'WSA_HI': '%d' % pct(wsA30[-1]), 'WSW_LO': '%d' % pct(wsA45[0]), 'WSW_HI': '%d' % pct(wsA45[-1]), 'WS1_X': '%.1f' % ws1,
     'ANY_TEN': WORD[int(round(10 * float(any6[3])))], 'CH_R': sig2(chr_), 'CH_S': sig2(float(chs[2])), 'N_STORMS_ALL': chs[1], 'SPT_N': str(int(spt[4]) - int(spt[3])), 'M1_STORMS': WORD[int(m1s[1])],
     'REF_HELD': refheld, 'RTW_N': rtw[1], 'RTW_OF': rtw[0], 'PAIR_LO': pairs[1], 'PAIR_HI': pairs[2], 'PAIR_JULY': pj, 'REFSYN_LO': refsyn[0], 'REFSYN_HI': refsyn[2], 'REFDIE': '%d' % pct(refdie[0]), 'REFNEAR': '%d' % pct(refnear[0]),
     'T_PCT': '%d' % pct(fit['d_T'] / st['r_storm']), 'REF_A2MAX2': km(a2max2), 'R_REF': km(rref), 'REF_A2MAX': a2max, 'REF_N': ref8[0], 'REF_TOP': ref8[1], 'REF_OF': ref8[2], 'REF_CH': '%d' % round(float(ref8[3])),
     'LIFE_R0': km(float(blow[6])), 'LIFE_R1': km(float(blow[12])), 'OLD_U': '%d' % round(float(earlier[0])), 'OLD_DAY': '%d July' % int(earlier[1]),
     'SIM_KM': '{:,}'.format(SIMD), 'SIM1': '%d to %d' % tuple(s1), 'SIM2': '%d to %d' % tuple(s2),
     'N_PLACEBO': npl, 'TOP1': top1[0], 'TOP1_CH': '%d' % round(float(top1[2])), 'TOP2': top2[0], 'TOP2_CH': '%d' % round(float(top2[2])),
     'PL_LO': '%d' % round(100 * (1 - float(h4[2]))), 'PL_HI': '%d' % round(100 * (float(h4[3]) - 1)), 'NSH': h4[1], 'H2': h2[0], 'H3': h3[0], 'H4': h4[0], 'H5': h5[0],
     'M1_N': WORD[int(m1[0])], 'M1_LO': '%d' % pct(m1[2]), 'M1_HI': '%d' % pct(m1[3]), 'M3_N': WORD.get(int(m3[0]), m3[0]), 'M3_OVER': WORD.get(int(m3[1]), m3[1]),
     'SO_N': WORD[int(so[0])], 'SO_STORMS': WORD[int(so[1])], 'SO_LO': '%d' % pct(so[2]), 'SO_HI': '%d' % pct(so[3]), 'RT_OF': rt[0], 'RT_N': rt[1], 'RT_PCT': '%d' % pct(rt[2]),
     'N_ALL': str(len(S)), 'CTL_OK': str(sum(u >= 15 for u in ctl)), 'CTL_N': str(len(ctl)), 'CTL_MORE': n1b.split(' of ')[0], 'N_STORMS': nst,
     'S1': n1, 'S1B': n1b, 'S2': n2, 'S3': n3, 'S4': '%d' % round(100 * (m4 - 1)), 'S5': ('%d too far' % round(100 * (m5 - 1))) if m5 >= 1 else ('%d too near' % round(100 * (1 - m5))), 'S6': rho.replace('-', '−'),
     'S7A': '%d' % round(u7), 'S7B': km(r7) + ' km', 'S7C': '%d' % round(-l7), 'S7D': '%d' % round(100 * (d7 - 1)), 'S8': '%d degrees' % round(a8), 'S8N': '%d' % round(a8), 'S9': '%s km and %d hours apart' % (km9, round(float(h9))),
     'PRED_PCT': '%d' % round(100 * (float(pred) - 1)), 'FOUND_PCT': '%d' % round(100 * (float(found) - 1))}
assert n1b.split(' of ')[1] == str(len(S)), n1b
part = lambda f: open(f, encoding='utf-8').read()
# (the four parts were named rule.html, sealed.html, print.html and notdone.html until 30 November 2026, 11:20 UTC, when they went out on the public page as
#  pages with no line saying who wrote them: they are parts of this page's source, not pages, and are named as text now)
for k, f in (('RULE', 'fold-rule.txt'), ('SEALED', 'fold-sealed.txt'), ('PRINT', 'fold-print.txt'), ('NOTDONE', 'fold-notdone.txt')):
    assert s.count('@@%s@@' % k) == 1; s = s.replace('@@%s@@' % k, part(f))
s = s.replace('@@READERS@@', part('readers.txt').strip())
used = set()
for k, v in V.items():
    if '@@%s@@' % k in s: used.add(k); s = s.replace('@@%s@@' % k, v)
assert s.count('@@DATA@@') == 1; s = s.replace('@@DATA@@', json.dumps(D, separators=(',', ':')).replace('</', '<\\/'))
left_over = re.findall(r'@@\w+@@', s); assert not left_over, left_over
unused = sorted(set(V) - used)
for k in unused: del V[k]
print('values made and not used on the page (%d): %s' % (len(unused), ' '.join(unused)))
open('page.html', 'w', encoding='utf-8').write(s); json.dump(V, open('page-values.json', 'w'), indent=1, ensure_ascii=False)
vis = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', s, flags=re.S).split(); fold = re.sub(r'<details.*?</details>', ' ', s, flags=re.S); visc = re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', fold, flags=re.S).split()
print('page.html: %d bytes; %d words outside the script (%d with the parts folded)' % (len(s.encode()), len(vis), len(visc)))
for k in sorted(V): print('   %-11s %s' % (k, V[k]))
