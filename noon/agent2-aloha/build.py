"""build.py -- make aloha.html from page.src.html: the core and the data pasted in, the first pictures and words made by the core
itself (so the page shows them before any script runs), and every number in the words taken from the outputs of the programs.
Usage: build.py"""
import json, math, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def must(cond, what):
    if not cond: sys.exit('build stopped: ' + what)
core = rd('core.js'); data = rd('data.json').strip(); src = rd('page.src.html'); N = json.loads(rd('numbers.json'))
L0, A0 = 10, 1999
js = r"""
const core = require(process.argv[1]); core.init(JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8')));
const L = Number(process.argv[3]), a = Number(process.argv[4]), st = core.state(L, a), w = core.sentence(st);
console.log(JSON.stringify({frame: core.frame(), win: core.picture(st), marks: core.stripPicture(L, a), say: w[0], say2: w[1], count: core.count(L), label: core.label(L, a),
  view: core.VIEW, strip: core.STRIPVIEW, amin: core.FIRST, amax: core.END - L, nstates: core.LENGTHS.reduce((s, l) => s + core.starts(l).length, 0)}));
"""
first = json.loads(subprocess.run(['node', '-e', js, os.path.join(here, 'core.js'), os.path.join(here, 'data.json'), str(L0), str(A0)], capture_output=True, text=True, check=True).stdout)

tc = rd('test-core.out'); m = re.search(r'(\d+) settings compared; (\d+) different', tc)
must(m and m.group(2) == '0' and int(m.group(1)) == first['nstates'], 'test-core.out does not say that every setting agrees')
must(os.path.getmtime(os.path.join(here, 'test-core.out')) >= max(os.path.getmtime(os.path.join(here, f)) for f in ('core.js', 'data.json')), 'test-core.out is older than the core or the data: run test-core.py again')
def score(name):
    rows = [l.split() for l in rd(name).splitlines() if re.match(r'\s+\d+\s+odds', l)]
    return sum(1 for r in rows if r[3] == 'held'), len(rows), sum(float(r[2]) for r in rows)
h1, n1, e1 = score('score1.first-run.out'); h2, n2, e2 = score('score2.first-run.out'); must((n1, n2) == (20, 19), 'the score files')
m14 = re.search(r'first part \+([\d.]+), second part \+([\d.]+)', rd('score1.first-run.out')); must(m14, 'statement 14')
so = rd('salt.out'); r1 = re.search(r'likeness \(r\) ([\d.]+);', so); r2 = re.search(r'likeness between what the line says and what was found: ([\d.]+);', so); must(r1 and r2, 'salt.out')
ho = rd('heat.out'); hw = re.search(r"\(CO2 at the sea's temperature and at 20 degrees, \d+ cruises\): ([\d.]+) in 100", ho)
hr = re.search(r'CO2 in the sea against temperature: likeness (-?[\d.]+);', ho); hs = re.search(r'CO2 in the sea against salinity: likeness (-?[\d.]+)', ho)
hb = re.search(r'CO2 reckoned at a fixed 20 degrees against temperature: likeness -[\d.]+; -[\d.]+ microatmospheres a degree, which is -([\d.]+) in 100', ho); hn = re.search(r'dissolved carbon at a fixed salinity against temperature: likeness -([\d.]+); -([\d.]+) micromoles', ho)
hl = re.search(r'CO2 in the sea against temperature: likeness [\d.]+; [\d.]+ microatmospheres a degree, which is ([\d.]+) in 100', ho)
hx = re.search(r'the same from 2013 on: CO2 against temperature ([\d.]+), against salinity ([\d.]+);', ho); must(hw and hr and hs and hb and hn and hl and hx, 'heat.out')
ar = rd('after-referee.out'); AR = lambda pat: (re.search(pat, ar) or must(False, 'after-referee.out: ' + pat)).groups()
n5, dim5 = AR(r' 5 years: (\d+) windows; the fall is not clear in (\d+):'); must(AR(r'10 years: \d+ windows; the fall is not clear in (\d+);')[0] == '0', 'ten years')
mb = AR(r'before 2013   measured -([\d.]+) a year'); ma = AR(r'from 2013     measured -([\d.]+) a year')
ab = AR(r'1989 to 2012: the air \+([\d.]+) '); aa = AR(r'2013 to 2024: the air \+([\d.]+) '); a89 = AR(r'the years of the paper of 2003: the water \+([\d.]+) \(widened error [\d.]+\), the air \+([\d.]+)')
st = AR(r'salt with warmth -([\d.]+)'); w2 = AR(r'a line on warmth fitted before 2013, held against the eight windows from 2013: likeness ([\d.]+);'); sl = AR(r'\(that line: ([\d.]+) for each unit of salinity')
cc = AR(r'for each degree warmer: -([\d.]+) in 100 through the carbon')
nm = AR(r'all with both measured -[\d.]+ a year, calculated -[\d.]+, on (\d+) cruises \(first 1992')
pr = AR(r'(\d+) such runs of eight .*? as high as the true pairing\'s [\d.]+ in (\d+); as far from nought, either way, in (\d+)')
ow = rd('other-ways.out'); must(all(re.search(r'^%s  five years: [34] of 32 .*ten: 0 of 27' % w, ow, re.M) for w in 'ABCDEF'), 'other-ways.out')
MINUS = '−'
def sg(v, f): return (MINUS if v < 0 else '+') + f % abs(v)
six = ''.join('<tr><td>%d to %d</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>\n' % (
    r['from'], r['to'], sg(r['sea'], '%.1f'), sg(r['air'], '%.1f'), sg(r['sal'], '%.3f'), sg(r['ph'], '%.4f')) for r in N['six'])
must(len(N['six']) == 6, 'six stretches')
yrows = []
for l in rd('chart/sea-table.md').splitlines()[2:]:
    c = [x.strip() for x in l.strip().strip('|').split('|')]; must(len(c) == 5, 'sea-table.md')
    yrows.append('<tr><td>%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td><td class="n">%s</td></tr>' % tuple(c))
must(len(yrows) == 37, 'thirty-seven years in the table')
gap = abs(N['gap_all'])
rep = {
    'CORE': core, 'DATA': data, 'L0': str(L0), 'A0': str(A0), 'AMIN': str(first['amin']), 'AMAX0': str(first['amax']),
    'VW': str(first['view'][0]), 'VH': str(first['view'][1]), 'SW': str(first['strip'][0]), 'SH': str(first['strip'][1]),
    'FRAME': first['frame'], 'WIN0': first['win'], 'MARKS0': first['marks'], 'SAY0': first['say'], 'SAY20': first['say2'], 'COUNT0': first['count'], 'LABEL0': first['label'],
    'NCRUISES': str(N['with_carbon']), 'NALL': str(N['cruises']), 'NSTATES': str(first['nstates']),
    'PH1989': '%.3f' % N['ph_line_1989'], 'PH2024': '%.3f' % N['ph_line_2024'], 'ACID': '%.0f' % N['acid_more_percent'],
    'GAP': '%d or %d' % (math.floor(gap), math.ceil(gap)), 'SIXROWS': six, 'SALTR1': r1.group(1), 'SALTR2': r2.group(1),
    'WARM': hw.group(1), 'HEATR': hr.group(1), 'HEATS': hs.group(1), 'NDICR': hn.group(1), 'NDICSLOPE': hn.group(2), 'HEATLEFT': hl.group(1), 'HEATR2': hx.group(1), 'HEATS2': hx.group(2),
    'FALL': '%.3f' % N['ph_fall'], 'N5': n5, 'DIM5': dim5, 'MEASBEFORE': MINUS + '%.4f' % float(mb[0]), 'MEASAFTER': MINUS + '%.4f' % float(ma[0]),
    'AIRBEFORE': ab[0], 'AIRAFTER': aa[0], 'SEA8901': a89[0], 'AIR8901': a89[1], 'SALTTEMP': st[0], 'WARMR2': w2[0], 'SALTSLOPE': '%.0f' % float(sl[0]),
    'NMEAS': nm[0], 'TENLO': '%.4f' % abs(N['ten']['most']), 'TENHI': '%.4f' % abs(N['ten']['least']), 'PHALLABS': '%.4f' % abs(N['ph_all']['trend']), 'COLDC': '%.0f' % float(cc[0]), 'PAIRN': pr[0], 'PAIRHI': pr[1], 'PAIRABS': pr[2],
    'S1HELD': str(h1), 'S2HELD': str(h2), 'S14A': m14.group(1), 'S14B': m14.group(2), 'HELD': str(h1 + h2), 'EXPECT': '%.1f' % (e1 + e2),
    'AFTER': '%.2f' % N['pco2_after']['trend'], 'BEFORE': '%.2f' % N['pco2_before']['trend'],
    'PHALL': sg(N['ph_all']['trend'], '%.4f'), 'PHBEFORE': sg(N['ph_before']['trend'], '%.4f'), 'PHAFTER': sg(N['ph_after']['trend'], '%.4f'),
    'SWING': '%.3f' % N['ph_all']['swing'], 'YEARROWS': '\n'.join(yrows),
}
out = src
for k, v in rep.items():
    must('@@%s@@' % k in out, 'the source has no @@%s@@' % k)
    out = out.replace('@@%s@@' % k, v)
left = re.findall(r'@@[A-Z0-9]+@@', out); must(not left, 'left unfilled: %s' % left[:5])
must('@' not in re.sub(r'@media', '', out), 'an @ in the page: an address?')
open(os.path.join(here, 'aloha.html'), 'w', encoding='utf-8').write(out)
print('aloha.html written: %d bytes; %d settings; sheets %d of %d and %d of %d, %.1f expected; the gap %s; warmth %s, carbon for a degree %s' % (
    len(out.encode()), first['nstates'], h1, n1, h2, n2, e1 + e2, rep['GAP'], rep['WARM'], rep['NDICSLOPE']))
