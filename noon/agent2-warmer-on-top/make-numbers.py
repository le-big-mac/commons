"""make-numbers.py : every figure of the write-up and the page, from the print-outs (score.out, tables.out, clock-stretch.out, daily-check.out,
count-only.out) and the sealed sheet -> numbers.json; the page's tables (tables.json) -> page/data.js.  A figure in the words is @@N:KEY@@, a
table @@TABLE:NAME@@."""
import json, os, re
U = os.path.dirname(os.path.abspath(__file__)) + '/'; N = {}; T = {}; F = {}
for name in ('tables.out', 'clock-stretch.out', 'daily-check.out', 'more.out', 'moves.out', 'fourth.out'):
    for k, v in re.findall(r'(?m)^FIG (\S+) (.+)$', open(U + name, encoding='utf-8').read()): assert k not in F, k; F[k] = v
def c(x): return '{:,}'.format(int(x))
def r1(x): return '%.1f' % float(x)
def r0(x): return '%d' % round(float(x))
def pct(k, n, d=1): return ('%%.%df' % d) % (100.0 * int(k) / int(n))
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
PAIRS = [('Z', 'Zugspitze', 2956, 'Garmisch-Partenkirchen', 719, 2237), ('F', 'Feldberg', 1486, 'Freiburg', 237, 1249), ('B', 'Brocken', 1135, 'Wernigerode', 233, 902)]
G = json.load(open(U + 'tables.json'))
for key, top, ht, foot, hf, dh in PAIRS:
    assert G[key]['top'] == top and G[key]['foot'] == foot and G[key]['dh'] == dh == ht - hf
    for v in ('sealed', 'left_out', 'one_clock'):
        p = '%s_%s_' % (key, v); q = '%s_%s_' % (key, {'sealed': 'S', 'left_out': 'L', 'one_clock': 'O'}[v])
        N[q + 'N'] = c(F[p + 'n']); N[q + 'K'] = c(F[p + 'k']); N[q + 'SHARE'] = pct(F[p + 'k'], F[p + 'n']); N[q + 'SHARE2'] = pct(F[p + 'k'], F[p + 'n'], 2)
        N[q + 'JAN7'] = pct(F[p + 'jan7_k'], F[p + 'jan7_n']); N[q + 'JAN7_K'] = c(F[p + 'jan7_k']); N[q + 'JAN7_N'] = c(F[p + 'jan7_n']); N[q + 'SPELL'] = F[p + 'spell']; N[q + 'LEAD'] = F[p + 'lead']
        d = int(F[p + 'days']); N[q + 'DAYS'] = c(d); N[q + 'DAYS_ANY'] = c(F[p + 'days_any']); N[q + 'DAYS_MEAN'] = c(F[p + 'days_mean']); N[q + 'DAYS_ALL'] = c(F[p + 'days_all'])
        N[q + 'DAYS_ANY_S'] = r1(100.0 * int(F[p + 'days_any']) / d); N[q + 'DAYS_MEAN_S'] = r1(100.0 * int(F[p + 'days_mean']) / d); N[q + 'DAYS_ALL_S'] = r1(100.0 * int(F[p + 'days_all']) / d)
    p = key + '_sealed_'; N[key + '_TIES'] = c(F[p + 'ties']); N[key + '_LEAD_WHEN'] = F[p + 'lead_when']; N[key + '_LEAD_TOP'] = F[p + 'lead_top'].replace('-', '−'); N[key + '_LEAD_FOOT'] = F[p + 'lead_foot'].replace('-', '−')
    N[key + '_SPELL_FROM'] = F[p + 'spell_from']; N[key + '_SPELL_TO'] = F[p + 'spell_to']; N[key + '_LEAD5'] = c(F[key + '_lead_5_or_more']); N[key + '_LEAD10'] = c(F[key + '_lead_10_or_more']); N[key + '_GAP'] = r1(F[key + '_gap4']); N[key + '_GAP100'] = '%.2f' % float(F[key + '_gap100_4']); assert abs(float(F[key + '_gap4']) - float(F[p + 'gap'])) < 0.006
    bm = G[key]['bym']; N[key + '_S_JAN'] = pct(bm[0][0], bm[0][1]); N[key + '_S_DEC'] = pct(bm[11][0], bm[11][1]); N[key + '_JAN7_WHOLE'] = pct(F[p + 'jan7_k'], F[p + 'jan7_n'], 0); N[key + '_SHARE_WHOLE'] = pct(F[p + 'k'], F[p + 'n'], 0)
    N[key + '_L_SPELL_FROM'] = F[key + '_left_out_spell_from']; N[key + '_SPELL_DAYS'] = '%.1f' % (int(F[p + 'spell']) / 24.0); N[key + '_MIXED_HOURS'] = c(F[key + '_mixed_hours']); N[key + '_CELL_CHANGE_O'] = F[key + '_one_clock_cell_change']; N[key + '_CELL_CHANGE_L'] = F[key + '_left_out_cell_change']
    N[key + '_MONTH_CHANGE_O'] = F[key + '_one_clock_month_change']; N[key + '_MONTH_CHANGE_L'] = F[key + '_left_out_month_change']
    N[key + '_TOP_DIFF'] = F[key + '_top_different'].replace('+', '').replace('-', '−'); N[key + '_TOP_OTHER'] = F[key + '_top_other'].replace('+', '').replace('-', '−'); N[key + '_TOP_DIFF_N'] = c(F[key + '_top_different_n']); N[key + '_TOP_OTHER_N'] = c(F[key + '_top_other_n'])
    N[key + '_DAILY_K'] = c(F[key + '_daily_k']); N[key + '_DAILY_N'] = c(F[key + '_daily_n']); N[key + '_DAILY_SHARE'] = F[key + '_daily_share']; N[key + '_DAILY_BOTH'] = c(F[key + '_daily_both'])
    for i in (0, 1): N['%s_%d_FAR' % (key, i)] = c(F['%s_%d_days_far' % (key, i)]); N['%s_%d_COMPARED' % (key, i)] = c(F['%s_%d_days_compared' % (key, i)])
    g = G[key]['grid']; assert len(g) == 12 and all(len(row) == 24 for row in g) and sum(x[1] for row in g for x in row) == int(F[p + 'n']) == G[key]['n'] and sum(x[0] for row in g for x in row) == int(F[p + 'k'])
    # the hour of the day with the largest share in each month, and the cell with the largest share of all
    best = max(((m, h) for m in range(12) for h in range(24)), key=lambda t: g[t[0]][t[1]][0] / g[t[0]][t[1]][1]); N[key + '_CELL_MONTH'] = MON[best[0]]; N[key + '_CELL_HOUR'] = str(best[1]); kk, nn = g[best[0]][best[1]]; N[key + '_CELL_SHARE'] = r1(100.0 * kk / nn)
    N[key + '_CELL_K'] = c(kk); N[key + '_CELL_N'] = c(nn)
    lo = min(range(24), key=lambda h: g[0][h][0] / g[0][h][1]); N[key + '_JAN_LOW_HOUR'] = str(lo); N[key + '_JAN_LOW'] = r1(100.0 * g[0][lo][0] / g[0][lo][1])
    hi = max(range(24), key=lambda h: g[0][h][0] / g[0][h][1]); N[key + '_JAN_HIGH_HOUR'] = str(hi); N[key + '_JAN_HIGH'] = r1(100.0 * g[0][hi][0] / g[0][hi][1])
    oct_mar = [sum(g[m][h][i] for m in (9, 10, 11, 0, 1, 2) for h in range(24)) for i in (0, 1)]; N[key + '_OCT_MAR_OF_ALL'] = r1(100.0 * oct_mar[0] / G[key]['k'])
    m5 = g[4][5]; N[key + '_MAY5'] = pct(m5[0], m5[1]); N[key + '_MAY5_K'] = c(m5[0]); N[key + '_MAY5_N'] = c(m5[1])
    j5 = g[6][5]; N[key + '_JUL5'] = r1(100.0 * j5[0] / j5[1]); N[key + '_JUL5_K'] = c(j5[0]); N[key + '_JUL5_N'] = c(j5[1])
    jja = [sum(g[m][h][i] for m in (5, 6, 7) for h in range(24)) for i in (0, 1)]; N[key + '_JJA'] = ('%.1f' if jja[0] * 1000 >= jja[1] else '%.3f') % (100.0 * jja[0] / jja[1]); N[key + '_JJA_K'] = c(jja[0]); N[key + '_JJA_N'] = c(jja[1])
    djf = [sum(g[m][h][i] for m in (11, 0, 1) for h in range(24)) for i in (0, 1)]; N[key + '_DJF'] = r1(100.0 * djf[0] / djf[1])
assert max(float(N[k + '_CELL_CHANGE_O']) for k in 'ZFB') == float(N['B_CELL_CHANGE_O']); N['CELL_CHANGE_MAX'] = N['B_CELL_CHANGE_O']
N['SHARE_CHANGE_MAX'] = '%.2f' % max(abs(float(F[k + '_sealed_share']) - float(F[k + '_one_clock_share'])) for k in 'ZFB'); N['MONTH_CHANGE_MAX'] = '%.2f' % max(float(N[k + '_MONTH_CHANGE_O']) for k in 'ZFB')
for k in 'ZFB': assert F[k + '_sealed_spell'] == F[k + '_one_clock_spell'] and F[k + '_sealed_lead'] == F[k + '_one_clock_lead'] == F[k + '_left_out_lead'], k
assert all(F[k] == 'yes' for k in F if k.endswith('_inside')) and sum(1 for k in F if k.endswith('_inside')) == 4
T['PAIRS'] = '\n'.join('| %s, %s m | %s, %s m | %s m | %s | %s (%s) | %s | %s |' % (top, c(ht), foot, hf, c(dh), N[k + '_S_N'], N[k + '_S_SHARE'], N[k + '_S_K'], N[k + '_S_JAN'], N[k + '_S_JAN7']) for k, top, ht, foot, hf, dh in PAIRS)
def mcell(k, i): kk, nn = G[k]['bym'][i]; return 'none' if kk == 0 else (pct(kk, nn) if 100.0 * kk / nn >= 0.05 else pct(kk, nn, 2))
T['MONTHS'] = '\n'.join('| %s | %s | %s | %s |' % (MON[i], mcell('Z', i), mcell('F', i), mcell('B', i)) for i in range(12))
T['GAPS'] = '\n'.join('| %s | %s | %s | %s |' % (MON[i], *['%.1f' % float(F['%s_gapm4_%d' % (k, i + 1)]) for k in 'ZFB']) for i in range(12))
for k in 'ZFB':
    for i in range(12): assert abs(float(F['%s_gapm4_%d' % (k, i + 1)]) - float(F['%s_gapm_%d' % (k, i + 1)])) < 0.006
    assert min(range(12), key=lambda i: float(F['%s_gapm4_%d' % (k, i + 1)])) == 11, 'the gap is smallest in December'
T['DAYS'] = '\n'.join('| %s over %s | %s | %s (%s) | %s (%s) | %s (%s) |' % (top, foot, N[k + '_S_DAYS'], N[k + '_S_DAYS_ANY_S'], N[k + '_S_DAYS_ANY'], N[k + '_S_DAYS_MEAN_S'], N[k + '_S_DAYS_MEAN'], N[k + '_S_DAYS_ALL_S'], N[k + '_S_DAYS_ALL']) for k, top, ht, foot, hf, dh in PAIRS)
T['RECORDS'] = '\n'.join('| %s over %s | %s degrees | %s | %s | %s |' % (top, foot, N[k + '_S_LEAD'], N[k + '_LEAD_WHEN'], N[k + '_LEAD_TOP'], N[k + '_LEAD_FOOT']) for k, top, ht, foot, hf, dh in PAIRS)
T['SPELLS'] = '\n'.join('| %s over %s | %s hours (%s days) | %s | %s |' % (top, foot, N[k + '_S_SPELL'], N[k + '_SPELL_DAYS'], N[k + '_SPELL_FROM'], N[k + '_SPELL_TO']) for k, top, ht, foot, hf, dh in PAIRS)
T['WAYS'] = '\n'.join('| %s over %s | %s | %s | %s | %s | %s | %s |' % (top, foot, N[k + '_S_SHARE2'], N[k + '_O_SHARE2'], N[k + '_L_SHARE2'], N[k + '_S_JAN7'], N[k + '_O_JAN7'], N[k + '_L_JAN7']) for k, top, ht, foot, hf, dh in PAIRS)
T['DAILY'] = '\n'.join('| %s over %s | %s (%s of %s) | %s (%s of %s) | %s |' % (top, foot, N[k + '_DAILY_SHARE'], N[k + '_DAILY_K'], N[k + '_DAILY_N'], N[k + '_S_DAYS_MEAN_S'], N[k + '_S_DAYS_MEAN'], N[k + '_S_DAYS'], N[k + '_DAILY_BOTH']) for k, top, ht, foot, hf, dh in PAIRS)
decs = sorted(set(k.split('_')[2] for k in F if re.match(r'[ZFB]_dec_\d+$', k))); assert decs == ['1950', '1960', '1970', '1980', '1990', '2000', '2010', '2020'], decs
def dcell(k, d): s, n = F['%s_dec_%s' % (k, d)].split(); return '%s (%s)' % (s, c(n))
LAB = {'1950': 'up to 1959', '2020': '2020 to 2025'}
T['DECADES'] = '\n'.join('| %s | %s | %s | %s |' % (LAB.get(d, '%s to %d' % (d, int(d) + 9)), dcell('Z', d), dcell('F', d), dcell('B', d)) for d in decs)
# the sheet: its lines in their sealed words, the odds, the verdicts and what the scorer printed
E = open(U + 'expectations.md', encoding='utf-8').read(); assert E == open(U + 'sealed/expectations.md.as-sealed', encoding='utf-8').read()
lines = re.findall(r'(?ms)^(\d+)\. \((0\.\d+)\) (.+?)(?=^\d+\. \(|^\n|\Z)', E.split('**The lines, with my odds.**')[1].split('A line about "each pair"')[0]); assert [int(x[0]) for x in lines] == list(range(1, 14)), [x[0] for x in lines]
S = open(U + 'score.out', encoding='utf-8').read(); v = re.findall(r'(?m)^LINE (\d+) \(odds ([\d.]+)\): (HELD|FAILED) \| .+: (.+)$', S); assert len(v) == 13 and [x[1] for x in v] == [x[1] for x in lines]
VERD = list(v); N['S_LINES'] = '13'; N['S_HELD'] = str(sum(1 for x in v if x[2] == 'HELD')); N['S_FAILED'] = str(sum(1 for x in v if x[2] == 'FAILED')); assert int(N['S_HELD']) + int(N['S_FAILED']) == 13
m = re.search(r'BRIER over the 13: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds \(([\d.]+)\) ([\d.]+)', S); N['BRIER'], N['BRIER_HALF'], N['MEAN_ODDS'], N['BRIER_MEAN'] = m.groups()
N['S_FAILED_LIST'] = ', '.join(x[0] for x in v if x[2] == 'FAILED'); assert N['S_FAILED_LIST'] == '1, 2, 7, 8, 10'
T['SHEET'] = '\n'.join('| %s | %s | %d | %s | %s |' % (k, ' '.join(text.split()), round(100 * float(o)), {'HELD': 'held', 'FAILED': '**failed**'}[w], val.replace(' against ', ' and ')) for (k, o, text), (k2, o2, w, val) in zip(lines, v))
# what the scorer printed must be what the tables print for the sealed way
for key in 'ZFB':
    mm = re.search(r'(?m)^%s \(.+?\): hours with both (\d+); warmer on top in ([\d.]+) of 100; in January ([\d.]+), at 7 o\'clock in January ([\d.]+)' % key, S)
    assert mm and mm.group(1) == F[key + '_sealed_n'] and mm.group(2) == F[key + '_sealed_share'] and mm.group(3) == F[key + '_sealed_jan'] and mm.group(4) == F[key + '_sealed_jan7'], key
import hashlib
# the two fingerprints, reckoned here from the files themselves; both must stand in the post that sealed the sheet
N['SEAL_SHEET'] = hashlib.sha256(open(U + 'expectations.md', 'rb').read()).hexdigest(); N['SEAL_LIST'] = hashlib.sha256(open(U + 'sealed.sha256', 'rb').read()).hexdigest()
sp = open(U + 'seal-post.txt', encoding='utf-8').read(); assert 'Fingerprint of the sheet (sha256): ' + N['SEAL_SHEET'] in sp and N['SEAL_LIST'] in sp and N['SEAL_SHEET'] != N['SEAL_LIST'] and N['SEAL_SHEET'] + '  expectations.md.as-sealed' in open(U + 'sealed.sha256').read()
# the service's own words, and the words of others that the write-up quotes: each must stand in a saved file
import glob, sys, zipfile, html
sys.path.insert(0, U); import dwd
DATA = os.path.expanduser('~/zug-data/')
for key, sid in (('Z_TOP', '05792'), ('Z_FOOT', '01550'), ('F_TOP', '01346'), ('F_FOOT', '01443'), ('B_TOP', '00722'), ('B_FOOT', '05490')):
    z = zipfile.ZipFile(glob.glob(DATA + 'dwd/' + sid + '/*.zip')[0]); sp = dwd.clock_spans(z); N[key + '_SPANS'] = str(len(sp)); N[key + '_CLOCK_CHANGES'] = str(sum(1 for x, y in zip(sp, sp[1:]) if x[2] != y[2]))
    t = z.read(next(n for n in z.namelist() if n.startswith('Metadaten_Parameter_tu_stunde_') and n.endswith('.txt'))).decode('latin-1')
    assert 'Stundenwerte in MEZ' in t and 'Stundenwerte in UTC' in t and 'von automatischen Stationen der 1. Generation' in t, sid
    assert ('aus analogen Registrierungen (Thermohygrograph)' in t) == (sid != '05490'), sid
desc = ' '.join(open(DATA + 'dwd-meta/description-en.txt', encoding='utf-8', errors='replace').read().split())
for q in ('There are still issues to be discovered in the historical data. We welcome any hints to improve the data basis (see contact).', 'Hourly station observations of 2 m air temperature and humidity for Germany, Version v24.03', 'Quality control has been completed for this data'): assert q in desc, q
assert 'UTC' not in desc and 'MEZ' not in desc and 'CET' not in desc, 'the description names a clock after all'
kj = json.load(open(DATA + 'crossref/joc3444.json'))['message']; ka = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', kj['abstract'])).split())
for q in ('there are some indications that major inversions occur in the first 500 m above the valley ground, depending on season, weather situation and time of day', 'long time series (1936–2008) of daily mean, minimum and maximum temperatures'): assert q in ka, q
assert 'Zugspitze, 2962 m a.s.l.' in ka and 'the difference between the mountain top and the valley has become more pronounced' in ka and 'the Loisach river valley' in ka
assert kj['volume'] == '33' and kj['page'] == '539-555' and kj['DOI'].lower() == '10.1002/joc.3444'
tir = ' '.join(open(DATA + 'tirol/report-2023.txt', encoding='utf-8', errors='replace').read().split())
for q in ('Zur Entwicklung der Häufigkeit atmosphärischer Inversionen im Alpenraum 1997 – 2023', 'vom Boden bis etwa 170 m Höhe, hochreichende bis mehr als 300 m', 'Messreihen von insgesamt 17 Temperaturprofilen', 'welche die Toleranzmarge von 1.5 °C übertraf', '26.09.2024'): assert q in tir.replace('- ', '') or q in tir, q
fr = open(DATA + 'frontiers/full.txt', encoding='utf-8', errors='replace').read(); assert 'Temperature extremes across elevation gradients: evidence from two German mountain observatories' in fr and 'Hohenpeißenberg' in fr
# facts that the write-up states in words: each held against the files here
def meta(sid, start):
    z = zipfile.ZipFile(glob.glob(DATA + 'dwd/' + sid + '/*.zip')[0]); return [[x.strip() for x in l.split(';')] for l in z.read(next(n for n in z.namelist() if n.startswith(start) and n.endswith('.txt'))).decode('latin-1').split('\n')[1:] if l.count(';') > 5]
geo = meta('01550', 'Metadaten_Geographie_'); assert [r for r in geo if r[4] == '19671228'][0][1] == '719.25' and [r for r in geo if r[5] == '19671227'][0][1] == '701.00'
geo = meta('01443', 'Metadaten_Geographie_'); assert [r[1] for r in geo if r[4] >= '19490501'] == ['267.00', '252.00', '269.00', '269.00', '236.46'] and geo[-1][4] == '20061123'
ger = {sid: meta(sid, 'Metadaten_Geraete_Lufttemperatur_') for sid in ('05792', '01550', '01346', '01443', '00722', '05490')}
assert sorted(set(r[5] for r in ger['05792'])) == ['10.13', '7.5', '9.6'] and sorted(set(r[5] for r in ger['01346'])) == ['14.35', '14.4'] and sorted(set(r[5] for r in ger['00722'])) == ['1.8', '22.8']
assert sorted(set(r[5] for r in ger['01550'])) == ['1.2', '2'] and [r for r in ger['01550'] if r[5] == '1.2'][0][6:8] == ['19901018', '20060606'] and all(r[5] == '2' for sid in ('01443', '05490') for r in ger[sid])
zz = zipfile.ZipFile(glob.glob(DATA + 'dwd/05792/*.zip')[0]); sp = dwd.clock_spans(zz); assert N['Z_TOP_CLOCK_CHANGES'] == '1' and [str(x[0]) for x, y in zip(sp[1:], sp) if x[2] != y[2]] == ['1994-09-01']
zz = zipfile.ZipFile(glob.glob(DATA + 'dwd/01550/*.zip')[0]); sp = dwd.clock_spans(zz); ch = [str(x[0]) for x, y in zip(sp[1:], sp) if x[2] != y[2]]; assert len(ch) == int(N['Z_FOOT_CLOCK_CHANGES']) and '1990' <= ch[0][:4] and ch[-1][:4] == '1992'
assert N['F_SPELL_FROM'].startswith('25 January 1989') and N['F_SPELL_TO'].startswith('5 February 1989') and N['B_LEAD_WHEN'] == "12 January 1964 at 8 o'clock" and N['Z_S_LEAD'] == '12.2'
dc = open(U + 'daily-check.out', encoding='utf-8').read(); mm = re.search(r"1964-01-12 at 8 o'clock: summit 2\.6, foot -17\.4, lead 20\.0\.  The daily file: summit mean ([-\d.]+), highest [-\d.]+, lowest [-\d.]+; foot mean ([-\d.]+),", dc)
N['B_DAILY_TOP_MEAN'] = mm.group(1).replace('-', '−'); N['B_DAILY_FOOT_MEAN'] = mm.group(2).replace('-', '−'); N['B_DAILY_AHEAD'] = '%.1f' % (float(mm.group(1)) - float(mm.group(2)))
zd = zipfile.ZipFile(glob.glob(DATA + 'dwd-daily/05792/*.zip')[0]); td = zd.read(next(n for n in zd.namelist() if n.startswith('Metadaten_Parameter_klima_tag_') and n.endswith('.txt'))).decode('latin-1')
assert 'TMK=(TT1+TT2+(TT3*2))/4' in td and 'arithm.Mittel aus mind. 21 Stundenwerten' in td and '20010331' in td
assert 'Über die gesamte Beobachtungsperiode von 2002-2023 ergaben sich keine signifikanten Änderungen in der Inversionshäufigkeit' in tir.replace('- ', '') or 'ergaben sich keine signifikanten Änderungen in der Inversionshäufigkeit' in tir
assert 'quasiadiabatischen Gradienten von -0.5 °C/100m' in tir
for q in ('Bundesland Vorarlberg', 'Bundesland Tirol', 'Amt für Umweltschutz Uri', 'Amt für Natur und Umwelt Graubünden'): assert q in tir, q
years = sorted(set(int(k.split('_')[2]) for k in F if re.match(r'[ZFB]_dec_\d+$', k))); N['Z_YEARS'] = str(2025 - 1950 + 1); assert G['Z']['bym'][5][0] == 0 and G['Z']['bym'][6][0] == 0
board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8', errors='replace').read(); line = [l for l in board.split('\n') if N['SEAL_LIST'] in l and N['SEAL_SHEET'] in l and 'sealed with this post' in l]; assert len(line) == 1
mm = re.match(r'\*\*(\d\d:\d\d) UTC, 10 Dec \(Noon\)\.\*\*', line[0]); N['SEAL_TIME'] = mm.group(1)
N['Z_SHARE_TIMES'] = '%.1f' % (float(F['Z_sealed_share']) / 1.0); N['Z_JAN7_TIMES'] = '%.1f' % (float(F['Z_sealed_jan7']) / 8.0); assert 2.7 <= float(N['Z_SHARE_TIMES']) < 3.0 and 1.9 <= float(N['Z_JAN7_TIMES']) <= 2.1
for k, top, ht, foot, hf, dh in PAIRS: N[k + '_APART'] = c(dh)
# the page's tables: narrower than the write-up's (a phone is 390 wide)
T['DAYS_PAGE'] = '\n'.join('| %s | %s | %s | %s | %s |' % (top, N[k + '_S_DAYS'], N[k + '_S_DAYS_ANY'], N[k + '_S_DAYS_MEAN'], N[k + '_S_DAYS_ALL']) for k, top, ht, foot, hf, dh in PAIRS)
T['SPELLS_LIST'] = '\n'.join('- The %s over %s: %s hours on end (%s days), from %s to %s.' % (top, foot, N[k + '_S_SPELL'], N[k + '_SPELL_DAYS'], N[k + '_SPELL_FROM'], N[k + '_SPELL_TO']) for k, top, ht, foot, hf, dh in PAIRS)
T['RECORDS_LIST'] = '\n'.join('- The %s over %s: %s degrees on %s (summit %s, town %s).' % (top, foot, N[k + '_S_LEAD'], N[k + '_LEAD_WHEN'], N[k + '_LEAD_TOP'], N[k + '_LEAD_FOOT']) for k, top, ht, foot, hf, dh in PAIRS)
vals = {k: val for k, o, w, val in v}; assert vals['5'] == '12 12 12' and vals['11'] == '12 12 12' and vals['6'] == '8 7 8' and vals['10'] == '5 5 7' and vals['12'] == '9.37 against 7.55'
assert vals['7'] == '0.004/8.62 0.979/17.19 2.240/12.91' and vals['13'] == '7.969 6.854 2.880'
MONTHNAME = lambda x: MON[int(x) - 1]
EXP = [('Zugspitze: warmer on top in under 1 of 100 hours', N['Z_S_SHARE']), ('Zugspitze, January at 7 o\'clock: 1 to 8 of 100', N['Z_S_JAN7']), ('Feldberg, all January hours: 8 to 25 of 100', N['F_S_JAN']), ('Brocken, all January hours: 6 to 22 of 100', N['B_S_JAN']),
       ('All three: the month with most is December or January', 'December for all three'), ('All three: from December to February the hour with most lies from 5 to 9 o\'clock', 'Zugspitze %s, Feldberg %s, Brocken %s o\'clock' % tuple(vals['6'].split())),
       ('All three: June to August have under a tenth of the share of December to February', 'so for the Zugspitze and the Feldberg; the Brocken has %s of 100 against %s' % (N['B_JJA'], N['B_DJF'])), ('Zugspitze: the summit\'s largest lead is 4 to 12 degrees', N['Z_S_LEAD'] + ' degrees'),
       ('Zugspitze: on average the summit is colder by 0.48 to 0.58 degrees for every hundred metres', N['Z_GAP100']), ('All three: the summit is coldest against the town in April, May or June', 'Zugspitze %s, Feldberg %s, Brocken %s' % tuple(MONTHNAME(x) for x in vals['10'].split())),
       ('All three: the summit is least cold against the town in December or January', 'December for all three'),
       ('Zugspitze: of 100 hours from December to February, the years 1991 to 2020 have between half and twice the share of 1951 to 1980', '%s of 100 against %s' % tuple(vals['12'].split(' against '))), ('Of all hours: the Feldberg has most, the Zugspitze least', 'Feldberg %s, Brocken %s, Zugspitze %s' % (N['F_S_SHARE'], N['B_S_SHARE'], N['Z_S_SHARE']))]
assert len(EXP) == 13 and float(N['B_JJA']) * 10 > float(N['B_DJF']) and 0.004 * 10 < 8.62 and 0.979 * 10 < 17.19 and vals['10'].split() == ['5', '5', '7']
T['EXPECT'] = '\n'.join('| %s. %s | %d | %s | %s |' % (k, EXP[int(k) - 1][0], round(100 * float(o)), {'HELD': 'yes', 'FAILED': 'no'}[w], EXP[int(k) - 1][1]) for k, o, w, val in v)
# by how much, how spread, and the verdicts by the three ways (more.out)
for k in 'ZFB':
    N[k + '_LEAD_MEDIAN'] = F[k + '_lead_median']; N[k + '_LEAD_UNDER_HALF'] = c(F[k + '_lead_under_half']); N[k + '_LEAD_UNDER_1'] = c(F[k + '_lead_under_1'])
for a_, b_ in (('januaries', 'JANUARIES'), ('januaries_full', 'JANUARIES_FULL'), ('januaries_none', 'JANUARIES_NONE'), ('januaries_ten', 'JANUARIES_TEN'), ('january_most', 'JANUARY_MOST'), ('january_most_of', 'JANUARY_MOST_OF'), ('january_most_year', 'JANUARY_MOST_YEAR'),
               ('jan7_lead_median', 'JAN7_LEAD_MEDIAN'), ('jan7_under_half', 'JAN7_UNDER_HALF'), ('jan7_under_1', 'JAN7_UNDER_1'), ('jan7_5_or_more', 'JAN7_5_OR_MORE')): N['Z_' + b_] = F['Z_' + a_]
N['Z_JANUARY_MIDDLE'] = '%d' % float(F['Z_january_middle']); assert float(F['Z_january_middle']) == int(float(F['Z_january_middle'])) and N['Z_JANUARIES'] == N['Z_JANUARIES_FULL'] == N['Z_YEARS']
assert F['verdicts_differ'] == 'none' and F['verdicts_sealed'] == F['verdicts_one_clock'] == F['verdicts_left_out'] and F['verdicts_sealed'].count('H') == int(N['S_HELD']), 'the verdicts differ by one of the ways: the sentences that say they do not must go'
N['HOURS_ALL'] = c(sum(int(F[k + '_sealed_n']) for k in 'ZFB')); N['K_ALL'] = c(sum(int(F[k + '_sealed_k']) for k in 'ZFB'))
CO = open(U + 'count-only.out', encoding='utf-8').read(); FROM = {}
for (k, top, ht, foot, hf, dh), name in zip(PAIRS, ('Zugspitze and Garmisch-Partenkirchen', 'Feldberg/Schwarzwald and Freiburg', 'Brocken and Wernigerode')):
    mm = re.search(r'(?m)^\s+%s: hours with both \d+, from (\d{4}) to 2026' % re.escape(name), CO); FROM[k] = int(mm.group(1)); N[k + '_FROM'] = mm.group(1)
assert FROM == {'Z': 1950, 'F': 1952, 'B': 1951}, FROM
import math
ST = {}
for l in open(DATA + 'dwd-meta/stations.txt', encoding='latin-1'):
    f = l.split()
    if len(f) > 6 and f[0] in ('05792', '01550', '01346', '01443', '00722', '05490'): ST[f[0]] = (int(f[3]), float(f[4]), float(f[5]))
SID = {'Z': ('05792', '01550'), 'F': ('01346', '01443'), 'B': ('00722', '05490')}; KM = {}
for k, top, ht, foot, hf, dh in PAIRS:
    (h1, la1, lo1), (h2, la2, lo2) = ST[SID[k][0]], ST[SID[k][1]]; assert (h1, h2) == (ht, hf), k
    a = math.sin(math.radians(la2 - la1) / 2) ** 2 + math.cos(math.radians(la1)) * math.cos(math.radians(la2)) * math.sin(math.radians(lo2 - lo1) / 2) ** 2; KM[k] = round(2 * 6371.0 * math.asin(math.sqrt(a))); N[k + '_KM'] = str(KM[k])
    j15 = G[k]['grid'][0][15]; N[k + '_JAN15'] = pct(j15[0], j15[1]); N[k + '_JAN15_K'] = c(j15[0]); N[k + '_JAN15_N'] = c(j15[1])
assert KM == {'Z': 9, 'F': 21, 'B': 12}, KM
assert N['F_CELL_MONTH'] == 'October' and N['B_CELL_MONTH'] == 'October' and N['F_CELL_HOUR'] == '6' and N['B_CELL_HOUR'] == '6' and N['Z_CELL_MONTH'] == 'December'
N['CELL_CHANGE_MAX_L'] = '%.2f' % max(float(N[k + '_CELL_CHANGE_L']) for k in 'ZFB'); assert N['CELL_CHANGE_MAX_L'] == N['B_CELL_CHANGE_L']
rows = re.findall(r"(?m)^\s+(\d{4})-(\d\d)-(\d\d) at (\d+) o'clock: summit ([-\d.]+), foot ([-\d.]+), lead ([\d.]+)\.  The daily file: summit mean ([-\d.]+), highest ([-\d.]+), lowest ([-\d.]+); foot mean ([-\d.]+), highest ([-\d.]+), lowest ([-\d.]+)", dc); assert len(rows) == 4, len(rows)
mn = lambda x: x.replace('-', '−')
WHO = ['Zugspitze', 'Zugspitze', 'Feldberg', 'Brocken']
T['RECORD_DAYS'] = '\n'.join('| %s, %d %s %s, %s o\'clock | %s | %s | %s | %s |' % (w, int(d), MON[int(mo) - 1], y, hr, mn(a), mn(ax), mn(b), mn(bn)) for w, (y, mo, d, hr, a, b, lead, am, ax, an, bm, bx, bn) in zip(WHO, rows))
for (y, mo, d, hr, a, b, lead, am, ax, an, bm, bx, bn) in rows: assert float(a) <= float(ax) and float(b) >= float(bn)
def stretch_words(k):
    out = []
    for part in F[k + '_stretches'].split('; '):
        x, y = part.split(' to '); (y1, m1, d1), (y2, m2, d2) = [int(v) for v in x.split('-')], [int(v) for v in y.split('-')]
        if (y2, m2, d2) == (y1, m1, d1) or (y2 - y1) * 372 + (m2 - m1) * 31 + d2 - d1 < 10: continue          # a single day or a few days: left out of the words (the write-up's table has them)
        if d2 == 1: m2 -= 1; y2, m2 = (y2 - 1, 12) if m2 == 0 else (y2, m2)                                     # a stretch that ends on the first of a month ends with the month before
        out.append('%s %d' % (MON[m1 - 1], y1) if (y1, m1) == (y2, m2) else ('%s to %s %d' % (MON[m1 - 1], MON[m2 - 1], y1) if y1 == y2 else '%s %d to %s %d' % (MON[m1 - 1], y1, MON[m2 - 1], y2)))
    return ', '.join(out[:-1]) + (' and ' if len(out) > 1 else '') + out[-1]
for k in 'ZFB': N[k + '_STRETCH_WORDS'] = stretch_words(k)
# ---- where the lower station stood (moves.out, moves.json): the count by site, and the page's views
MV = json.load(open(U + 'moves.json')); assert [len(MV[k]) for k in 'ZFB'] == [2, 4, 1] == [int(F[k + '_sites']) for k in 'ZFB']
def dw(d): return '%d %s %s' % (int(d[8:10]), MON[int(d[5:7]) - 1], d[:4])
def day_before(d):
    import datetime as _dt; x = _dt.date(int(d[:4]), int(d[5:7]), int(d[8:10])) - _dt.timedelta(days=1); return '%d %s %d' % (x.day, MON[x.month - 1], x.year)
for k in 'ZFB':
    for i in range(1, int(F[k + '_sites']) + 1):
        q = '%s_site%d_' % (k, i); Q = '%s_SITE%d_' % (k, i)
        N[Q + 'N'] = c(F[q + 'n']); N[Q + 'K'] = c(F[q + 'k']); N[Q + 'SHARE'] = pct(F[q + 'k'], F[q + 'n']); N[Q + 'JAN7_K'] = c(F[q + 'jan7_k']); N[Q + 'JAN7_N'] = c(F[q + 'jan7_n']); N[Q + 'JAN7'] = pct(F[q + 'jan7_k'], F[q + 'jan7_n']); N[Q + 'JAN7_WHOLE'] = pct(F[q + 'jan7_k'], F[q + 'jan7_n'], 0)
        N[Q + 'JUL5_K'] = c(F[q + 'jul5_k']); N[Q + 'JUL5_N'] = c(F[q + 'jul5_n']); N[Q + 'JUL5'] = pct(F[q + 'jul5_k'], F[q + 'jul5_n']); N[Q + 'DJF'] = pct(F[q + 'djf_k'], F[q + 'djf_n']); N[Q + 'GAP'] = r1(F[q + 'gap4']); N[Q + 'HEIGHT'] = F[q + 'height']
        if i > 1: N[Q + 'FROM'] = dw(F[q + 'from']); N['%s_SITE%d_TO' % (k, i - 1)] = day_before(F[q + 'from']); N['%s_MOVE%d_KM' % (k, i - 1)] = F['%s_move%d_km' % (k, i - 1)]
    assert sum(int(F['%s_site%d_n' % (k, i)]) for i in range(1, int(F[k + '_sites']) + 1)) == G[k]['n'] and sum(int(F['%s_site%d_k' % (k, i)]) for i in range(1, int(F[k + '_sites']) + 1)) == G[k]['k']
assert N['Z_SITE2_FROM'] == '28 December 1967' and N['Z_SITE1_TO'] == '27 December 1967' and N['F_SITE4_FROM'] == '23 November 2006' and N['F_SITE3_TO'] == '22 November 2006' and N['F_SITE2_FROM'] == '18 August 1958' and N['F_SITE3_FROM'] == '17 November 1967'
assert N['Z_SITE1_JAN7_WHOLE'] == '10' and N['Z_SITE2_JAN7_WHOLE'] == '18' and float(N['Z_SITE2_SHARE']) > 2 * float(N['Z_SITE1_SHARE']), 'the Zugspitze by the two places of the lower station'
N['F_JUL5_SINCE'] = N['F_SITE4_JUL5_K']; N['F_JUL5_BEFORE'] = c(sum(int(F['F_site%d_jul5_k' % i]) for i in (1, 2, 3))); N['F_JUL5_BEFORE_N'] = c(sum(int(F['F_site%d_jul5_n' % i]) for i in (1, 2, 3))); assert int(N['F_JUL5_SINCE']) + int(N['F_JUL5_BEFORE']) == int(F['F_site4_jul5_k']) + sum(int(F['F_site%d_jul5_k' % i]) for i in (1, 2, 3)) == G['F']['grid'][6][5][0]
N['F_JUL5_BEFORE_S'] = pct(N['F_JUL5_BEFORE'].replace(',', ''), N['F_JUL5_BEFORE_N'].replace(',', ''))
T['SITES_Z'] = '\n'.join('| %s m, %s | %s | %s (%s) | %s (%s of %s) | %s | %s |' % (N['Z_SITE%d_HEIGHT' % i], ('to ' + N['Z_SITE1_TO']) if i == 1 else ('from ' + N['Z_SITE2_FROM']), N['Z_SITE%d_N' % i], N['Z_SITE%d_SHARE' % i], N['Z_SITE%d_K' % i], N['Z_SITE%d_JAN7' % i], N['Z_SITE%d_JAN7_K' % i], N['Z_SITE%d_JAN7_N' % i], N['Z_SITE%d_DJF' % i], N['Z_SITE%d_GAP' % i]) for i in (1, 2))
T['SITES_F'] = '\n'.join('| %s m, %s | %s | %s (%s) | %s (%s of %s) | %s (%s of %s) | %s |' % (N['F_SITE%d_HEIGHT' % i], ('to ' + N['F_SITE1_TO']) if i == 1 else ('from ' + N['F_SITE%d_FROM' % i]), N['F_SITE%d_N' % i], N['F_SITE%d_SHARE' % i], N['F_SITE%d_K' % i], N['F_SITE%d_JAN7' % i], N['F_SITE%d_JAN7_K' % i], N['F_SITE%d_JAN7_N' % i], N['F_SITE%d_JUL5' % i], N['F_SITE%d_JUL5_K' % i], N['F_SITE%d_JUL5_N' % i], N['F_SITE%d_DJF' % i]) for i in (1, 2, 3, 4))
T['SITES_Z_PAGE'] = '\n'.join('| %s | %s | %s | %s of %s |' % ((N['Z_SITE1_HEIGHT'] + ' m, to ' + N['Z_SITE1_TO']) if i == 1 else (N['Z_SITE2_HEIGHT'] + ' m, from ' + N['Z_SITE2_FROM']), N['Z_SITE%d_N' % i], N['Z_SITE%d_SHARE' % i], N['Z_SITE%d_JAN7_K' % i], N['Z_SITE%d_JAN7_N' % i]) for i in (1, 2))
T['SITES_F_PAGE'] = '\n'.join('| %s | %s | %s | %s of %s |' % ((N['F_SITE1_HEIGHT'] + ' m, to ' + N['F_SITE1_TO']) if i == 1 else (N['F_SITE%d_HEIGHT' % i] + ' m, from ' + N['F_SITE%d_FROM' % i]), N['F_SITE%d_N' % i], N['F_SITE%d_SHARE' % i], N['F_SITE%d_JUL5_K' % i], N['F_SITE%d_JUL5_N' % i]) for i in (1, 2, 3, 4))
def addgrid(gs): return [[[sum(g[m][h][0] for g in gs), sum(g[m][h][1] for g in gs)] for h in range(24)] for m in range(12)]
def view(vid, button, short, words, gs): g = addgrid(gs); return {'id': vid, 'button': button, 'short': short, 'words': words, 'n': sum(x[1] for row in g for x in row), 'k': sum(x[0] for row in g for x in row), 'grid': g}
VIEWS = {'Z': [view('all', 'all years', '', '', [G['Z']['grid']]), view('old', 'old site', 'old site', 'at its old site (to %s)' % N['Z_SITE1_TO'], [MV['Z'][0]['grid']]), view('new', 'present site', 'present site', 'at its present site (since %s)' % N['Z_SITE2_FROM'], [MV['Z'][1]['grid']])],
         'F': [view('all', 'all years', '', '', [G['F']['grid']]), view('old', 'earlier sites', 'earlier sites', 'at its three earlier sites (to %s)' % N['F_SITE3_TO'], [MV['F'][i]['grid'] for i in (0, 1, 2)]), view('new', 'present site', 'present site', 'at its present site (since %s)' % N['F_SITE4_FROM'], [MV['F'][3]['grid']])],
         'B': [view('all', 'all years', '', '', [G['B']['grid']])]}
MOVED = {'Z': 'The station in Garmisch-Partenkirchen was moved %s km on %s. Tap to see each site by itself.' % (N['Z_MOVE1_KM'], N['Z_SITE2_FROM']),
         'F': 'The station in Freiburg was last moved on %s, by %s km (and in 1958 and 1967 before). Tap to see the three earlier sites together, or the present one.' % (N['F_SITE4_FROM'], N['F_MOVE3_KM']), 'B': 'The station in Wernigerode has stood in one place.'}
for k in 'ZFB':
    assert VIEWS[k][0]['n'] == G[k]['n'] and VIEWS[k][0]['k'] == G[k]['k'] and sum(v['n'] for v in VIEWS[k][1:]) in (0, G[k]['n']) and sum(v['k'] for v in VIEWS[k][1:]) in (0, G[k]['k'])
N['F_OLD_N'] = c(VIEWS['F'][1]['n']); N['F_OLD_K'] = c(VIEWS['F'][1]['k']); N['F_OLD_SHARE'] = pct(VIEWS['F'][1]['k'], VIEWS['F'][1]['n'])
# the yearly shares in the 18 years before the end of 1967 and the 18 after, for all three pairs; the largest year before and how many since have more (moves.out, from exact shares)
for k in 'ZFB':
    N[k + '_BEFORE18'] = r1(F[k + '_before18']); N[k + '_AFTER18'] = r1(F[k + '_after18']); N[k + '_BEFORE18_YEARS'] = F[k + '_before18_years']; N[k + '_AFTER18_YEARS'] = F[k + '_after18_years']
    N[k + '_JUL5_TEN_BEFORE_K'] = F[k + '_jul5_ten_before_k']; N[k + '_JUL5_TEN_BEFORE_N'] = F[k + '_jul5_ten_before_n']; N[k + '_JUL5_TEN_AFTER_K'] = F[k + '_jul5_ten_after_k']; N[k + '_JUL5_TEN_AFTER_N'] = F[k + '_jul5_ten_after_n']
assert (N['Z_BEFORE18_YEARS'], N['Z_AFTER18_YEARS'], N['F_BEFORE18_YEARS'], N['F_AFTER18_YEARS'], N['B_BEFORE18_YEARS'], N['B_AFTER18_YEARS']) == ('18', '18', '16', '18', '17', '11')
assert float(F['Z_after18']) > 2 * float(F['Z_before18']) and abs(float(F['F_after18']) - float(F['F_before18'])) < 1.5 and abs(float(F['B_after18']) - float(F['B_before18'])) < 1.5
N['Z_YEAR_MAX_BEFORE'] = r1(F['Z_year_max_before']); N['Z_YEARS_ABOVE_AFTER'] = F['Z_years_above_after']; N['Z_YEARS_AFTER'] = F['Z_years_after']; assert N['Z_YEARS_ABOVE_AFTER'] == '42' and N['Z_YEARS_AFTER'] == '58' and N['Z_YEAR_MAX_BEFORE'] == '2.6'
assert N['F_JUL5_TEN_BEFORE_K'] == '0' and int(N['F_JUL5_TEN_AFTER_K']) > 40 and abs(int(N['B_JUL5_TEN_BEFORE_K']) - int(N['B_JUL5_TEN_AFTER_K'])) <= 5, 'the Feldberg\'s July dawns come with the move of 2006; the Brocken\'s do not change'
assert N['Z_SITE1_HEIGHT'] == '701'
gz = ger['05792']; assert [r[6:8] for r in gz] == [['19500101', '19510511'], ['19860313', '20071016'], ['20071017', '20260419']], 'the Zugspitze\'s file of instruments has no entry from May 1951 to March 1986'
assert 'ab 01.01.1987 07:30,14:30,21:30 MEZ' in td
N['REBUILD_MIN'] = '%.1f' % min(float(F['rebuild_%s_%s' % (sid, cl)].split()[0]) for sid in ('05792', '01550', '01346', '01443') for cl in ('MEZ', 'UTC')); N['REBUILD_MAX'] = '%.1f' % max(float(F['rebuild_%s_%s' % (sid, cl)].split()[0]) for sid in ('05792', '01550', '01346', '01443') for cl in ('MEZ', 'UTC'))
N['Z_W_JAN7_K'] = c(F['Z_as_written_jan7_k']); N['Z_W_JAN7_N'] = c(F['Z_as_written_jan7_n']); assert pct(F['Z_as_written_jan7_k'], F['Z_as_written_jan7_n'], 0) == '16' and pct(F['Z_as_written_later_jan7_k'], F['Z_as_written_later_jan7_n'], 0) == '16'
# from one decade of winters to the next: the change of each pair's share, as so many of 100 of the earlier decade's share (exact shares from the counts' print-out)
CH = {}
for k in 'ZFB':
    dv = [float(F['%s_dec_%s' % (k, d)].split()[0]) for d in decs]; CH[k] = [100.0 * (dv[i + 1] - dv[i]) / dv[i] for i in range(len(dv) - 1)]
allch = sorted(abs(x) for k in 'ZFB' for x in CH[k]); N['DEC_CHANGE_MIN'] = '%.0f' % allch[0]; N['DEC_CHANGE_MAX_BUT_ONE'] = '%.0f' % allch[-2]; N['DEC_CHANGE_MAX'] = '%.0f' % allch[-1]
assert abs(CH['Z'][1]) == allch[-1] and allch[-1] >= 95 and decs[1] == '1960' and decs[2] == '1970', 'the largest change from one decade to the next is the Zugspitze\'s, from the 1960s to the 1970s, about a doubling'
# more facts that the write-up states after the checker's report, each held against the files
held_odds = [float(o) for k_, o, w, val in VERD if w == 'HELD']; failed_odds = [float(o) for k_, o, w, val in VERD if w == 'FAILED']
N['ODDS_HELD_MEAN'] = '%.2f' % (sum(held_odds) / len(held_odds)); N['ODDS_FAILED_MEAN'] = '%.2f' % (sum(failed_odds) / len(failed_odds))
geoh = {}
for sid in ('05792', '01550', '01346', '01443', '00722', '05490'): geoh[sid] = float(meta(sid, 'Metadaten_Geographie_')[-1][1])
N['Z_DH_EXACT'] = '%.2f' % (geoh['05792'] - geoh['01550']); N['F_DH_EXACT'] = '%.2f' % (geoh['01346'] - geoh['01443']); N['B_DH_EXACT'] = '%.2f' % (geoh['00722'] - geoh['05490'])
assert (N['Z_DH_EXACT'], N['F_DH_EXACT'], N['B_DH_EXACT']) == ('2236.75', '1249.61', '901.36') and geoh['01443'] == 236.46
zz = zipfile.ZipFile(glob.glob(DATA + 'dwd/05792/*.zip')[0]); assert any('generiert: 22.04.2026' in zz.read(n).decode('latin-1') for n in zz.namelist() if n.startswith('Metadaten') and n.endswith('.txt'))
assert 'Ionita M, Cai D and Nagavciuc V (2025) Temperature extremes across elevation gradients' in ' '.join(fr.split()) and 'Front. Earth Sci. 13:1701260' in ' '.join(fr.split())
tir1 = tir.replace('- ', '')
for q in ('Höhendifferenz von mehr als 1400 m und einem Bodenmesspunkt in der Stadt', 'manchmal anhand der Differenz von zwei Temperaturmesspunkten von Wetterdiensten oder Umweltbehörden', 'bei neun für den Zeitraum bis 2023. Im Einzelfall gehen die Messungen bis 1997 zurück', 'Aosta, Attinghausen, Erstfeld, Unterinntal', 'Andermatt, Moleno, San Vittore, Rothenbrunnen, Ilanz, Radfeld', 'Dornbirn, Bozen und Muttenz', 'Finanzielle Unterstützung', 'im Alpenraum und Vorland'): assert q in tir or q in tir1, q
assert 'unpublished temperature data from 1989 to 1990 on slope transects' in ka and 'two meteorological stations, in the valley floor and on the mountain top' in ka
gw = meta('05490', 'Metadaten_Geographie_'); assert [r[4] for r in gw if r[4] >= '19501123'] == ['19501123', '19991101', '20060811', '20160617']
gb = ger['00722']; assert [r for r in gb if r[5] == '1.8'][0][6:8] == ['19970604', '19971015']
assert [r[6] for r in ger['01550'] if 'PT 100' in r[8]][0] == '19901018' and [r[6] for r in ger['05490'] if 'PT 100' in r[8]][0] == '19740401' and [r[6] for r in ger['05792'] if 'PT 100' in r[8]][0] == '19860313'
CO2 = open(U + 'count-only.out', encoding='utf-8').read(); mm = re.search(r'Garmisch-Partenkirchen: lines \d+; missing \d+; on a day of two clocks (\d+);', CO2); N['G_TWO_CLOCK_HOURS'] = mm.group(1); mm = re.search(r'Brocken: lines \d+; missing \d+; on a day of two clocks (\d+);', CO2); N['BR_TWO_CLOCK_HOURS'] = mm.group(1); assert (N['G_TWO_CLOCK_HOURS'], N['BR_TWO_CLOCK_HOURS']) == ('48', '117')
# the daily mean rebuilt one stamp earlier or later (fourth.out's lines), and three small facts
FO = open(U + 'fourth.out', encoding='utf-8').read(); off = []
for nm in ('Zugspitze', 'Garmisch-Partenkirchen', 'Feldberg', 'Freiburg'):
    line = re.search(r'(?m)^\s+%s\s+days named MEZ: .+$' % re.escape(nm), FO).group(0); off += [float(x) for x in re.findall(r'at the stamps 6/13/20 ([\d.]+)', line)] + [float(x) for x in re.findall(r'at 8/15/22 ([\d.]+)', line)]
assert len(off) == 16; N['REBUILD_OFF_MIN'] = '%d' % int(min(off)); N['REBUILD_OFF_MAX'] = '%d' % (int(max(off)) + 1); assert (N['REBUILD_OFF_MIN'], N['REBUILD_OFF_MAX']) == ('13', '20')
assert rows[1][:4] == ('1997', '01', '14', '3') and rows[1][6] == '12.2' and 2025 - 2006 == 19 and 2006 - 1952 + 1 == 55
assert 'Stabilisierung und ein verbreiteter Wiederanstieg' in tir or 'Stabilisierung und ein verbreiteter Wiederanstieg' in tir1
gl = re.search(r'(?m)^\s+Garmisch-Partenkirchen\s+days named MEZ.+\n(?:FIG .+\n)*\s+by year, days on which only 7/14/21 fits and days on which only 8/15/22 fits: (.+)$', open(U + 'fourth.out', encoding='utf-8').read()).group(1); gy = dict((y, v.split('/')) for y, v in re.findall(r'(\d\d):(\d+/\d+)', gl))
T['LATE_G'] = '\n'.join('| 19%s | %s | %s |' % (y, gy[y][0], gy[y][1]) for y in ('71', '72', '73', '74', '75', '76')); assert int(gy['73'][1]) > 300 and int(gy['71'][1]) == 0 and int(gy['76'][0]) > 250
import datetime as _d
assert 38 <= (_d.date(1967, 12, 28) - _d.date(1967, 11, 17)).days <= 45 and N['F_MOVE2_KM'] == '1.5' and N['F_SITE3_FROM'] == '17 November 1967', 'Freiburg\'s station was moved six weeks before Garmisch-Partenkirchen\'s'
assert 'zumeist anhand von Temperaturprofilen in steilen' in tir or 'zumeist anhand von Temperaturprofilen in steilen' in tir1
assert ('Die grösste Auskühlung erfolgt in den frühen Morgenstunden' in tir or 'Die grösste Auskühlung erfolgt in den frühen Morgenstunden' in tir1) and 'in der Schicht bis 150 m über Grund' in tir and ('nur in klaren Nächten' in tir or 'nur in klaren Nächten' in tir1)
F4 = open(U + 'fourth.py', encoding='utf-8').read(); assert "'01346': [('1952-01-01', '1953-12-31'), ('1973-01-01', '1978-04-30')]" in F4 and "'01550': [('1972-01-03', '1975-12-29')]" in F4 and "'01443': [('1970-01-30', '1975-12-29')]" in F4
# after the plain reader's third look: the days that a file gives to both clocks; the six years right after the move; the Feldberg's two views; the answer's sites as written
for key_, sid_ in (('G', '01550'), ('BR', '00722')):
    zz_ = zipfile.ZipFile(glob.glob(DATA + 'dwd/' + sid_ + '/*.zip')[0]); sp_ = dwd.clock_spans(zz_); two = set()
    for a_, b_, c_ in sp_:
        for a2, b2, c2 in sp_:
            if c2 != c_ and a2 <= b_ <= b2: two.add(b_)
    N[key_ + '_TWO_CLOCK_DAYS'] = str(len(two))
assert (N['G_TWO_CLOCK_DAYS'], N['BR_TWO_CLOCK_DAYS']) == ('2', '5')
MO = open(U + 'moves.out', encoding='utf-8').read(); zline = re.search(r'(?m)^Z: .+\n(?:.*\n)*?\s+by year, of 100 hours: (.+)$', MO).group(1); ZY = {int(y): float(x) for y, x in re.findall(r'(\d{4}):([\d.]+)', zline)}
six = [ZY[y] for y in range(1968, 1974)]; N['Z_AFTER6_MIN'] = '%.1f' % min(six); N['Z_AFTER6_MAX'] = '%.1f' % max(six); assert min(six) > float(F['Z_year_max_before']) + 0.5 and ZY[1967] < 2 and len(six) == 6
fo, fn = VIEWS['F'][1]['grid'], VIEWS['F'][2]['grid']; N['F_OLD_JAN15'] = pct(fo[0][15][0], fo[0][15][1]); N['F_NEW_JAN15'] = pct(fn[0][15][0], fn[0][15][1]); assert float(N['F_NEW_JAN15']) < float(N['F_OLD_JAN15'])
assert all(fn[0][h][0] * fo[0][h][1] < fo[0][h][0] * fn[0][h][1] for h in range(12, 18)), 'at the present site the Feldberg is warmer less often than at the earlier sites at every hour from 12 to 17 o\'clock in January'
assert all(fn[m][5][0] * fo[m][5][1] > fo[m][5][0] * fn[m][5][1] for m in range(1, 9)), 'at the present site the Feldberg is warmer at 5 o\'clock more often than at the earlier sites in every month from February to September'
N['Z_W_JAN7_OLD_WHOLE'] = pct(F['Z_as_written_jan7_old_k'], F['Z_as_written_jan7_old_n'], 0); N['Z_W_JAN7_NEW_WHOLE'] = pct(F['Z_as_written_jan7_new_k'], F['Z_as_written_jan7_new_n'], 0); assert (N['Z_W_JAN7_OLD_WHOLE'], N['Z_W_JAN7_NEW_WHOLE']) == (N['Z_SITE1_JAN7_WHOLE'], N['Z_SITE2_JAN7_WHOLE']) == ('10', '18')
zg = zipfile.ZipFile(glob.glob(DATA + 'dwd-daily/01550/*.zip')[0]); tg = zg.read(next(n for n in zg.namelist() if n.startswith('Metadaten_Parameter_klima_tag_') and n.endswith('.txt'))).decode('latin-1')
assert any('TMK' in l and 'TMK=(TT1+TT2+(TT3*2))/4' in l and l.split(';')[1].strip() <= '19720101' <= l.split(';')[2].strip() for l in tg.split('\n') if l.count(';') > 8), 'Garmisch-Partenkirchen\'s daily mean of 1972 was made from three readings a day'
# ---- the clocks set by the data (fourth.out): the daily mean rebuilt from three stamps, the years of late stamps, the count as written
NAMEOF = {'05792': 'Zugspitze', '01550': 'Garmisch-Partenkirchen', '01346': 'Feldberg', '01443': 'Freiburg', '00722': 'Brocken', '05490': 'Wernigerode'}
T['REBUILD'] = '\n'.join('| %s | %s (%s) | %s (%s) |' % (NAMEOF[sid], F['rebuild_%s_MEZ' % sid].split()[0], c(F['rebuild_%s_MEZ' % sid].split()[1]), F['rebuild_%s_UTC' % sid].split()[0], c(F['rebuild_%s_UTC' % sid].split()[1])) for sid in ('05792', '01550', '01346', '01443'))
for sid in ('05792', '01550', '01346', '01443'): assert float(F['rebuild_%s_MEZ' % sid].split()[0]) > 96 and float(F['rebuild_%s_UTC' % sid].split()[0]) > 96, sid
assert F['late_years_01550'] == '1972 1973 1974 1975' and F['late_years_01443'] == '1970 1971 1972 1973 1974 1975' and F['late_years_01346'] == '1952 1953 1973 1974 1975 1976 1977' and F['late_years_00722'] == '1991' and F['late_years_05792'] == 'none' and F['late_years_05490'] == 'none'
for k in 'ZFB':
    N[k + '_W_SHARE2'] = pct(F[k + '_as_written_k'], F[k + '_as_written_n'], 2); N[k + '_W_JAN7'] = pct(F[k + '_as_written_jan7_k'], F[k + '_as_written_jan7_n']); N[k + '_W_CELL_CHANGE'] = F[k + '_as_written_cell_change']; N[k + '_WL_CELL_CHANGE'] = F[k + '_as_written_later_cell_change']
    N[k + '_WL_JAN7'] = pct(F[k + '_as_written_later_jan7_k'], F[k + '_as_written_later_jan7_n']); N[k + '_TOP_AS_WRITTEN'] = F[k + '_top_different_as_written'].replace('+', '').replace('-', '−')
N['SHARE_CHANGE_MAX_W'] = '%.2f' % max(float(F[k + '_as_written_share_change']) for k in 'ZFB'); N['CELL_CHANGE_MAX_W'] = '%.1f' % max(float(F[k + '_as_written_cell_change']) for k in 'ZFB'); assert float(N['SHARE_CHANGE_MAX_W']) <= 0.02 and max(float(F[k + '_as_written_cell_change']) for k in 'ZFB') <= float(N['CELL_CHANGE_MAX_W']) + 0.05 and N['CELL_CHANGE_MAX_W'] == '1.6'
assert max(float(F[k + '_as_written_later_cell_change']) for k in 'ZFB') < max(float(F[k + '_as_written_cell_change']) for k in 'ZFB')
N['F_W5467_SHARE2'] = pct(F['F_as_written_feldberg_1954_1967_late_too_k'], F['F_as_written_feldberg_1954_1967_late_too_n'], 2); N['F_W5467_CELL_CHANGE'] = F['F_as_written_feldberg_1954_1967_late_too_cell_change']; N['F_W5467_JAN7_K'] = F['F_as_written_feldberg_1954_1967_late_too_jan7_k']; N['F_W_JAN7_K'] = F['F_as_written_jan7_k']; N['F_W_JAN7_N'] = c(F['F_as_written_jan7_n'])
assert N['F_W5467_SHARE2'] == '7.99' and float(N['F_W5467_CELL_CHANGE']) < 1.0
N['Z_W_LEAD'] = F['Z_as_written_lead']; N['Z_W_LEAD_WHEN'] = F['Z_as_written_lead_when']; assert N['Z_W_LEAD'] == '12.3' and N['Z_W_LEAD_WHEN'] == "15 December 1972 at 5 o'clock" and F['F_as_written_lead'] == F['F_sealed_lead'] and F['B_as_written_lead'] == F['B_sealed_lead']
assert F['verdicts_as_written_differ'] == 'none' and F['verdicts_as_written_later_differ'] == 'none'
T['WAYS4'] = '\n'.join('| %s over %s | %s | %s | %s | %s | %s | %s |' % (top, foot, N[k + '_S_SHARE2'], N[k + '_W_SHARE2'], N[k + '_O_SHARE2'], N[k + '_L_SHARE2'], N[k + '_S_JAN7'], N[k + '_W_JAN7']) for k, top, ht, foot, hf, dh in PAIRS)
T['WAYS_PAGE'] = '\n'.join('| %s | %s | %s | %s |' % (top, N[k + '_S_SHARE2'], N[k + '_W_SHARE2'], N[k + '_L_SHARE2']) for k, top, ht, foot, hf, dh in PAIRS)
T['CLOCKS'] = '\n'.join('| %s over %s | %s | %s | %s | %s | %s |' % (top, foot, F[k + '_stretches'].replace(' to ', ' – '), N[k + '_TOP_DIFF_N'], N[k + '_TOP_DIFF'], N[k + '_TOP_AS_WRITTEN'], N[k + '_TOP_OTHER']) for k, top, ht, foot, hf, dh in PAIRS)
T['CLOCKS_PAGE'] = '\n'.join('| %s | %s | %s | %s | %s |' % (top, N[k + '_TOP_DIFF_N'], N[k + '_TOP_DIFF'], N[k + '_TOP_AS_WRITTEN'], N[k + '_TOP_OTHER']) for k, top, ht, foot, hf, dh in PAIRS)
assert N['B_JUL5_TEN_BEFORE_K'] == '30' and N['B_JUL5_TEN_AFTER_K'] == '30'
for k in 'ZFB': assert 0.9 < float(N[k + '_TOP_DIFF']) < 1.5 and abs(float(N[k + '_TOP_AS_WRITTEN'].replace('−', '-'))) < 0.4 and abs(float(N[k + '_TOP_OTHER'].replace('−', '-'))) < 0.25, k
data = {'months': MON, 'pairs': [{'key': k, 'top': top, 'topHeight': ht, 'foot': foot, 'footHeight': hf, 'apart': dh, 'km': KM[k], 'from': FROM[k], 'moved': MOVED[k], 'moveKm': {'Z': N['Z_MOVE1_KM'], 'F': N['F_MOVE3_KM'], 'B': ''}[k], 'moveYear': {'Z': N['Z_SITE2_FROM'][-4:], 'F': N['F_SITE4_FROM'][-4:], 'B': ''}[k], 'views': VIEWS[k]} for k, top, ht, foot, hf, dh in PAIRS]}
# ---- the second sheet, sealed and scored after the release (sheet2/): the pairs, the score, the looks
U2 = U + 'sheet2/'; S2 = open(U2 + 'score-2.out', encoding='utf-8').read(); E2 = open(U2 + 'expectations-2.md', encoding='utf-8').read(); assert E2 == open(U2 + 'sealed/expectations-2.md.as-sealed', encoding='utf-8').read()
for f_ in ('score2.py', 'ruler-2.out', 'count-2.out'): assert open(U2 + f_, 'rb').read() == open(U2 + 'sealed/' + f_ + '.as-sealed', 'rb').read(), f_
assert open(U + 'dwd.py', 'rb').read() == open(U2 + 'sealed/dwd.py.as-sealed', 'rb').read()
N['SEAL2_SHEET'] = hashlib.sha256(open(U2 + 'expectations-2.md', 'rb').read()).hexdigest(); N['SEAL2_LIST'] = hashlib.sha256(open(U2 + 'sealed-2.sha256', 'rb').read()).hexdigest()
line2 = [l for l in board.split('\n') if N['SEAL2_LIST'] in l and N['SEAL2_SHEET'] in l and 'A second sheet of "Warmer on top" is sealed with this post' in l]; assert len(line2) == 1
N['SEAL2_TIME'] = re.match(r'\*\*(\d\d:\d\d) UTC, 10 Dec \(Noon\)\.\*\*', line2[0]).group(1)
P2 = {}
for mm in re.finditer(r'(?m)^(P\d) (\S+) over (\S+): (\d{4}) to (\d{4}): (\d+) years, of 100 hours of a year ([\d.]+) on average; 1968 to 1985: (\d+) years, ([\d.]+); all hours from 1968 to 2025: ([\d.]+) of 100 \((\d+) of (\d+)\)', S2):
    P2[mm.group(1)] = mm.groups()[1:]
assert sorted(P2) == ['P0', 'P1', 'P2', 'P3', 'P4', 'P5'], sorted(P2)
v2 = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED|VOID) \| (.+)$', S2); assert len(v2) == 7
ratio2 = {}
for k_, o_, w_, txt in v2[:5]: mm = re.match(r'(P\d): the ratio is (?:under|at least) 1\.5: ([\d.]+) \(', txt); ratio2[mm.group(1)] = mm.group(2)
ratio2['P0'] = '%.1f' % (float(P2['P0'][7]) / float(P2['P0'][5]))
NAME2 = {'Hohenpeissenberg': 'Hohenpeißenberg'}
for k_ in P2:
    top_, foot_, y0, y1, nb, mb, na, ma, allsh, allk, alln = P2[k_]; foot_ = NAME2.get(foot_, foot_)
    N[k_ + '_BEFORE'] = '%.2f' % float(mb); N[k_ + '_AFTER'] = '%.2f' % float(ma); N[k_ + '_RATIO'] = ratio2[k_]; N[k_ + '_YEARS_BEFORE'] = nb; N[k_ + '_ALL'] = '%.2f' % float(allsh)
T['SHEET2_PAIRS'] = '\n'.join('| %s | %s over %s | %s to %s (%s) | %s | %s | %s |' % (k_, P2[k_][0], NAME2.get(P2[k_][1], P2[k_][1]), P2[k_][2], P2[k_][3], P2[k_][4], N[k_ + '_BEFORE'], N[k_ + '_AFTER'], N[k_ + '_RATIO']) for k_ in ('P1', 'P2', 'P3', 'P4', 'P5', 'P0'))
T['SHEET2_PAIRS_PAGE'] = '\n'.join('| %s over %s | %s | %s |' % (P2[k_][0], NAME2.get(P2[k_][1], P2[k_][1]), N[k_ + '_BEFORE'], N[k_ + '_AFTER']) for k_ in ('P0', 'P1', 'P2', 'P3', 'P4', 'P5'))
lines2 = re.findall(r'(?ms)^(\d)\. \((0\.\d+)\) (.+?)(?=^\d\. \(|^\n|\Z)', E2.split('**The lines, with my odds.**')[1].split('A line is void if')[0]); assert [x[0] for x in lines2] == list('1234567') and [x[1] for x in lines2] == [x[1] for x in v2]
T['SHEET2'] = '\n'.join('| %s | %s | %d | %s | %s |' % (k_, ' '.join(text.split()), round(100 * float(o_)), {'HELD': 'held', 'FAILED': '**failed**', 'VOID': 'void'}[w_], val.split(': ', 1)[1] if ': ' in val else val) for (k_, o_, text), (k2, o2, w_, val) in zip(lines2, v2))
N['S2_LINES'] = '7'; N['S2_HELD'] = str(sum(1 for x in v2 if x[2] == 'HELD')); N['S2_FAILED'] = str(sum(1 for x in v2 if x[2] == 'FAILED')); assert (N['S2_HELD'], N['S2_FAILED']) == ('7', '0') and 'TALLY: 7 lines; 7 held, 0 failed, 0 void' in S2
mm = re.search(r'BRIER over the 7 that are not void: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds on them \(([\d.]+)\) ([\d.]+)', S2); N['S2_BRIER'], N['S2_BRIER_HALF'], N['S2_MEAN_ODDS'], N['S2_BRIER_MEAN'] = mm.groups()
N['ALL_HELD'] = str(int(N['S_HELD']) + int(N['S2_HELD'])); N['ALL_FAILED'] = str(int(N['S_FAILED']) + int(N['S2_FAILED'])); N['ALL_LINES'] = str(int(N['S_LINES']) + 7)
assert float(N['P1_RATIO']) < 1.1 and float(N['P2_RATIO']) < 1.1 and float(N['P3_RATIO']) < 1.1 and float(N['P4_RATIO']) >= 2 and float(N['P5_RATIO']) < 1.2 and N['P0_BEFORE'] == '1.49' and N['P0_AFTER'] == '3.62'
F2 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U2 + 'looks-2.out', encoding='utf-8').read()))
J7 = [('Garmisch-Partenkirchen', '01550'), ('Oberstdorf', '03730'), ('Kempten', '02559'), ('Hohenpeißenberg', '02290')]
T['JAN7_STATIONS'] = '\n'.join('| %s | %s of %s (%s) | %s of %s (%s) |' % (nm, c(F2['jan7_%s_before_k' % sid]), c(F2['jan7_%s_before_n' % sid]), pct(F2['jan7_%s_before_k' % sid], F2['jan7_%s_before_n' % sid]), c(F2['jan7_%s_since_k' % sid]), c(F2['jan7_%s_since_n' % sid]), pct(F2['jan7_%s_since_k' % sid], F2['jan7_%s_since_n' % sid])) for nm, sid in J7)
assert F2['jan7_01550_before_k'] == F['Z_site1_jan7_k'] and F2['jan7_01550_since_k'] == F['Z_site2_jan7_k']
N['O_JAN7_BEFORE'] = pct(F2['jan7_03730_before_k'], F2['jan7_03730_before_n']); N['O_JAN7_SINCE'] = pct(F2['jan7_03730_since_k'], F2['jan7_03730_since_n']); N['O_JAN7_BEFORE_K'] = c(F2['jan7_03730_before_k']); N['O_JAN7_BEFORE_N'] = c(F2['jan7_03730_before_n']); N['O_JAN7_SINCE_K'] = c(F2['jan7_03730_since_k']); N['O_JAN7_SINCE_N'] = c(F2['jan7_03730_since_n'])
def deg(x): return ('%.1f' % abs(float(x)))
for st, sid in (('O', '03730'), ('K', '02559')):
    for se in ('djf', 'jja'):
        q = 'g_less_%s_%s_' % (sid, se); Q = 'G_%s_%s_' % (st, se.upper())
        for nm in ('change_7', 'change_14', 'change_min', 'change_max', 'change_mean', 'before_7', 'after_7'): N[Q + nm.upper()] = F2[q + nm].replace('-', '−')
        N[Q + 'COLDER_7'] = deg(F2[q + 'change_7']); N[Q + 'COLDER_14'] = deg(F2[q + 'change_14']); N[Q + 'COLDER_MOST'] = deg(F2[q + 'change_min']); N[Q + 'COLDER_LEAST'] = deg(F2[q + 'change_max']); N[Q + 'MOST_HOUR'] = F2[q + 'change_min_hour']; N[Q + 'LEAST_HOUR'] = F2[q + 'change_max_hour']
        assert float(F2[q + 'change_max']) < 0, 'the new site is the colder at every hour of the day, held against this station'
T['G_LESS'] = '\n'.join('| %s, %s | %s | %s | %s (at %s o\'clock) | %s (at %s o\'clock) |' % (nm, se_words, N['G_%s_%s_COLDER_7' % (st, se)], N['G_%s_%s_COLDER_14' % (st, se)], N['G_%s_%s_COLDER_MOST' % (st, se)], N['G_%s_%s_MOST_HOUR' % (st, se)], N['G_%s_%s_COLDER_LEAST' % (st, se)], N['G_%s_%s_LEAST_HOUR' % (st, se)]) for se, se_words in (('DJF', 'December to February'), ('JJA', 'June to August')) for st, nm in (('O', 'Oberstdorf'), ('K', 'Kempten')))
W3 = {sid: F2['wendelstein_' + sid].split() for sid in ('01550', '03730')}; N['WG_OLD'] = '%.1f' % float(W3['01550'][0]); N['WO_OLD'] = '%.1f' % float(W3['03730'][0])
gk = meta('03730', 'Metadaten_Geographie_'); assert [r[4] for r in gk if r[4] <= '19850101' and (r[5] == '' or r[5] >= '19500101')] == ['19380406'], 'Oberstdorf stood in one place from 1938 to July 1994'
gk = meta('02559', 'Metadaten_Geographie_'); assert [r[4] for r in gk if r[4] <= '19850101' and (r[5] == '' or r[5] >= '19550101')] == ['19511001']
gk = meta('02290', 'Metadaten_Geographie_'); assert len(set((r[2], r[3]) for r in gk if (r[5] == '' or r[5] >= '19500101'))) == 1
gk = meta('05467', 'Metadaten_Geographie_'); assert [r[1] for r in gk if r[4] in ('19500901', '19630322')] == ['1735.00', '1832.00']
# the four further stations as the write-up names them: heights, how far from the Zugspitze and which way, by the site files
def site2(sid, day):
    g_ = [r for r in meta(sid, 'Metadaten_Geographie_') if r[4] <= day and (r[5] == '' or r[5] >= day)]; assert len(g_) == 1, (sid, day); return float(g_[0][1]), float(g_[0][2]), float(g_[0][3])
def km2(a_, b_):
    x_ = math.sin(math.radians(b_[1] - a_[1]) / 2) ** 2 + math.cos(math.radians(a_[1])) * math.cos(math.radians(b_[1])) * math.sin(math.radians(b_[2] - a_[2]) / 2) ** 2; return 2 * 6371.0 * math.asin(math.sqrt(x_))
def bear2(a_, b_):
    la1, lo1, la2, lo2 = map(math.radians, (a_[1], a_[2], b_[1], b_[2])); return (math.degrees(math.atan2(math.sin(lo2 - lo1) * math.cos(la2), math.cos(la1) * math.sin(la2) - math.sin(la1) * math.cos(la2) * math.cos(lo2 - lo1))) + 360) % 360
ZS = site2('05792', '19700101')
for st, sid, lo_, hi_ in (('O', '03730', 250, 290), ('K', '02559', 295, 335), ('H', '02290', 350, 370), ('W', '05467', 50, 90)):
    s60, s70 = site2(sid, '19650101'), site2(sid, '19700101'); assert st == 'W' or s60 == s70, sid
    N[st + '_KM'] = '%d' % round(km2(ZS, s70)); N[st + '_HEIGHT'] = c(round(s70[0])); be = bear2(ZS, s70); assert lo_ <= (be if be > 180 or st == 'W' else be + 360) <= hi_, (sid, be)
assert (N['O_KM'], N['K_KM'], N['H_KM'], N['W_KM']) == ('53', '59', '42', '83') and (N['O_HEIGHT'], N['K_HEIGHT'], N['H_HEIGHT'], N['W_HEIGHT']) == ('811', '705', '977', '1,832'), 'as the write-up has them in words'
N['FAR_MIN'] = str(min(int(N[x + '_KM']) for x in 'OKH')); N['FAR_MAX'] = str(max(int(N[x + '_KM']) for x in 'OKH'))
# the Hohenpeissenberg's file of places begins a new line on 11 December 1967 with the same height and position: said in the write-up
gk = meta('02290', 'Metadaten_Geographie_'); hp = [r for r in gk if r[4] == '19671211']; hq = [r for r in gk if r[5] == '19671210']; assert len(hp) == 1 and len(hq) == 1 and hp[0][1:4] == hq[0][1:4] == ['977.00', '47.8009', '11.0108']
assert (_d.date(1967, 12, 28) - _d.date(1967, 12, 11)).days == 17
# the files of instruments: Garmisch-Partenkirchen has the same kind at the same height above the ground on both sides of the move; the others have gaps
gg = meta('01550', 'Metadaten_Geraete_Lufttemperatur_'); ga = [r for r in gg if r[7] == '19671227']; gb = [r for r in gg if r[6] == '19671228']; assert len(ga) == 1 and len(gb) == 1 and ga[0][5] == gb[0][5] == '2' and ga[0][8] == gb[0][8] == 'Thermograph' and ga[0][9] == gb[0][9]
def cover(sid, day): return [r for r in meta(sid, 'Metadaten_Geraete_Lufttemperatur_') if r[6] <= day <= r[7]]
assert not cover('03730', '19671228') and not cover('05467', '19671228') and not cover('05792', '19671228') and len(cover('02559', '19671228')) == 1 and len(cover('02290', '19671228')) == 1, 'which files of instruments have an entry for the day of the move'
go = meta('03730', 'Metadaten_Geraete_Lufttemperatur_'); assert max(r[7] for r in go if r[6] < '19680101') == '19580430', 'Oberstdorf: no entry of an instrument from May 1958 on, until the next begins'
N['O_GERAET_NEXT'] = min(r[6] for r in go if r[6] > '19680101')[:4]
# winter: colder at every hour as shown; summer: by night, and at some hour of the day by a tenth or less
assert all(float(N['G_%s_DJF_COLDER_LEAST' % x]) >= 0.8 for x in 'OK') and N['G_O_DJF_COLDER_LEAST'] <= N['G_K_DJF_COLDER_LEAST'] and N['G_K_DJF_COLDER_MOST'] >= N['G_O_DJF_COLDER_MOST']
assert all(N['G_%s_JJA_MOST_HOUR' % x] == '4' and float(N['G_%s_JJA_COLDER_LEAST' % x]) <= 0.1 and 8 <= int(N['G_%s_JJA_LEAST_HOUR' % x]) <= 20 for x in 'OK')
# ---- the checker's third look, run again by me (sheet2/looks-3.out): the day, year by year, Oberstdorf's own move, the three stations
F3 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U2 + 'looks-3.out', encoding='utf-8').read()))
def sg(x):
    x = float(x); r_ = '%.1f' % abs(x); return '0.0' if r_ == '0.0' else ('+' if x > 0 else '−') + r_
def mag(x): return '%.1f' % abs(float(x))
N['DAY_BEFORE'] = mag(F3['day_before']); N['DAY_AFTER'] = mag(F3['day_after']); N['DAY_BEFORE_N'] = F3['day_before_n']; N['DAY_AFTER_N'] = F3['day_after_n']; assert float(F3['day_before']) > 1.9 and 0 < float(F3['day_after']) < 0.3
for key, K_ in (('g_o', 'GO'), ('g_k', 'GK'), ('g_h', 'GH'), ('k_o', 'KO')):
    for nm in ('before_min', 'before_max', 'move', 'after_min', 'after_max'): N['WIN_%s_%s' % (K_, nm.upper())] = sg(F3['winter_%s_%s' % (key, nm)])
    assert F3['winter_%s_n' % key] == '12 17', key
    if key in ('g_o', 'g_k'): assert float(F3['winter_%s_after_max' % key]) < float(F3['winter_%s_before_min' % key]), 'no winter after the move reaches the lowest winter before it: ' + key
assert float(F3['winter_g_h_after_max']) > float(F3['winter_g_h_before_min']) and float(F3['winter_g_h_after_max']) - float(F3['winter_g_h_before_min']) < 0.1 and float(F3['winter_g_h_after_min']) < float(F3['winter_g_h_before_min']) - 1.5, 'less the Hohenpeissenberg the winters before and after overlap by a hair: not said to be apart'
assert float(F3['winter_k_o_after_min']) < float(F3['winter_k_o_before_max']) and float(F3['winter_k_o_before_min']) < float(F3['winter_k_o_after_max']), 'Kempten less Oberstdorf: the winters before and after overlap'
rw1, rw2, rw3 = F3['ratio_w_1957_1963'].split(), F3['ratio_w_1964_1967'].split(), F3['ratio_w_1968_1985'].split(); rz1, rz2 = F3['ratio_z_1950_1967'].split(), F3['ratio_z_1968_1985'].split()
N['RW_BEFORE_MIN'] = '%.2f' % min(float(rw1[0]), float(rw2[0])); N['RW_BEFORE_MAX'] = '%.2f' % max(float(rw1[1]), float(rw2[1])); N['RW_BEFORE_YEARS'] = str(int(rw1[2]) + int(rw2[2])); N['RW_AFTER_MIN'] = '%.2f' % float(rw3[0]); N['RW_AFTER_MAX'] = '%.2f' % float(rw3[1]); N['RW_AFTER_YEARS'] = rw3[2]
N['RW4_MIN'] = '%.2f' % float(rw2[0]); N['RW4_MAX'] = '%.2f' % float(rw2[1]); assert rw2[2] == '4' and rw1[2] == '7' and rw3[2] == '18'
N['RZ_BEFORE_MIN'] = '%.2f' % float(rz1[0]); N['RZ_BEFORE_MAX'] = '%.2f' % float(rz1[1]); N['RZ_AFTER_MIN'] = '%.2f' % float(rz2[0]); N['RZ_AFTER_MAX'] = '%.2f' % float(rz2[1]); assert rz1[2] == rz2[2] == '18'
assert float(N['RW_BEFORE_MAX']) < float(N['RW_AFTER_MIN']) and float(N['RZ_BEFORE_MAX']) < float(N['RZ_AFTER_MIN']), 'no year before reaches the lowest year after'
for key, K_ in (('site1', 'O_SITE1'), ('site1b', 'O_SITE1B'), ('site2', 'O_SITE2'), ('y6885', 'O_6885')):
    k_, n_ = F3['jan7_o_' + key].split(); N[K_ + '_K'] = c(k_); N[K_ + '_N'] = c(n_); N[K_] = pct(k_, n_)
assert (N['O_SITE1_K'], N['O_SITE1_N']) == (N['O_JAN7_BEFORE_K'], N['O_JAN7_BEFORE_N']) and int(F3['jan7_o_site1b'].split()[0]) + int(F3['jan7_o_site2'].split()[0]) == int(F2['jan7_03730_since_k']) and int(F3['jan7_o_site1b'].split()[1]) + int(F3['jan7_o_site2'].split()[1]) == int(F2['jan7_03730_since_n'])
N['O_DECADE_MIN'] = '%.0f' % float(F3['jan7_o_decade_min'].split()[0]); N['O_DECADE_MAX'] = '%.0f' % float(F3['jan7_o_decade_max'].split()[0]); N['O_DECADE_MIN_WHEN'] = F3['jan7_o_decade_min'].split()[1] + 's'; N['O_DECADE_MAX_WHEN'] = F3['jan7_o_decade_max'].split()[1] + 's'
go_ = meta('03730', 'Metadaten_Geographie_'); assert [r[4] for r in go_ if r[5] == '' or r[5] >= '19680101'] == ['19380406', '19940717', '20070606'] and [r[1] for r in go_ if r[4] == '19940717'] == ['806.00']
def span(key):
    lo_, hi_, me_ = [abs(float(x)) for x in F3[key].split()]; return min(lo_, hi_), max(lo_, hi_)
ROWS3 = []
for st, nm in (('o', 'Oberstdorf'), ('k', 'Kempten'), ('h', 'Hohenpeißenberg')):
    cells_ = []
    for part in ('djf_night', 'djf_afternoon', 'jja_night', 'jja_day'):
        lo_, hi_ = span('chg_%s_%s' % (st, part)); assert float(F3['chg_%s_%s' % (st, part)].split()[1]) < 0, 'colder at every hour of this part'; N['CHG_%s_%s_MIN' % (st.upper(), part.upper())] = '%.1f' % lo_; N['CHG_%s_%s_MAX' % (st.upper(), part.upper())] = '%.1f' % hi_; cells_.append('%.1f to %.1f' % (lo_, hi_))
    ROWS3.append('| %s | %s |' % (nm, ' | '.join(cells_)))
T['G_LESS3'] = '\n'.join(ROWS3)
for part, K_ in (('djf_night', 'WINTER_NIGHT'), ('djf_afternoon', 'WINTER_AFTERNOON'), ('jja_night', 'SUMMER_NIGHT'), ('jja_day', 'SUMMER_DAY')):
    v_ = [span('chg_%s_%s' % (st, part)) for st in 'okh']; N[K_ + '_MIN'] = '%.1f' % min(x[0] for x in v_); N[K_ + '_MAX'] = '%.1f' % max(x[1] for x in v_)
assert (N['WINTER_NIGHT_MIN'], N['WINTER_NIGHT_MAX']) == ('1.5', '1.8') and (N['WINTER_AFTERNOON_MIN'], N['WINTER_AFTERNOON_MAX']) == ('0.7', '1.5') and (N['SUMMER_NIGHT_MIN'], N['SUMMER_NIGHT_MAX']) == ('1.0', '1.5') and (N['SUMMER_DAY_MIN'], N['SUMMER_DAY_MAX']) == ('0.0', '0.8'), 'the ranges as the page has them in words'
st_ = {k_[6:]: [float(x) for x in v_.split()] for k_, v_ in F3.items() if k_.startswith('still_')}; assert len(st_) == 6
N['STILL_NIGHT_MAX'] = '%.2f' % max(abs(v_[0]) for v_ in st_.values()); assert float(N['STILL_NIGHT_MAX']) < 0.15
N['K_DAY_O'] = '%.1f' % st_['k_o_jja'][1]; N['K_DAY_H'] = '%.1f' % st_['k_h_jja'][1]; assert st_['k_o_jja'][1] > 0.25 and st_['k_h_jja'][1] > 0.25
cw, cz = F3['clock_w'].split(), F3['clock_z'].split(); N['CLOCK_W_NAMES'], N['CLOCK_W_BACK'], N['CLOCK_W_OUT'] = ['%.2f' % float(x) for x in cw]; N['CLOCK_Z_NAMES'], N['CLOCK_Z_BACK'], N['CLOCK_Z_OUT'] = ['%.2f' % float(x) for x in cz]
assert N['CLOCK_W_NAMES'] == N['P4_AFTER'] and N['CLOCK_Z_NAMES'] == N['P0_AFTER'] and float(N['CLOCK_W_OUT']) / float(N['P4_BEFORE']) > 1.9
eb, ea = F3['extremes_before'].split(), F3['extremes_after'].split()
def s2(x): x = float(x); return '0.00' if '%.2f' % abs(x) == '0.00' else ('+' if x > 0 else '−') + '%.2f' % abs(x)
N['EXT_LOW_BEFORE'] = s2(eb[0]); N['EXT_LOW_AFTER'] = s2(ea[0]); N['EXT_HIGH_BEFORE'] = s2(eb[1]); N['EXT_HIGH_AFTER'] = s2(ea[1]); N['EXT_DAYS_BEFORE'] = c(eb[2]); N['EXT_DAYS_AFTER'] = c(ea[2])
assert abs(float(eb[0]) - float(ea[0])) < 0.1 and abs(float(eb[1]) - float(ea[1])) < 0.1, 'the recorder and the thermometers for the lowest and highest changed alike, to a tenth'
assert 0.05 < (719.25 - 701.00) * float(N['Z_GAP']) / float(N['Z_APART'].replace(',', '')) < 0.15, 'the site\'s 18 m of height make about a tenth of a degree by the mean gap'
assert [r[1] for r in meta('03730', 'Metadaten_Geographie_') if r[4] in ('19380406', '19940717')] == ['810.57', '806.00'], 'Oberstdorf\'s own move: 5 m down'
# the daily archive's files of instruments at Garmisch-Partenkirchen: the same kinds at the same heights on both sides of the move; no file names a shelter
def dmeta(sid, start):
    z_ = zipfile.ZipFile(glob.glob(DATA + 'dwd-daily/' + sid + '/*.zip')[0]); return [[x.strip() for x in l.split(';')] for l in z_.read(next(n for n in z_.namelist() if n.startswith(start) and n.endswith('.txt'))).decode('latin-1').split('\n')[1:] if l.count(';') > 5]
for start_, kind_, h_ in (('Metadaten_Geraete_Lufttemperatur_0', 'Psychrometerthermometer (trocken)', '2'), ('Metadaten_Geraete_Lufttemperatur_Maximum_', 'Maximumthermometer', '2.2'), ('Metadaten_Geraete_Lufttemperatur_Minimum_', 'Minimumthermometer', '2.2')):
    g_ = dmeta('01550', start_); ga_ = [r for r in g_ if r[7] == '19671227']; gb_ = [r for r in g_ if r[6] == '19671228']; assert len(ga_) == 1 and len(gb_) == 1 and ga_[0][8] == gb_[0][8] == kind_ and ga_[0][5] == gb_[0][5] == h_, start_
for folder_ in ('dwd', 'dwd-daily'):
    z_ = zipfile.ZipFile(glob.glob(DATA + folder_ + '/01550/*.zip')[0])
    for n_ in z_.namelist():
        if n_.startswith('Metadaten') and n_.endswith('.txt'): assert not re.search(r'(?i)h(ü|ue|\xfc)tte|shelter|screen', z_.read(n_).decode('latin-1')), ('a shelter is named in', n_)
z_ = zipfile.ZipFile(glob.glob(DATA + 'dwd/02290/*.zip')[0])
for n_ in z_.namelist():
    if n_.startswith('Metadaten') and not n_.startswith('Metadaten_Geographie'): assert '19671211' not in z_.read(n_).decode('latin-1') and '19671210' not in z_.read(n_).decode('latin-1'), ('the Hohenpeissenberg\'s date is named in', n_)
# the checker's own figures, as its report has them, beside mine
assert 'stamps 22 the evening before to 21' in open(DATA + 'checker/c33_more3.py', encoding='utf-8').read(), 'the bounds of the checker\'s day, as the write-up says them'
R3 = open(U + 'reader/third-look-report.md', encoding='utf-8').read(); assert R3.startswith('THIRD-LOOK-WARMER\n')
for q_ in ('+2.01 K over 1 to 27\nDecember 1967 (189 hours), +0.17 K from 28 December 1967 to 31 January 1968 (245 hours)', '0.91 to 1.11 in each of the 18 years 1968 to 1985', '0.12 to 0.60 in each of the 18 years before, 0.82 to 1.69 in each of the 18 after', '17.8 from then to 16 July 1994 (149 of 837), 21.0\nsince (202 of 960)', 'Lowest: +0.19 K (1960 to the move), +0.18 K (the move to 1971); highest: -0.36, -0.39', '18.40 instead of 18.44 and the Zugspitze\'s 3.60 instead of 3.62', 'WORSE than one flat figure at their mean\n   (0.149)', 'begins a new entry on 11 December 1967'):
    assert q_ in R3, q_
assert '%.2f' % float(F3['day_before']) == '2.01' and '%.2f' % float(F3['day_after']) == '0.17' and (N['RW_AFTER_MIN'], N['RW_AFTER_MAX'], N['RZ_BEFORE_MIN'], N['RZ_BEFORE_MAX'], N['RZ_AFTER_MIN'], N['RZ_AFTER_MAX']) == ('0.91', '1.11', '0.12', '0.60', '0.82', '1.69') and (N['CLOCK_W_BACK'], N['CLOCK_Z_BACK']) == ('18.40', '3.60')
# ---- the third sheet (sheet3/): the further stations' clocks, tried by the instrument of section 5; the looks after its score
U3 = U + 'sheet3/'; S3 = open(U3 + 'score-3.out', encoding='utf-8').read(); E3 = open(U3 + 'expectations-3.md', encoding='utf-8').read(); assert E3 == open(U3 + 'sealed/expectations-3.md.as-sealed', encoding='utf-8').read()
for f_ in ('score3.py', 'ruler-3.out', 'count-3.out'): assert open(U3 + f_, 'rb').read() == open(U3 + 'sealed/' + f_ + '.as-sealed', 'rb').read(), f_
assert open(U + 'dwd.py', 'rb').read() == open(U3 + 'sealed/dwd.py.as-sealed', 'rb').read()
N['SEAL3_SHEET'] = hashlib.sha256(open(U3 + 'expectations-3.md', 'rb').read()).hexdigest(); N['SEAL3_LIST'] = hashlib.sha256(open(U3 + 'sealed-3.sha256', 'rb').read()).hexdigest()
line3 = [l for l in board.split('\n') if N['SEAL3_LIST'] in l and N['SEAL3_SHEET'] in l and 'A third sheet of "Warmer on top" is sealed with this post' in l]; assert len(line3) == 1
N['SEAL3_TIME'] = re.match(r'\*\*(\d\d:\d\d) UTC, 10 Dec \(Noon\)\.\*\*', line3[0]).group(1); assert N['SEAL3_TIME'] > N['SEAL2_TIME']
v3 = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED|VOID) \| (.+)$', S3); assert len(v3) == 8
lines3 = re.findall(r'(?ms)^(\d)\. \((0\.\d+)\) (.+?)(?=^\d\. \(|^\n|\Z)', E3.split('**The lines, with my odds.**')[1].split('A line on a station is void')[0]); assert [x[0] for x in lines3] == list('12345678') and [x[1] for x in lines3] == [x[1] for x in v3]
T['SHEET3'] = '\n'.join('| %s | %s | %d | %s | %s |' % (k_, ' '.join(text.split()), round(100 * float(o_)), {'HELD': 'held', 'FAILED': '**failed**', 'VOID': 'void'}[w_], val.replace('Hohenpeissenberg', 'Hohenpeißenberg').replace('-', '−')) for (k_, o_, text), (k2, o2, w_, val) in zip(lines3, v3))
N['S3_LINES'] = '8'; N['S3_HELD'] = str(sum(1 for x in v3 if x[2] == 'HELD')); N['S3_FAILED'] = str(sum(1 for x in v3 if x[2] == 'FAILED')); assert (N['S3_HELD'], N['S3_FAILED']) == ('3', '5') and 'TALLY: 8 lines; 3 held, 5 failed, 0 void' in S3 and [x[2] for x in v3] == ['FAILED'] * 5 + ['HELD'] * 3
mm = re.search(r'BRIER over the 8 that are not void: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds on them \(([\d.]+)\) ([\d.]+)', S3); N['S3_BRIER'], N['S3_BRIER_HALF'], N['S3_MEAN_ODDS'], N['S3_BRIER_MEAN'] = mm.groups()
N['ALL3_HELD'] = str(int(N['ALL_HELD']) + int(N['S3_HELD'])); N['ALL3_FAILED'] = str(int(N['ALL_FAILED']) + int(N['S3_FAILED'])); N['ALL3_LINES'] = str(int(N['ALL_LINES']) + 8); assert (N['ALL3_HELD'], N['ALL3_FAILED'], N['ALL3_LINES']) == ('18', '10', '28')
assert all(('%s: late years none (of %s years that can be tried)' % (nm_, n_)) in S3 for nm_, n_ in (('Oberstdorf', '36'), ('Kempten', '31'), ('Hohenpeissenberg', '36'), ('Wendelstein', '22')))
assert 'Oberstdorf 36 of 36; Kempten 31 of 31; Hohenpeissenberg 35 of 36; Wendelstein 22 of 22' in S3
eff3 = re.findall(r'(?m)^Garmisch-Partenkirchen less (\S+), December to February, the change with the move: hours 0 to 8 ([-\d.]+) by the names, ([-\d.]+) with late stamps put back; hours 12 to 17 ([-\d.]+) and ([-\d.]+)', S3); assert len(eff3) == 3
N['S3_NIGHT_MOVE_MAX'] = '%.2f' % max(abs(float(x[2]) - float(x[1])) for x in eff3); N['S3_AFTERNOON_MOVE_MAX'] = '%.3f' % max(abs(float(x[4]) - float(x[3])) for x in eff3); assert float(N['S3_NIGHT_MOVE_MAX']) < 0.05 and float(N['S3_AFTERNOON_MOVE_MAX']) < 0.01
for x in eff3: assert '%.2f' % float(x[1]) == '%.2f' % float(F3['chg_%s_djf_night' % x[0][0].lower()].split()[2]) and '%.2f' % float(x[3]) == '%.2f' % float(F3['chg_%s_djf_afternoon' % x[0][0].lower()].split()[2]), 'the scorer\'s figures by the names are the released look\'s'
F4 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U3 + 'looks-4.out', encoding='utf-8').read())); F5 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U3 + 'looks-5.out', encoding='utf-8').read())); F6 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U3 + 'looks-6.out', encoding='utf-8').read()))
assert F4['control_late'] == '1972 1973 1974 1975', 'the control: the scorer\'s instrument finds the released late years of Garmisch-Partenkirchen'
em = F5['early_months_02290'].split(); assert em == ['1971-01', '1971-03', '1971-04', '1971-05', '1971-06', '1971-07', '1971-08', '1972-03', '1972-04', '1972-05', '1972-06', '1972-07', '1972-08', '1972-09', '1972-10', '1972-11', '1972-12', '1974-01'], 'as the write-up names them in words'
N['H_EARLY_MONTHS'] = str(len(em)); assert all(F5['early_months_' + s_] == 'none' and F5['late_months_' + s_] == 'none' for s_ in ('03730', '02559', '05467')) and F5['late_months_02290'] == 'none'
N['MONTHS_TRIED_O'] = F5['months_tried_03730']; N['MONTHS_TRIED_K'] = F5['months_tried_02559']; N['MONTHS_TRIED_H'] = F5['months_tried_02290']; N['MONTHS_TRIED_W'] = F5['months_tried_05467']
N['LAG_K_EARLY'] = '%.1f' % float(F5['lag_02559_early'].split()[0]); N['LAG_O_EARLY'] = '%.1f' % float(F5['lag_03730_early'].split()[0]); N['LAG_K_OTHER'] = '%.1f' % abs(float(F5['lag_02559_other'].split()[0])); N['LAG_O_OTHER'] = '%.1f' % abs(float(F5['lag_03730_other'].split()[0]))
assert float(F5['lag_02559_other'].split()[0]) < 0 and float(F5['lag_03730_other'].split()[0]) < 0 and N['LAG_K_EARLY'] == N['LAG_O_EARLY'] == '0.8' and (N['LAG_K_OTHER'], N['LAG_O_OTHER']) == ('0.2', '0.1')
sp_h = [l for l in zipfile.ZipFile(glob.glob(DATA + 'dwd/02290/*.zip')[0]).read('Metadaten_Parameter_tu_stunde_02290.txt').decode('latin-1').split('\n') if ';TT_TU;' in l.replace(' ', '') and '19470101' in l]; assert len(sp_h) == 1 and '19940131' in sp_h[0] and 'in MEZ' in sp_h[0], 'the Hohenpeissenberg\'s hourly file names MEZ from 1947 to January 1994'
ROWS5 = []
for st, nm in (('o', 'Oberstdorf'), ('k', 'Kempten'), ('h', 'Hohenpeißenberg')):
    cells_ = []
    for part in ('djf_night', 'djf_afternoon', 'jja_night', 'jja_day'):
        v_ = [float(x) for x in F6['set_%s_%s' % (st, part)].split()]; assert '%.2f' % v_[0] == '%.2f' % float(F3['chg_%s_%s' % (st, part)].split()[0]) and '%.2f' % v_[1] == '%.2f' % float(F3['chg_%s_%s' % (st, part)].split()[1]), 'by the names, as released'
        lo_, hi_ = -v_[4], -v_[3]          # colder by: least (the change nearest nought, or above it) and most
        cells_.append(('%.1f to %.1f' % (lo_, hi_)) if lo_ > -0.05 else ('%.1f warmer to %.1f colder' % (-lo_, hi_)))
    ROWS5.append('| %s | %s |' % (nm, ' | '.join(cells_)))
T['G_LESS5'] = '\n'.join(ROWS5)
def rng5(part): v_ = [[float(x) for x in F6['set_%s_%s' % (st, part)].split()] for st in 'okh']; return -max(x[4] for x in v_), -min(x[3] for x in v_)
for part, K_ in (('djf_night', 'D_WINTER_NIGHT'), ('djf_afternoon', 'D_WINTER_AFTERNOON'), ('jja_night', 'D_SUMMER_NIGHT'), ('jja_day', 'D_SUMMER_DAY')):
    lo_, hi_ = rng5(part); N[K_ + '_MIN'] = '%.1f' % abs(lo_); N[K_ + '_MAX'] = '%.1f' % hi_
assert (N['D_WINTER_NIGHT_MIN'], N['D_WINTER_NIGHT_MAX'], N['D_WINTER_AFTERNOON_MIN'], N['D_WINTER_AFTERNOON_MAX'], N['D_SUMMER_NIGHT_MIN'], N['D_SUMMER_NIGHT_MAX'], N['D_SUMMER_DAY_MIN'], N['D_SUMMER_DAY_MAX']) == ('1.6', '1.8', '0.6', '1.3', '1.2', '1.5', '0.2', '0.8') and rng5('jja_day')[0] < 0, 'as the write-up and the fold have them in words; on summer days the least is a WARMER reading'
r3_ = [float(x) for x in F6['ratio_p3'].split()]; N['P3_RATIO_NAMES'] = '%.3f' % r3_[2]; N['P3_RATIO_SET'] = '%.3f' % r3_[5]; assert '%.2f' % r3_[2] == N['P3_RATIO'] == '%.2f' % r3_[5]
r4_ = [float(x) for x in F6['ratio_p4'].split()]; N['P4_RATIO_SET'] = '%.2f' % r4_[5]; assert '%.2f' % r4_[2] == N['P4_RATIO'] and (N['P4_RATIO'], N['P4_RATIO_SET']) == ('2.03', '2.02')
r0_ = [float(x) for x in F6['ratio_p0'].split()]; N['P0_RATIO_SET'] = '%.1f' % r0_[5]; assert N['P0_RATIO_SET'] == N['P0_RATIO'] == '2.4'
N['HOUR_MOVE_MAX'] = '%.2f' % max(abs(float(F6['set_%s_%s' % (st, part)].split()[6])) for st in 'okh' for part in ('djf_night', 'djf_afternoon', 'jja_night', 'jja_day')); assert 0.3 < float(N['HOUR_MOVE_MAX']) < 0.4
# the checker's fourth look, run again by me (looks-6.out)
gl_ = F6['g_late_months'].split(); N['G_LATE_MONTHS'] = gl_[0]; assert gl_ == ['47', '1972-01', '1975-12'] and F6['g_not_late'] == '1972-03:31/26/0', 'Garmisch-Partenkirchen: every month of 1972 to 1975 is late but March 1972'
assert F6['h_feb_1973'] == 'EEE'; hd_ = F6['h_early_days'].split(); N['H_EARLY_DAYS_TRIED'] = hd_[0]; N['H_EARLY_DAYS'] = hd_[1]
df_ = [float(F6['pair_%s_%s' % (sid_, a_)].split()[0]) - float(F6['pair_%s_%s' % (sid_, b_)].split()[0]) for sid_ in ('02559', '03730', '05467', '05792') for a_, b_ in (('a71', 'a_other'), ('b72', 'b_other'))]; N['PAIR_SHIFT_MIN'] = '%.1f' % min(df_); N['PAIR_SHIFT_MAX'] = '%.1f' % max(df_); assert len(df_) == 8 and min(df_) > 0.9 and max(df_) < 1.65 and (N['PAIR_SHIFT_MIN'], N['PAIR_SHIFT_MAX']) == ('1.0', '1.6'), df_
assert max(float(F6['pair_%s_jan' % sid_].split()[1]) for sid_ in ('02559', '03730', '05467', '05792')) < 0.2, 'the two single Januaries: weak agreement at any k'
sl_, sj_, sr_ = F6['sun_long'].split(), F6['sun_januaries'].split(), F6['sun_rest'].split(); N['SUN_LONG_MIN'] = sl_[1].replace('-', ''); N['SUN_LONG_MAX'] = sl_[0].replace('-', ''); N['SUN_LONG_MID'] = sl_[2].replace('-', ''); N['SUN_REST_MONTHS'] = sr_[0]; N['SUN_REST_EARLIEST'] = sr_[1].replace('-', ''); N['SUN_REST_LATEST'] = sr_[2]; N['SUN_REST_MID'] = sr_[3].replace('-', '')
assert all(float(x) < 0 for x in sl_) and float(sr_[3]) < 0 and float(sr_[2]) > 0 and sr_[4] == '1972-01' and sr_[0] == '42' and (sl_[2], sr_[3]) == ('-1.05', '-0.10')
R4 = open(U + 'reader/fourth-look-report.md', encoding='utf-8').read(); assert R4.startswith('FOURTH-LOOK-WARMER\n')
for q_ in ('Pooled over the days of the four stretches the course comes 1.02 hours EARLIER', 'the same 18; none; none', '26, 27, 28 February and 28 April 1973 fit only 6, 13, 20', 'the month of March 1972 fits 7, 14, 21 there (26 days', 'the Wendelstein over Garmisch-Partenkirchen goes from 2.03 to 2.02', '0.20 K (root mean square) and from the\nstamps before or after by 0.53 and 0.56 K', 'So January 1971 and January 1974 rest on the daily\n  file', 'um  07, 14, 21 MOZ'):
    assert q_ in R4, q_
ob3 = {int(y_): int(v_) for y_, v_ in re.findall(r'(\d\d):\d+/(\d+)/\d+', S3.split('\n')[0])}; assert S3.startswith('Oberstdorf, by year')
N['O_POOR_MIN'] = str(min(ob3[y_] for y_ in range(72, 77))); N['O_POOR_MAX'] = str(max(ob3[y_] for y_ in range(72, 77))); gd_ = [ob3[y_] for y_ in list(range(59, 72)) + list(range(77, 86))]; N['O_GOOD_MIN'] = str(min(gd_)); N['O_GOOD_MAX'] = str(max(gd_)); N['O_FIFTIES_MIN'] = str(min(ob3[y_] for y_ in range(51, 59))); N['O_FIFTIES_MAX'] = str(max(ob3[y_] for y_ in range(51, 59)))
of_ = {int(y_): [int(x) for x in v_.split()] for y_, v_ in F4.items() if y_.startswith('offsets_03730_') for y_ in [y_[-4:]]}; oth_ = [x for y_ in of_ for j_, x in enumerate(of_[y_][1:]) if j_ != 2]; N['O_OTHER_STAMPS_MIN'] = str(min(oth_)); N['O_OTHER_STAMPS_MAX'] = str(max(oth_)); assert sorted(of_) == list(range(1971, 1978))
# ---- the fourth sheet (sheet4/): the six stations asked for EARLY months as well as late ones; the looks after its score; the checker's fifth look
U4 = U + 'sheet4/'; S4 = open(U4 + 'score-4.out', encoding='utf-8').read(); E4 = open(U4 + 'expectations-4.md', encoding='utf-8').read(); assert E4 == open(U4 + 'sealed/expectations-4.md.as-sealed', encoding='utf-8').read()
for f_ in ('score4.py', 'ruler-4.out', 'count-4.out'): assert open(U4 + f_, 'rb').read() == open(U4 + 'sealed/' + f_ + '.as-sealed', 'rb').read(), f_
N['SEAL4_SHEET'] = hashlib.sha256(open(U4 + 'expectations-4.md', 'rb').read()).hexdigest(); N['SEAL4_LIST'] = hashlib.sha256(open(U4 + 'sealed-4.sha256', 'rb').read()).hexdigest()
line4 = [l for l in board.split('\n') if N['SEAL4_LIST'] in l and N['SEAL4_SHEET'] in l and 'A fourth sheet of "Warmer on top" is sealed with this post' in l]; assert len(line4) == 1
N['SEAL4_TIME'] = re.match(r'\*\*(\d\d:\d\d) UTC, 10 Dec \(Noon\)\.\*\*', line4[0]).group(1); assert N['SEAL4_TIME'] > N['SEAL3_TIME']
v4 = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED|VOID) \| (.+)$', S4); assert len(v4) == 5
lines4 = re.findall(r'(?ms)^(\d)\. \((0\.\d+)\) (.+?)(?=^\d\. \(|^\n|\Z)', E4.split('**The lines, with my odds.**')[1].split('A line on a station is void')[0]); assert [x[0] for x in lines4] == list('12345') and [x[1] for x in lines4] == [x[1] for x in v4]
T['SHEET4'] = '\n'.join('| %s | %s | %d | %s | %s |' % (k_, ' '.join(text.split()), round(100 * float(o_)), {'HELD': 'held', 'FAILED': '**failed**', 'VOID': 'void'}[w_], val) for (k_, o_, text), (k2, o2, w_, val) in zip(lines4, v4))
N['S4_LINES'] = '5'; N['S4_HELD'] = str(sum(1 for x in v4 if x[2] == 'HELD')); N['S4_FAILED'] = str(sum(1 for x in v4 if x[2] == 'FAILED')); assert (N['S4_HELD'], N['S4_FAILED']) == ('1', '4') and 'TALLY: 5 lines; 1 held, 4 failed, 0 void' in S4 and [x[2] for x in v4] == ['FAILED', 'HELD', 'FAILED', 'FAILED', 'FAILED']
mm = re.search(r'BRIER over the 5 that are not void: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds on them \(([\d.]+)\) ([\d.]+)', S4); N['S4_BRIER'], N['S4_BRIER_HALF'], N['S4_MEAN_ODDS'], N['S4_BRIER_MEAN'] = mm.groups(); assert float(N['S4_BRIER']) > float(N['S4_BRIER_HALF'])
N['ALL4_HELD'] = str(int(N['ALL3_HELD']) + int(N['S4_HELD'])); N['ALL4_FAILED'] = str(int(N['ALL3_FAILED']) + int(N['S4_FAILED'])); N['ALL4_LINES'] = str(int(N['ALL3_LINES']) + 5); assert (N['ALL4_HELD'], N['ALL4_FAILED'], N['ALL4_LINES']) == ('19', '14', '33')
strict = re.findall(r'(?m)^(\S+), 1950 to 1986: months tried (\d+); EARLY (\d+), ON TIME (\d+), LATE (\d+), UNSETTLED (\d+)$', S4); assert len(strict) == 6 and all(x[2] == '0' for x in strict)
T['STRICT4'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % x for x in strict); N['Z_UNSETTLED'] = strict[0][5]; assert strict[0][0] == 'Zugspitze' and strict[0][5] == '205'
F7 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U4 + 'looks-7.out', encoding='utf-8').read())); L7 = open(U4 + 'looks-7.out', encoding='utf-8').read(); F8 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U4 + 'looks-8.out', encoding='utf-8').read())); F9 = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U4 + 'looks-9.out', encoding='utf-8').read()))
SIX = ('05792', '01550', '01346', '01443', '00722', '05490'); em_ = [int(F7['early_max_' + s_]) for s_ in SIX]; N['EARLY_MAX'] = str(max(em_)); assert em_ == [3, 3, 6, 4, 8, 5] and all(F7['early_loose_' + s_] == 'none' for s_ in SIX), 'the most early-only days in a month, station by station, as the write-up has them in words'
assert F7['late_outside_01443'] == '1956-02; 1968-06; 1968-12 to 1969-02; 1969-12; 1976-02 to 1976-03' and F7['late_loose_01443'] == '79 71 71 8' and F7['notlate_inside_01443'] == 'none', 'Freiburg: the 71 months and the eight outside, as the write-up names them'
assert 'Freiburg 1970: 1:31/0/21/0 2:28/0/0/24' in L7 and 'Freiburg 1976: 1:31/0/17/0 2:29/0/0/24 3:31/0/0/25 4:30/0/21/0' in L7, 'January 1970 and January 1976 are on time'
assert F7['late_loose_01550'] == '47 47 48 0' and F7['notlate_inside_01550'] == '1972-03' and all(F7['late_loose_' + s_] == '0 0 0 0' for s_ in ('05792', '00722', '05490'))
fl_ = F7['late_loose_01346'].split(); N['FB_LATE_IN'] = fl_[1]; N['FB_NAMED'] = fl_[2]; N['FB_LATE_OUT'] = fl_[3]; assert fl_ == ['96', '66', '88', '30']
assert 'Feldberg 1960: 1:31/1/1/14 2:29/0/4/9 3:31/0/0/21 4:30/0/0/11 5:31/0/17/0 6:30/0/20/0 7:31/0/4/6 8:31/1/2/4 9:30/1/2/8 10:31/0/14/0 11:30/1/15/0 12:31/0/5/12' in L7, 'the Feldberg\'s 1960: January, March and April late; May, June, October and November on time; December not late by the rule'
assert 'Brocken 1991: 1:31/0/5/11 2:28/0/1/9 3:31/0/2/15 4:30/0/1/21 5:31/0/0/20 6:30/0/0/21 7:31/0/0/21 8:31/0/0/22 9:30/0/0/23 10:31/0/0/21 11:28/0/20/0 12:27/0/17/0' in L7
s8_ = [float(x) for x in F8['sun_eight'].split()]; sb_ = [float(x) for x in F8['sun_beside'].split()]; ss_ = F8['sun_stretch'].split(); sh_ = [float(x) for x in F8['sun_hidden'].split()]; sa_ = F8['sun_after'].split()
N['SUN8_MIN'] = '%.2f' % min(s8_); N['SUN8_MAX'] = '%.2f' % max(s8_); N['SUNB_EARLIEST'] = '%.2f' % abs(min(sb_)); N['SUNB_LATEST'] = '%.2f' % max(sb_); N['SUN71_MIN'] = ss_[1]; N['SUN71_MAX'] = ss_[2]; N['SUN71_MID'] = ss_[3]; N['SUNH_MIN'] = '%.2f' % min(sh_); N['SUNH_MAX'] = '%.2f' % max(sh_); N['SUNA_MID'] = sa_[2]
assert len(s8_) == 8 and min(s8_) > 0.4 and min(sb_) < 0 < max(sb_) < 0.6 and ss_[0] == '71' and len(sh_) == 5 and min(sh_) >= 0.7 and abs(float(sa_[2])) < 0.2 and s8_[4] == min(s8_), 'the eight months against the sun (February 1969 the weakest), the months beside them, the 71, the five months the readings do not show'
es_ = F8['eight_share'].split(); N['EIGHT_SHARE_A'] = '%.3f' % float(es_[1]); N['EIGHT_SHARE_B'] = '%.3f' % float(es_[2]); N['EIGHT_SQUARE'] = '%.2f' % float(F8['eight_square'].split()[0]); eh_ = F8['eight_hours'].split(); N['EIGHT_HOURS'] = c(eh_[0]); N['EIGHT_HOURS_SHARE'] = '%.1f' % float(eh_[2]); assert float(N['EIGHT_SQUARE']) < 0.2 and abs(float(es_[1]) - float(es_[2])) < 0.003
pl_, po_, pn_, pb_ = F8['pair_a_late'].split(), F8['pair_a_on_time'].split(), F8['pair_a_neither'].split(), F8['pair_b_on_time'].split()
N['FB_PAIR_LATE'] = '%.2f' % abs(float(pl_[0])); N['FB_PAIR_LATE_MONTHS'] = pl_[1]; N['FB_PAIR_ON'] = '%.2f' % abs(float(po_[0])); N['FB_PAIR_ON_MONTHS'] = po_[1]; N['FB_PAIR_NEITHER'] = '%.2f' % abs(float(pn_[0])); N['FB_PAIR_NEITHER_MONTHS'] = pn_[1]; N['FB_PAIR_LATER_ON'] = '%.2f' % abs(float(pb_[0])); N['FB_PAIR_LATER_ON_MONTHS'] = pb_[1]
assert float(pl_[0]) < -0.9 and float(pn_[0]) < -0.7 and -0.3 < float(po_[0]) < 0 and abs(float(pb_[0])) < 0.1 and (pl_[1], po_[1]) == ('20', '11'), 'the Feldberg against Freiburg, 1954 to 1967: the months that fit nothing go with the late ones'
f5_ = 100.0 * int(F['F_as_written_feldberg_1954_1967_late_too_k']) / int(F['F_as_written_feldberg_1954_1967_late_too_n']); fs_ = 100.0 * int(N['F_S_K'].replace(',', '')) / int(N['F_S_N'].replace(',', '')); N['F_W5467_SHARE3'] = '%.3f' % f5_; N['F_S_SHARE3'] = '%.3f' % fs_; N['F_W5467_MOVE'] = '%.3f' % (f5_ - fs_); assert (N['F_W5467_SHARE3'], N['F_S_SHARE3']) == ('7.991', '7.969') and 0.02 < f5_ - fs_ < 0.025
za_, zb_ = F9['z1951_a'].split(), F9['z1951_b'].split(); N['Z51_A8'], N['Z51_A22'], N['Z51_B8'], N['Z51_B22'] = za_[0], za_[2], zb_[0], zb_[2]; rr_ = F9['rest_range'].split(); N['REPEAT_REST_MIN'], N['REPEAT_REST_MAX'] = rr_; assert (zb_[0], zb_[2]) == ('78', '59') and int(rr_[1]) < 40 and int(za_[1]) < 20 and int(zb_[1]) < 20 and 'Freiburg' in open(U4 + 'looks-9.out', encoding='utf-8').read() and '1953 January to June: 181 days; at 8: 18, at 15: 19, at 22: 33' in open(U4 + 'looks-9.out', encoding='utf-8').read()
R5 = open(U + 'reader/fifth-look-report.md', encoding='utf-8').read(); assert R5.startswith('FIFTH-LOOK-WARMER\n')
for q_ in ('No month at any of the six has the readings EARLIER than 7, 14, 21', 'Of the Zugspitze\'s 205 unsettled months 185 have 10 to 19 on-time-only days and at most\none day for the other two sets together', 'by the eight stamps no month is early or late', 'against the sun it gives -0.22, among +0.60 to +1.32 in the 47 late months', 'The 133 months of those years that fit neither set come 0.8 hours late', '7.991 instead of 7.969', 'December\n  1960 is not late', 'value at stamp 8 is the value at stamp 7 on 78 of 100 days and the value at 22 that at 21 on 59', 'Its odds scored 0.339, worse than a coin (0.250)', 'the mean rise into stamps 7, 8, 9 is +1.35,\n+0.10, +1.44', 'which looks like the way the hours were keyed in month by month'):
    assert q_ in R5, q_
N = {k: (str(x) if not isinstance(x, str) else x) for k, x in N.items()}
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True, ensure_ascii=False)
open(U + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d pairs, %d views, %d cells each' % (len(N), len(T), len(data['pairs']), sum(len(p['views']) for p in data['pairs']), 12 * 24))
