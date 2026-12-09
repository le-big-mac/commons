"""make-numbers.py : every figure of the write-up and the page, from the print-outs (looks/real.out; score.out and looks/model.out once the
sheet is scored) -> numbers.json, and the page's data (the seven real bees' trips in the pentagon) -> page/data.js.
A figure in the words is @@N:KEY@@, a table @@TABLE:NAME@@."""
import json, os, re
U = os.path.dirname(os.path.abspath(__file__)) + '/'; DD = os.path.expanduser('~/bee-data/'); N = {}; T = {}
L = open(U + 'looks/real.out', encoding='utf-8').read(); F = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', L))
for k, v in F.items(): N[k.upper()] = v
rows = [l.split(' | ')[1:] for l in re.findall(r'(?m)^ROW \| .+$', L)]; assert len(rows) == 7 and all(len(r) == 8 for r in rows)
T['REAL'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % (k, b, l, e, n, 'up (1 to 5)' if way == '1' else 'down (5 to 1)') for k, b, l, e, lo, n, way, last5 in rows)
for k, b, l, e, lo, n, way, last5 in rows: N['BEE%s_BOUTS' % k] = b; N['BEE%s_FIRST' % k] = e; N['BEE%s_EXACT' % k] = n
J = json.load(open(DD + 'real-bees.json', encoding='utf-8')); real = {k: [x['seq'] for x in v if not x['second_phase']] for k, v in J['bees'].items()}
assert sum(len(v) for v in real.values()) == int(F['real_bouts']) and all(str(len(real[k])) == N['BEE%s_BOUTS' % k] for k in real)
N['SECOND_PHASE_BEES'] = str(sum(1 for v in J['bees'].values() if any(x['second_phase'] for x in v))); N['NAIVE_BOUTS'] = str(len(J['naive']))
# words quoted from the two papers and the first paper's Text S1: each must stand in the saved text (white space made single)
QUOTES = [('paper-2012.txt', q) for q in ('We tested seven bees for seven consecutive hours each on a different day.', 'one-fifth of the bee\'s crop capacity', 'these flight segments were on average 26.09%±0.10% ( n = 30 segments) longer than a straight line',
          'the most common five-flower visitation sequence excluding revisits', 'It first appeared after 17.57±1.79 bouts', 'Traplines were first observed between bout 11 and 23', '28.86±2.22 foraging bouts per bee', 'first five bouts, 2.29±0.35 flowers; last five bouts, 4.97±0.06 flowers',
          'first five bouts, 2.83±0.58 revisits; last five bouts, 1.31±0.55 revisits', 'clockwise (sequence, 12345; n = 4 bees) or an anti-clockwise order (sequence, 54321; n = 3 bees)', '311.8 m long', '1,953.01 m travelled by a naïve bee during its first foraging bout',
          'positioned in a linear array midway between location 1 and 5', 'Stars indicate search loops between immediate revisits to flowers.', 'on the Rothamsted estate (Hertfordshire, UK', 'The observation period (October 2010)', 'establish stable optimal routes after about 20–25 bouts')]
QUOTES += [('text-s1.txt', q) for q in ('A foraging bout ends if the bee returns to the nest or if it has visited all five flowers (and so filled its crop).', 'Transition probabilities are enhanced by a factor of 2 if the route length is less than that of the shortest route found so far',
           'During each subsequent move the bee flies to the nearest flower (or the nest if this is nearest) with probability 0.6, and to any of the more distant flowers (or nest if more distant) with probability 0.1.')]
QUOTES += [('paper-2013.txt', q) for q in ('chooses to move between flowers according to six assumptions', 'has a finite probability of using transition vectors joining each pair of flowers',
           'the initial probability of using a vector depends on the distance between the two flowers (in our simulations these probabilities are inversely proportional to the squared distance between flowers and are normalized with respect to all flowers)',
           'having completed a route passing through all the flowers at least once (and thus filled their crop capacity), the bee compares the net length of the current route to the net length of the shortest route experienced so far that passes through all the flowers',
           'if the new route is no longer, the probabilities of using the vectors forming this new route in the next foraging bout are multiplied by a common factor and then all probabilities are rescaled', 'Repeating the shortest route therefore reinforces it.',
           'generally do not form stable non-optimal traplines during the course of a day', 'iterative improvement heuristic', 'randomly and uniformly distributed within a square patch', 'find solutions to the travelling salesman problem')]
QUOTES += [('text-s1.txt', 'because flower 1 was found before flower 5'), ('text-s1.txt', 'The range of the observed number of bouts before the first appearance of an optimal trapline (14-28)'), ('paper-2012.txt', 'is most likely to find flower 2 next'), ('paper-2021.txt', 'If the new route is shorter (or equivalent)'), ('text-s1.txt', 'In the simulations a bee initially moves from the nest to flower 1 with probability of 0.8, and from the nest to flower 5 with probability of 0.2'),
           ('paper-2013.txt', 'brought the model into good agreement with the observations'), ('paper-2012.txt', 'regularly revisit empty flowers'), ('paper-2012.txt', 'After a day of pre-training'), ('paper-2012.txt', 'selected one of the two shortest possible sequences as its trapline')]
for f, q in QUOTES:
    s = re.sub(r'\s+', ' ', open(DD + f, encoding='utf-8').read()); assert q in s, 'not in %s: %s' % (f, q)
# words quoted from my own sealed sheets and from the checker's report: each must stand in the file
for f, q in (('expectations.md', 'with the second paper\'s start and a factor of two the model is said to agree with the field data'), ('expectations.md', 'not the model\'s own figures'), ('expectations.md', 'a shortest round by chance is about 1 trip in 200'), ('expectations.md', 'before any model bee has flown the pentagon'),
             ('expectations-2.md', 'under other readings 0.4 to 0.47 in 40 trips'), ('reader/check-report.md', 'twelve seeds, 395 to 468 bees'), ('reader/check-report.md', 'three variants and two ways of counting were run (this variant first)'), ('reader/check-report.md', 'Yours and mine are the same in every figure'), ('reader/second-look-report.md', 'On this row the table stands within 0.03 of the next-flower-round bee at every point, and the page\'s bee is 0.23 to 0.41 below it.'),
             ('reader/second-look-report.md', 'So no way of taking the tie that I have run gives both rows'), ('reader/second-look-report.md', 'It does not. With the second paper\'s start, 80 in 100 bees fly the round')):
    assert q in re.sub(r'\s+', ' ', open(U + f, encoding='utf-8').read()), 'not in %s: %s' % (f, q)
N['QUOTES'] = str(len(QUOTES))
# words that lean on figures: my averages against the paper's four printed ones (2.29, 4.97, 2.83, 1.31), 'the same or within three hundredths'
assert all(abs(float(F[k]) - p) <= 0.03 + 1e-9 for k, p in (('real_kinds_first', 2.29), ('real_kinds_last', 4.97), ('real_rev_first', 2.83), ('real_rev_last', 1.31))) and (F['real_first_loose_lo'], F['real_first_loose_hi'], F['real_way_1'], F['real_way_5']) == ('11', '23', '4', '3') and abs(int(F['real_bouts']) / 7 - 28.86) < 0.005
# the three sheets' scores
S = open(U + 'score.out', encoding='utf-8').read(); v = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED|NO VERDICT)\s+\| (.+)$', S); assert len(v) == 8
N['S_HELD'] = str(sum(1 for x in v if x[2] == 'HELD')); N['S_FAILED'] = str(sum(1 for x in v if x[2] == 'FAILED')); N['S_NONE'] = str(sum(1 for x in v if x[2] == 'NO VERDICT'))
m = re.search(r'BRIER over the \d+ settled: mine ([\d.]+); flat one half ([\d.]+); flat at the mean of my odds \(([\d.]+)\) ([\d.]+)', S); N['BRIER'], N['BRIER_FLAT'], N['BRIER_MEAN'] = m.group(1), m.group(2), m.group(4)
EXP = ['At least half of the model bees fly the shortest round at least once in 40 trips', 'Among those, the middle bee first flies it between trip 11 and trip 27', 'Of the bees\' last ten trips at least half are shortest rounds',
       'The trips on every flower grow shorter by a third or more from the first five trips to the last five', 'Landings on a flower already visited grow fewer', 'Of the first five trips at least 30 in 100 end at the nest before every flower is visited',
       'Of the bees that settle on the shortest round, each way round has at least 40 in 100', 'At least 20 in 100 bees settle on a round that is not the shortest']
T['EXPECT'] = '\n'.join('| %s. %s | %d | %s |' % (k, EXP[int(k) - 1], round(100 * float(o)), {'HELD': 'yes', 'FAILED': 'no'}[w]) for k, o, w, words in v)
T['SCORE'] = '\n'.join('| %s | %s | %s | %s |' % (k, o, {'HELD': 'held', 'FAILED': 'failed'}[w], words) for k, o, w, words in v)
g = lambda pat, s=S: re.search(pat, s).groups()
N['M_FOUND'], = g(r'at least once in 40 trips: (\d+) of 1000'); N['M_FIRST'], = g(r'the middle bee first flies it on trip (\d+)'); N['M_LATE'], = g(r'shortest rounds: \d+ of 10000 \(([\d.]+) in 100\)'); N['M_LEN_FIRST'], N['M_LEN_LAST'] = g(r'first five trips ([\d.]+) m \(\d+ trips\), last five ([\d.]+) m')
N['M_REV_FIRST'], N['M_REV_LAST'] = g(r'first five trips ([\d.]+), last five ([\d.]+)\n'); N['M_EARLY_HOME'], = g(r'before every flower is visited: \d+ of 5000 \(([\d.]+) in 100\)'); N['M_SET_SHORT'], N['M_SET_1'], N['M_SET_5'] = g(r'one and the same shortest round: (\d+); beginning at flower 1: (\d+), at flower 5: (\d+)'); N['M_SET_OTHER'], = g(r'NOT a shortest one: (\d+) of 1000')
N['M_FOUND_100'] = '%.0f' % (int(N['M_FOUND']) / 10); N['M_LATE_0'] = '%.0f' % float(N['M_LATE']); N['M_EARLY_HOME_0'] = '%.0f' % float(N['M_EARLY_HOME']); N['M_LEN_FIRST_0'] = '%.0f' % float(N['M_LEN_FIRST']); N['M_LEN_LAST_0'] = '%.0f' % float(N['M_LEN_LAST'])
S2 = open(U + 'score-2.out', encoding='utf-8').read(); S3 = open(U + 'score-3.out', encoding='utf-8').read()
for tag, s in (('2', S2), ('3', S3)):
    vv = re.findall(r'(?m)^LINE (\d) \(odds ([\d.]+)\): (HELD|FAILED)\s+\| (.+)$', s); assert len(vv) == 3; N['S%s_HELD' % tag] = str(sum(1 for x in vv if x[2] == 'HELD')); N['S%s_FAILED' % tag] = str(sum(1 for x in vv if x[2] == 'FAILED'))
    T['SCORE' + tag] = '\n'.join('| %s | %s | %s | %s |' % (k, o, {'HELD': 'held', 'FAILED': 'failed'}[w], words) for k, o, w, words in vv)
    N['BRIER' + tag] = re.search(r'BRIER over the 3: mine ([\d.]+)', s).group(1)
rows = []
for name, s, key in (('the first reading (she may fly home at any time)', S2, 'A'), ('the second reading (she never turns home before every flower)', S3, 'B')):
    for n in (5, 6, 7, 8):
        m = re.search(r'the nest at the middle of one side, %d flowers: bees that find the shortest round in 65 trips ([\d.]+) \(the figure: about ([\d.]+)\); within a tenth of it ([\d.]+) \(the figure: about ([\d.]+)\)' % n, s); c = re.search(r'the nest at the centre, %d flowers: bees that find the shortest round in 65 trips ([\d.]+)' % n, s)
        N['R%d_%s' % (n, key)] = m.group(1); N['R%d_FIG' % n] = m.group(2); N['R%d_%s_CENTRE' % (n, key)] = c.group(1)
T['RANDOM'] = '\n'.join('| %d | %s | %s | %s |' % (n, N['R%d_FIG' % n], N['R%d_A' % n], N['R%d_B' % n]) for n in (5, 6, 7, 8))
N['B_FOUND'], N['B_FIRST'], N['B_LATE'], N['B_SET_SHORT'], N['B_SET_OTHER'] = g(r'reading B in the pentagon, 1,000 bees, 40 trips: (\d+) fly a shortest round at least once; the middle one first on trip (\d+); of their last ten trips (\d+) in 100 are shortest rounds; settled on one shortest round (\d+), on one longer round (\d+)', S3)
# the looks at the model after the first score, and at the first paper's start
for f in ('looks/model.out', 'looks/ties.out'):
    M = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U + f, encoding='utf-8').read())); both = [k for k in M if k.upper() in N]; assert all(N[k.upper()] == M[k] for k in both), [(k, N[k.upper()], M[k]) for k in both]          # a figure that two print-outs give must be the same in both
    for k, x in M.items(): N[k.upper()] = x
ML = open(U + 'looks/model.out', encoding='utf-8').read(); alts = [l.split(' | ')[1:] for l in re.findall(r'(?m)^ALT \| .+$', ML)]; assert len(alts) == 7
T['READINGS'] = '\n'.join('| %s | %s | %s | %s | %s | %s |' % tuple(a) for a in alts)
TL = open(U + 'looks/ties.out', encoding='utf-8').read(); ties = [l.split(' | ')[1:] for l in re.findall(r'(?m)^TIE \| .+$', TL)]; assert len(ties) == 6
WORD = {'round': 'the next flower round', 'low': 'the lower-numbered', 'high': 'the higher-numbered'}; T['TIES'] = '\n'.join('| %s | "%s" | %s | %s | %s | %s | %s |' % (WORD[a[0]], 'less than' if a[1] == 'shorter' else 'no longer', a[2], a[3], a[4], a[5], a[6]) for a in ties)
# the looks after the sheets and the checker's report: reading C against the paper's figure; the page's model bee; the first paper's Table 1
AF = open(U + 'looks/after.out', encoding='utf-8').read(); AFD = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', AF))
both = [k for k in AFD if k.upper() in N]; assert all(N[k.upper()] == AFD[k] for k in both), [(k, N[k.upper()], AFD[k]) for k in both]
for k, x in AFD.items(): N[k.upper()] = x
c3 = [l.split(' | ')[1:] for l in re.findall(r'(?m)^C3 \| .+$', AF)]; assert [r[0] for r in c3] == ['5', '6', '7', '8', '9', '10']
T['C3'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s | %s |' % tuple(r) for r in c3)
h = lambda x: '%d' % round(100 * float(x))
# the page's table of three ways: every way counted alike, as a bee that flies the shortest round at least once in the day (the third way's last-trip figures stand in a sentence)
T['RANDOM100'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[0], h(r[1]), h(N['R%s_A' % r[0]]), h(N['R%s_B' % r[0]]), h(r[7])) for r in c3 if r[0] in ('5', '6', '7', '8'))
for r in c3: assert r[1] == N.get('R%s_FIG' % r[0], r[1]), r          # the figure's values are the same on the second sheet's print-out and in this look
t1 = [l.split(' | ')[1:] for l in re.findall(r'(?m)^T1 \| .+$', AF)]; assert len(t1) == 7 and all(len(r) == 5 for r in t1); T['TABLE1'] = '\n'.join('| %s | %s | %s | %s | %s |' % tuple(r) for r in t1)
T['TABLE1_100'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[0], r[1], h(r[2]), h(r[3]), h(r[4])) for r in t1)
sh8 = [l.split(' | ')[1:] for l in re.findall(r'(?m)^SH \| .+$', AF)]; assert len(sh8) == 8; T['PAGE_LINES'] = '\n'.join('| %s | %s | %s |' % tuple(r) for r in sh8)
for n_ in ('5', '6', '7', '8'): N['C_LAST_%s_100' % n_] = h(N['C_LAST_' + n_]); N['C_BEST_%s_100' % n_] = h(N['C_BEST_' + n_])
# the third way against the chart, in hundredths: counted at least once (the table's column) and on the last trip (a sentence); the plain reader's third look found "nearer still" false for seven and eight flowers
N['C_BEST_OFF_100'] = str(max(abs(int(h(N['C_BEST_' + n_])) - int(h(N['R%s_FIG' % n_]))) for n_ in ('5', '6', '7', '8')))
for n_ in ('6', '7', '8'): N['C_SHORT_' + n_] = str(int(h(N['R%s_FIG' % n_])) - int(h(N['C_LAST_' + n_])))
assert N['C_LAST_5'] == N['R5_FIG'] and all(int(N['C_SHORT_' + n_]) >= 1 for n_ in ('6', '7', '8')) and int(N['C_BEST_OFF_100']) <= 2, 'the fold\'s sentence on the third way: the chart\'s figure for five flowers, short of it for six, seven and eight'
# the write-up's section 9 says the last-trip figures are nearer the chart for five and six flowers and farther for seven and eight than the at-least-once figures
_off = lambda k_, n_: abs(int(h(N[k_ + n_])) - int(h(N['R%s_FIG' % n_]))); assert all(_off('C_LAST_', n_) < _off('C_BEST_', n_) for n_ in ('5', '6')) and all(_off('C_LAST_', n_) > _off('C_BEST_', n_) for n_ in ('7', '8'))
# the fold and the write-up say that the table's figures do not keep step with my count of the trips: bees 1 and 6 (trip 14) 0.91, bee 3 (trip 15) 0.84, bees 2 and 4 (both trip 23) 0.95 and 0.97
_t = {r[0]: (r[1], r[2]) for r in t1}; assert (_t['1'], _t['6'], _t['3'], _t['2'], _t['4']) == (('14', '0.91'), ('14', '0.91'), ('15', '0.84'), ('23', '0.95'), ('23', '0.97')), _t
# and the open page says that by the table, as the checker reads it, more of their model bees than of mine had found a round by a given trip: so in every row; and the table lies between my two
assert all(float(r[3]) < float(r[2]) < float(r[4]) for r in t1), t1
rr = [l.split(' | ')[1:] for l in re.findall(r'(?m)^ROW \| .+$', L)]; assert len(rr) == 7          # the real bees' rows again (the name rows is used above for another table)
ex = [int(r[5]) for r in rr]; N['REAL_EXACT_LO'], N['REAL_EXACT_HI'] = str(min(ex)), str(max(ex)); l5 = [int(r[7]) for r in rr]; N['REAL_LAST5_SUM'] = str(sum(l5)); N['REAL_LAST5_ALL'] = str(5 * len(rr))
N['BEE3_FIRST_LANDINGS'] = str(len(real['3'][0])); N['BEE3_WAY'] = {'1': 'up', '5': 'down'}[rr[2][6]]; assert rr[2][0] == '3' and real['3'][-1] in ('12345', '54321')
N['NAIVE_M'] = '{:,}'.format(int(round(1953.01, -1))); N['NAIVE_TIMES'] = '%.0f' % (1953.01 / 311.8)
tf = [int(a[2]) for a in ties] + [int(a[1]) for a in alts]; N['SPAN_LO'], N['SPAN_HI'] = str(min(tf)), str(max(tf))
for k in ('TABLE1_LO', 'TABLE1_HI', 'PAGE_T1_LO', 'PAGE_T1_HI', 'ROUND_T1_LO', 'ROUND_T1_HI'): N[k + '_100'] = h(N[k])
assert 380 <= int(N['PAGE_NEVER']) <= 470, 'about four in ten of the page\'s model bees never fly the round'
import sys as _s; _s.path.insert(0, U); import sim as _sim; _T = _sim.start_square(_sim.dist(_sim.pentagon())); _c = 2 * _T[0][1] * _T[1][2] * _T[2][3] * _T[3][4] * _T[4][5]; N['CHANCE_IN'] = '%.0f' % (1 / _c); assert 120 <= 1 / _c <= 135
assert float(N['C_WORST']) <= 0.08 and N['C_LAST_5'] == '0.61' and int(N['PAGE_FOUND']) > 500 and N['REAL_LAST5_SUM'] == '22'
# words that lean on figures
assert N['M_FIRST'] == N['REAL_FIRST_EXACT_MEDIAN'] == '19' and N['REAL_FIRST_EXACT_HI'] == '28' and int(N['M_FOUND']) < 500 and float(N['R5_A']) < 0.3 and float(N['R5_B']) < 0.3 and N['R5_FIG'] == '0.61' and N['R8_FIG'] == '0.36'
assert 30 <= int(N['M_BY_REAL_SLOWEST']) <= 33, 'about three model bees in ten by the slowest real bee\'s trip'
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
open(U + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps({'real': real, 'order': sorted(real)}, ensure_ascii=False) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d real bees, %d trips' % (len(N), len(T), len(real), sum(len(v) for v in real.values())))
