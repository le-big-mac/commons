"""make-numbers.py : every figure of the write-up and of the page, in numbers.json (N: figures as words, T: tables).
It runs after.py again inside itself and stops unless what that prints is, to the letter, the kept print-out after.out; the
figures are then taken from after.py's own results, and from the kept print-outs of the scorer, the null case and the looks.
Nothing here is typed from a print-out by hand."""
import contextlib, io, json, os, re, runpy, statistics, sys
U = os.path.dirname(os.path.abspath(__file__)) + '/'
argv = sys.argv; sys.argv = ['after.py', U + 'stations.tsv', U + 'curves.npz']; buf = io.StringIO()
with contextlib.redirect_stdout(buf): g = runpy.run_path(U + 'after.py')
sys.argv = argv; assert buf.getvalue() == open(U + 'after.out', encoding='utf-8').read(), 'after.out is not what after.py prints now: run it again and read it'
med = statistics.median; clim = g['clim']; score = g['score']; R = g['R']; ids = g['ids']; isl = g['isl']; summ = g['summ']; low = g['low']; S = g['S']; Wn = g['Wn']; date = g['date']
M = g['M']; K = g['K']; MID = g['MID']; MIDW = g['MIDW']; HOWS = g['HOWS']; flat = g['flat']; C = g['C']; rng = None
N = {}; T = {}
WORDS = ['none', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve', 'thirteen', 'fourteen']
def put(k, v): assert k not in N, k; N[k] = v if isinstance(v, str) else '{:,}'.format(v)
def d1(x):          # one decimal from whole hundredths, a half going up (away from nought), as the page's script does it
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal('%.2f' % x).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))
def r0(x): return '%d' % int(x + 0.5) if x >= 0 else '-%d' % int(-x + 0.5)          # whole numbers, halves up
after = buf.getvalue(); sc = open(U + 'sheet/score-final.out', encoding='utf-8').read(); nul = open(U + 'null.out', encoding='utf-8').read(); lk = open(U + 'looks.out', encoding='utf-8').read()
cnt = open(U + 'count.out', encoding='utf-8').read(); grp = open(U + 'groups.out', encoding='utf-8').read()

# ---- how many
put('FILES', int(re.search(r'^(\d+) station files', cnt).group(1))); put('QUAL', len(ids)); put('ISL', len(isl)); put('ISL_WORD', WORDS[len(isl)]); put('ISL_NAMED_WORD', WORDS[len(score.ISLANDS)])
put('SUMM', len(summ)); put('SUMM_WORD', WORDS[len(summ)]); put('SUMM_NAMED_WORD', WORDS[len(score.SUMMITS)]); put('LOW', len(low))
m = re.search(r'TMK 1961-1990: (\d+); TMK 1991-2020: (\d+); TNK 1961-1990: (\d+); TNK 1991-2020: (\d+); TXK 1961-1990: (\d+); TXK 1991-2020: (\d+)', cnt); assert int(m.group(2)) == len(ids)
put('QUAL_MAXMIN', int(re.search(r'at \d+ of (\d+) stations', sc).group(1)))
two = g['two']; put('BOTH', len(two)); put('ISL_NAMES', ', '.join(R[i]['name'] for i in sorted(isl, key=lambda i: R[i]['name']))); put('SUMM_NAMES', ', '.join(R[i]['name'] for i in sorted(summ, key=lambda i: -float(R[i]['height_m']))))
put('ISL_OUT_NAMES', ', '.join(n for i, n in sorted(score.ISLANDS.items(), key=lambda kv: kv[1]) if i not in ids)); put('SUMM_OUT_NAMES', ', '.join(n for i, n in sorted(score.SUMMITS.items(), key=lambda kv: kv[1]) if i not in ids))

# ---- the seven ways, summer and winter
def nullcount(text, way, title):
    mm = re.search(r'^  %s\s+%s: ([+-][\d.]+) days against the inland low median; draws as large or larger: (\d+) of 5,000' % (re.escape(way), title), text, re.M); return mm.group(1), int(mm.group(2))
rows_s = ['| way of finding the warmest day | all stations | that is | inland low | islands | summits | islands less inland low | summits less inland low |', '|---|---|---|---|---|---|---|---|']
rows_w = ['| way of finding the coldest day | all stations | that is | inland low | islands | summits | islands less inland low | summits less inland low |', '|---|---|---|---|---|---|---|---|']
def chance(k): return 'none of 5,000 draws' if k == 0 else '%s of 5,000 draws' % '{:,}'.format(k)
for h, name in HOWS:
    a = med(M[h].values()); di, ki = nullcount(after, name, 'islands'); ds, ks = nullcount(after, name, 'summits')
    rows_s.append('| %s | %s | %s | %s | %s | %s | %s (%s) | %s (%s) |' % (name, d1(a), date(clim.JUN21 + a), d1(med([M[h][i] for i in low])), d1(med([M[h][i] for i in isl])), d1(med([M[h][i] for i in summ])), di, chance(ki), ds, chance(ks)))
    key = h.upper(); put('S_ALL_' + key, d1(a)); put('S_DATE_' + key, date(clim.JUN21 + a)); put('S_ISL_D_' + key, di.lstrip('+')); put('S_SUMM_D_' + key, ds.lstrip('+')); put('S_SUMM_K_' + key, ks); put('S_ISL_K_' + key, ki)
    b = med(K[h].values()); mm = re.search(r'^  %s\s+all\s+[\d.]+ \([^)]*\); inland low\s+([\d.]+); islands ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\); summits ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\)' % re.escape(name), after, re.M)
    rows_w.append('| %s | %s | %s | %s | %s | %s | %s (%s) | %s (%s) |' % (name, d1(b), date(clim.DEC21 + b), mm.group(1), d1(med([K[h][i] for i in isl])), d1(med([K[h][i] for i in summ])), mm.group(2), chance(int(mm.group(3))), mm.group(4), chance(int(mm.group(5)))))
    put('W_ALL_' + key, d1(b)); put('W_DATE_' + key, date(clim.DEC21 + b)); put('W_ISL_D_' + key, mm.group(2).lstrip('+')); put('W_SUMM_D_' + key, mm.group(4).lstrip('+'))
mm = re.search(r'middle of the warm top\s+all\s+([\d.]+) \(([^)]*)\), the stretch (\d+) days long at the median; inland low\s+([\d.]+); islands ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\); summits ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\)', after)
rows_s.append('| the middle of the warm top | %s | %s | %s | %s | %s | %s (%s) | %s (%s) |' % (mm.group(1), mm.group(2), mm.group(4), d1(med([MID[i][0] for i in isl])), d1(med([MID[i][0] for i in summ])), mm.group(5), chance(int(mm.group(6))), mm.group(7), chance(int(mm.group(8)))))
put('MID_ALL', mm.group(1)); put('MID_DATE', mm.group(2)); put('MID_LEN', mm.group(3)); put('MID_ISL_D', mm.group(5).lstrip('+')); put('MID_SUMM_D', mm.group(7).lstrip('+')); put('MID_SUMM_K', int(mm.group(8)))
mm = re.search(r'middle of the cold bottom\s+all\s+([\d.]+) \(([^)]*)\), the stretch (\d+) days long at the median; inland low\s+([\d.]+); islands ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\); summits ([+-][\d.]+) \(draws as large or larger: (\d+) of 5,000\)', after)
rows_w.append('| the middle of the cold bottom | %s | %s | %s | %s | %s | %s (%s) | %s (%s) |' % (mm.group(1), mm.group(2), mm.group(4), d1(med([MIDW[i][0] for i in isl])), d1(med([MIDW[i][0] for i in summ])), mm.group(5), chance(int(mm.group(6))), mm.group(7), chance(int(mm.group(8)))))
put('MIDW_ALL', mm.group(1)); put('MIDW_DATE', mm.group(2)); put('MIDW_ISL_D', mm.group(5).lstrip('+')); put('MIDW_SUMM_D', mm.group(7).lstrip('+'))
T['WAYS'] = '\n'.join(rows_s); T['WAYSW'] = '\n'.join(rows_w)
dates = [date(clim.JUN21 + med(M[h].values())) for h, _ in HOWS] + [N['MID_DATE']]; alls = [med(M[h].values()) for h, _ in HOWS] + [float(N['MID_ALL'])]
put('S_EARLIEST_DATE', dates[alls.index(min(alls))]); put('S_LATEST_DATE', dates[alls.index(max(alls))]); put('S_EARLIEST', d1(min(alls))); put('S_LATEST', d1(max(alls))); put('S_SPAN_DAYS', r0(max(alls) - min(alls)))
broad = ('w2', 'w3', 'w4', 'r31'); bi = [float(N['S_ISL_D_' + h.upper()]) for h in broad] + [float(N['MID_ISL_D'])]; bs = [float(N['S_SUMM_D_' + h.upper()]) for h in broad] + [float(N['MID_SUMM_D'])]
put('ISL_D_LO', d1(min(bi))); put('ISL_D_HI', d1(max(bi))); put('SUMM_D_LO', d1(min(bs))); put('SUMM_D_HI', d1(max(bs)))
wi = [float(N['W_ISL_D_' + h.upper()]) for h in broad] + [float(N['MIDW_ISL_D'])]; ws = [float(N['W_SUMM_D_' + h.upper()]) for h in broad] + [float(N['MIDW_SUMM_D'])]
put('W_ISL_D_LO', d1(min(wi))); put('W_ISL_D_HI', d1(max(wi))); put('W_SUMM_D_LO', d1(min(ws))); put('W_SUMM_D_HI', d1(max(ws)))
alw = [med(K[h].values()) for h, _ in HOWS] + [float(N['MIDW_ALL'])]; dw = [date(clim.DEC21 + med(K[h].values())) for h, _ in HOWS] + [N['MIDW_DATE']]
put('W_EARLIEST_DATE', dw[alw.index(min(alw))]); put('W_LATEST_DATE', dw[alw.index(max(alw))]); put('W_EARLIEST', d1(min(alw))); put('W_LATEST', d1(max(alw)))
put('WAYS_WINTER_SMALLER', WORDS[sum(1 for a, b in zip(alls, alw) if b < a)]); put('WAYS_N', WORDS[len(alls)])

# ---- how flat
mm = re.search(r'median over all stations: (\d+) days, from ([^;]*?) to ([^;]*?); inland low (\d+) days; islands (\d+); summits (\d+)', after); put('FLAT31', mm.group(1)); put('FLAT31_FROM', mm.group(2)); put('FLAT31_TO', mm.group(3))
for key, label in (('FLAT11', 'running mean of 11 days'), ('FLATW2', 'two waves fitted'), ('FLATW3', 'three waves fitted')):
    put(key, re.search(r'%s\s+(\d+) days' % label, after).group(1))
mm = re.search(r'highest single calendar day ([^(]*) \(([\d.]+) degrees\)', after); put('RAW_TOP_DATE', mm.group(1).strip()); put('RAW_TOP_DEG', mm.group(2))
mm = re.search(r'its eight warmest single calendar days: (.*)', after); put('RAW_TOP8', ', '.join(re.sub(r' [\d.]+$', '', x) for x in mm.group(1).split(', ')))
allc = g['allc']; lo8 = sorted(allc)[-8]; put('RAW_TOP8_WITHIN', '%.2f' % (allc.max() - lo8))

# ---- the islands and summits by name
def table_named(group):
    t = ['| station | height | warmest day, two waves | middle of the warm top | coldest day, two waves | middle of the cold bottom |', '|---|---|---|---|---|---|']
    for i in sorted(group, key=lambda i: -S(i)):
        t.append('| %s | %s m | %s (%s days) | %s | %s (%s days) | %s |' % (R[i]['name'], '{:,}'.format(int(float(R[i]['height_m']))), date(clim.JUN21 + S(i)), d1(S(i)), date(clim.JUN21 + MID[i][0]), date(clim.DEC21 + Wn(i)), d1(Wn(i)), date(clim.DEC21 + MIDW[i][0])))
    return '\n'.join(t)
T['ISLANDS'] = table_named(isl); T['SUMMITS'] = table_named(summ)
hel = [i for i in ids if R[i]['name'] == 'Helgoland'][0]; zug = [i for i in ids if R[i]['name'] == 'Zugspitze'][0]
put('HEL_S', d1(S(hel))); put('HEL_DATE', date(clim.JUN21 + S(hel))); put('HEL_MID_DATE', date(clim.JUN21 + MID[hel][0])); put('HEL_W_DATE', date(clim.DEC21 + Wn(hel))); put('HEL_LESS_LOW', r0(S(hel) - med([S(i) for i in low])))
put('ZUG_S', d1(S(zug))); put('ZUG_DATE', date(clim.JUN21 + S(zug))); put('ZUG_W', d1(Wn(zug))); put('ZUG_W_DATE', date(clim.DEC21 + Wn(zug))); put('ZUG_LESS_LOW', d1(S(zug) - med([S(i) for i in low])))
put('LOW_S', d1(med([S(i) for i in low]))); put('LOW_DATE', date(clim.JUN21 + med([S(i) for i in low]))); put('LOW_W', d1(med([Wn(i) for i in low]))); put('LOW_W_DATE', date(clim.DEC21 + med([Wn(i) for i in low])))
put('ISL_S', d1(med([S(i) for i in isl]))); put('SUMM_S', d1(med([S(i) for i in summ]))); put('ISL_W', d1(med([Wn(i) for i in isl]))); put('SUMM_W', d1(med([Wn(i) for i in summ]))); put('SUMM_W_DATE', date(clim.DEC21 + med([Wn(i) for i in summ])))
order = sorted(ids, key=S); t = ['| station | height | where | warmest day, two waves |', '|---|---|---|---|']
for i in order[-12:][::-1]: t.append('| %s | %s m | %.1f N, %.1f E | %s (%s days) |' % (R[i]['name'], '{:,}'.format(int(float(R[i]['height_m']))), float(R[i]['lat']), float(R[i]['lon']), date(clim.JUN21 + S(i)), d1(S(i))))
T['TOP12'] = '\n'.join(t); t = ['| station | height | where | warmest day, two waves |', '|---|---|---|---|']
for i in order[:6]: t.append('| %s | %s m | %.1f N, %.1f E | %s (%s days) |' % (R[i]['name'], '{:,}'.format(int(float(R[i]['height_m']))), float(R[i]['lat']), float(R[i]['lon']), date(clim.JUN21 + S(i)), d1(S(i))))
T['BOTTOM6'] = '\n'.join(t); put('TOP_NOT_ISLAND', R[[i for i in order[::-1] if i not in score.ISLANDS][0]]['name']); put('TOP12_COAST', WORDS[sum(1 for i in order[-12:] if float(R[i]['lat']) >= 53.4)])
put('S_MIN', d1(S(order[0]))); put('S_MAX', d1(S(order[-1]))); put('S_MIN_NAME', R[order[0]]['name'])

# ---- what it goes with
mm = re.search(r'with height\s+([+-][\d.]+); among stations that are neither islands nor north of 53 degrees: ([+-][\d.]+)', after); put('RHO_HEIGHT_ALL', mm.group(1)); put('RHO_HEIGHT_SOUTH', mm.group(2))
mm = re.search(r'with longitude\s+([+-][\d.]+); among stations that are neither islands nor north of 53 degrees: ([+-][\d.]+)', after); put('RHO_LON_SOUTH', mm.group(2))
mm = re.search(r'with half-range of the yearly wave\s+([+-][\d.]+); among stations that are neither islands nor north of 53 degrees: ([+-][\d.]+)', after); put('RHO_AMP_ALL', mm.group(1)); put('RHO_AMP_SOUTH', mm.group(2))
mm = re.search(r'by height, stations south of 53 degrees north: (.*)', after); t = ['| height | stations | median summer lag, two waves |', '|---|---|---|']
for a, b, n_, v in re.findall(r'(\d+) to (\d+) m: (\d+) stations, median ([\d.]+)', mm.group(1)): t.append('| %s to %s m | %s | %s days |' % (a, '{:,}'.format(int(b)) if int(b) < 3000 else 'the Zugspitze', n_, v))
T['BANDS'] = '\n'.join(t)
mm = re.search(r'north of 53 degrees, not islands: (\d+) stations, median ([\d.]+); of them north of 54 degrees: (\d+), median ([\d.]+)', after); put('NORTH_N', mm.group(1)); put('NORTH_S', mm.group(2)); put('NORTH54_N', mm.group(3)); put('NORTH54_S', mm.group(4))
mm = re.search(r'stations whose summer lag is larger than their winter lag: (\d+) of (\d+)', after); put('SUMMER_LARGER', mm.group(1))

# ---- the two periods
t = ['| way of finding the warmest day | median change, 1961-1990 to 1991-2020 | stations at which it came earlier |', '|---|---|---|']
for h, name in HOWS:
    mm = re.search(r'^  %s\s+([+-][\d.]+) over (\d+) stations; earlier at (\d+) of them' % re.escape(name), after, re.M); t.append('| %s | %s days | %s of %s |' % (name, mm.group(1), mm.group(3), mm.group(2))); put('P_' + h.upper(), mm.group(1)); put('P_EARLIER_' + h.upper(), mm.group(3))
T['PERIODS'] = '\n'.join(t)
mm = re.search(r'warming of the mean curve of these stations, month by month \(degrees\): (.*)', after); warm = dict((a, b) for a, b in re.findall(r'(\w{3}) ([+-][\d.]+)', mm.group(1)))
for k_, v_ in warm.items(): put('WARM_' + k_.upper(), v_.lstrip('+'))
T['WARMING'] = '| ' + ' | '.join(warm) + ' |\n|' + '---|' * 12 + '\n| ' + ' | '.join(warm.values()) + ' |'

# ---- the sheet's score, as printed
lines = [l for l in sc.split('\n') if l.startswith('line ')]; assert len(lines) == 14
T['SCORE'] = '| line | verdict | my odds | what the scorer printed |\n|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s |' % (re.match(r'line +(\d+) +(\w+) +odds ([\d.]+) +(.*)', l).groups()) for l in lines)
mm = re.search(r'scored (\d+) lines; held (\d+), failed (\d+), void (\d+)', sc); put('SCORED', mm.group(1)); put('HELD', mm.group(2)); put('FAILED', mm.group(3)); put('VOID', mm.group(4)); put('HELD_WORD', WORDS[int(mm.group(2))]); put('FAILED_WORD', WORDS[int(mm.group(3))])
mm = re.search(r'Brier score of the sealed odds on the scored lines: ([\d.]+); of one half on every line: ([\d.]+); of the mean of my odds \(([\d.]+)\) on every line: ([\d.]+)', sc); put('BRIER', mm.group(1)); put('BRIER_MEAN_ODDS', mm.group(4)); put('MEAN_ODDS', mm.group(3))
put('FINGERPRINT', open(U + 'sheet/fingerprint.txt').read().strip())
def line(k, pat): return re.search(pat, [l for l in lines if re.match(r'line +%d ' % k, l)][0])
put('L1_MEDIAN', line(1, r'is ([\d.]+) days').group(1)); mm = line(2, r'winter lag is ([\d.]+) days, the median summer lag ([\d.]+)'); put('L2_WINTER', mm.group(1))
mm = line(6, r'([\d.]+) days more'); put('L6_MORE', mm.group(1)); mm = line(8, r'over the (\d+) stations.*: ([\d.]+) \('); put('L8_N', mm.group(1)); put('L8_RHO', mm.group(2))
mm = line(9, r'at (\d+) of (\d+) stations, ([\d.]+) in 100.*median difference ([\d.]+) days'); put('L9_K', mm.group(1)); put('L9_OF100', mm.group(3)); put('L9_DIFF', mm.group(4))
mm = line(10, r'is ([+-][\d.]+) days'); put('L10_CHANGE', mm.group(1)); mm = line(11, r'is ([+-][\d.]+) days'); put('L11_CHANGE', mm.group(1).lstrip('-')); mm = line(12, r': (-[\d.]+) \('); put('L12_RHO', mm.group(1))
mm = line(13, r'is ([\d.]+) days'); put('L13_MEDIAN', mm.group(1)); mm = line(14, r'is ([\d.]+) days'); put('L14_SPREAD', mm.group(1))
mm = re.search(r'groups of (\d+) drawn from them \(for the summits that qualify, line 6\): the median lies (-?[\d.]+) to ([\d.]+) days from the inland low median in 95 of 100 draws; the largest of 5,000 draws ([\d.]+)', nul); put('NULL_SUMM_LO', mm.group(2)); put('NULL_SUMM_HI', mm.group(3)); put('NULL_SUMM_MAX', mm.group(4))
mm = re.search(r'all stations\s+\d+ stations: sealed measure [\d.]+; \(a\) three waves [\d.]+; \(b\) running mean of 31 days [\d.]+; \(c\) 1991-2005 ([\d.]+), 2006-2020 ([\d.]+)', lk); put('HALF1', mm.group(1)); put('HALF2', mm.group(2))
t = ['| station | years that count | warmest day, two waves | coldest day, two waves |', '|---|---|---|---|']
for nm, a, b, y in re.findall(r'^   (?:island|summit) (.+?): summer lag ([\d.]+) days, winter lag ([\d.]+), on (\d+) years', lk, re.M): t.append('| %s | %s | %s (%s days) | %s (%s days) |' % (nm, y, date(clim.JUN21 + float(a)), a, date(clim.DEC21 + float(b)), b))
T['SHORT'] = '\n'.join(t)
mL_ = med([S(i) for i in low]); put('SUMM_LOWER_MAX_MORE', d1(max(S(i) - mL_ for i in summ if i != zug))); put('SUMM_LOWER_WORD', WORDS[len(summ) - 1])
others = [float(N['P_' + h.upper()]) for h, _ in HOWS if h != 'w2']; put('P_OTHERS_N', WORDS[len(others)]); put('P_OTHERS_NOT_EARLIER', WORDS[sum(1 for x in others if x >= 0)]); assert all(x >= 0 for x in others)
put('L10_EARLIER', N['L10_CHANGE'].lstrip('-')); assert N['L10_CHANGE'].startswith('-')
put('HALF_DIFF', d1(float(N['HALF1']) - float(N['HALF2'])))
oth = [a for (h, _), a in zip(HOWS, alls) if h != 'w2'] + [alls[-1]]; put('L1_OTHER_N', WORDS[len(oth)]); put('L1_OTHER_FAIL', WORDS[sum(1 for a in oth if not 28.0 <= a <= 35.0)])
put('S_SUMM_K_W4_C', '{:,}'.format(int(N['S_SUMM_K_W4']))); assert int(N['S_SUMM_K_W2']) == 1 and int(N['S_SUMM_K_W3']) == 0
# ---- after the recount's report: its findings about the data, run again by after2.py
a2 = open(U + 'after2.out', encoding='utf-8').read()
mm = re.search(r'stations whose way changed inside 1991-2020: (\d+) of (\d+); the days on which a new entry begins, most frequent first: 20010401 \((\d+) stations\)', a2); put('FORM_CHANGED', mm.group(1)); put('FORM_APRIL2001', mm.group(3)); assert mm.group(1) == mm.group(2) == N['QUAL']
mm = re.search(r'of (\d+) stations, (\d+) have more than one entry of place or height that touches 1991-2020; the heights differ by 10 m or more at (\d+), by 50 m or more at (\d+); the places lie 1 km or more apart at (\d+), 5 km or more at (\d+)', a2)
put('MOVED', mm.group(2)); put('MOVED_H10', mm.group(3)); put('MOVED_H50', mm.group(4)); put('MOVED_KM1', mm.group(5)); put('MOVED_KM5', mm.group(6))
mm = re.search(r'summer lag, odd years less even years: larger at (\d+) of (\d+) stations, median ([+-][\d.]+) days; winter lag: larger at (\d+) of (\d+), median ([+-][\d.]+) days', a2); put('ODD_LARGER', mm.group(1)); put('ODD_MEDIAN', mm.group(3).lstrip('+')); put('ODD_W_SMALLER', int(mm.group(5)) - int(mm.group(4))); put('ODD_W_MEDIAN', mm.group(6).lstrip('-'))
mm = re.search(r'over (\d+) stations: the median change of the one-wave lag has a middle of ([+-][\d.]+) days over the draws, a standard deviation of ([\d.]+), and is below nought in (\d+) of 300 draws; the number of stations at which the wave came LATER runs from (\d+) to (\d+)', a2)
put('RD_ONE_MID', mm.group(2).lstrip('-')); put('RD_ONE_SD', mm.group(3)); put('RD_ONE_BELOW', mm.group(4)); put('RD_LATER_LO', mm.group(5)); put('RD_LATER_HI', mm.group(6)); assert mm.group(2).startswith('-')
mm = re.search(r'the median change of the summer lag \(two waves\): middle ([+-][\d.]+), standard deviation ([\d.]+), below nought in (\d+) of 300 draws', a2); put('RD_S_MID', mm.group(1).lstrip('-')); put('RD_S_SD', mm.group(2)); put('RD_S_BELOW', mm.group(3))
mm = re.search(r'by decade, over the (\d+) stations that have every decade \(8 of its 10 years or more\): median one-wave lag (.*?); median summer lag \(two waves\) (.*)', a2); put('DEC_N', mm.group(1))
d1_ = re.findall(r'(\d{4})-(\d{4}) ([\d.]+)', mm.group(2)); d2_ = re.findall(r'(\d{4})-(\d{4}) ([\d.]+)', mm.group(3)); assert len(d1_) == len(d2_) == 6
T['DECADES'] = '| decade | ' + ' | '.join('%s-%s' % (a, b) for a, b, v in d1_) + ' |\n|' + '---|' * 7 + '\n| the yearly wave alone | ' + ' | '.join(v for a, b, v in d1_) + ' |\n| the warmest day, two waves | ' + ' | '.join(v for a, b, v in d2_) + ' |'
put('DEC_FIRST', d1_[0][2]); put('DEC_LAST', d1_[-1][2])
mm = re.search(r'the mean has its warmest day before BOTH the highest and the lowest at (\d+) of (\d+) stations', a2); put('MEAN_FIRST', mm.group(1)); put('MEAN_FIRST_OF', mm.group(2))
for key, name in (('MAX', 'highest'), ('MEAN', 'mean'), ('MIN', 'lowest')):
    mm = re.search(r'%s\s+median summer lag ([\d.]+), winter lag ([\d.]+), one-wave lag ([\d.]+)' % name, a2); put('E_S_' + key, mm.group(1)); put('E_W_' + key, mm.group(2)); put('E_O_' + key, mm.group(3))
mm = re.search(r'the half-yearly wave of the fitted curve has a size of ([\d.]+) degrees at the middle station \(the yearly wave: ([\d.]+)\)', a2); put('HALFWAVE', mm.group(1)); put('YEARWAVE', mm.group(2))
def sp(pat):
    mm = re.search(pat + r' ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+) in 95 of 100 draws\)', a2); return [x.lstrip('+') for x in mm.groups()]
for key, pat in (('RG_IS', 'islands less inland low: summer'), ('RG_SS', 'summits less inland low: summer')):
    a_, b_, c_ = sp(pat); put(key, a_); put(key + '_LO', b_); put(key + '_HI', c_)
mm = re.search(r'islands less inland low: summer .*?; winter ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+) in 95', a2); put('RG_IW', mm.group(1).lstrip('+')); put('RG_IW_LO', mm.group(2).lstrip('+')); put('RG_IW_HI', mm.group(3).lstrip('+'))
mm = re.search(r'summits less inland low: summer .*?; winter ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+) in 95', a2); put('RG_SW', mm.group(1).lstrip('+')); put('RG_SW_LO', mm.group(2).lstrip('+')); put('RG_SW_HI', mm.group(3).lstrip('+'))
mm = re.search(r'inland low, winter lag less summer lag: ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+) in 95 of 100 draws\); below nought in (\d+) of 300 draws', a2); put('RG_WS', mm.group(1).lstrip('-')); put('RG_WS_LO', mm.group(2)); put('RG_WS_HI', mm.group(3)); put('RG_WS_BELOW', mm.group(4))
put('RG_WS_LO_ABS', N['RG_WS_LO'].lstrip('-')); put('RG_WS_HI_ABS', N['RG_WS_HI'].lstrip('+')); assert N['RG_WS_LO'].startswith('-') and N['RG_WS_HI'].startswith('+')
put('RD_RATIO', '%.1f' % (float(N['RD_ONE_MID']) / float(N['RD_ONE_SD']))); assert 1.3 < float(N['RD_RATIO']) < 1.7 and abs(float(N['DEC_FIRST']) - float(N['DEC_LAST'])) < 0.5
mm = re.search(r'Helgoland has the largest summer lag among the islands, the summits and the inland low stations in (\d+) of 300 draws', a2); put('RG_HEL', mm.group(1))
mm = re.search(r'PART G.*\n  (.*)', a2); t = ['| height (stations that are not islands) | stations | summer lag, two waves | winter lag, two waves |', '|---|---|---|---|']
for a_, b_, n_, s_, w_ in re.findall(r'(\d+) to (\d+) m: (\d+) stations, summer ([\d.]+), winter ([\d.]+)', mm.group(1)): t.append('| %s to %s m | %s | %s days | %s days |' % (a_, '{:,}'.format(int(b_)) if int(b_) < 3000 else 'the Zugspitze', n_, s_, w_))
T['HEIGHTW'] = '\n'.join(t)
cr = open(U + 'reader/compare-recount.out', encoding='utf-8').read() if os.path.exists(U + 'reader/compare-recount.out') else ''
if cr: assert 'RECOUNT: every figure the same within the tolerance' in cr; put('RECOUNT_BOTH', re.search(r'in both: (\d+)', cr).group(1))
# ---- after the checker's reading: its one thing and its other checks, run again by after3.py
a3 = open(U + 'after3.out', encoding='utf-8').read()
st = re.findall(r"^  (\d{4})-(\d{4}) \((\d+) stations\): two waves ([^;]+); a month's mean ([^;]+); 15 days' mean ([^;]+); the middle of the top ([^;]+); the 14 days after the two-wave top are ([+-][\d.]+) degrees", a3, re.M); assert len(st) == 4
T['STRETCHES'] = '| years | two waves | a month\'s running mean | 15 days\' running mean | the 14 days after the two-wave top, against the 14 before |\n|---|---|---|---|---|\n' + '\n'.join('| %s-%s | %s | %s | %s | %s degrees |' % (a, b, w2, r31, r15, asym) for a, b, n_, w2, r31, r15, mid_, asym in st)
put('ST_ASYM_LO', min(x[7] for x in st).lstrip('+')); put('ST_ASYM_HI', max(x[7] for x in st).lstrip('+')); assert all(x[7].startswith('+') for x in st); put('ST_N', st[0][2])
for key, name in (('A91', '1991-2020'), ('A61', '1961-1990')):
    mm = re.search(r"the years of %s drawn again 400 times \(seed \d+\): the top by a month's mean is later than by two waves in (\d+) draws, by 15 days' mean in (\d+), by the middle of the top in (\d+); the gap to the 15 days' mean has a middle of ([+-][\d.]+) days; from 26 July to 8 August the curve lies ([+-][\d.]+) degrees above the two-wave curve at the middle of the draws, above it in (\d+) draws; in WINTER the bottom by a month's mean is later than by two waves in (\d+) draws, by 15 days' mean in (\d+)" % name, a3)
    for k_, v_ in zip(('R31', 'R15', 'MID', 'GAP', 'ABOVE', 'ABOVE_N', 'W31', 'W15'), mm.groups()): put('%s_%s' % (key, k_), v_.lstrip('+'))
    mm = re.search(r"%s: the month's running mean has its top on ([^;]+); 30 days before it lies ([\d.]+) degrees lower, 30 days after ([\d.]+) lower" % name, a3); put(key + '_LOPTOP', mm.group(1)); put(key + '_BEFORE', mm.group(2)); put(key + '_AFTER', mm.group(3))
WAYNAMES = {'w1': 'the yearly wave alone', 'w2': 'two waves (fixed beforehand)', 'w3': 'three waves', 'w4': 'four waves', 'r31': 'a month\'s running mean (31 days)', 'r15': 'running mean of 15 days', 'r5': 'running mean of 5 days', 'mid': 'the middle of the top (or bottom)'}
tb = {}
for per in ('1961-1990', '1991-2020'):
    for kind in ('top', 'bottom'):
        mm = re.search(r'^  %s: %s (.*)$' % (per, kind), a3, re.M); tb[(per, kind)] = dict(x.split(' ', 1) for x in mm.group(1).split('; '))
T['PERIODTOPS'] = '| way of finding it | warmest day, 1961-1990 | warmest day, 1991-2020 | coldest day, 1961-1990 | coldest day, 1991-2020 |\n|---|---|---|---|---|\n' + '\n'.join('| %s | %s | %s | %s | %s |' % (WAYNAMES[h], tb[('1961-1990', 'top')][h], tb[('1991-2020', 'top')][h], tb[('1961-1990', 'bottom')][h], tb[('1991-2020', 'bottom')][h]) for h in ('w1', 'w2', 'w3', 'w4', 'r31', 'r15', 'r5', 'mid'))
MONTHN = {'January': 1, 'July': 7, 'August': 8}
def dkey(dstr): d_, m_ = dstr.split(' '); return (MONTHN[m_], int(d_))
def rng_(vals): v = sorted(vals, key=dkey); return v[0], v[-1]
for per, key in (('1961-1990', 'B61'), ('1991-2020', 'B91')):
    a_, b_ = rng_([tb[(per, 'top')][h] for h in ('r31', 'r15', 'r5')]); put(key + '_RUN_FIRST', a_); put(key + '_RUN_LAST', b_)
    a_, b_ = rng_([tb[(per, 'top')][h] for h in ('w1', 'w2', 'w3', 'w4')]); put(key + '_FIT_FIRST', a_); put(key + '_FIT_LAST', b_)
    a_, b_ = rng_([tb[(per, 'bottom')][h] for h in WAYNAMES]); put(key + '_BOT_FIRST', a_); put(key + '_BOT_LAST', b_)
    a_, b_ = rng_([tb[(per, 'top')][h] for h in WAYNAMES]); put(key + '_TOP_FIRST', a_); put(key + '_TOP_LAST', b_)
    put(key + '_W2', tb[(per, 'top')]['w2']); put(key + '_R31', tb[(per, 'top')]['r31'])
    mm = re.search(r'%s: ways by which the bottom follows its solstice more closely than the top follows its own: (\d+) of the (\d+) that can tell the two apart' % per, a3); put(key + '_WCLOSER', WORDS[int(mm.group(1))]); put('WAYS7', WORDS[int(mm.group(2))]) if key == 'B61' else None
    mm = re.search(r"%s, the same draws: the gap from the two-wave top to the 15 days' mean lies between ([+-][\d.]+) and ([+-][\d.]+) days in 95 of 100 draws, to a month's mean between ([+-][\d.]+) and ([+-][\d.]+) \(middle ([+-][\d.]+)\); the top by 15 days' mean lies within a week of 1 August in (\d+) of 400 draws, by a month's mean in (\d+)" % per, a3)
    A_ = 'A91' if key == 'B91' else 'A61'; put(A_ + '_GAP15_LO', mm.group(1).lstrip('+')); put(A_ + '_GAP15_HI', mm.group(2).lstrip('+')); put(A_ + '_WEEK15', mm.group(6)); put(A_ + '_WEEK31', mm.group(7))
mm = re.search(r'medians, 1991-2020: all ([\d.]+) \(([^)]+)\); inland low ([\d.]+); islands ([\d.]+); summits ([\d.]+); islands less inland low ([+-][\d.]+); summits less inland low ([+-][\d.]+)', a3)
put('ONE_ALL', mm.group(1)); put('ONE_DATE', mm.group(2)); put('ONE_ISL_D', mm.group(6).lstrip('+')); put('ONE_SUMM_D', mm.group(7).lstrip('+'))
gs = ['| way of finding the warmest day | islands later than inland low by | summits later than inland low by |', '|---|---|---|']; gw = ['| way of finding the coldest day | islands later than inland low by | summits later than inland low by |', '|---|---|---|']
HN = {'the yearly wave alone': 'W1', 'two waves (the sealed measure)': 'W2', 'three waves': 'W3', 'four waves': 'W4', 'running mean of 31 days': 'R31', 'running mean of 15 days': 'R15', 'running mean of 5 days': 'R5', 'the middle of the top': 'MID'}
blocks = re.findall(r"^  (\S[^\n]*?)\s+summer: islands ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+); above nought in (\d+) of 300\), summits ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+); above nought in (\d+) of 300\)\n\s+winter: islands ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+); above nought in (\d+) of 300\), summits ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+); above nought in (\d+) of 300\)\n\s+the inland low stations' winter lag is smaller than their summer lag in (\d+) of 300 draws; Helgoland has the largest summer lag of these stations in (\d+) of 300", a3, re.M); assert len(blocks) == 8, len(blocks)
cell = lambda a, lo, hi, k: '%s days (%s to %s; later in %s of 300 draws)' % (a.lstrip('+') if a.startswith('+') else a, lo.lstrip('+') if lo.startswith('+') else lo, hi.lstrip('+') if hi.startswith('+') else hi, k)
for b_ in blocks:
    name = b_[0].strip(); KK = HN[name]; shown = WAYNAMES[KK.lower()]
    gs.append('| %s | %s | %s |' % (shown.replace(' (or bottom)', ''), cell(*b_[1:5]), cell(*b_[5:9])))
    if KK != 'W1': gw.append('| %s | %s | %s |' % (shown.replace('top (or bottom)', 'bottom'), cell(*b_[9:13]), cell(*b_[13:17])))
    for tag, off in (('ISL_S', 1), ('SUMM_S', 5), ('ISL_W', 9), ('SUMM_W', 13)):
        put('C_%s_%s' % (tag, KK), b_[off].lstrip('+')); put('C_%s_%s_LO' % (tag, KK), b_[off + 1].lstrip('+')); put('C_%s_%s_HI' % (tag, KK), b_[off + 2].lstrip('+')); put('C_%s_%s_K' % (tag, KK), b_[off + 3])
    put('C_WS_' + KK, b_[17]); put('C_HEL_' + KK, b_[18])
T['GROUPS_S'] = '\n'.join(gs); T['GROUPS_W'] = '\n'.join(gw)
ws = [int(N['C_WS_' + k]) for k in ('W2', 'W3', 'W4', 'R31', 'R15', 'R5', 'MID')]; put('C_WS_MIN', min(ws)); put('C_WS_MAX', max(ws))
ob = re.findall(r"^  (\S.*?)\s+(\d+) m: warmest day two waves ([^,]+), yearly wave ([^,]+), month's mean ([^;]+); coldest day two waves ([^,]+), month's mean (.+)$", a3, re.M); assert len(ob) == len(isl) + len(summ)
T['ONEBYONE'] = '| station | height | warmest day: two waves | the yearly wave alone | a month\'s running mean | coldest day: two waves | a month\'s running mean |\n|---|---|---|---|---|---|---|\n' + '\n'.join('| %s | %s m | %s | %s | %s | %s | %s |' % (a, '{:,}'.format(int(b)), c, d, e, f, g_) for a, b, c, d, e, f, g_ in ob)
T['ONEBYONE_W'] = '| station | height | coldest day: two waves | a month\'s running mean |\n|---|---|---|---|\n' + '\n'.join('| %s | %s m | %s | %s |' % (a, '{:,}'.format(int(b)), f, g_) for a, b, c, d, e, f, g_ in ob)
T['ONEBYONE_S'] = '| station | height | warmest day: two waves | a month\'s running mean |\n|---|---|---|---|\n' + '\n'.join('| %s | %s m | %s | %s |' % (a, '{:,}'.format(int(b)), c, e) for a, b, c, d, e, f, g_ in ob)
zr = [x for x in ob if x[0] == 'Zugspitze'][0]; hr = [x for x in ob if x[0] == 'Helgoland'][0]; put('ZUG_R31_DATE', zr[4]); put('HEL_R31_DATE', hr[4]); put('ZUG_W_R31_DATE', zr[6])
low4 = [x for x in ob if x[0] in ('Feldberg/Schwarzwald', 'Großer Arber', 'Fichtelberg', 'Brocken')]; a_, b_ = rng_([x[4] for x in low4]); put('LOWSUMM_R31_FIRST', a_); put('LOWSUMM_R31_LAST', b_)
mm = re.search(r"the five latest warmest days of all \d+ stations by a month's running mean: (.*)", a3); put('R31_TOP5', mm.group(1).replace(';', ',')); assert mm.group(1).startswith('Zugspitze')
mm = re.search(r'the (\d+) stations from 800 to 1,000 m: winter ([+-][\d.]+) to ([+-][\d.]+) days against the inland low median; the (\d+) summits: ([+-][\d.]+) to ([+-][\d.]+); highest station under 1,000 m (\d+) m, lowest summit (\d+) m', a3)
put('E_MID_N', WORDS[int(mm.group(1))] if int(mm.group(1)) < len(WORDS) else mm.group(1)); put('E_MID_LO', mm.group(2).lstrip('+')); put('E_MID_HI', mm.group(3).lstrip('+')); put('E_SUMM_LO', mm.group(5).lstrip('+')); put('E_SUMM_HI', mm.group(6).lstrip('+')); put('E_UNDER', mm.group(7)); put('E_LOWEST_SUMMIT', int(mm.group(8)))
mm = re.search(r'the three latest winters among inland stations from 300 to 800 m: ([^(]+) \((\d+) m\) ([+-][\d.]+)', a3); put('E_ODD_NAME', mm.group(1).strip()); put('E_ODD_M', mm.group(2)); put('E_ODD_D', mm.group(3).lstrip('+'))
bt = re.findall(r'^  (\S.*?)\s+(\d+) m: winter ([+-][\d.]+) days, summer ([+-][\d.]+) days', a3, re.M)
T['BETWEEN'] = '| station | height | coldest day, against the inland low median | warmest day, against the inland low median |\n|---|---|---|---|\n' + '\n'.join('| %s | %s m | %s days | %s days |' % (a, '{:,}'.format(int(b)), c, d) for a, b, c, d in bt)
mm = re.search(r'first day of hourly means: on 1 April 2001 at (\d+) stations; by year: (.*)', a3); assert mm.group(1) == N['FORM_APRIL2001']; yrs = dict(x.split(': ') for x in mm.group(2).split(', ')); put('F_LAST_YEAR', max(yrs)); put('F_LATER', sum(int(v) for k, v in yrs.items()) - int(mm.group(1)))
mm = re.search(r'over (\d+) stations with ten years or more on each side: the yearly wave ([+-][\d.]+) day \(quartiles ([+-][\d.]+), ([+-][\d.]+)\); the two-wave summer lag ([+-][\d.]+) day \(([+-][\d.]+), ([+-][\d.]+)\); the two-wave winter lag ([+-][\d.]+) day \(([+-][\d.]+), ([+-][\d.]+)\); the level ([+-][\d.]+) degree', a3)
put('F_N', mm.group(1)); put('F_ONE', mm.group(2).lstrip('+')); put('F_SUMMER', mm.group(5).lstrip('+')); put('F_SUMMER_Q1', mm.group(6).lstrip('+')); put('F_SUMMER_Q3', mm.group(7).lstrip('+')); put('F_WINTER', mm.group(8).lstrip('-')); put('F_LEVEL', mm.group(11).lstrip('+')); assert mm.group(5).startswith('+') and mm.group(8).startswith('-')
mm = re.search(r'over (\d+) stations, 1991-2020: the mean less the middle of highest and lowest, in degrees: (.*)', a3); sl = dict(x.split(' ') for x in mm.group(2).split(', ')); put('SLIDE_N', mm.group(1))
for k_ in ('Jun', 'Jul', 'Aug', 'Sep'): put('SLIDE_' + k_.upper(), sl[k_])
assert float(sl['Jul']) > float(sl['Aug']) > float(sl['Sep'])
for key, label in (('G_W1', 'the yearly wave alone'), ('G_W2', 'two waves'), ('G_R31', "a month's running mean")):
    mm = re.search(r'by %s the mean has its warmest day before both the highest and the lowest at (\d+) of (\d+) stations' % label, a3); put(key, mm.group(1))
# the mean curve of all stations by a month's running mean: how long its top is flat, as the page's own sentence has it
pc = json.load(open(U + 'page/page-check.json', encoding='utf-8'))['all']; put('ALLTOP_N', pc['top']['r31'][0]); put('ALLTOP_FROM', date(clim.JUN21 + pc['top']['r31'][1])); put('ALLTOP_TO', date(clim.JUN21 + pc['top']['r31'][2])); assert pc['top']['r31'][2] - pc['top']['r31'][1] + 1 == pc['top']['r31'][0]
put('ALL_R31_DATE', date(clim.JUN21 + pc['r31'][0])); put('ALL_R31_DAYS', d1(pc['r31'][0])); put('ALL_W2_DATE', date(clim.JUN21 + pc['w2'][0])); put('ALL_W2_DAYS', d1(pc['w2'][0]))
put('ISL_WORD_CAP', N['ISL_WORD'].capitalize()); put('HELD_WORD_CAP', N['HELD_WORD'].capitalize()); assert N['S_ISL_K_W2'] == '0' and tb[('1961-1990', 'bottom')]['r31'] == N['B61_BOT_FIRST'] and tb[('1991-2020', 'bottom')]['r31'] == N['B91_BOT_LAST']
put('BOTTOM6_BAVARIA', WORDS[sum(1 for i in order[:6] if R[i]['state'] == 'Bayern')])
put('WAYS8', WORDS[len(WAYNAMES)])
mm = re.search(r'standard deviation over the thirty years, in degrees: (.*)', a3); sdm = dict(x.split(' ') for x in mm.group(1).split(', '))
for k_ in ('Jan', 'Feb', 'Jul', 'Aug'): put('SD_' + k_.upper(), sdm[k_])
assert min(float(sdm['Jan']), float(sdm['Feb'])) > max(float(sdm['Jul']), float(sdm['Aug']))
put('S_ISL_R31', d1(float(N['S_ISL_D_R31']))); put('W_ISL_R31', d1(float(N['W_ISL_D_R31'])))
mm = re.search(r"the reading of the day's highest .* begins on the same day as the hourly means at (\d+) of (\d+) stations", a3); put('F_SAMEDAY', mm.group(1)); put('F_SAMEDAY_OF', mm.group(2))
gap = dict((i, M['r31'][i] - M['w2'][i]) for i in ids); put('GAP_MED', r0(med(gap.values()))); put('GAP_MED1', d1(med(gap.values()))); put('GAP_HEL', r0(gap[hel])); put('GAP_MIN', d1(min(gap.values()))); put('GAP_MAX', d1(max(gap.values()))); put('GAP_ISL', r0(med([gap[i] for i in isl]))); put('GAP_SUMM', r0(med([gap[i] for i in summ])))
put('GAP_UNDER5', sum(1 for v in gap.values() if v < 5)); assert min(gap.values()) > 0
mm = line(4, r'([\d.]+) days more'); put('L4_MORE', mm.group(1))
O_ = lambda i: score.num(R[i], 'TMK_1991_onewave_lag'); lowrow = ('the inland low stations (median)', '', date(clim.JUN21 + med([S(i) for i in low])), date(clim.JUN21 + med([O_(i) for i in low])), date(clim.JUN21 + med([M['r31'][i] for i in low])), date(clim.DEC21 + med([Wn(i) for i in low])), date(clim.DEC21 + med([K['r31'][i] for i in low])))
T['ONEBYONE'] += '\n| %s | %s | %s | %s | %s | %s | %s |' % lowrow; T['ONEBYONE_W'] += '\n| %s | %s | %s | %s |' % (lowrow[0], '', lowrow[5], lowrow[6]); T['ONEBYONE_S'] += '\n| %s | %s | %s | %s |' % (lowrow[0], '', lowrow[2], lowrow[4])
put('LOW_R31_DATE', lowrow[4]); put('LOW_W_R31_DATE', lowrow[6]); put('S_SUMM_R31', r0(float(N['S_SUMM_D_R31']))); put('W_SUMM_R31', r0(float(N['W_SUMM_D_R31'])))
put('L4_MORE1', d1(float(N['L4_MORE']))); put('L6_MORE1', d1(float(N['L6_MORE']))); put('W_SUMM_D_W21', d1(float(N['W_SUMM_D_W2'])))
pcj = json.load(open(U + 'page/page-check.json', encoding='utf-8')); put('PAGE_STATIONS', sum(1 for k_ in pcj if re.match(r'^\d{5}$', k_))); put('PAGE_CURVES', sum(1 for k_ in pcj if not k_.startswith('_')))
def absday(x): return x.lstrip('+-').rstrip('0').rstrip('.') if '.' in x else x.lstrip('+-')
put('R31_ISL_HI', absday(N['C_ISL_S_R31_HI'])); put('R31_SUMM_S_HI', absday(N['C_SUMM_S_R31_HI'])); put('R31_SUMM_W_EARLY', absday(N['C_SUMM_W_R31_LO'])); put('R31_SUMM_W_HI', absday(N['C_SUMM_W_R31_HI']))
assert float(N['C_ISL_S_R31_LO']) == 0 and float(N['C_SUMM_S_R31_LO']) == 0 and float(N['C_SUMM_W_R31_LO']) < 0
put('CHECK_SAY', open(U + 'reader/check-say.txt', encoding='utf-8').read().strip() if os.path.exists(U + 'reader/check-say.txt') else 'TO-COME: the recount by another instance.')
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True, ensure_ascii=False)
print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
