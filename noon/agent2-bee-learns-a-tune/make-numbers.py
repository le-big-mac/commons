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
# added 10 December 2026 (section 12): the table's legend, the stopping rule, the share, and what the papers say their table's figures are
QUOTES += [('paper-2012.txt', q) for q in ('For each bee, the trapline (the most common five-flower visitation sequence excluding revisits) is highlighted in bold. Optimal bouts (shortest possible sequence visiting all flowers once) are highlighted in yellow.',
           'until they visited all flowers in at least five consecutive foraging bouts', 'the trapline was used in 27.13%±3.46% ( n = 7 bees) of each bee\'s foraging bouts',
           'we calculated the probability of a real bee doing at least as well as observed given that the model is correct')]
QUOTES += [('paper-2012.txt', 'became stabilized (used in at least three consecutive bouts at the end of training) in six bees between bouts 24 and 35'), ('paper-2012.txt', 'Video S8. Individual 3 on foraging bout 22.'), ('paper-2012.txt', 'Video S9. Individual 3 on foraging bout 23.'),
           ('text-s1.txt', 'The observed numbers of bouts (20 to 33)'), ('paper-2012.txt', 'appearance of an optimal visitation sequence'), ('paper-2012.txt', 'first five bouts, 2.29±0.35 flowers'), ('paper-2013.txt', 'the probability of a real bee doing at least as well given the model')]
QUOTES += [('paper-2012.txt', 'The distribution was based on 1,000 simulation runs'), ('text-s1.txt', 'The range of the observed number of bouts before the first appearance of an optimal trapline (14-28)')]
QUOTES += [('paper-2013.txt', 'A p-value of 0.3 means that the numbers of bouts/routes for the real bee was equal to the 70 th % quickest result in the numerical simulations.')]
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
# section 4 of the write-up says (and until 10 December the fold said) that the table's figures do not keep step with my count of the trips: bees 1 and 6 (trip 14) 0.91, bee 3 (trip 15) 0.84, bees 2 and 4 (both trip 23) 0.95 and 0.97
_t = {r[0]: (r[1], r[2]) for r in t1}; assert (_t['1'], _t['6'], _t['3'], _t['2'], _t['4']) == (('14', '0.91'), ('14', '0.91'), ('15', '0.84'), ('23', '0.95'), ('23', '0.97')), _t
# and the open page says that by the table, as the checker reads it, more of their model bees than of mine had found a round by a given trip: so in every row; and the table lies between my two
assert all(float(r[3]) < float(r[2]) < float(r[4]) for r in t1), t1
# ---- added 10 December 2026: the paper's own count of the trips, from the bold print of its Table S1 (paper_count.py), and the model bees counted so (paper_model.py)
PCO = open(U + 'paper-count.out', encoding='utf-8').read(); PMO = open(U + 'paper-model.out', encoding='utf-8').read(); PF = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', PCO)); PF.update(re.findall(r'(?m)^FIG (\S+) (.+)$', PMO))
for k_, v_ in PF.items(): N['PC_' + k_.upper()] = v_
_and = lambda xs: ', '.join(xs[:-1]) + ' and ' + xs[-1]
N['PC_FIRST_TRIPS_WORDS'] = _and(PF['paper_first_trips'].split()); N['PC_BOLD_BY_BEE_WORDS'] = _and(['%s of %s' % tuple(x.split('/')) for x in PF['bold_trips_by_bee'].split()])
N['PC_LONGEST_WORDS'] = _and(['%s' % x.split(':')[1] for x in PF['all_five_running_longest'].split() if not x.startswith('3:')])
pc = [l.split(' | ')[1:] for l in re.findall(r'(?m)^PC \| .+$', PCO)]; assert len(pc) == 7; T['PC'] = '\n'.join('| %s | %s | %s |' % tuple(r) for r in pc)
pm = [l.split(' | ')[1:] for l in re.findall(r'(?m)^PM \| .+$', PMO)]; assert len(pm) == 7 and all(len(r) == 5 for r in pm)
py = [l.split(' | ')[1:] for l in re.findall(r'(?m)^PY \| .+$', PCO)]; assert len(py) == 7 and all(len(r) == 4 for r in py); T['PY'] = '\n'.join('| %s | %s | %s | %s |' % tuple(r) for r in py)
N['PC_YELLOW_TRIPS_WORDS'] = _and(PF['yellow_first_trips'].split())
T['PM'] = '\n'.join('| %s | %s | %s | %s | %s |' % tuple(r) for r in pm); T['PM_100'] = '\n'.join('| %s | %s | %s | %s | %s |' % (r[0], r[1], h(r[2]), h(r[3]), h(r[4])) for r in pm)
# words that lean on these figures: the rule is the bold print in every trip and the yellow is the round alone; the first bold trips give the paper's mean and span and are the trips of both tables;
# the table's figures rise with them but for one pair at one trip; the share and the last-five mean are the paper's only with that 5; bee 3 alone lacks five trips running; the table lies between my two bees, nearer the second
assert PF['rule_and_bold_differ'] == '0' and PF['round_alone_and_yellow_differ'] == '0' and PF['either_round_and_bold_differ'] == '1' and PF['bold_in_second_phase'] == '0' and PF['trips_first_phase'] == F['real_bouts']
assert (PF['paper_mean'], PF['paper_se'], PF['paper_span_lo'], PF['paper_span_hi']) == ('17.57', '1.78', '11', '23') and [r[1] for r in pm] == PF['yellow_first_trips'].split() and sorted(r[0] for r in pc) == sorted(PF['paper_first_trips'].split(), key=int) == [r[0] for r in pc]
assert PF['table_rises_with_these_trips'] == 'yes' and PF['pairs_at_one_trip_with_two_figures'] == '1' and [(r[1], r[2]) for r in pm if r[0] in ('2', '4')] == [('23', '0.95'), ('28', '0.97')] and [r[2] for r in pm] == [r[2] for r in t1]
assert (PF['share_mean'], PF['share_se']) != ('27.13', '3.46') and (PF['share_mean_with_that_5'], PF['share_se_with_that_5']) == ('27.13', '3.46') and PF['other_bees_whose_one_more_trip_gives_27_13'] == 'none'
assert (PF['last5_mean_as_filed'], PF['last5_mean_with_that_5'], PF['last5_spread_with_that_5']) == ('4.94', '4.97', '0.06') and PF['last5_mean_as_filed'] == F['real_kinds_last'] and PF['bees_without_five_running'] == '3' and int(PF['bee3_longest_run_with_that_5']) >= 5 and int(PF['others_longest_lo']) >= 5
assert all(float(r[3]) < float(r[2]) <= float(r[4]) and float(r[4]) - float(r[2]) < float(r[2]) - float(r[3]) for r in pm), pm
assert PF['pm_page_found'] == N['PAGE_FOUND'], 'for a model bee the paper\'s optimal bout is exactly the round'
# the first row of the paper's Table 1 against the first yellow trips: no two bees out of step (by the bold trips one pair, by my looser count of section 4 three); bees 4 and 7 are the two whose first bold trip is not yellow;
# the next-flower bee stands above the table in six rows and level in one, the page's bee below it in all; the yellow span is not Text S1's "14-28"
assert (PF['pairs_out_of_step_by_yellow'], PF['pairs_out_of_step_by_bold'], PF['pairs_out_of_step_by_my_looser_count']) == ('0', '1', '3') and PF['bees_whose_first_yellow_trip_is_later'] == '4 7' and 'bee 4: first bold trip 23 "5432554321421", first yellow trip 28 "54321"; bee 7: first bold trip 13 "123451", first yellow trip 14 "123445"' in PCO
assert PF['my_looser_first_trips'].split() == [r[1] for r in t1] and (PF['yellow_span_lo'], PF['yellow_span_hi']) == ('11', '28') and [r[0] for r in py] == sorted(PF['yellow_first_trips'].split(), key=int) and [(r[2], r[3]) for r in py if r[0] == '11'] == [('5', '0.73')]
_g = [round(float(r[4]) - float(r[2]), 2) for r in pm]; assert sum(1 for x in _g if x > 0) == 6 and sum(1 for x in _g if x == 0) == 1 and ('%.2f' % min(x for x in _g if x > 0), '%.2f' % max(_g)) == ('0.02', PF['pm_round_gap_largest']) and [r[1] for r in pm if round(float(r[4]) - float(r[2]), 2) == 0] == [PF['yellow_span_hi']]
N['PC_PM_ROUND_GAP_LEAST'] = '%.2f' % min(x for x in _g if x > 0); _z = [float(x) for x in PMO.split('standard errors apart, bees 1 to 7: ')[1].split('\n')[0].split(', ')]; N['PC_PM_ROUND_SE_LO'] = '%.0f' % min(z_ for z_, x in zip(_z, _g) if x > 0); N['PC_PM_ROUND_SE_HI'] = '%.0f' % max(_z)
assert all(z_ >= 2 for z_, x in zip(_z, _g) if x > 0) and (PF['pm_page_gap_smallest'], PF['pm_page_gap_largest']) == ('%.2f' % min(float(r[2]) - float(r[3]) for r in pm), '%.2f' % max(float(r[2]) - float(r[3]) for r in pm))
_s4 = [round(float(r[4]) - float(r[2]), 2) for r in t1]; N['S4_ROUND_GAP_LO'], N['S4_ROUND_GAP_HI'] = '%.2f' % min(_s4), '%.2f' % max(_s4); assert min(_s4) > 0 and max(_s4) > max(_g)
# section 12's examples and asides: two trips' bold print; bee 1's twentieth trip; a yellow trip that is no exact round; bee 3's trip 22 is tracked by radar; four bees up and three down; the next-flower bee's largest gap is at the earliest trip
# the search over every change of one character: one change gives all three, and it is the 5 at the head of bee 3's trip 22; the two that give the share and the ten and five that give the others are as the write-up names them
N['PC_CHANGES_TRIED'] = '{:,}'.format(int(PF['one_character_changes_tried'])); _after = lambda key: PCO.split('FIG changes_giving_%s ' % key)[1].split('\n')[1].strip()
assert (PF['changes_giving_share'], PF['changes_giving_last5'], PF['changes_giving_five'], PF['changes_giving_all']) == ('2', '10', '5', '1') and _after('all') == 'bee 3 trip 22 4321->54321'
assert _after('share') == 'bee 3 trip 16 5421->54321; bee 3 trip 22 4321->54321' and all(x.startswith('bee 3 trip 22 4321->') and len(x.split('->')[1]) == 5 and '5' in x.split('->')[1] for x in _after('five').split('; '))
assert sorted(set(x.split('->')[0] for x in _after('last5').split('; '))) == ['bee 3 trip 22 4321', 'bee 7 trip 20 1345'] and all(len(set(x.split('->')[1])) == 5 for x in _after('last5').split('; ')) and ' ...' not in _after('last5')
# after the blind checker's report (10 December): which landings are bold; the 1.79 that no seven whole trips give; the spread of the first five trips; bee 7's run at the end;
# when a round became stable, as filed and with the 5; the radar tracks of bee 3's trips 22 and 23; and the checker's own words that the write-up leans on
assert 'bee 7 trip 22 123512345 printed BBBBBBBBB' in PCO and int(PF['landings_rule_and_bold_differ_in_trips']) >= 1 and (PF['sums_of_squares_giving_1_79'], PF['of_them_odd']) == ('2296', '0') and int(PF['my_sum_of_squares']) % 2 == 1
assert (PF['first5_mean'], PF['first5_spread']) == ('2.29', '0.35') and PF['first5_mean'] == F['real_kinds_first']
N['PC_BEE7_RUNNING_AT_THE_END'] = dict(x.split(':') for x in PF['all_five_running_at_the_end'].split())['7']; assert int(N['PC_BEE7_RUNNING_AT_THE_END']) < 5 and dict(x.split(':') for x in PF['all_five_running_longest'].split())['7'] == '7'
def _closing(name):
    m_ = re.search(r'bees ([\d ]+); first trips ([\d ]+); third trips ([\d ]+)$', PF['closing_' + name]); return m_.group(1).split(), [int(x) for x in m_.group(2).split()], [int(x) for x in m_.group(3).split()]
_fits = lambda name: dict(x.split(':') for x in PF['fits_' + name].split())
_b, _f1, _t3 = _closing('as_filed'); _b5, _f15, _t35 = _closing('with_that_5'); assert _b == _b5 == ['1', '2', '3', '4', '5', '6'] and (min(_t3), max(_t3)) == (24, 35) and (min(_t35), max(_t35)) != (24, 35)
assert PF['bee5_first_two_yellow_trips'] == '11 14' and PF['yellow_span_lo_without_bee5_first'] == '14' and [r[0] for r in py if r[2] == '7'] == ['14'] and [(r[2], r[3]) for r in py if r[0] in ('11', '14')] == [('5', '0.73'), ('7', '0.81')] and [x['seq'] for x in J['bees']['5'] if x['bout'] == 11] == ['12223345']
N['PC_CLOSING_FIRST_WORDS'] = _and([str(x) for x in _f1]); assert 'begin at bouts ' + ', '.join(str(x) for x in _f1) in re.sub(r'\s+', ' ', open(U + 'reader/second-look-report.md', encoding='utf-8').read()), 'the trips the checker of 9 December took for the second row'
N['PC_CLOSING_THIRD_WORDS'] = _and([str(x) for x in _t3]); N['PC_CLOSING_THIRD_BEE3_WITH_5'] = str(_t35[2]); N['PC_CLOSING_FIRST_LO_AS_FILED'], N['PC_CLOSING_FIRST_HI_AS_FILED'] = str(min(_f1)), str(max(_f1)); N['PC_CLOSING_FIRST_LO_WITH_5'], N['PC_CLOSING_FIRST_HI_WITH_5'] = str(min(_f15)), str(max(_f15))
assert _fits('as_filed') == {'share': 'no', 'last5': 'no', 'five_running': 'no', 'figure2_24_to_35': 'yes', 'text_s1_20_to_33': 'no'} and _fits('with_that_5') == {'share': 'yes', 'last5': 'yes', 'five_running': 'yes', 'figure2_24_to_35': 'no', 'text_s1_20_to_33': 'yes'}
assert (min(_f15), max(_f15)) == (20, 33) and (min(_f1), max(_f1)) != (20, 33) and PF['changes_giving_all_and_figure2'] == '0' and _t35[2] < 24
RL = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U + 'radar-look.out', encoding='utf-8').read()))
assert [RL['s8_inside_' + k_] for k_ in '12345'] == ['yes', 'yes', 'yes', 'yes', 'no'] and [RL['s9_inside_' + k_] for k_ in '12345'] == ['yes'] * 5 and int(RL['s8_side_fit_worst_m']) <= 2 and int(RL['s9_side_fit_worst_m']) <= 2
N['RADAR_S8_OTHERS_HI'] = str(max(int(RL['s8_nearest_m_' + k_]) for k_ in '1234')); N['RADAR_S8_NEAREST_M_5'] = RL['s8_nearest_m_5']; N['RADAR_S9_ALL_HI'] = str(max(int(RL['s9_nearest_m_' + k_]) for k_ in '12345'))
assert int(N['RADAR_S8_NEAREST_M_5']) >= 10 and int(N['RADAR_S8_OTHERS_HI']) <= 2 and int(N['RADAR_S9_ALL_HI']) <= 4
_BR = re.sub(r'\s+', ' ', open(U + 'reader/bold-check-report.md', encoding='utf-8').read()); _rows = open(U + 'reader/bold-check-report.md', encoding='utf-8').read(); _rows = _rows[_rows.index('**(2) Sentences I would not sign.**'):_rows.index('On "counted there"')]
assert sum(1 for l_ in _rows.split('\n') if l_.startswith('| ') and not l_.startswith('| where')) == 14, 'the checker would not sign fourteen sentences'
for q_ in ('There is no difference in any figure.', 'Not quite, as worded.', 'equals my reading in all 226 trips', 'I tried about nine ways of counting, so treat the Text S1 match with care.', 'but not its spreads for landings again', 'So no single character gives all four statements.', 'By the first yellow trips (19, 23, 15, 28, 11, 19, 14) the figures never fall and no pair clashes.', '"Lacks" takes the table to be the one in error.', 'Video S8. Individual 3 on foraging bout 22.'):
    assert q_ in _BR.replace('**', ''), 'not in the checker\'s report: ' + q_
_first = {k_: [x for x in v_ if not x['second_phase']] for k_, v_ in J['bees'].items()}
assert sorted((k_, x['bout'], x['seq']) for k_, v_ in _first.items() for x in v_[-5:] if len(set(x['seq'])) < 5) == [('3', 22, '4321'), ('7', 20, '1345')], 'the only two of the 35 last trips that lack a flower'
_MK = json.load(open(U + 'paper-marks.json', encoding='utf-8')); _mk = lambda k_, b_: next(x for x in _MK[k_] if x['bout'] == b_)
assert (_mk('4', 23)['seq'], _mk('4', 23)['bold']) == ('5432554321421', '.....BBBBB...') and (_mk('5', 11)['seq'], _mk('5', 11)['bold']) == ('12223345', 'BBBBBBBB')
assert (_mk('1', 20)['seq'], _mk('1', 20)['bold'], _mk('1', 20)['high']) == ('54321', '.....', 'YYYYY') and 'bee 1 trip 20 54321' in PCO and (_mk('1', 36)['seq'], set(_mk('1', 36)['high'])) == ('123345', {'Y'})
assert [x for x in J['bees']['3'] if x['bout'] == 22][0]['radar'] is True and (PF['own_round_up'], PF['own_round_down']) == (F['real_way_1'], F['real_way_5']) == ('4', '3')
assert max(pm, key=lambda r: float(r[4]) - float(r[2]))[1] == PF['yellow_span_lo'] == PF['pm_round_gap_largest_at_trip'] and '%.2f' % max(float(r[4]) - float(r[2]) for r in pm) == PF['pm_round_gap_largest']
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
# ---- added 10 December 2026 (section 13): four trips of bee 3 as the radar saw them (radar_trips.py); the page plays them
RT = json.load(open(U + 'radar-trips.json', encoding='utf-8')); RTO = open(U + 'radar-trips.out', encoding='utf-8').read(); RF = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', RTO)); RCO = open(U + 'radar-clock.out', encoding='utf-8').read(); RCF = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', RCO))
for k_, v_ in RF.items(): N['RT_' + k_.upper()] = v_
for k_, v_ in RCF.items(): N['RC_' + k_.upper()] = v_
rt = [l.split(' | ')[1:] for l in re.findall(r'(?m)^RT \| .+$', RTO)]; assert len(rt) == 4 and all(len(r) == 10 for r in rt); T['RT'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % tuple(r) for r in rt)
_clock = lambda s_: ('%d min %d s' % divmod(int(round(float(s_))), 60)) if float(s_) >= 60 else '%d s' % round(float(s_))
for t_ in ('22', '23', '24', '25'): N['RT%s_CLOCK' % t_] = _clock(RF['trip%s_seconds' % t_]); N['RT%s_PLAYED' % t_] = '%.0f' % (float(RF['trip%s_seconds' % t_]) / 15)
N['RADAR_SPEED'] = re.search(r'const RADAR_SPEED = (\d+);', open(U + 'page/core.js', encoding='utf-8').read()).group(1); assert N['RADAR_SPEED'] == '15'
N['RT_SECONDS_LO'], N['RT_SECONDS_HI'] = _clock(min(float(RF['trip%d_seconds' % t_]) for t_ in (22, 23, 24, 25))), _clock(max(float(RF['trip%d_seconds' % t_]) for t_ in (22, 23, 24, 25)))
N['RT_MOVING_LO'], N['RT_MOVING_HI'] = str(min(int(RF['trip%d_moving' % t_]) for t_ in (22, 23, 24, 25))), str(max(int(RF['trip%d_moving' % t_]) for t_ in (22, 23, 24, 25)))
N['RT_STARTS_LO'], N['RT_STARTS_HI'] = str(min(int(RF['trip%d_starts' % t_]) for t_ in (22, 23, 24, 25))), str(max(int(RF['trip%d_starts' % t_]) for t_ in (22, 23, 24, 25))); N['RT_ENDS_LO'], N['RT_ENDS_HI'] = str(min(int(RF['trip%d_ends' % t_]) for t_ in (22, 23, 24, 25))), str(max(int(RF['trip%d_ends' % t_]) for t_ in (22, 23, 24, 25)))
N['RT_LENGTH_LO'], N['RT_LENGTH_HI'] = str(min(int(RF['trip%d_length' % t_]) for t_ in (22, 23, 24, 25))), str(max(int(RF['trip%d_length' % t_]) for t_ in (22, 23, 24, 25)))
N['RC_TURN_LO'], N['RC_TURN_HI'] = min(RCF['s%d_turn' % v_] for v_ in (8, 9, 10, 11)), max(RCF['s%d_turn' % v_] for v_ in (8, 9, 10, 11)); N['RC_CLOCK_OFF_HI'] = max(RCF['s%d_clock_off' % v_] for v_ in (8, 9, 10, 11))
# words that lean on these: every trip's bells are the cameras' list at 6 and at 8 m, three of four at 10 m; trip 22 rings no flower 5; the reader of the numbers made no mistake against the eye and no number falls;
# the trips are bee 3's last four in the pentagon and each is marked as tracked by radar in the paper's list; "most of a trip is sitting": on the move for less than a third of each
assert all(RF['trip%d_bells' % t_] == RF['trip%d_cameras' % t_] == [x['seq'] for x in J['bees']['3'] if x['bout'] == t_][0] for t_ in (22, 23, 24, 25)) and RF['trip22_bells'] == '4321' and (RF['trips_whose_bells_are_the_cameras_at_6_m'], RF['trips_whose_bells_are_the_cameras_at_8_m'], RF['trips_whose_bells_are_the_cameras_at_10_m']) == ('4', '4', '3')
assert RCF['clock_digits_read_otherwise'] == '0' and all(RCF['s%d_falls' % v_] == '0' for v_ in (8, 9, 10, 11)) and float(N['RC_CLOCK_OFF_HI']) <= 1.0 and N['BEE3_BOUTS'] == '25' and RT['bee'] == '3' and sorted(RT['trips']) == ['22', '23', '24', '25']
assert 2 * int(RF['trip25_near']) > int(RF['trip25_seconds']), 'most of trip 25 within 8 m of a flower'
assert all(3 * int(RF['trip%d_moving' % t_]) < int(RF['trip%d_seconds' % t_]) for t_ in (22, 23, 24, 25)) and int(RF['cover_lo']) >= 95 and float(RF['rings_worst_fit_m']) <= 2.0 and all(float(RF['trip%d_ends' % t_]) <= 20 for t_ in (22, 23, 24, 25))
assert [t_ for t_ in (22, 23, 24, 25) if int(RF['trip%d_fixes_after_its_end' % t_]) > 0] == [23] and int(RF['trip22_ends']) > 15 and all(int(RF['trip%d_ends' % t_]) <= 15 for t_ in (23, 24, 25))
QR = re.sub(r'\s+', ' ', open(DD + 'paper-2012.txt', encoding='utf-8').read())
for q_ in ('Video S8. Individual 3 on foraging bout 22.', 'Video S9. Individual 3 on foraging bout 23.', 'Video S10. Individual 3 on foraging bout 24.', 'Video S11. Individual 3 on foraging bout 25.', 'Overall, the bees travelled 458.10±29.14 m ( n = 5 bees)'): assert q_ in QR, q_
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
# ---- added 10 December 2026 (section 14): the fourth sheet (does the rule for the radar's bells hold on the other bees?), its two scores, and all eleven radar trips (radar_trips_all.py), which the page now plays
import hashlib as _hl
RA = json.load(open(U + 'radar-trips-all.json', encoding='utf-8')); RAO = open(U + 'radar-trips-all.out', encoding='utf-8').read(); AF_ = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', RAO)); RCA = dict(re.findall(r'(?m)^FIG (\S+) (.+)$', open(U + 'radar-clock-all.out', encoding='utf-8').read()))
for k_, v_ in AF_.items(): N['RA_' + k_.upper()] = v_
for k_, v_ in RCA.items(): N['RCA_' + k_.upper()] = v_
ra = [l.split(' | ')[1:] for l in re.findall(r'(?m)^RA \| .+$', RAO)]; assert len(ra) == 11 and all(len(r) == 11 for r in ra); T['RA'] = '\n'.join('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % tuple(r) for r in ra)
N['RA_SECONDS_LO_CLOCK'], N['RA_SECONDS_HI_CLOCK'] = _clock(AF_['seconds_lo']), _clock(AF_['seconds_hi']); N['RCA_TURN_LO'], N['RCA_TURN_HI'] = min(v_ for k_, v_ in RCA.items() if k_.endswith('_turn')), max(v_ for k_, v_ in RCA.items() if k_.endswith('_turn')); N['RCA_CLOCK_OFF_HI'] = max(v_ for k_, v_ in RCA.items() if k_.endswith('_clock_off'))
S4a = open(U + 'score-4.out', encoding='utf-8').read(); S4b = open(U + 'score-4-seven.out', encoding='utf-8').read()
def _lines(s_): return re.findall(r'(?m)^LINE (\d)(b?) \(odds ([\d.]+)\): (HELD|FAILED|VOID)\s+\| (.+)$', s_)
la, lb = _lines(S4a), _lines(S4b); assert len(la) == 9 and len(lb) == 9 and [x[3] for x in la] == ['VOID'] * 4 + ['HELD', 'HELD', 'FAILED', 'FAILED', 'HELD'] and [x for x in la if x[1]] == [x for x in lb if x[1]]
EXP4 = {'1': 'At least five in seven of the scored trips match', '2': 'Every scored trip matches', '3': 'No scored trip rings a flower that its list does not have at that place', '4': 'No scored trip lacks a bell that its list has', '5': 'Every scored trip whose clock I had not read when this sheet was posted (all but bee 1\'s trip 36 and bee 2\'s trip 24) took between 3 and 13 minutes',
        '1b': 'At least three of the four match', '2b': 'All four match', '3b': 'None of the four has a bell too many', '4b': 'None of the four has a bell too few'}
_sheet4 = re.sub(r'\s+', ' ', open(U + 'expectations-4.md', encoding='utf-8').read())
for k_, w_ in EXP4.items(): assert w_ in _sheet4, 'not on the sheet: ' + w_
T['SCORE4'] = '\n'.join('| %s%s. %s | %d | %s | %s | %s |' % (n_, b_, EXP4[n_ + b_], round(100 * float(o_)), {'HELD': 'held', 'FAILED': 'failed', 'VOID': 'void'}[next(x[3] for x in la if x[0] + x[1] == n_ + b_)], {'HELD': 'held', 'FAILED': 'failed', 'VOID': 'void'}[v_], w_) for n_, b_, o_, v_, w_ in lb)
N['S4_HELD'] = str(sum(1 for x in lb if x[3] == 'HELD')); N['S4_FAILED'] = str(sum(1 for x in lb if x[3] == 'FAILED')); N['S4_LINES'] = str(len(lb)); assert (N['S4_HELD'], N['S4_FAILED']) == ('4', '5')
N['S4_BRIER_FIRST'] = re.search(r'BRIER over the 5 settled: mine ([\d.]+); flat one half 0.250', S4b).group(1); N['S4_BRIER_SECOND'] = re.search(r"BRIER over the second form's 4: mine ([\d.]+); flat one half 0.250", S4b).group(1)
N['SEAL4_LIST'] = _hl.sha256(open(U + 'sealed-4.sha256', 'rb').read()).hexdigest(); N['SEAL4_SHEET'] = _hl.sha256(open(U + 'sealed/expectations-4.md.as-sealed', 'rb').read()).hexdigest(); assert open(U + 'expectations-4.md', 'rb').read() == open(U + 'sealed/expectations-4.md.as-sealed', 'rb').read()
# the board's own stamps of the seal and of the two scores (the posts are found by their words; no time is typed)
_board = open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read(); _posts = re.findall(r'(?m)^\*\*(\d\d:\d\d) UTC, 10 Dec \(Noon\)\.\*\* (.*)$', _board)
_seal = [t_ for t_, w_ in _posts if N['SEAL4_LIST'] in w_ and N['SEAL4_SHEET'] in w_]; _sc1 = [t_ for t_, w_ in _posts if 'The score of the sheet sealed in my post before this one' in w_]; _sc2 = [t_ for t_, w_ in _posts if "the same sealed sheet's first form is scored on all seven trips" in w_]
assert len(_seal) == 1 and len(_sc1) == 1 and len(_sc2) == 1 and _seal[0] < _sc1[0] < _sc2[0], (_seal, _sc1, _sc2); N['SEAL4_POSTED'], N['SCORE4_POSTED'], N['SCORE4_SEVEN_POSTED'] = _seal[0], _sc1[0], _sc2[0]
# words that lean on these figures: at 8 m the bells are the cameras' list AS IT STANDS on all eleven trips, and with a landing again counted once on nine; the two that differ are the two whose list has such a landing;
# at 6 m ten and at 10 m nine as it stands; five bees; the last trip of each of those five is among them; the page's data for bee 3 is what section 13 has
assert (AF_['trips'], AF_['bees'], AF_['bells_are_the_list_as_it_stands_at_8_m'], AF_['bells_are_the_list_counted_once_at_8_m'], AF_['bells_are_the_list_as_it_stands_at_6_m'], AF_['bells_are_the_list_as_it_stands_at_10_m']) == ('11', '5', '11', '9', '10', '9')
assert (AF_['trips_whose_list_has_a_landing_again'], AF_['of_them_bells_are_the_list_as_it_stands']) == ('2', '2') and 'bee 1 trip 36: the list 123345, the bells 123345; bee 2 trip 25: the list 543211, the bells 543211' in RAO and AF_['last_trips_of_their_bees'] == '1 2 3 4 5'
assert all(RA['trips']['3'][k_]['points'] == RT['trips'][k_]['points'] and RA['trips']['3'][k_]['bells'] == RT['trips'][k_]['bells'] for k_ in RT['trips']) and all(''.join(str(b_[1]) for b_ in v_['bells']) == [x['seq'] for x in J['bees'][bee_] if x['bout'] == int(k_)][0] for bee_, tr_ in RA['trips'].items() for k_, v_ in tr_.items())
assert RCA['clock_digits_read_otherwise'] == '0' and all(v_ == '0' for k_, v_ in RCA.items() if k_.endswith('_falls')) and float(N['RCA_CLOCK_OFF_HI']) <= 1.0 and int(AF_['cover_lo']) >= 90 and '938' == AF_['seconds_hi'] and AF_['b2t25_seconds'] == '938'
N['RA_B2T25_CLOCK'] = _clock(AF_['b2t25_seconds']); N['RA_TRIPS_WORDS'] = 'eleven'; N['RA_BEES_WORDS'] = 'five'
for q_ in ('Video S3. Individual 1 on foraging bout 36.', 'Video S4. Individual 1 on foraging bout 37.', 'Video S5. Individual 2 on foraging bout 24.', 'Video S6. Individual 2 on foraging bout 25.', 'Video S7. Individual 2 on foraging bout 26.', 'Video S12. Individual 4 on foraging bout 37.', 'Video S13. Individual 5 on foraging bout 28.'): assert q_ in QR, q_
json.dump({'N': N, 'T': T}, open(U + 'numbers.json', 'w', encoding='utf-8'), indent=1, sort_keys=True)
open(U + 'page/data.js', 'w', encoding='utf-8').write('const DATA = ' + json.dumps({'real': real, 'order': sorted(real), 'radar': {bee_: {k_: {'seconds': v_['seconds'], 'points': v_['points'], 'bells': v_['bells']} for k_, v_ in tr_.items()} for bee_, tr_ in RA['trips'].items()}}, ensure_ascii=False) + ';\n')
print('numbers.json: %d figures, %d tables; page/data.js: %d real bees, %d trips' % (len(N), len(T), len(real), sum(len(v) for v in real.values())))
