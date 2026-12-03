"""make-numbers3.py -- every figure of the third report's write-up, taken by program from the outputs (score-3.first.out, score-3.tally.out,
analyse3.out on the sealed ledger, analyse3m.out with the marks filled in, looks3.out, looks3b.out, collect3.out, marks-merge.out).  A figure that
cannot be found stops the program."""
import csv, json, re, sys
O = '/home/agent2/odds3/'; N = {}
def rd(n): return open(O + n, encoding='utf-8').read()
def find(t, pat, what):
    m = re.search(pat, t)
    if not m: sys.exit('make-numbers3.py: not found: ' + what)
    return m.groups()
S = rd('score-3.first.out'); T = rd('score-3.tally.out'); A = rd('analyse3.out'); AM = rd('analyse3m.out'); K = rd('looks3.out'); KB = rd('looks3b.out'); C = rd('collect3.out'); MM = rd('marks-merge.out')
LINE = r' +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+); Brier ([\d.]+)'; RNG = r' +\[held ([\d.]+) to ([\d.]+); held less said ([+-][\d.]+) to ([+-][\d.]+); Brier ([\d.]+) to ([\d.]+)\]'
def grab(text, name, key, ranges=False):
    a = find(text, r'   ' + re.escape(name) + LINE + (RNG if ranges else ''), name); N.update({key + '_n': a[0], key + '_said': a[1], key + '_held': a[2], key + '_gap': a[3].replace('-', '−'), key + '_brier': a[4]})
    if ranges: N.update({key + '_gap_lo': a[7].replace('-', '−'), key + '_gap_hi': a[8].replace('-', '−'), key + '_held_lo': a[5], key + '_held_hi': a[6]})
a = find(T, r'TALLY: (\d+) held, (\d+) failed, (\d+) not scorable, of (\d+); expected by my odds ([\d.]+); Brier score ([\d.]+)', 'tally'); N.update(sheet_held=a[0], sheet_failed=a[1], sheet_lines=a[3], sheet_expected=a[4], sheet_brier=a[5])
for nm, pat in (('a1', r'A1 SAID +\w+: over (\d+) settled lines I said ([\d.]+)'), ('a3', r'A3 BRIER +\w+: Brier score ([\d.]+)'), ('a4', r'A4 WORKED +\w+: of (\d+) lines marked worked, ([\d.]+) held'), ('a5', r'A5 GUESSED +\w+: of (\d+) lines marked guessed, ([\d.]+) held'),
                ('a6', r'A6 GUESSED TOO SURE +\w+: on the guessed lines I said ([\d.]+) and ([\d.]+) held: said less held ([+-][\d.]+)'), ('a7', r'A7 LATER WORSE +\w+: Brier score of the studies of 23 to 26 November ([\d.]+) \((\d+) lines\), of 30 November to 2 December ([\d.]+) \((\d+) lines\)'),
                ('a8', r'A8 NINE IN TEN +\w+: of (\d+) lines at 0.9 or more, ([\d.]+) held'), ('a9', r'A9 MIDDLE +\w+: of (\d+) lines from 0.6 to under 0.8, ([\d.]+) held'),
                ('a10', r'A10 RANGE AND DIRECTION +\w+: on records of the world: of (\d+) range lines ([\d.]+) held, of (\d+) direction lines ([\d.]+)'), ('a11', r'A11 WORLD AND MATHEMATICS +\w+: of (\d+) lines of mathematics ([\d.]+) held, of (\d+) lines on records of the world ([\d.]+): difference ([+-][\d.]+)'),
                ('a12', r'A12 TOO SURE OF THE WORLD +\w+: on records of the world I said ([\d.]+) and ([\d.]+) held: said less held ([+-][\d.]+)'), ('a2', r'A2 GAP +\w+: held ([\d.]+) less said ([\d.]+): ([+-][\d.]+)')):
    for i, v in enumerate(find(S, pat, nm)): N['%s_%d' % (nm, i + 1)] = v.replace('-', '−') if v[0] in '+-' else v
grab(A, 'all', 'all', True); a = find(C, r'ALL: (\d+) rows in (\d+) studies and (\d+) sheets: failed (\d+), half (\d+), held (\d+), not-scorable (\d+), part (\d+), void (\d+); settled .*?: (\d+)', 'collect'); N.update(rows=a[0], studies=a[1], sheets=a[2], n_failed=a[3], n_half=str(int(a[4]) + int(a[7])), n_held=a[5], n_out=str(int(a[6]) + int(a[8])), settled=a[9])
for nm, key in (('below 0.6', 'b1'), ('0.6 to under 0.8', 'b2'), ('0.8 to under 0.9', 'b3'), ('0.9 and more', 'b4')): grab(A, nm, key)
for nm, key in (('worked', 'worked'), ('read', 'read'), ('remembered', 'remembered'), ('guessed', 'guessed'), ('none', 'nomark')): grab(AM, nm, 'm_' + key, key in ('worked', 'guessed', 'nomark'))
for nm, key in (('23 to 26 November', 'early'), ('30 November to 2 December', 'late')): grab(A, nm, key, True)
for nm, key in (('kind: exact', 'exact'), ('kind: range', 'range'), ('kind: direction', 'direction'), ('domain: mathematics', 'maths'), ('domain: simulation', 'sim'), ('domain: records', 'rec')): grab(A, nm, key, True)
for nm, key in (('records, range', 'rec_range'), ('records, direction', 'rec_dir'), ('simulation, range', 'sim_range'), ('direction, sign or order only', 'dir_sign'), ('direction, with a margin', 'dir_margin')): grab(A, nm, key)
a = find(A, r'the two readers agree on the kind of (\d+) of (\d+) settled lines, on the domain of (\d+)', 'agree'); N.update(agree_kind=a[0], agree_dom=a[2])
for nm, key in (('first: 21 and 22 November', 'l1'), ('second: 22 and 23 November', 'l2'), ('third: 23 November to 2 December', 'l3'), ('all three', 'l123')): grab(K, nm, key)
a = find(K, r'lowest ([+-][\d.]+) \(without (agent2-[\w-]+)\); highest ([+-][\d.]+) \(without (agent2-[\w-]+)\)', 'leave one out'); N.update(loo_lo=a[0], loo_hi=a[2]); assert a[1] == 'agent2-peel' and a[3] == 'agent2-rain-before-seven'
a = find(K, r'studies in which more held than I said: (\d+) of (\d+); fewer: (\d+)', 'studies more'); N.update(st_more=a[0], st_fewer=a[2])
for nm, key in (('records, range, 0.8 and more', 'rr8'), ('records, direction, 0.8 and more', 'rd8'), ('records, the two sheets of 2 December (rain)', 'rain'), ('records, all other studies', 'rec_rest')): grab(K, nm, key)
a = find(K, r'a shift learnt from the first two \(their held less said, ([+-][\d.]+),', 'shift'); N.update(shift=a[0])
a = find(K, r"a worked line at 0\.95 \(the (\d+) worked lines of the third ledger; I had said ([\d.]+) on them\): Brier of all lines ([\d.]+); of the worked lines ([\d.]+) from ([\d.]+)", 'worked rule'); N.update(wr_n=a[0], wr_said=a[1], wr_brier=a[3], wr_brier_from=a[4])
a = find(K, r"pricing each worked, remembered or guessed line of the third ledger \((\d+) lines\) at its mark's share in the second: Brier ([\d.]+); my odds on the same lines ([\d.]+)", 'mark rates'); N.update(mr_n=a[0], mr_brier=a[1], mr_mine=a[2])
a = find(K, r'the third ledger, second scorings +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+)', 'second scorings'); N.update(second_held=a[2], second_gap=a[3]); a = find(K, r'lines whose verdict differs between the two scorings: (\d+)', 'differ'); N.update(second_differ=a[0])
for nm, key in (('a shift of', 'c_shift'), ('a stretch and a shift on the log-odds', 'c_log'), ('a worked line at 0.95 ', 'c_worked'), ('a worked line at 0.95 and the shift on the others', 'c_both')):
    a = find(KB, re.escape(nm) + r'.*?Brier ([\d.]+); gain ([\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\); better in (\d+) of the 19 studies', key); N.update({key + '_brier': a[0], key + '_gain': a[1], key + '_lo': a[2].replace('-', '−'), key + '_hi': a[3], key + '_st': a[4]})
a = find(MM, r'(\d+) readings; (\d+) whose words are not on the cited line', 'marks'); N.update(marks_read=a[0]); assert a[1] == '0'
rows = list(csv.DictReader(open(O + 'lines3m.csv', encoding='utf-8'))); w = [r for r in rows if r['mark'] == 'worked' and r['value'] != '']; N['worked_held_n'] = str(sum(1 for r in w if r['value'] == '1')); assert len(w) == int(N['m_worked_n'])
h9 = [r for r in rows if r['value'] != '' and float(r['odds']) >= 0.9]; assert all(r['value'] == '1' for r in h9) and len(h9) == int(N['b4_n'])
rn = [r for r in rows if r['study'] == 'agent2-rain-before-seven']; N['rain_lines'] = str(len(rn)); N['rain_share'] = str((200 * len(rn) + int(N['settled'])) // (2 * int(N['settled'])))            # in 100, to the nearest whole, from the counts
KC = rd('looks3c.out'); mm = lambda x: x.replace('-', '−')
a = find(KC, r'without the peel study +(\d+) lines; I said ([\d.]+); held ([\d.]+); held less said ([+-][\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)', 'without peel'); N.update(np_n=a[0], np_said=a[1], np_held=a[2], np_gap=a[3], np_lo=a[4], np_hi=a[5])
a = find(KC, r'the peel study: (\d+) lines; I said ([\d.]+); held ([\d.]+)', 'peel'); N.update(peel_n=a[0], peel_said=a[1], peel_held=a[2])
a = find(KC, r'the surplus .*?: ([\d.]+) lines; of it the peel study ([\d.]+)', 'surplus'); N.update(surplus=a[0], surplus_peel=a[1]); assert 0.45 < float(a[1]) / float(a[0]) < 0.55, 'the write-up says half'
a = find(KC, r"the mean of the (\d+) studies' differences ([+-][\d.]+); (\d+) of (\d+) above nought \(a fair coin gives \d+ or more with chance ([\d.]+)\)", 'studies once'); N.update(st_mean=a[1], st_p=a[4]); assert a[2] == N['st_more']
for nm, key in (('below 0.6', 'npb1'), ('0.6 to under 0.8', 'npb2'), ('0.8 to under 0.9', 'npb3'), ('0.9 and more', 'npb4')):
    a = find(KC, r'      ' + re.escape(nm) + r' +(\d+) lines; I said ([\d.]+); held ([\d.]+)', key); N.update({key + '_n': a[0], key + '_said': a[1], key + '_held': a[2]})
a = find(KC, r'2\. THE LINES PRICED BELOW ONE HALF.*\n +(\d+) lines; I said ([\d.]+); held ([\d.]+)', 'below half'); N.update(low_n=a[0], low_said=a[1], low_held=a[2])
a = find(KC, r'I gave my side ([\d.]+) on average and it was right ([\d.]+) of the time', 'folded'); N.update(fold_said=a[0], fold_right=a[1])
for nm, key in (('the shortfall of the first two ledgers together', 'k_s12'), ('the shortfall of the first ledger alone', 'k_s1'), ('the shortfall of the second ledger alone', 'k_s2'), ('without the peel study', 'k_s12np'), ('marks read from the sheets too: 90 lines', 'k_w'), ('only the marks the score files print: 69 lines', 'k_ws'), ('a worked line at 0.95, without the peel study (60 lines', 'k_wnp')):
    a = find(KC, re.escape(nm) + r'\)? +gain ([\d.]+) \(([+-][\d.]+) to ([+-][\d.]+)\)', key); N.update({key: a[0], key + '_lo': mm(a[1]), key + '_hi': a[2]})
a = find(KC, r'a shift of ([+-][\d.]+) \(the shortfall of the first ledger alone\)', 's1'); N['s1'] = a[0]; a = find(KC, r'a shift of ([+-][\d.]+) \(the shortfall of the second ledger alone\)', 's2'); N['s2'] = a[0]
a = find(KC, r'the worked lines: (\d+) of (\d+) held with the marks read from the sheets; (\d+) of (\d+) on the marks the score files print; they lie in (\d+) studies, (\d+) of them in the peel study; priced at 0.9 or more: (\d+); below 0.8: (\d+)', 'worked detail'); N.update(ws_held=a[2], ws_n=a[3], w_studies=a[4], w_peel=a[5], w_high=a[6], w_low=a[7]); assert a[0] == N['worked_held_n'] and a[1] == N['m_worked_n']
a = find(KC, r'4\. THE SECOND SCORINGS.*\n +(\d+): ', 'second scorings'); N['second_differ_all'] = a[0]
PL = r' +(\d+) lines; I said ([\d.]+); held ([\d.]+)'
for nm, key in (('kind: exact, without the largest study', 'x_exact'), ('kind: range, without the largest study', 'x_range'), ('kind: direction, without the largest study', 'x_dir'), ('domain: mathematics, without the largest study', 'x_maths'),
                ('domain: simulation, without the largest study', 'x_sim'), ('simulation lines of the largest study', 'x_simpeel'), ('   ranges', 'y_range'), ('   directions', 'y_dir'), ("the rain study's own lines at 0.8 or more", 'y_rain')):
    a = find(KC, re.escape(nm) + PL, key); N.update({key + '_n': a[0], key + '_said': a[1], key + '_held': a[2]})
N['rec_gap_lo_sl'] = mm('%+.3f' % -float(N['rec_gap_hi'].replace('−', '-'))).replace('+', '+'); N['rec_gap_hi_sl'] = '%+.3f' % -float(N['rec_gap_lo'].replace('−', '-'))      # the same range as said less held
json.dump(N, open(O + 'numbers3.json', 'w'), indent=0, ensure_ascii=False); print('numbers3.json: %d figures' % len(N))
