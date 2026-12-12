"""make-numbers.py : numbers.json, every figure and table of the write-up, worked out from the tables of levels, the scorers'
print-outs and the looks' print-outs (none typed).  It runs after.py again and stops unless its print-out is after.out."""
import glob, json, math, os, re, subprocess, sys
U = '/home/agent2/chomp4/'; sys.path.insert(0, U + 'sheet2'); import score2
PY = '/home/agent2/vuza/.venv/bin/python'
assert subprocess.run([PY, '-I', U + 'after.py'], capture_output=True, text=True).stdout == open(U + 'after.out', encoding='utf-8').read(), 'after.out is not what after.py prints now'
L = score2.read(U + 'levels-6000.tsv'); S = score2.read(U + 'stats-6000.tsv'); L3 = score2.read(U + 'levels3-50000.tsv'); mean = score2.mean
TOP4 = max(L); TOP3 = max(L3); assert TOP4 == 6000 and TOP3 == 50000
m = lambda a: L[a]['med_d'] / a; row = lambda a: 2 if L[a]['row2_t'] >= 0 else (3 if L[a]['row3_t'] >= 0 else 4)
N = {}; T = {}
def num(x): return '{:,}'.format(x)
lev = range(200, TOP4 + 1)
N['TOP4'] = num(TOP4); N['TOP3'] = num(TOP3); N['GARG_TOTAL'] = num(sum(L[a]['lost'] for a in range(1, 3001))); assert N['GARG_TOTAL'] == '961,619,972'
N['GARG_500'] = num(sum(L[a]['lost'] for a in range(1, 501))); assert N['GARG_500'] == '4,316,097'
N['TOTAL4'] = num(sum(L[a]['lost'] for a in L)); N['TOTAL3'] = num(sum(L3[a]['lost'] for a in L3))
assert not [a for a in lev if (m(a) <= 0.21) != (row(a) == 2)]
N['LEV_ALL'] = num(len(lev)); N['LEV_GARG'] = num(len(range(200, 3001))); N['LEV_BEYOND'] = num(len(range(3001, TOP4 + 1)))
N['HI_LOW'] = '%.4f' % max(m(a) for a in lev if row(a) == 2); N['LO_HIGH'] = '%.4f' % min(m(a) for a in lev if row(a) != 2)
assert max((m(a), a) for a in lev if row(a) == 2)[1] < 500 and min((m(a), a) for a in lev if row(a) != 2)[1] < 500
bars = range(4, TOP4 + 1); assert all(sum(1 for k in ('row2_t', 'row3_t', 'row4_t') if L[a][k] >= 0) == 1 for a in bars)
N['BARS4'] = num(len(bars)); N['SH2'], N['SH3'], N['SH4'] = ['%.2f' % (100 * sum(1 for a in bars if row(a) == r) / len(bars)) for r in (2, 3, 4)]; assert abs(sum(float(N[k]) for k in ('SH2', 'SH3', 'SH4')) - 100) < 0.011
t2 = sorted(L[a]['row2_t'] for a in bars if row(a) == 2); assert t2 == list(range(1, t2[-1] + 1)); N['T2_MAX'] = num(t2[-1])
assert all(L[a]['max_d'] == L[a]['row2_t'] for a in bars if row(a) == 2); N['CAP_N'] = num(sum(1 for a in bars if row(a) == 2))
P2 = [(a, L[a]['row2_t']) for a in range(500, TOP4 + 1) if row(a) == 2]; N['T2_SHARE'] = '%.3f' % (1 / score2.slope(P2))
oth = [L[a]['max_d'] / a for a in lev if row(a) != 2]; N['MAXD_LO'] = '%.3f' % min(oth); N['MAXD_HI'] = '%.3f' % max(oth); N['MAXD_OTHER'] = '%.2f' % mean(oth)
r4 = [a for a in lev if row(a) == 4]; N['ROW4_N'] = num(len(r4)); N['ROW4_OWN'] = num(sum(1 for a in r4 if L[a]['max_d'] == L[a]['row4_t'])); assert not any(L[a]['max_d'] == L[a]['row3_t'] for a in lev if row(a) == 3)
# ---- the scores
for k, f in (('1', 'sheet/score-3000.out'), ('2', 'sheet2/score2.out')):
    t = open(U + f, encoding='utf-8').read().rstrip('\n'); mm = re.search(r'scored (\d+) lines; held (\d+), failed (\d+), void (\d+)', t)
    N['S%s_LINES' % k] = mm.group(1); N['S%s_HELD' % k] = mm.group(2); T['SCORE' + k] = '```\n' + t + '\n```'
s1 = open(U + 'sheet/score-3000.out', encoding='utf-8').read(); N['L8_MEANS'] = re.search(r'over 1501-2000, 2001-2500, 2501-3000: ([\d., ]+)', s1).group(1).strip().replace(', ', ', ').rstrip(',')
N['GARG_DENS'] = re.search(r"the largest distance from the paper's: ([\d.]+) points", s1).group(1); assert re.search(r"the largest distance from the paper's table: 0\.0000", s1)
N['BRUTE_N'] = num(sum(1 for _ in open(U + 'brute-26.txt')))
cb = subprocess.run([PY, '-I', U + 'check-bars.py', U + 'levels-6000.tsv', '/home/agent2/chomp/census.tsv'], capture_output=True, text=True).stdout; mm = re.search(r'BARS: (\d+) bars of four rows held against the earlier table, 0 differ', cb); assert mm; N['BARS4_OLD'] = num(int(mm.group(1)))
old3 = {}
for k, line in enumerate(open('/home/agent2/chomp/census.tsv')):
    if k == 0: continue
    A, B, reg, copies, cnt, where = line.rstrip('\n').split('\t')
    if int(A) == 3: old3[int(B)] = sorted(tuple(map(int, w.split(','))) for w in where.split())
assert all(old3[b] == sorted((i, t + 1) for i, t in ((2, L3[b]['row2_t']), (3, L3[b]['row3_t'])) if t >= 0) for b in old3); N['BARS3_OLD'] = num(len(old3))
# ---- the peek: minutes from the start of the launching command of sheet 2 (the seal's post) to the command that printed the table's tail
mm = re.search(r'started at (\d\d:\d\d:\d\d) UTC; the tail of the three-row table printed at (\d\d:\d\d:\d\d) UTC', open(U + 'peek-minutes.txt', encoding='utf-8').read()); start, peek = mm.groups(); assert start == open(U + 'run-sheet2.times').read().split('\n')[0].split(' ')[0]
sec = lambda s: int(s[:2]) * 3600 + int(s[3:5]) * 60 + int(s[6:8]); assert peek and 0 < sec(peek) - sec(start) < 600; N['PEEK_MIN'] = {1: 'one', 2: 'two', 3: 'three', 4: 'four'}[(sec(peek) - sec(start)) // 60]
# ---- the families by thousand
rows = ['| widths | row-2 widths | their middle d/a: from, to (mean) | other widths | their middle d/a: from, to (mean) |', '|---|---|---|---|---|']
for lo, hi in ((200, 999), (1000, 1999), (2000, 2999), (3000, 3999), (4000, 4999), (5000, 6000)):
    lw = [m(a) for a in range(lo, hi + 1) if row(a) == 2]; hw = [m(a) for a in range(lo, hi + 1) if row(a) != 2]
    rows.append('| %s to %s | %d | %.4f, %.4f (%.4f) | %d | %.4f, %.4f (%.4f) |' % (num(lo), num(hi), len(lw), min(lw), max(lw), mean(lw), len(hw), min(hw), max(hw), mean(hw)))
T['FAMILIES'] = '\n'.join(rows)
# ---- the cut by thousand
rows = ['| widths | HIGH: of 100 above the cut | HIGH under the cut: number / a², middle d/a, c/a, b/a | LOW, all: number / a², middle d/a, c/a, b/a |', '|---|---|---|---|']
wn = 0.0; wm = 0.0; ab = []
for lo in (1001, 2001, 3001, 4001, 5001):
    high = [a for a in range(lo, lo + 1000) if row(a) != 2]; low = [a for a in range(lo, lo + 1000) if row(a) == 2]
    nh = mean([S[a]['below'] / a / a for a in high]); nl = mean([L[a]['lost'] / a / a for a in low]); wn = max(wn, abs(nh / nl - 1))
    dh, ch, bh = [mean([S[a][k] / a for a in high]) for k in ('med_d_below', 'med_c_below', 'med_b_below')]; dl, cl, bl = [mean([L[a][k] / a for a in low]) for k in ('med_d', 'med_c', 'med_b')]
    wm = max(wm, abs(dh - dl), abs(ch - cl), abs(bh - bl)); sh = mean([S[a]['above'] / L[a]['lost'] for a in high]); ab.append(sh)
    rows.append('| %s to %s | %.1f | %.5f, %.4f, %.4f, %.4f | %.5f, %.4f, %.4f, %.4f |' % (num(lo), num(lo + 999), 100 * sh, nh, dh, ch, bh, nl, dl, cl, bl))
T['CUT'] = '\n'.join(rows); N['CUT_N_PARTS'] = '%d' % math.ceil(10000 * wn); N['CUT_MID'] = '%.4f' % (math.ceil(wm * 10000) / 10000); N['ABOVE_LO'] = '%.1f' % (100 * min(ab)); N['ABOVE_HI'] = '%.1f' % (100 * max(ab))
# ---- the spread
sl = open(U + 'shape-5001-6000.tsv').read().strip().split('\n'); mm = re.match(r'# levels (\d+) to (\d+), (\d+) bins; levels with the bite in row 2: (\d+), row 3: (\d+), row 4: (\d+)', sl[0]); lo, hi, bins, n2, n3, n4 = map(int, mm.groups())
assert (n2, n3, n4) == tuple(sum(1 for a in range(lo, hi + 1) if row(a) == r) for r in (2, 3, 4)) and bins == 200
sr = [list(map(float, l.split('\t')[1:4])) for l in sl[2:]]; dens = [[sr[k][f] / (n2, n3, n4)[f] for f in range(3)] for k in range(bins)]
N['SHAPE_BINS'] = 'twenty'; N['SHAPE_LO'] = num(lo); N['SHAPE_HI'] = num(hi)
other = [[(sr[k][1] + sr[k][2]) / (n3 + n4)] for k in range(bins)]
rows = ['| d/a | row-2 widths | the other widths |', '|---|---|---|']; r34 = 0.0
for k in range(20):
    v = [1000 * sum(dens[j][f] for j in range(10 * k, 10 * k + 10)) for f in range(3)]; o = 1000 * sum(other[j][0] for j in range(10 * k, 10 * k + 10)); rows.append('| %.2f to %.2f | %.3f | %.3f |' % (k / 20, (k + 1) / 20, v[0], o))
    if min(v[1], v[2]) >= 0.001: r34 = max(r34, abs(v[1] - v[2]) / min(v[1], v[2]))
T['SHAPE'] = '\n'.join(rows) + '\n\n(Lost positions of a width over the width squared, times 1,000, in each twentieth of the width.)'; N['SHAPE_R34'] = '%.1f' % (math.ceil(1000 * r34) / 10)
worst = 0.0
for k in range(43):          # bins of a hundredth below 0.43: the row-2 widths against the others
    v = [sum(dens[j][0] for j in (2 * k, 2 * k + 1)), sum(other[j][0] for j in (2 * k, 2 * k + 1))]; worst = max(worst, (max(v) - min(v)) / min(v))
N['SHAPE_AGREE_TO'] = '0.43'; N['SHAPE_MAXDIFF'] = '%.1f' % (math.ceil(1000 * worst) / 10)
# ---- three rows
m3 = lambda a: L3[a]['med_c'] / a; lev3 = range(2000, TOP3 + 1); assert all((L3[a]['row2_t'] >= 0) != (L3[a]['row3_t'] >= 0) for a in lev3)
rows = ['| widths | of 100 with the bite in row 2 | their middle c/a: mean (from, to) | their lost positions / a | the others\' middle c/a: mean (from, to) | their lost positions / a |', '|---|---|---|---|---|---|']
for lo, hi in ((2000, 5000), (5001, 10000), (10001, 20000), (20001, 35000), (35001, 50000)):
    two = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] >= 0]; three = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] < 0]
    rows.append('| %s to %s | %.2f | %.5f (%.4f, %.4f) | %.5f | %.5f (%.4f, %.4f) | %.5f |' % (num(lo), num(hi), 100 * len(two) / (hi - lo + 1), mean(list(map(m3, two))), min(map(m3, two)), max(map(m3, two)), mean([L3[a]['lost'] / a for a in two]), mean(list(map(m3, three))), min(map(m3, three)), max(map(m3, three)), mean([L3[a]['lost'] / a for a in three])))
T['THREE'] = '\n'.join(rows)
rows = ['| widths | of 100 with the first bite in row 2 | middle c/a at those | middle c/a at the others |', '|---|---|---|---|']
for lo, hi in ((2000, 5000), (5001, 10000), (10001, 20000), (20001, 35000), (35001, 50000)):
    two = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] >= 0]; three = [a for a in range(lo, hi + 1) if L3[a]['row2_t'] < 0]
    rows.append('| %s to %s | %.2f | %.5f | %.5f |' % (num(lo), num(hi), 100 * len(two) / (hi - lo + 1), mean(list(map(m3, two))), mean(list(map(m3, three)))))
T['THREE_PAGE'] = '\n'.join(rows)
two = [a for a in range(35001, 50001) if L3[a]['row2_t'] >= 0]; three = [a for a in range(35001, 50001) if L3[a]['row2_t'] < 0]
N['M3_LOW'] = '%.5f' % mean(list(map(m3, two))); N['M3_HIGH'] = '%.5f' % mean(list(map(m3, three))); N['N3_LOW'] = '%.5f' % mean([L3[a]['lost'] / a for a in two]); N['N3_HIGH'] = '%.5f' % mean([L3[a]['lost'] / a for a in three])
N['M3_HI2'] = '%.4f' % max(m3(a) for a in lev3 if L3[a]['row2_t'] >= 0); N['M3_LO3'] = '%.4f' % min(m3(a) for a in lev3 if L3[a]['row2_t'] < 0)
g = open(U + 'after3rows.out', encoding='utf-8').read()
mm2 = re.search(r'bite in row 2: (\d+) levels, \d+ lost positions; nearest to piece 1: ([\d.]+) of them, piece 2: ([\d.]+), piece 3: ([\d.]+); the farthest from its piece: ([\d.]+) squares\n\s+the smallest b lies within 2 of \(2 - sqrt\(2\)\) a at (\d+) of the (\d+) levels; of the b from the smallest up to a, ([\d.]+) have', g)
mm3 = re.search(r'bite in row 3: (\d+) levels, \d+ lost positions; nearest to piece 1: ([\d.]+) of them, piece 2: ([\d.]+), piece 3: ([\d.]+); the farthest from its piece: ([\d.]+) squares\n\s+the smallest b lies within 2 of \(2 - sqrt\(2\)\) a at (\d+) of the (\d+) levels; of the b from the smallest up to a, ([\d.]+) have', g)
assert mm2 and mm3 and mm2.group(6) == mm2.group(7) and mm3.group(6) == mm3.group(7) and mm3.group(8) == '1.0000' and int(mm2.group(1)) + int(mm3.group(1)) == 100
N['GEO_WITHIN2'] = re.search(r'([\d.]+) of 100 lie within 2 squares of their piece', g).group(1); dq = [L[a]['row2_t'] - (4379 * a) // 10000 for a in lev if row(a) == 2]; N['CUT_T_BELOW'] = str(-min(dq)); N['CUT_T_ABOVE'] = str(max(dq)); assert min(dq) < 0 < max(dq)
N['GEO_LO'] = '49,901'; N['GEO_HI'] = '50,000'; N['GEO_FAR'] = '%d' % math.ceil(max(float(mm2.group(5)), float(mm3.group(5)))); N['GEO3_P1'], N['GEO3_P2'], N['GEO3_P3'] = mm3.group(2), mm3.group(3), mm3.group(4); N['GEO2_SHARE'] = mm2.group(8)
first = open(U + 'dump3-49901-50000.txt').readline().split()[0]; assert first == '49901'
# ---- the three rows of bites by stretch of 500
rows = ['| bars of | row 2: of 100 bars; mean t/a | row 3: of 100 bars; mean t/a | row 4: of 100 bars; mean t/a |', '|---|---|---|---|']; mt = {2: [], 3: [], 4: []}
for lo in range(500, TOP4, 500):
    hi = lo + 499 if lo + 500 < TOP4 else TOP4; cells = []
    for r in (2, 3, 4):
        key = 'row%d_t' % r; P = [(a, L[a][key]) for a in range(lo, hi + 1) if L[a][key] >= 0]; ta = mean([t / a for a, t in P]); mt[r].append(ta); cells.append('%.1f; %.4f' % (100 * len(P) / (hi - lo + 1), ta))
    rows.append('| %s to %s columns | %s | %s | %s |' % (num(lo), num(hi), cells[0], cells[1], cells[2]))
T['TRACKS'] = '\n'.join(rows) + '\n\n(t/a: the column left of the bite as a share of the width, averaged over the bars of the stretch whose bite lies in that row.)'
for r in (2, 3, 4):
    key = 'row%d_t' % r; P = [(L[a][key], a) for a in range(500, TOP4 + 1) if L[a][key] >= 0]; sl = score2.slope(P); c0 = mean([t for t, a in P]) - sl * mean([a for t, a in P]); res = [t - sl * a - c0 for t, a in P]; loc = []
    for lo in range(500, TOP4, 500):
        hi = lo + 499 if lo + 500 < TOP4 else TOP4; Q = [(t, a) for t, a in P if lo <= a <= hi]; s2 = score2.slope(Q); c2 = mean([t for t, a in Q]) - s2 * mean([a for t, a in Q]); loc.append(max(abs(t - s2 * a - c2) for t, a in Q))
    N['STRAY%d_UNDER' % r] = '%d' % round(-min(res)); N['STRAY%d_OVER' % r] = '%d' % round(max(res)); N['STRAY%d_LOCAL' % r] = '%d' % math.ceil(max(loc)); N['MT%d_LO' % r] = '%.4f' % min(mt[r]); N['MT%d_HI' % r] = '%.4f' % max(mt[r])
# ---- the paper's limits by thousand
rows = ['| widths | HIGH: middle d/a, c/a, b/a (means over the widths) | LOW: middle d/a, c/a, b/a | of 100 widths HIGH |', '|---|---|---|---|']; hd = []
for lo in (1001, 2001, 3001, 4001, 5001):
    high = [a for a in range(lo, lo + 1000) if row(a) != 2]; low = [a for a in range(lo, lo + 1000) if row(a) == 2]; hd.append(mean([m(a) for a in high]))
    rows.append('| %s to %s | %.4f, %.4f, %.4f | %.4f, %.4f, %.4f | %.1f |' % (num(lo), num(lo + 999), hd[-1], mean([L[a]['med_c'] / a for a in high]), mean([L[a]['med_b'] / a for a in high]), mean([m(a) for a in low]), mean([L[a]['med_c'] / a for a in low]), mean([L[a]['med_b'] / a for a in low]), 100 * len(high) / 1000))
T['LIMITS'] = '\n'.join(rows); N['HIGH_D_LIST'] = ', '.join('%.4f' % x for x in hd)
# ---- after the checker's report: its findings as run again by after2.py (worked out here once more; after2.out must be what after2.py prints)
assert subprocess.run([PY, '-I', U + 'after2.py'], capture_output=True, text=True).stdout == open(U + 'after2.out', encoding='utf-8').read(), 'after2.out is not what after2.py prints now'
MB = score2.read(U + 'minb-6000.tsv'); sd = lambda v: math.sqrt(sum((x - mean(v)) ** 2 for x in v) / (len(v) - 1))
bad = [a for a in range(4, 200) if (m(a) <= 0.21) != (row(a) == 2)]; N['RULE_BELOW_BAD'] = {10: 'ten', 12: 'twelve'}.get(len(bad), str(len(bad))); N['RULE_LAST_BAD'] = str(bad[-1]); N['RULE_FROM'] = str(bad[-1] + 1)
N['HI_LOW_AT'] = str(max((m(a), a) for a in lev if row(a) == 2)[1]); N['LO_HIGH_AT'] = str(min((m(a), a) for a in lev if row(a) != 2)[1])
ck = open(U + 'reader/check-say.txt', encoding='utf-8').read().strip().split('\n'); assert len(ck) == 2; N['CHECK_SAY'], N['CHECK_SHORT'] = ck
for line in open(U + 'reader/check-keys.txt'): k, v = line.rstrip('\n').split('\t'); N[k] = v
dd = []; oo = []
for a in range(1001, TOP4 + 1):
    if row(a) == 2:
        nb = [x for x in (a - 1, a + 1) if x in S and x <= TOP4 and row(x) != 2]
        if nb: dd.append(L[a]['med_d'] / a - S[nb[0]]['med_d_below'] / nb[0])
    elif a < TOP4 and row(a + 1) != 2: oo.append(S[a]['med_d_below'] / a - S[a + 1]['med_d_below'] / (a + 1))
N['PAIRS_N'] = num(len(dd)); N['PAIRS_MEAN'] = '%.5f' % abs(mean(dd)); N['PAIRS_SD'] = '%.5f' % sd(dd); N['PAIRS_SD_SAME'] = '%.5f' % sd(oo); assert abs(mean(dd)) < 0.0001 and sd(dd) <= sd(oo) * 1.1
mb = [MB[a]['min_b'] / a for a in lev]; N['MINB_LO'] = '%.3f' % min(mb); N['MINB_HI'] = '%.3f' % max(mb)
r2l = [a for a in lev if row(a) == 2]; N['MINB_N'] = num(len(r2l)); N['MINB_EQ'] = num(sum(1 for a in r2l if MB[a]['min_b'] == L[a]['row2_t'])); assert all(MB[a]['min_b'] <= L[a]['row2_t'] for a in r2l)
assert all(L[a]['with_d0'] == L3[a]['lost'] for a in range(1, TOP4 + 1))
ko = [a for a in lev if row(a) != 2]; N['TIE_2'] = '%.1f' % (100 * sum(1 for a in r2l if L3[a]['row2_t'] >= 0) / len(r2l)); N['TIE_O'] = '%.1f' % (100 * sum(1 for a in ko if L3[a]['row2_t'] >= 0) / len(ko))
al = 2 - math.sqrt(2); be = 1 / math.sqrt(2); dev = [abs(L3[a]['row2_t'] - al * a) for a in range(1000, TOP3 + 1) if L3[a]['row2_t'] >= 0] + [abs(L3[a]['row3_t'] - be * a) for a in range(1000, TOP3 + 1) if L3[a]['row3_t'] >= 0]
N['T3_WITHIN'] = {2: 'two', 3: 'three'}[math.ceil(max(dev))]
tt = [L[a]['row2_t'] for a in bars if row(a) == 2]; N['T2_FALLS'] = num(sum(1 for x, y in zip(tt, tt[1:]) if y < x))
m3l = [m(a) for a in lev if row(a) == 3]; m4l = [m(a) for a in lev if row(a) == 4]; N['M34_3'] = '%.5f' % mean(m3l); N['M34_4'] = '%.5f' % mean(m4l); assert abs(mean(m4l) - mean(m3l)) < 0.0002
dth = [mean([m(a) for a in range(lo, lo + 1000) if row(a) == 4]) - mean([m(a) for a in range(lo, lo + 1000) if row(a) == 3]) for lo in (1001, 2001, 3001, 4001, 5001)]; assert all(x > 0 for x in dth); N['M34_DLO'] = '%.5f' % min(dth); N['M34_DHI'] = '%.5f' % max(dth)
# ---- after the checker's second look
A2 = open(U + 'after2.out', encoding='utf-8').read()
mm = re.search(r'settings with a second row of at most (\d+): (\d+); with a bite in row 1 that already leaves a lost position \(so no width at all\): (\d+); lost at exactly one width: (\d+); neither, within 26 columns: 0', A2); N['SET_BMAX'], N['SET_N'], N['SET_NONE'], N['SET_ONE'] = mm.groups()
assert re.search(r'settings that occur at two or more widths: 0 of', A2)
ap = re.findall(r'widths (\d+) to 3000, (?:HIGH|LOW): .*?furthest apart ([\d.]+)', A2); N['LIM_APART_W1'] = max(x for w, x in ap if w == '2500'); N['LIM_APART_W2'] = max(x for w, x in ap if w == '2750')
N['HIGH_SHARE_RULE'] = re.search(r'HIGH widths among 200 to 3000 by the paper\'s rule: \d+ of \d+, ([\d.]+) of 100', A2).group(1)
mm = re.search(r'share of lost positions above the cut:\n  from ([\d.]+) to ([\d.]+) of 100', A2); N['ABOVE_SINGLE_LO'], N['ABOVE_SINGLE_HI'] = mm.groups()
mm = re.search(r'the same at the widths 200 to 1000: from ([\d.]+) to ([\d.]+) of 100', A2); N['ABOVE_EARLY_LO'], N['ABOVE_EARLY_HI'] = mm.groups()
mm = re.search(r'third rows with more than one value: (\d+) of (\d+)', A2); N['GAP_MORE'] = num(int(mm.group(1))); N['GAP_ALL'] = num(int(mm.group(2)))
mm = re.search(r'of those (\d+): by the number of values of a - b: 2 values (\d+), 3 values (\d+); furthest apart (\d+) squares; the values come round again after: (.*?) \(0 =', A2); assert mm and int(mm.group(2)) + int(mm.group(3)) == int(mm.group(1)) == int(N['GAP_MORE'].replace(',', ''))
rd_ = dict((int(x.split()[0]), int(x.split()[2])) for x in mm.group(5).split(', ')); assert sum(rd_.values()) == int(mm.group(1)) and 0 not in rd_
N['GAP_FAR'] = mm.group(4); N['GAP_ROUND'] = num(rd_.get(2, 0) + rd_.get(3, 0) + rd_.get(4, 0))
mm = re.search(r'for every third row c from 50 to 0\.49 a \((\d+) cases at 100 widths\).*?exceptions: 0\n\s+third rows from 50 to 30000 that are not the t of a row-3 bite: ([\d.]+) of them', A2); N['C3_CASES'] = num(int(mm.group(1))); N['C3_SHARE'] = mm.group(2)
CP = open(U + 'compare-paper.out', encoding='utf-8').read(); assert 'differs from mine at 0 widths' in CP and 'the two differ at 0 widths' in CP and 'the paper\'s table: 2801 widths, 200 to 3000' in CP
N['PAPER_MED_DIFF'] = {'4': 'four'}.get(re.search(r'it differs by more than a millionth at (\d+) widths', CP).group(1), re.search(r'it differs by more than a millionth at (\d+) widths', CP).group(1))
N['ROW2_FROM200'] = num(sum(1 for a in range(200, TOP4 + 1) if row(a) == 2))
# ---- the checker's last look, L1 and L2, counted again by after4.py from the files that sieve2d.c wrote (36 MB, kept beside the study)
PERD = '/home/agent2/chomp4-scratch/perd/perd'; A4 = open(U + 'after4.out', encoding='utf-8').read()
if os.path.exists(PERD + '.cnt.u32'): assert subprocess.run([PY, '-I', U + 'after4.py', PERD, U + 'levels-6000.tsv', '6000', '5001', '6000'], capture_output=True, text=True).stdout == A4, 'after4.out is not what after4.py prints now'
mm = re.search(r'the (\d+) pairs of widths a, a\+1 from 5001 to 6000; every length d under 0\.43 a', A4); N['LEN_PAIRS'] = mm.group(1)
bands = re.findall(r'(?m)^  (\d\.\d\d) to (\d\.\d\d) \| (\d+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+)$', A4); assert len(bands) == 5
rows = ['| Fourth row, as a share of the width | Of 100 cases: the same number at both widths | apart by more than a tenth | apart by more than half |', '|---|---|---|---|'] + ['| %s to %s | %s | %s | %s |' % (b[0], b[1], b[3], b[4], b[5]) for b in bands]
T['LENGTHS'] = '\n'.join(rows); same = [float(b[3]) for b in bands]; tenth = [float(b[4]) for b in bands]
N['LEN_SAME_LO'] = '%.0f' % min(same); N['LEN_SAME_HI'] = '%.0f' % max(same); N['LEN_TENTH_LO'] = '%.0f' % min(tenth); N['LEN_TENTH_HI'] = '%.0f' % max(tenth)
mm = re.search(r"left by a narrower bar's row-4 bite: (\d+) \(([\d.]+) of 100\)\n  the bound \(third row shorter than k\) holds in (\d+) of (\d+) cases", A4); assert mm.group(1) == mm.group(3) == mm.group(4)
N['LEN_SUCH_SHARE'] = mm.group(2); N['LEN_BOUND_CASES'] = num(int(mm.group(4)))
mm = re.search(r'on average: (\d+) at such a length, (\d+) at the others', A4); N['LEN_SUCH_MEAN'] = mm.group(1); N['LEN_OTHER_MEAN'] = num(int(mm.group(2)))
mm = re.search(r"fewer than 50 lost positions: (\d+) cases, of which left by a narrower bar's row-4 bite: (\d+)", A4); assert mm.group(1) == mm.group(2); N['LEN_THIN'] = num(int(mm.group(1)))
mm = re.search(r'the fourth row it leaves is from ([\d.]+) to ([\d.]+) of the bar', A4); N['R4_LEAVE_LO'], N['R4_LEAVE_HI'] = mm.groups()
mm = re.search(r'width 5990 alone: lengths under 0\.43 a: (\d+); such lengths: (\d+); lost positions for one length: (\d+) at such, (\d+) at the others; lengths with fewer than 50: (\d+), of which such: (\d+)', A4)
ll = open(U + 'reader/last-look-report.md', encoding='utf-8').read()
# the checker's own figures for the width 5,990, read out of its report, must be these
assert '%s of the %s lengths under 0.43a' % (mm.group(2), num(int(mm.group(1)))) in ll and 'They hold %s lost positions on average against %s at the others' % (mm.group(3), num(int(mm.group(4)))) in ll and 'All %s thin lengths are among them' % mm.group(5) in ll and mm.group(5) == mm.group(6)
N['LEN_5990'] = '%s of %s lengths, %s and %s lost positions on average, %s thin lengths' % (mm.group(2), num(int(mm.group(1))), mm.group(3), num(int(mm.group(4))), mm.group(5))
mm = re.search(r"the shortest second row among a width's lost positions: from ([\d.]+) to ([\d.]+) of the width at these 100 widths", A2); N['GEO_MINB_LO'], N['GEO_MINB_HI'] = mm.groups(); assert '%.3f' % float(mm.group(1)) == '%.3f' % float(mm.group(2)) == '0.586'
N['GEO_MINB'] = '%.3f' % float(N['GEO_MINB_LO'])
N['PAIRS_REST'] = num(sum(1 for a in range(1001, TOP4 + 1) if row(a) == 2) - int(N['PAIRS_N'].replace(',', '')))
# ---- five rows: a side look, said on the board before the count; the scorer's print-out and the table of widths
F5 = open(U + 'five/five-score-250.out', encoding='utf-8').read()
mm = re.search(r'five rows, widths 1 to (\d+); scored on the widths (\d+) to (\d+)', F5); N['FIVE_TOP'] = mm.group(1); N['FIVE_LO'] = mm.group(2)
mm = re.search(r"an empty fifth row are not the four-row table's number: 0; bars of 5 columns and more with other than one winning first bite: 0", F5); assert mm
mm = re.search(r'1\. .*?row 2 \((\d+)\): ([\d.]+) to ([\d.]+); the other widths \((\d+)\): ([\d.]+) to ([\d.]+); HELD', F5); N['F5_N2'], N['F5_LOW_LO'], N['F5_LOW_HI'], N['F5_NO'], N['F5_HIGH_LO'], N['F5_HIGH_HI'] = mm.groups()
mm = re.search(r'2\. the lengths t that row-2 bites leave: (\d+) bars, lengths twice: 0; every length from 1 to (\d+) is there \(the longest found: (\d+)\); HELD\n   \(the cap: at (\d+) of (\d+) widths', F5); assert mm.group(4) == mm.group(5); N['F5_T_FULL'] = mm.group(2); N['F5_CAP_N'] = mm.group(4)
mm = re.search(r"3\. row 2's t is on average ([\d.]+) of the width; at the other widths the share of lost positions with a fifth row above that: ([\d.]+) of 100 on average \(from ([\d.]+) to ([\d.]+)\); HELD", F5); N['F5_T'] = '%.3f' % float(mm.group(1)); N['F5_ABOVE'], N['F5_ABOVE_LO'], N['F5_ABOVE_HI'] = mm.group(2), mm.group(3), mm.group(4)
assert len(re.findall(r'(?m)^[123]\. .*HELD', F5)) == 3 and 'FAILED' not in F5
f5 = [l.split('\t') for l in open(U + 'five/five-250.tsv', encoding='utf-8').read().split('\n')[1:] if l]; N['F5_TOTAL'] = num(sum(int(x[1]) for x in f5)); assert len(f5) == int(N['FIVE_TOP'])
mm = re.search(r'first bites by row, widths \d+ to \d+: row 2: (\d+), row 3: (\d+), row 4: (\d+), row 5: (\d+)', F5); N['F5_ROWS'] = 'row 2: %s, row 3: %s, row 4: %s, row 5: %s' % mm.groups()
g5 = re.findall(r'widths with the bite in row (\d) \((\d+)\): middle from ([\d.]+) to ([\d.]+), mean ([\d.]+)', F5); assert len(g5) == 3; N['F5_MEANS345'] = ', '.join(x[4] for x in g5)
N['SL_HELD'] = re.search(r'\| Figures recomputed from my own tables, same formats \| (\d+) \|', open(U + 'reader/second-look-report.md', encoding='utf-8').read()).group(1)
ps = open(U + 'reader/pairs-say.txt', encoding='utf-8').read().strip().split('\n'); assert len(ps) == 2; N['PAIRS_SAY'], N['PAIRS_SHORT'] = ps
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
print('numbers.json: %d figures, %d tables' % (len(N), len(T)))
