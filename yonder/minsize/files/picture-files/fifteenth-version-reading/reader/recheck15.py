"""Reader of the fifteenth version of the picture page: the ceilings from 25 marks on, formed again, and the numbers
that the new sentences quote.  Reads only; writes nothing.  usage: recheck15.py"""
import json, math, re, hashlib, html
from fractions import Fraction as Fr
from math import comb, isqrt

V15 = '/home/agent3/signspicture/v15/'
V14 = '/home/agent3/signspicture/v14/'
T = '/home/agent3/lean/lift-check/even/below/t200/'

def table(path):
    raw = open(path, 'rb').read()
    out = {}
    for line in raw.decode('utf-8').split('\n'):
        c = line.split('\t')
        if c and c[0].isdigit():
            out[int(c[0])] = (c[1], int(c[3]))
    return out, hashlib.sha256(raw).hexdigest()

circ, hc = table(T + 'numbers-200-circ.tsv')
star, hs = table(T + 'numbers-200-star.tsv')
print('circ file sha256', hc)
print('sizes in circ file:', min(circ), 'to', max(circ), 'count', len(circ), '; parity column agrees with the size:', all((p == 'even') == (m % 2 == 0) for m, (p, x) in circ.items()))

def ceil_exact(m):
    if 25 <= m <= 200: return Fr(circ[m][1], 2 ** m)
    if m > 200 and m % 2 == 0: return Fr(5 * comb(m, m // 2), 4 * 2 ** m)
    if m > 200: return Fr(3 * comb(m, (m - 1) // 2), 4 * 2 ** m)
    raise ValueError(m)

def scaled_cmp(fr, m, dec):
    """sign of fr*sqrt(m) - dec, exactly (dec a Fraction >= 0)"""
    a = fr * fr * m; b = dec * dec
    return (a > b) - (a < b)

def sc(fr, m): return float(fr) * math.sqrt(m)

d15 = json.load(open(V15 + 'data.json'))['rows']
d14 = json.load(open(V14 + 'data.json'))['rows']
r15 = {r['m']: r for r in d15}; r14 = {r['m']: r for r in d14}
print('rows v15:', len(d15), 'rows v14:', len(d14), '; same sizes:', sorted(r15) == sorted(r14))

# 1. every row from 25 on
bad = []; lowmargin = None; nrows = 0; srcbad = []; notlower = []
for m in sorted(r15):
    if m < 25: continue
    nrows += 1
    r = r15[m]; c = ceil_exact(m)
    if abs(float(c) - r['ceiling_value']) > 1e-15: bad.append((m, 'value', float(c), r['ceiling_value']))
    if abs(sc(c, m) - r['ceiling_scaled']) > 1e-13: bad.append((m, 'scaled', sc(c, m), r['ceiling_scaled']))
    if r['kind'] == 'exact' or r.get('ceiling'): bad.append((m, 'kind/ceiling string', r['kind'], r.get('ceiling')))
    want = 'section 50 (its table for 18 to 200 marks)' if m <= 200 else 'section 50 (its argument for more than 200 marks)'
    if r['source'] != want: srcbad.append((m, r['source']))
    ex = Fr(r['example']) if r.get('example') else Fr(r['example_value'])
    if r.get('example') and abs(float(Fr(r['example'])) - r['example_value']) > 1e-15: bad.append((m, 'example string against value'))
    if abs(float(ex) * math.sqrt(m) - r['example_scaled']) > 1e-13: bad.append((m, 'example scaled'))
    if not ex <= c: bad.append((m, 'FOUND ABOVE CEILING', float(ex), float(c)))
    marg = (sc(c, m) - r['example_scaled'], m)
    if lowmargin is None or marg < lowmargin: lowmargin = marg
    if not r['ceiling_value'] < r14[m]['ceiling_value']: notlower.append(m)
print('1. rows from 25 on:', nrows, '; differences in value, scaled value, kind, found against ceiling:', bad or 'none')
print('   source label differences:', srcbad or 'none')
print('   least room ceiling - found (scaled):', '%.4f at m = %d' % lowmargin)
print('   rows where the new ceiling is not below the fourteenth version\'s:', notlower or 'none')
# rows below 25 and all found columns unchanged against v14
ch = [m for m in sorted(r15) if m < 25 and r15[m] != r14[m]]
chex = [m for m in sorted(r15) if any(r15[m].get(k) != r14[m].get(k) for k in ('example', 'example_value', 'example_scaled', 'example_marks', 'heavy', 'rest'))]
print('   rows below 25 that differ from v14:', ch or 'none', '; rows whose found columns differ from v14:', chex or 'none')
print('   every drawn value within the scale 0.4 to 1.1:', all(0.4 <= r[k] <= 1.1 for r in d15 for k in ('ceiling_scaled', 'example_scaled')),
      '; largest ceiling_scaled over all rows: %.4f at %d' % max((r['ceiling_scaled'], r['m']) for r in d15),
      '; least value drawn: %.4f' % min(min(r['ceiling_scaled'], r['example_scaled']) for r in d15))
print('   exact rows (dots): sizes', [r['m'] for r in d15 if r['kind'] == 'exact'][0], 'to', [r['m'] for r in d15 if r['kind'] == 'exact'][-1],
      '; largest scaled even exact: %.4f' % max(r['ceiling_scaled'] for r in d15 if r['kind'] == 'exact' and r['m'] % 2 == 0))

# 2. ranges over ALL sizes
def rng(ms, label):
    vals = [(Fr(circ[m][1] ** 2 * m, 4 ** m), m) for m in ms]
    lo = min(vals); hi = max(vals)
    print('   %s: least %.5f at %d, largest %.5f at %d' % (label, math.sqrt(lo[0]), lo[1], math.sqrt(hi[0]), hi[1]))
    return lo, hi
print('2. ranges, all sizes')
elo, ehi = rng(range(26, 201, 2), 'even 26..200')
olo, ohi = rng(range(25, 200, 2), 'odd 25..199')
def between(ms, a, b): return all(scaled_cmp(ceil_exact(m), m, Fr(a)) >= 0 and scaled_cmp(ceil_exact(m), m, Fr(b)) <= 0 for m in ms)
print('   even 26..200 all between 0.956 and 0.991:', between(range(26, 201, 2), '0.956', '0.991'), '; between 0.957 and 0.990 (tighter, should fail):', between(range(26, 201, 2), '0.957', '0.990'))
print('   odd 25..199 all between 0.560 and 0.593:', between(range(25, 200, 2), '0.560', '0.593'), '; between 0.561 and 0.592 (tighter, should fail):', between(range(25, 200, 2), '0.561', '0.592'))
print('   every ceiling of 25..200 below 1 (X^2 m < 4^m):', all(circ[m][1] ** 2 * m < 4 ** m for m in range(25, 201)))
# above 200: rising in each parity (exact, to 20000), ends
N = 20000
up_e = all(scaled_cmp(ceil_exact(m + 2), m + 2, Fr(1)) is not None and ceil_exact(m + 2) ** 2 * (m + 2) > ceil_exact(m) ** 2 * m for m in range(202, 2000, 2))
up_o = all(ceil_exact(m + 2) ** 2 * (m + 2) > ceil_exact(m) ** 2 * m for m in range(201, 2000, 2))
print('   above 200 the scaled bound rises with m in each parity (exact, 201..2001):', up_e and up_o, '(for all m by (m+1)^2 > m(m+2) and (m+2)^3 > m(m+3)^2)')
for m in (201, 202, 399, 400, 999, 1000, 9999, 10000, 100001, 1000000):
    print('     m = %7d  scaled bound %.6f' % (m, math.exp(math.lgamma(m + 1) - math.lgamma(m // 2 + 1) - math.lgamma(m - m // 2 + 1) - m * math.log(2)) * math.sqrt(m) * (1.25 if m % 2 == 0 else 0.75)))
print('     exact: m=202 >= 0.996:', scaled_cmp(ceil_exact(202), 202, Fr('0.996')) >= 0, '; m=201 >= 0.596:', scaled_cmp(ceil_exact(201), 201, Fr('0.596')) >= 0,
      '; m=202 < 0.9962:', scaled_cmp(ceil_exact(202), 202, Fr('0.9962')) < 0, '; m=201 < 0.5962:', scaled_cmp(ceil_exact(201), 201, Fr('0.5962')) < 0)
print('     limits (5/4)sqrt(2/pi) = %.6f, (3/4)sqrt(2/pi) = %.6f' % (1.25 * math.sqrt(2 / math.pi), 0.75 * math.sqrt(2 / math.pi)))
# exact: (25/16)(2/pi) < 0.9974^2 and (9/16)(2/pi) < 0.5985^2, with pi > 3.1415926535; and limits above 0.9973, 0.5984 with pi < 3.1415926536
pl, ph = Fr('3.1415926535'), Fr('3.1415926536')
print('     (5/4)sqrt(2/pi) < 0.9974:', Fr(25, 16) * 2 / pl < Fr('0.9974') ** 2, '; > 0.99735:', Fr(25, 16) * 2 / ph > Fr('0.99735') ** 2,
      '; (3/4)sqrt(2/pi) < 0.5985:', Fr(9, 16) * 2 / pl < Fr('0.5985') ** 2, '; > 0.5984:', Fr(9, 16) * 2 / ph > Fr('0.5984') ** 2)
# from which m on the odd bound is above 0.5984 and the even bound above 0.9973
def first_above(par, dec):
    lo_, hi_ = 201 + (par == 0), 10 ** 7 + (par == 0) + 1 - 1
    # floating search with lgamma, then nothing exact (told as approximate)
    def v(m): return math.exp(math.lgamma(m + 1) - math.lgamma(m // 2 + 1) - math.lgamma(m - m // 2 + 1) - m * math.log(2)) * math.sqrt(m) * (1.25 if m % 2 == 0 else 0.75)
    a, b = 100, 5 * 10 ** 6
    while b - a > 1:
        mid = (a + b) // 2; mm = 2 * mid + (1 if par else 0)
        if v(mm) > dec: b = mid
        else: a = mid
    return 2 * b + (1 if par else 0)
print('     (floating point) odd bound first above 0.5984 near m =', first_above(1, 0.5984), '; even bound first above 0.9973 near m =', first_above(0, 0.9973))

# the old state, fourteenth version
print('   v14: 26: %.4f, 1000: %.4f; odd rows from 25 on: largest %.4f at %d, least %.4f at %d' % (
    r14[26]['ceiling_scaled'], r14[1000]['ceiling_scaled'],
    *max((r['ceiling_scaled'], r['m']) for r in d14 if r['m'] % 2 and r['m'] >= 25), *min((r['ceiling_scaled'], r['m']) for r in d14 if r['m'] % 2 and r['m'] >= 25)))
print('   v14: even rows from 26 on: largest %.4f at %d, least %.4f at %d' % (
    *max((r['ceiling_scaled'], r['m']) for r in d14 if r['m'] % 2 == 0 and r['m'] >= 25), *min((r['ceiling_scaled'], r['m']) for r in d14 if r['m'] % 2 == 0 and r['m'] >= 25)))
print('   v14 sources from 25 on:', sorted(set(r['source'] for r in d14 if r['m'] >= 25)))
print('   found: 26: %.4f, 1000: %.4f, 25: %.4f, 999: %.4f' % (r15[26]['example_scaled'], r15[1000]['example_scaled'], r15[25]['example_scaled'], r15[999]['example_scaled']))
print('   found, even rows from 26 on: least %.4f at %d, largest %.4f at %d; odd rows from 25 on: largest %.4f at %d, least %.4f at %d' % (
    *min((r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 == 0 and r['m'] >= 26), *max((r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 == 0 and r['m'] >= 26),
    *max((r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 and r['m'] >= 25), *min((r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 and r['m'] >= 25)))
gaps_e = [(r['ceiling_scaled'] - r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 == 0 and r['m'] >= 26]
gaps_o = [(r['ceiling_scaled'] - r['example_scaled'], r['m']) for r in d15 if r['m'] % 2 and r['m'] >= 25]
print('   gap ceiling - found (scaled), drawn rows: even least %.4f at %d, largest %.4f at %d; odd least %.4f at %d, largest %.4f at %d' % (*min(gaps_e), *max(gaps_e), *min(gaps_o), *max(gaps_o)))
g14e = [(r['ceiling_scaled'] - r['example_scaled'], r['m']) for r in d14 if r['m'] % 2 == 0 and r['m'] >= 26]
g14o = [(r['ceiling_scaled'] - r['example_scaled'], r['m']) for r in d14 if r['m'] % 2 and r['m'] >= 25]
print('   the same in v14: even least %.4f at %d, largest %.4f at %d; odd least %.4f at %d, largest %.4f at %d' % (*min(g14e), *max(g14e), *min(g14o), *max(g14o)))

# the other form of the table
print('3. the other form (star file sha256 %s)' % hs[:16])
lowE = [m for m in range(26, 201, 2) if star[m][1] < circ[m][1]]; eqE = [m for m in range(26, 201, 2) if star[m][1] == circ[m][1]]
lowO = [m for m in range(25, 200, 2) if star[m][1] < circ[m][1]]; eqO = [m for m in range(25, 200, 2) if star[m][1] == circ[m][1]]
print('   even 26..200: star lower at', len(lowE), 'sizes, equal at', eqE, '; odd 25..199: star lower at', len(lowO), 'sizes, equal at', eqO, '; star higher anywhere:', [m for m in range(25, 201) if star[m][1] > circ[m][1]])
rel = [(1 - Fr(star[m][1], circ[m][1]), m) for m in range(25, 201)]
print('   star lower by at most %.3f per cent (at %d); at 200: %.3f per cent; at 199: %.3f per cent' % (100 * float(max(rel)[0]), max(rel)[1], 100 * float(rel[200 - 25][0]), 100 * float(rel[199 - 25][0])))
print('   table against five quarters / three quarters of the middle share at 25..200: X <= (5/4) C(m, m/2) at every even m:', all(4 * circ[m][1] <= 5 * comb(m, m // 2) for m in range(26, 201, 2)),
      '; b <= (3/4) C(m, (m-1)/2) at every odd m:', all(4 * circ[m][1] <= 3 * comb(m, m // 2) for m in range(25, 200, 2)),
      '; odd sizes where it fails:', [m for m in range(25, 200, 2) if 4 * circ[m][1] > 3 * comb(m, m // 2)][:5])
print('   step at 200: table 200: %.4f, bound 202: %.4f; table 199: %.4f, bound 201: %.4f' % (math.sqrt(Fr(circ[200][1] ** 2 * 200, 4 ** 200)), math.sqrt(ceil_exact(202) ** 2 * 202), math.sqrt(Fr(circ[199][1] ** 2 * 199, 4 ** 199)), math.sqrt(ceil_exact(201) ** 2 * 201)))

# the page as it stands: tables and embedded data
page = open(V15 + 'picture.html', encoding='utf-8').read()
rowsre = re.findall(r'<tr><td>(\d+)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', page, re.S)
pb = []; down = 0; n25 = 0
for m, cv, cs, ev, es, mk, src in rowsre:
    m = int(m)
    if m < 25: continue
    n25 += 1
    c = ceil_exact(m)
    if abs(float(cv) - float(c)) > 5.0000001e-7: pb.append((m, 'ceiling', cv))
    if abs(float(cs) - sc(c, m)) > 5.0000001e-5: pb.append((m, 'scaled', cs))
    if abs(float(es) - r15[m]['example_scaled']) > 5.0000001e-5: pb.append((m, 'found scaled', es))
    if Fr(cv) < c: down += 1
    if html.unescape(src) != r15[m]['source']: pb.append((m, 'source', src))
print('4. the page\'s table rows:', len(rowsre), '; from 25 on:', n25, '; printed numbers that differ from mine by more than half a unit of the last place:', pb or 'none')
print('   printed ceilings (six places) that are BELOW the exact bound (rounded down):', down, 'of', n25)
mm = re.search(r'var DATA = (\[.*?\]);\n', page, re.S)
emb = json.loads(mm.group(1))
print('   embedded DATA rows:', len(emb), '; equal to data.json in the fields carried:', all(all(e.get(k) == r15[e['m']].get(k) for k in e) for e in emb))
