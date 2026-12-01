"""figures.py FILE... -- every number in the write-up (and in the page's words) is either made again here from the programs' outputs, or
stands in a closed list of numbers that are quoted from a source, are dates, or are counts of things named beside them.  Prints each
number that is neither, and the made-again figures that the text does not hold."""
import sys, os, re, json, html
HERE = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(HERE, n), encoding='utf-8').read()
N = json.loads(rd('numbers.json')); M = '−'
def sg(v, f): return (M if v < 0 else '+') + f % abs(v)
made = {}
def add(name, *vals):
    for v in vals: made.setdefault(str(v), name)
add('cruises', N['cruises'], N['with_carbon'], N['pco2_before']['n'], N['pco2_after']['n'])
add('the line of pH', '%.3f' % N['ph_line_1989'], '%.3f' % N['ph_line_2024'], '%.3f' % N['ph_fall'], '%.0f' % N['acid_more_percent'])
add('the lines of CO2 and aragonite', '%.0f' % N['pco2_line_1989'], '%.0f' % N['pco2_line_2024'], '%.2f' % N['arag_line_1989'], '%.2f' % N['arag_line_2024'])
add('windows', N['ten']['windows'], N['five']['windows'], len(N['five']['not_falling']), *N['five']['not_falling'],
    sg(N['ten']['least'], '%.4f'), sg(N['ten']['most'], '%.4f'), sg(N['five']['least'], '%.4f'), sg(N['five']['most'], '%.4f'))
add('windows, without their signs', *['%.4f' % abs(N[k][q]) for k in ('ten', 'five') for q in ('least', 'most')])
add('the gap, without its sign', *['%.1f' % abs(g['gap']) for g in N['gap4']])
add('the gap', sg(N['gap_all'], '%.1f'), *[sg(g['gap'], '%.1f') for g in N['gap4']])
for k, f in (('pco2', '%.2f'), ('ph', '%.4f'), ('arag', '%.4f'), ('temp', '%.3f'), ('ndic', '%.2f')):
    for part in ('all', 'before', 'after'): add('trend of ' + k, sg(N[k + '_' + part]['trend'], f), f % abs(N[k + '_' + part]['trend']))
add('swing of pH', '%.3f' % N['ph_all']['swing']); add('widened error', '%.2f' % N['pco2_after']['trend_se_ar'])
add('the air', '%.2f' % N['air']['2001_2012'], '%.2f' % N['air']['2013_2024'], '%.1f' % N['air']['2013_2024'])
for r in N['six']: add('six years', sg(r['sea'], '%.2f'), sg(r['air'], '%.2f'), sg(r['sal'], '%.3f'), sg(r['ph'], '%.4f'), sg(r['sea'], '%.1f'), sg(r['air'], '%.1f'), '%.2f' % abs(r['sea']), r['from'], r['to'])
add('extremes', '%.1f' % N['highest_pco2']['value'], '%.4f' % N['lowest_ph']['value'])
def score(name):
    rows = [l.split() for l in rd(name).splitlines() if re.match(r'\s+\d+\s+odds', l)]
    return rows, sum(1 for r in rows if r[3] == 'held'), sum(float(r[2]) for r in rows)
r1, h1, e1 = score('score1.first-run.out'); r2, h2, e2 = score('score2.first-run.out')
add('scores', h1, len(r1), h2, len(r2), h1 + h2, len(r1) + len(r2), '%.1f' % (e1 + e2), len(r1) + len(r2) - h1 - h2)
add('odds of the failed', *[r[2] for r in r1 + r2 if r[3] != 'held'])
s1 = rd('score1.first-run.out'); s2 = rd('score2.first-run.out')
m = re.search(r'first part \+([\d.]+), second part \+([\d.]+)', s1); add('statement 14', m.group(1), m.group(2))
m = re.search(r'3  odds 0.85  held\s+([\d.]+) at 2019.0 against the first line\'s ([\d.]+)', s2); add('sheet 2, statement 3', m.group(1), m.group(2))
m = re.search(r'15  odds 0.55  held\s+mean (-[\d.]+), spread ([\d.]+) over (\d+) cruises', s1); add('measured less calculated, before', m.group(1).replace('-', M), m.group(2), m.group(3))
m = re.search(r'17  odds 0.70  held\s+mean (\+[\d.]+), spread ([\d.]+) over (\d+) cruises', s2); add('measured less calculated, after', m.group(1), m.group(2), m.group(3))
so = rd('salt.out'); add('salt', re.search(r'likeness \(r\) ([\d.]+);', so).group(1), *re.search(r'found: ([\d.]+); the line leaves a spread of ([\d.]+) where the windows themselves spread ([\d.]+)', so).groups(), 20, 8)
ho = rd('heat.out'); add('heat', re.search(r'cruises\): ([\d.]+) in 100', ho).group(1), re.search(r'CO2 in the sea against temperature: likeness ([\d.]+);', ho).group(1),
    re.search(r'CO2 in the sea against salinity: likeness ([\d.]+)', ho).group(1), re.search(r'temperature against salinity: likeness (-[\d.]+);', ho).group(1).replace('-', M),
    re.search(r'which is -([\d.]+) in 100 of the mean\n', ho).group(1), M + re.search(r'fixed salinity against temperature: likeness -([\d.]+);', ho).group(1))
# every number that the later looks print, and its rounding to fewer places
for name in ('after-referee.out', 'other-ways.out', 'heat.out', 'salt.out'):
    for tok in re.findall(r'(?<![\w.])[-+]?\d+\.\d+|(?<![\w.])\d+(?![\w.])', rd(name)):
        v = tok.lstrip('+-'); neg = tok.startswith('-')
        if '.' in v:
            dec = len(v.split('.')[1])
            for k in range(1, dec + 1):
                r_ = '%.*f' % (k, float(v)); add(name, r_, (M if neg else '+') + r_)
            add(name, '%.0f' % float(v))
        else: add(name, v)
tc = rd('test-core.out'); add('settings and windows', re.search(r'(\d+) settings compared; 0 different', tc).group(1), *re.findall(r'windows of \d+ years: (\d+);', tc))
js = json.loads(__import__('subprocess').run(['node', os.path.join(HERE, 'dump.js')], capture_output=True, text=True, check=True).stdout)
for s in js['states']:
    if s['L'] == 5 and s['a'] in (1999, 2000, 2001, 2007): add('the four windows', '%.1f' % abs(s['sea']), '%.1f' % abs(s['air']))
    if s['L'] == 10 and s['a'] == 1999: add('the page as it opens', s['n'], *re.findall(r'\d+\.\d+', ' '.join(s['words'])))
D = json.loads(rd('data.json')); i = max(range(len(D['co2'])), key=lambda k: D['co2'][k]); import datetime
dt = datetime.date(D['y'][i], 1, 1) + datetime.timedelta(days=D['d'][i]); add('the highest cruise', dt.year); assert dt.month == 8 and D['ph'][i] == min(D['ph']), dt
# a closed list: numbers quoted from sources (each is in searches.md in the source's own words), dates, and counts named beside them
QUOTED = '37 30 2 25 34.5 35.5 1.48 2.46 0.28 4.2 4.3 0.102 0.5 0.2 0.6 0.3 5627 5636 44 636881 1.7 2.2 1.4 0.0019 0.0002 1.72 0.09 0.0016 0.0001 0.0084 0.0011 1.05 0.05 232 0.50 1.88 0.16 2.0 0.1 8 15 16 41 9 22 2013 1 10 4 100 7 40'.split()
PLAIN = ('1988 2024 2026 2003 2004 2009 2012 2014 2019 2025 2001 2000 1989 2007 2002 2017 1994 20 30 36 24 31 5 3.06 25 12 13 106 12235 12240 424 754 757 18 27 126 141 11 421 439 '
         '06:45 07:10 8.1 4.0 03:00 03:10 02:05 02:09 02:00 02:07 02:10 02:16 02:20 02:33 0 2 6 14 17 19 21 23 39 3 1974 130 12281 1873334 1985 2015 2020 2008 2021 2018 2006 1995 2010 2023 22 45 158 99 38').split()
ok = set(made) | set(QUOTED) | set(PLAIN)
bad = 0
for f in sys.argv[1:]:
    t = open(f, encoding='utf-8').read()
    if f.endswith('.html'):
        t = re.sub(r'(?s)<script.*?</script>|<style.*?</style>|<svg.*?</svg>|<table id="years">.*?</table>', ' ', t); t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    t = re.sub(r'`[^`]*`|\]\([^)]*\)|sha256|https?://\S+|[0-9a-f]{8}…', ' ', t)
    toks = re.findall(r'(?<![\w.])[−+]?\d+(?:[.:]\d+)?(?![\w]|\.\d)', t)
    un = sorted(set(x for x in toks if x not in ok and x.lstrip(M + '+') not in ok))
    print('%s: %d numbers, %d kinds; not accounted for: %s' % (os.path.basename(f), len(toks), len(set(toks)), ' '.join(un) if un else 'none')); bad += len(un)
    if f.endswith('README.md'):
        miss = [k for k, v in made.items() if v in ('the line of pH', 'windows', 'scores', 'statement 14') and k not in t and (M + k) not in t]
        print('   made again here and not in the text: %s' % (' '.join(miss) if miss else 'none'))
print('FIGURES: %d made again from outputs, %d quoted, %d plain; %d not accounted for' % (len(made), len(QUOTED), len(PLAIN), bad))
